"""Local extraction component tests, deliberately outside the CI unit-test suite.

From the repository root (no running application stack or AWS credentials needed):

    docker compose run --build --rm extraction-tests

Append ``-k tiff`` or ``-k inline`` to select a case. The disposable
container isolates intermediate images written directly to /tmp by production
code. To retain crops and logs, additionally mount a host directory at /artifacts
and append ``--basetemp=/artifacts/extraction-tests --log-file=/artifacts/test.log``.
Use a dedicated basetemp directory: pytest clears it before running.

For an already configured native environment, run from lambdas/image_processor:

    PYTHONPATH=.:form-tools AWS_XRAY_SDK_ENABLED=false \
        uv run python -m pytest -v local_tests/test_extraction.py

These tests run the real conversion, barcode/OCR identification, alignment,
cropping and checkbox selection. Expected dimensions and text are recorded here,
independently of the extraction metadata; no reference images are generated or
automatically accepted. Pixel-level golden-image comparisons can be added later.
"""

from collections import Counter
from dataclasses import dataclass
import logging
from pathlib import Path
import re

import cv2
import pytest
import pytesseract
from aws_xray_sdk import global_sdk_config

from app.utility.bucket_manager import ScanLocation, ScanLocationStore
from app.utility.custom_logging import LogMessageDetails
from app.utility.extraction_service import ExtractionService
from app.utility.path_selection_service import PathSelectionService


PROCESSOR_ROOT = Path(__file__).resolve().parents[1]
FIXTURES = (
    PROCESSOR_ROOT.parents[1]
    / "local-services"
    / "localstack-request-handler"
    / "s3-uploads"
)

MAIN_FIELDS = {
    "instructions",
    "preferences",
    "continuation_checkbox_instructions",
    "continuation_checkbox_preferences",
}
CONTINUATION_FIELDS = {
    "continuation_sheet_p1",
    "continuation_sheet_p2",
    "instructions_checkbox_p1",
    "instructions_checkbox_p2",
    "preferences_checkbox_p1",
    "preferences_checkbox_p2",
}
MAIN_CROPS = {
    "instructions": ((335, 1435), "have some instructions"),
    "preferences": ((335, 1435), "have some prefs"),
}
@dataclass(frozen=True)
class ExtractionCase:
    scan: str
    template: str
    meta: str
    crops: dict[str, tuple[tuple[int, int], str]]
    continuations: tuple[str, ...] = ()
    continuation_meta: str = "lpc"
    continuation_count: int = 0
    dark_fields: frozenset[str] = frozenset()
    identification: str = "barcode"


INLINE_CROPS = {
    "instructions": ((335, 1435), "attorneys must not do anything"),
    "preferences": ((335, 1435), "prefer to be treated in a preferential manner"),
    "continuation_instructions_1": ((725, 1435), "attorneys must not do anything"),
    "continuation_preferences_1": (
        (725, 1435),
        "prefer to be treated in a preferential manner",
    ),
}

CASES = [
    pytest.param(
        ExtractionCase("LP1F-Scan.pdf", "LP1F", "lp1f", MAIN_CROPS),
        id="lp1f",
    ),
    pytest.param(
        ExtractionCase(
            "LP1H-Scan.pdf",
            "LP1H",
            "lp1h",
            {
                "instructions": ((335, 1435), "some instructions"),
                "preferences": ((335, 1435), "some preferences"),
            },
        ),
        id="lp1h",
    ),
    pytest.param(
        ExtractionCase(
            "LP1F-Scan.tiff", "LP1F", "lp1f", MAIN_CROPS, identification="OCR"
        ),
        id="lp1f-tiff-ocr",
    ),
    pytest.param(
        ExtractionCase(
            "LP1F-LP-Scan.pdf",
            "",
            "lp1f_lp",
            {
                "instructions": ((565, 1350), "large print instructions"),
                "preferences": ((555, 1350), "large print preferences"),
                "continuation_preferences_1": (
                    (515, 1350),
                    "the extra preference details",
                ),
            },
            continuations=("LPC-LP-Scan.pdf",),
            continuation_meta="lpc_lp",
            continuation_count=1,
            identification="OCR",
        ),
        id="large-print-with-continuation",
    ),
    *[
        pytest.param(
            ExtractionCase(
                f"LPA-ContinuationSheets-{barcode}-barcode-LP1F.pdf",
                "LP1F",
                "lp1f",
                INLINE_CROPS,
                continuation_meta="lpc_as_part_of_scan",
                continuation_count=2,
                identification="barcode" if barcode == "working" else "OCR",
            ),
            id=f"inline-continuations-{barcode}-barcode",
        )
        for barcode in ("working", "broken")
    ],
    pytest.param(
        ExtractionCase(
            "LP1F-Scan.pdf",
            "LP1F",
            "lp1f",
            {
                **MAIN_CROPS,
                "continuation_preferences_1": (
                    (725, 1435),
                    "these are some continuation sheets instructions that are to be extracted",
                ),
                "continuation_preferences_2": (
                    (725, 1435),
                    "these are some continuation sheets preferences that are to be extracted",
                ),
                "continuation_instructions_1": (
                    (725, 1435),
                    "these are some more continuation sheets instructions that are to be extracted",
                ),
            },
            continuations=("LPC-Scan.pdf", "LPC2-Scan.pdf"),
            continuation_count=2,
        ),
        id="separate-continuations",
    ),
    pytest.param(
        ExtractionCase(
            "LP1F REDACTED 6898.pdf",
            "LP1F",
            "lp1f",
            {
                "instructions": ((335, 1435), "discretionary investment management"),
                "preferences": ((335, 1435), ""),
            },
            continuation_meta="lpc_as_part_of_scan",
            continuation_count=1,
            identification="OCR",
        ),
        id="inline-continuation-not-instructions-or-preferences",
    ),
    pytest.param(
        ExtractionCase(
            "LP1F-Scan-black-instructions.pdf",
            "LP1F",
            "lp1f",
            {
                "instructions": ((335, 1435), ""),
                "preferences": ((335, 1435), ""),
            },
            dark_fields=frozenset({"instructions"}),
        ),
        id="dark-instructions",
    ),
]


def fixture_location(filename: str, template: str) -> ScanLocation:
    path = FIXTURES / filename
    assert path.is_file(), f"Missing fixture: {path}"
    return ScanLocation(template=template, location=str(path))


@pytest.fixture
def extraction(tmp_path, monkeypatch, caplog):
    monkeypatch.chdir(PROCESSOR_ROOT)
    caplog.set_level(logging.DEBUG, logger="extraction_service")
    was_enabled = global_sdk_config.sdk_enabled()
    global_sdk_config.set_sdk_enabled(False)
    info = LogMessageDetails()
    service = ExtractionService(
        extraction_folder_path="extraction",
        folder_name="local-test",
        output_folder_path=str(tmp_path),
        info_msg=info,
    )
    try:
        yield service, info, tmp_path
    finally:
        global_sdk_config.set_sdk_enabled(was_enabled)


@pytest.mark.parametrize("case", CASES)
def test_extract_fixture(extraction, case: ExtractionCase):
    service, info, output = extraction
    locations = ScanLocationStore()
    locations.add_scan(fixture_location(case.scan, case.template))
    expected_fields = Counter({(case.meta, field): 1 for field in MAIN_FIELDS})
    continuation_fields = (
        {name for name in CONTINUATION_FIELDS if name.endswith("_p1")}
        if case.continuation_meta == "lpc_as_part_of_scan"
        else CONTINUATION_FIELDS
    )
    expected_fields.update(
        {
            (case.continuation_meta, name): case.continuation_count
            for name in continuation_fields
            if case.continuation_count
        }
    )
    for index, filename in enumerate(case.continuations, start=1):
        locations.add_continuation(
            f"continuation_{index}", fixture_location(filename, "LPC")
        )

    continuation_keys = service.run_iap_extraction(locations)
    expected_continuations = [
        f"continuation_{index}" for index in range(1, case.continuation_count + 1)
    ]
    assert continuation_keys == expected_continuations, (
        f"Expected {expected_continuations}, got {continuation_keys}. "
        f"Template matches: {info.matched_templates}"
    )
    paths = sorted((output / "pass" / service.folder_name).rglob("*.jpg"))
    actual_fields = Counter(
        (
            next(
                part.removeprefix("meta=")
                for part in path.parts
                if part.startswith("meta=")
            ),
            next(
                part.removeprefix("field_name=")
                for part in path.parts
                if part.startswith("field_name=")
            ),
        )
        for path in paths
    )
    assert actual_fields == expected_fields
    assert not [path for path in (output / "fail").rglob("*") if path.is_file()]

    selected = PathSelectionService(service.folder_name).get_selected_paths_for_upload(
        [str(path) for path in paths], continuation_keys
    )
    assert set(selected) == set(case.crops)
    assert len(set(selected.values())) == len(case.crops)

    for field, (expected_shape, expected_text) in case.crops.items():
        image = cv2.imread(selected[field])
        assert image is not None, f"Unreadable {field} crop: {selected[field]}"
        assert image.shape[:2] == expected_shape, f"Wrong dimensions for {field}"
        assert service.image_is_dark(selected[field]) == (field in case.dark_fields), (
            f"Wrong darkness classification for {field}"
        )
        if not expected_text:
            continue
        text = " ".join(
            re.findall(r"[a-z0-9]+", pytesseract.image_to_string(image).lower())
        )
        assert expected_text in text, (
            f"Wrong content for {field}: expected {expected_text!r}, got {text!r}. "
            f"Crop: {selected[field]}"
        )

    assert any(
        message.startswith(f"Match on {case.meta} with {case.identification}")
        for message in info.matched_templates
    ), f"Expected {case.identification} identification: {info.matched_templates}"

def test_unrelated_correspondence_is_not_a_form(extraction):
    service, info, output = extraction
    locations = ScanLocationStore()
    locations.add_scan(
        fixture_location("Correspondence-Bad-Continuation-Scan.pdf", "Correspondence")
    )

    with pytest.raises(Exception, match="^No matches found in any documents$"):
        service.run_iap_extraction(locations)

    assert info.matched_templates == []
    assert not list((output / "pass").rglob("*.jpg"))

"""Alignment regressions using the repository's redacted integration fixtures.

Run from lambdas/image_processor with:
    PYTHONPATH=.:form-tools python -m pytest -q fixture_tests/test_similarity_alignment.py

These are component tests of the known instruction pages, not API integration tests.
They require Poppler, Tesseract and the PDFs in
local-services/localstack-request-handler/s3-uploads.
"""

from pathlib import Path

import cv2
import numpy as np
import pytest
import pytesseract
from pdf2image import convert_from_bytes

from app.utility.custom_logging import LogMessageDetails
from app.utility.extraction_service import ExtractionService
from form_tools.form_operators import FormOperator
from form_tools.form_operators.preprocessors import convert_img_to_grayscale


PROCESSOR = Path(__file__).resolve().parents[1]
UPLOADS = PROCESSOR.parents[1] / "local-services/localstack-request-handler/s3-uploads"

CASES = [
    ("5542_LP1H_redacted.pdf", "lp1h", "vegetarian diet"),
    ("6235_LP1F_redacted.pdf", "lp1f", "out of pocket expenses"),
    ("6480_LP1F_redacted.pdf", "lp1f", "transfer my investments"),
    ("7829_LP1F_redacted.pdf", "lp1f", "court of protection"),
    ("7881_LP1F_REDACTED.pdf", "lp1f", "testamentary disposition"),
    ("8327_LP1H_redacted.pdf", "lp1h", "advance decision"),
    ("9979_LP1H_redacted.pdf", "lp1h", "medical or health records"),
    ("LP1F_redacted.pdf", "lp1f", "transfer my investments"),
    ("lp1Fredacted.pdf", "lp1f", "copy of my will"),
    ("redacted_LPAF_2.pdf", "lp1f", "transfer my investments"),
]


@pytest.mark.parametrize("filename,meta_id,expected_text", CASES, ids=[c[0] for c in CASES])
def test_redacted_instruction_page_alignment(
    filename, meta_id, expected_text, tmp_path, monkeypatch
):
    monkeypatch.chdir(PROCESSOR)
    with (UPLOADS / filename).open("rb") as scan:
        pages = convert_from_bytes(
            scan.read(), first_page=8, last_page=8, output_folder=str(tmp_path), fmt="jpeg"
        )
    page_path = tmp_path / "page.jpg"
    pages[0].save(page_path, "JPEG")
    image = cv2.imread(str(page_path))
    assert image is not None

    operator = FormOperator.create_from_config("extraction/opg-config.yaml")
    meta = operator.form_meta_store("extraction/metadata")[meta_id]
    aligned = operator.align_images_to_template({1: [image]}, meta)
    fields = operator.extract_fields(aligned, meta, as_bytes=False)
    instructions = fields["instructions"]
    preferences = fields["preferences"]
    assert instructions.shape[:2] == (335, 1435)
    assert preferences.shape[:2] == (335, 1435)
    text = " ".join(pytesseract.image_to_string(instructions, config="--psm 6").lower().split())
    assert expected_text in text
    if filename == "8327_LP1H_redacted.pdf":
        assert "welfare records" in text
        assert np.mean(instructions) > 127
        assert np.mean(preferences) > 127
    if filename == "7881_LP1F_REDACTED.pdf":
        assert np.mean(cv2.cvtColor(instructions, cv2.COLOR_BGR2GRAY)) <= 127
        service = ExtractionService("extraction", "test", str(tmp_path), LogMessageDetails())
        for offset, expected_dark in [(0, False), (-20, False), (-100, False), (-120, True)]:
            variant = instructions if offset == 0 else cv2.GaussianBlur(
                cv2.add(instructions, (offset, offset, offset, 0)), (3, 3), 0
            )
            path = tmp_path / f"darkness-{offset}.png"
            assert cv2.imwrite(str(path), variant)
            assert service.image_is_dark(str(path)) is expected_dark


@pytest.mark.parametrize("angle,scale", [(5, 0.95), (-7, 1.05)])
def test_similarity_recovers_known_rotation_and_scale(angle, scale, monkeypatch):
    monkeypatch.chdir(PROCESSOR)
    template = cv2.imread("extraction/opg_images/lp1f_images/page_1.ppm")
    height, width = template.shape[:2]
    transform = cv2.getRotationMatrix2D((width / 2, height / 2), angle, scale)
    transform[:, 2] += [10, -8]
    page = cv2.warpAffine(
        template, transform, (width, height), borderValue=(255, 255, 255)
    )
    operator = FormOperator.create_from_config("extraction/opg-config.yaml").form_page_operator
    detector = operator.detector
    source_keypoints, source_desc = detector.detectAndCompute(convert_img_to_grayscale(page), None)
    template_keypoints, template_desc = detector.detectAndCompute(convert_img_to_grayscale(template), None)
    matches = operator._return_matches(source_desc, template_desc)
    estimated = operator._find_similarity(
        matches, source_keypoints, template_keypoints, page.shape, template.shape
    )
    operator._check_similarity_geometry(estimated, page.shape, template.shape)
    points = np.float32([[[110, 840], [1545, 840], [110, 2010], [1545, 2010]]])
    transformed = cv2.transform(points, transform)
    recovered = cv2.transform(transformed, estimated)
    assert np.max(np.linalg.norm(recovered - points, axis=2)) < 3


def test_strong_perspective_distortion_is_not_accepted(monkeypatch):
    monkeypatch.chdir(PROCESSOR)
    template = cv2.imread("extraction/opg_images/lp1f_images/page_1.ppm")
    height, width = template.shape[:2]
    original = np.float32([[0, 0], [width, 0], [width, height], [0, height]])
    distorted = np.float32(
        [[0, 0], [width, 0], [width * 0.9, height], [width * 0.1, height]]
    )
    page = cv2.warpPerspective(
        template,
        cv2.getPerspectiveTransform(original, distorted),
        (width, height),
        borderValue=(255, 255, 255),
    )
    operator = FormOperator.create_from_config("extraction/opg-config.yaml")
    with pytest.raises(RuntimeError, match="inlier|geometry|distort|limit"):
        operator.form_page_operator.align_image_to_template(page, template)

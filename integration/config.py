# Setup Data

environment = {
    "local": {
        "sirius_url": "http://localhost:4566",
        "sirius_bucket": "opg-backoffice-datastore-local",
        "iap_bucket": "lpa-iap",
    },
    "development": {
        "sirius_url": "http://api.integration.ecs",
        "sirius_bucket": "opg-backoffice-datastore-integration",
        "iap_bucket": "lpa-iap",
    },
}

templates = {
    "LP1H": {
        "lpa_uid": "700000000047",
        "expected_collection_started_response": {
            "uId": "700000000047",
            "status": "COLLECTION_NOT_STARTED",
            "signedUrls": {},
        },
        "expected_collection_in_progress_response": {
            "uId": "700000000047",
            "status": "COLLECTION_IN_PROGRESS",
            "signedUrls": {},
        },
        "expected_collection_completed_response": {
            "uId": "700000000047",
            "status": "COLLECTION_COMPLETE",
            "signedUrls": {
                "iap-700000000047-instructions": "",
                "iap-700000000047-preferences": "",
                "iap-700000000047-continuation_instructions_1": "",
                "iap-700000000047-continuation_preferences_1": "",
            },
        },
    },
    "LP1F": {
        "lpa_uid": "700000000138",
        "expected_collection_started_response": {
            "uId": "700000000138",
            "status": "COLLECTION_NOT_STARTED",
            "signedUrls": {},
        },
        "expected_collection_in_progress_response": {
            "uId": "700000000138",
            "status": "COLLECTION_IN_PROGRESS",
            "signedUrls": {},
        },
        "expected_collection_completed_response": {
            "uId": "700000000138",
            "status": "COLLECTION_COMPLETE",
            "signedUrls": {
                "iap-700000000138-instructions": "",
                "iap-700000000138-preferences": "",
                "iap-700000000138-continuation_instructions_1": "",
                "iap-700000000138-continuation_instructions_2": "",
                "iap-700000000138-continuation_preferences_1": "",
            },
        },
    },
    "PFA117": {
        "lpa_uid": "700000000088",
        "expected_collection_started_response": {
            "uId": "700000000088",
            "status": "COLLECTION_NOT_STARTED",
            "signedUrls": {},
        },
        "expected_collection_in_progress_response": {
            "uId": "700000000088",
            "status": "COLLECTION_IN_PROGRESS",
            "signedUrls": {},
        },
        "expected_collection_completed_response": {
            "uId": "700000000088",
            "status": "COLLECTION_COMPLETE",
            "signedUrls": {
                "iap-700000000088-instructions": "",
                "iap-700000000088-preferences": "",
            },
        },
    },
    "HW114": {
        "lpa_uid": "700000000089",
        "expected_collection_started_response": {
            "uId": "700000000089",
            "status": "COLLECTION_NOT_STARTED",
            "signedUrls": {},
        },
        "expected_collection_in_progress_response": {
            "uId": "700000000089",
            "status": "COLLECTION_IN_PROGRESS",
            "signedUrls": {},
        },
        "expected_collection_completed_response": {
            "uId": "700000000089",
            "status": "COLLECTION_COMPLETE",
            "signedUrls": {
                "iap-700000000089-instructions": "",
                "iap-700000000089-preferences": "",
                "iap-700000000089-continuation_unknown_1": "",
                "iap-700000000089-continuation_unknown_2": "",
            },
        },
    },
    "LPA_PW": {
        "lpa_uid": "700000000090",
        "expected_collection_started_response": {
            "uId": "700000000090",
            "status": "COLLECTION_NOT_STARTED",
            "signedUrls": {},
        },
        "expected_collection_in_progress_response": {
            "uId": "700000000090",
            "status": "COLLECTION_IN_PROGRESS",
            "signedUrls": {},
        },
        "expected_collection_completed_response": {
            "uId": "700000000090",
            "status": "COLLECTION_COMPLETE",
            "signedUrls": {
                "iap-700000000090-instructions": "",
                "iap-700000000090-preferences": "",
            },
        },
    },
    "LP1F_LP": {
        "lpa_uid": "700000000091",
        "expected_collection_started_response": {
            "uId": "700000000091",
            "status": "COLLECTION_NOT_STARTED",
            "signedUrls": {},
        },
        "expected_collection_in_progress_response": {
            "uId": "700000000091",
            "status": "COLLECTION_IN_PROGRESS",
            "signedUrls": {},
        },
        "expected_collection_completed_response": {
            "uId": "700000000091",
            "status": "COLLECTION_COMPLETE",
            "signedUrls": {
                "iap-700000000091-instructions": "",
                "iap-700000000091-preferences": "",
                "iap-700000000091-continuation_preferences_1": "",
            },
        },
    },
    "LP1F-continuation-broken-barcode": {
        "lpa_uid": "700000000094",
        "expected_collection_started_response": {
            "uId": "700000000094",
            "status": "COLLECTION_NOT_STARTED",
            "signedUrls": {},
        },
        "expected_collection_in_progress_response": {
            "uId": "700000000094",
            "status": "COLLECTION_IN_PROGRESS",
            "signedUrls": {},
        },
        "expected_collection_completed_response": {
            "uId": "700000000094",
            "status": "COLLECTION_COMPLETE",
            "signedUrls": {
                "iap-700000000094-instructions": "",
                "iap-700000000094-preferences": "",
                "iap-700000000094-continuation_instructions_1": "",
                "iap-700000000094-continuation_preferences_1": "",
            },
        },
    },
    "LP1F-continuation-working-barcode": {
        "lpa_uid": "700000000095",
        "expected_collection_started_response": {
            "uId": "700000000095",
            "status": "COLLECTION_NOT_STARTED",
            "signedUrls": {},
        },
        "expected_collection_in_progress_response": {
            "uId": "700000000095",
            "status": "COLLECTION_IN_PROGRESS",
            "signedUrls": {},
        },
        "expected_collection_completed_response": {
            "uId": "700000000095",
            "status": "COLLECTION_COMPLETE",
            "signedUrls": {
                "iap-700000000095-instructions": "",
                "iap-700000000095-preferences": "",
                "iap-700000000095-continuation_instructions_1": "",
                "iap-700000000095-continuation_preferences_1": "",
            },
        },
    },
    "LP1F-prefsonly-continuation-broken-barcode": {
        "lpa_uid": "700000000096",
        "expected_collection_started_response": {
            "uId": "700000000096",
            "status": "COLLECTION_NOT_STARTED",
            "signedUrls": {},
        },
        "expected_collection_in_progress_response": {
            "uId": "700000000096",
            "status": "COLLECTION_IN_PROGRESS",
            "signedUrls": {},
        },
        "expected_collection_completed_response": {
            "uId": "700000000096",
            "status": "COLLECTION_COMPLETE",
            "signedUrls": {
                "iap-700000000096-preferences": "",
                "iap-700000000096-instructions": "",
                "iap-700000000096-continuation_preferences_1": "",
                "iap-700000000096-continuation_preferences_2": "",
                "iap-700000000096-continuation_preferences_3": "",
            },
        },
    },
    "LP1F-prefsonly-continuation-working-barcode": {
        "lpa_uid": "700000000097",
        "expected_collection_started_response": {
            "uId": "700000000097",
            "status": "COLLECTION_NOT_STARTED",
            "signedUrls": {},
        },
        "expected_collection_in_progress_response": {
            "uId": "700000000097",
            "status": "COLLECTION_IN_PROGRESS",
            "signedUrls": {},
        },
        "expected_collection_completed_response": {
            "uId": "700000000097",
            "status": "COLLECTION_COMPLETE",
            "signedUrls": {
                "iap-700000000097-preferences": "",
                "iap-700000000097-instructions": "",
                "iap-700000000097-continuation_preferences_1": "",
                "iap-700000000097-continuation_preferences_2": "",
                "iap-700000000097-continuation_preferences_3": "",
            },
        },
    },
    "LP1F-tiff-file": {
        "lpa_uid": "700000000093",
        "expected_collection_started_response": {
            "uId": "700000000093",
            "status": "COLLECTION_NOT_STARTED",
            "signedUrls": {},
        },
        "expected_collection_in_progress_response": {
            "uId": "700000000093",
            "status": "COLLECTION_IN_PROGRESS",
            "signedUrls": {},
        },
        "expected_collection_completed_response": {
            "uId": "700000000093",
            "status": "COLLECTION_COMPLETE",
            "signedUrls": {
                "iap-700000000093-preferences": "",
                "iap-700000000093-instructions": "",
                "iap-700000000093-continuation_instructions_1": "",
                "iap-700000000093-continuation_preferences_1": "",
            },
        },
    },
    # TODO once UML-3201 and UML-3202 are done, we will switch on the throwing of an error, and so need to uncomment this
    # "LP1H-continuation-checked-but-no-continuation-images": {
    #     "lpa_uid": "700000000098",
    #     "expected_collection_started_response": {
    #         "uId": "700000000098",
    #         "status": "COLLECTION_NOT_STARTED",
    #         "signedUrls": {},
    #     },
    #     "expected_collection_in_progress_response": {
    #         "uId": "700000000098",
    #         "status": "COLLECTION_IN_PROGRESS",
    #         "signedUrls": {},
    #     },
    #     "expected_collection_completed_response": {
    #         "uId": "700000000098",
    #         "status": "COLLECTION_ERROR",
    #         "signedUrls": {},
    #     },
    # },
    "LP1F-instructions-are-too-black": {
        "lpa_uid": "700000000099",
        "expected_collection_started_response": {
            "uId": "700000000099",
            "status": "COLLECTION_NOT_STARTED",
            "signedUrls": {},
        },
        "expected_collection_in_progress_response": {
            "uId": "700000000099",
            "status": "COLLECTION_IN_PROGRESS",
            "signedUrls": {},
        },
        "expected_collection_completed_response": {
            "uId": "700000000099",
            "status": "COLLECTION_ERROR",
            "signedUrls": {},
        },
    },
    "LP1F-hi-res": {
        "lpa_uid": "700000000100",
        "expected_collection_started_response": {
            "uId": "700000000100",
            "status": "COLLECTION_NOT_STARTED",
            "signedUrls": {},
        },
        "expected_collection_in_progress_response": {
            "uId": "700000000100",
            "status": "COLLECTION_IN_PROGRESS",
            "signedUrls": {},
        },
        "expected_collection_completed_response": {
            "uId": "700000000100",
            "status": "COLLECTION_COMPLETE",
            "signedUrls": {
                "iap-700000000100-instructions": "",
                "iap-700000000100-preferences": "",
            },
        },
    },
    "LP1F-with-hi-res-continuation-sheet": {
        "lpa_uid": "700000000101",
        "expected_collection_started_response": {
            "uId": "700000000101",
            "status": "COLLECTION_NOT_STARTED",
            "signedUrls": {},
        },
        "expected_collection_in_progress_response": {
            "uId": "700000000101",
            "status": "COLLECTION_IN_PROGRESS",
            "signedUrls": {},
        },
        # TODO due to a known issue UML-3915 this won't get the continuation sheets yet but will appear to have worked
        "expected_collection_completed_response": {
            "uId": "700000000101",
            "status": "COLLECTION_COMPLETE",
            "signedUrls": {
                "iap-700000000101-instructions": "",
                "iap-700000000101-preferences": "",
            },
        },
        # TODO below is the expected response when UML-3915 is fixed
        # "expected_collection_completed_response": {
        #    "uId": "700000000101",
        #    "status": "COLLECTION_COMPLETE",
        #    "signedUrls": {
        #        "iap-700000000101-instructions": "",
        #        "iap-700000000101-preferences": "",
        #        "iap-700000000101-continuation_instructions_1": "",
        #        "iap-700000000101-continuation_instructions_2": "",
        #        "iap-700000000101-continuation_preferences_1": "",
        #        "iap-700000000101-continuation_preferences_2": "",
        #        "iap-700000000101-continuation_preferences_3": "",
        #    },
        # },
    },
    "LP1H-with-lpanote-attachments": {
        "lpa_uid": "700000000102",
        "expected_collection_started_response": {
            "uId": "700000000102",
            "status": "COLLECTION_NOT_STARTED",
            "signedUrls": {},
        },
        "expected_collection_in_progress_response": {
            "uId": "700000000102",
            "status": "COLLECTION_IN_PROGRESS",
            "signedUrls": {},
        },
        "expected_collection_completed_response": {
            "uId": "700000000102",
            "status": "COLLECTION_COMPLETE",
            "signedUrls": {
                "iap-700000000102-instructions": "",
                "iap-700000000102-preferences": "",
                "iap-700000000102-continuation_instructions_1": "",
                "iap-700000000102-continuation_preferences_1": "",
            },
        },
    },
    "Fake_Test_Data_322507_LP1F": {
        "lpa_uid": "700000000103",
        "expected_collection_started_response": {
            "uId": "700000000103",
            "status": "COLLECTION_NOT_STARTED",
            "signedUrls": {},
        },
        "expected_collection_in_progress_response": {
            "uId": "700000000103",
            "status": "COLLECTION_IN_PROGRESS",
            "signedUrls": {},
        },
        "expected_collection_completed_response": {
            "uId": "700000000103",
            "status": "COLLECTION_COMPLETE",
            "signedUrls": {
                "iap-700000000103-instructions": "",
                "iap-700000000103-preferences": "",
            },
        },
    },
    "Fake_Test_Data_553668_LP1F": {
        "lpa_uid": "700000000104",
        "expected_collection_started_response": {
            "uId": "700000000104",
            "status": "COLLECTION_NOT_STARTED",
            "signedUrls": {},
        },
        "expected_collection_in_progress_response": {
            "uId": "700000000104",
            "status": "COLLECTION_IN_PROGRESS",
            "signedUrls": {},
        },
        "expected_collection_completed_response": {
            "uId": "700000000104",
            "status": "COLLECTION_COMPLETE",
            "signedUrls": {
                "iap-700000000104-instructions": "",
                "iap-700000000104-preferences": "",
                "iap-700000000104-continuation_preferences_1": "",
            },
        },
    },
    "Fake_Test_Data_820042_LP1F": {
        "lpa_uid": "700000000105",
        "expected_collection_started_response": {
            "uId": "700000000105",
            "status": "COLLECTION_NOT_STARTED",
            "signedUrls": {},
        },
        "expected_collection_in_progress_response": {
            "uId": "700000000105",
            "status": "COLLECTION_IN_PROGRESS",
            "signedUrls": {},
        },
        "expected_collection_completed_response": {
            "uId": "700000000105",
            "status": "COLLECTION_COMPLETE",
            "signedUrls": {
                "iap-700000000105-instructions": "",
                "iap-700000000105-preferences": "",
            },
        },
    },
    "Fake_Test_Data_LP1H.pdf": {
        "lpa_uid": "700000000106",
        "expected_collection_started_response": {
            "uId": "700000000106",
            "status": "COLLECTION_NOT_STARTED",
            "signedUrls": {},
        },
        "expected_collection_in_progress_response": {
            "uId": "700000000106",
            "status": "COLLECTION_IN_PROGRESS",
            "signedUrls": {},
        },
        "expected_collection_completed_response": {
            "uId": "700000000106",
            "status": "COLLECTION_COMPLETE",
            "signedUrls": {
                "iap-700000000106-instructions": "",
                "iap-700000000106-preferences": "",
            },
        },
    },
    "5542_LP1H_redacted.pdf": {
        "lpa_uid": "700000000107",
        "expected_collection_started_response": {
            "uId": "700000000107",
            "status": "COLLECTION_NOT_STARTED",
            "signedUrls": {},
        },
        "expected_collection_in_progress_response": {
            "uId": "700000000107",
            "status": "COLLECTION_IN_PROGRESS",
            "signedUrls": {},
        },
        "expected_collection_completed_response": {
            "uId": "700000000107",
            "status": "COLLECTION_COMPLETE",
            "signedUrls": {
                "iap-700000000107-instructions": "",
                "iap-700000000107-preferences": "",
            },
        },
    },
    "6235_LP1F_redacted.pdf": {
        "lpa_uid": "700000000108",
        "expected_collection_started_response": {
            "uId": "700000000108",
            "status": "COLLECTION_NOT_STARTED",
            "signedUrls": {},
        },
        "expected_collection_in_progress_response": {
            "uId": "700000000108",
            "status": "COLLECTION_IN_PROGRESS",
            "signedUrls": {},
        },
        "expected_collection_completed_response": {
            "uId": "700000000108",
            "status": "COLLECTION_COMPLETE",
            "signedUrls": {
                "iap-700000000108-instructions": "",
                "iap-700000000108-preferences": "",
            },
        },
    },
    "6480_LP1F_redacted.pdf": {
        "lpa_uid": "700000000109",
        "expected_collection_started_response": {
            "uId": "700000000109",
            "status": "COLLECTION_NOT_STARTED",
            "signedUrls": {},
        },
        "expected_collection_in_progress_response": {
            "uId": "700000000109",
            "status": "COLLECTION_IN_PROGRESS",
            "signedUrls": {},
        },
        "expected_collection_completed_response": {
            "uId": "700000000109",
            "status": "COLLECTION_COMPLETE",
            "signedUrls": {
                "iap-700000000109-instructions": "",
                "iap-700000000109-preferences": "",
            },
        },
    },
    "7829_LP1F_redacted.pdf": {
        "lpa_uid": "700000000110",
        "expected_collection_started_response": {
            "uId": "700000000110",
            "status": "COLLECTION_NOT_STARTED",
            "signedUrls": {},
        },
        "expected_collection_in_progress_response": {
            "uId": "700000000110",
            "status": "COLLECTION_IN_PROGRESS",
            "signedUrls": {},
        },
        "expected_collection_completed_response": {
            "uId": "700000000110",
            "status": "COLLECTION_COMPLETE",
            "signedUrls": {
                "iap-700000000110-instructions": "",
                "iap-700000000110-preferences": "",
            },
        },
    },
    # TODO 111 throws a "too dark to be readable" error, this is something we will fix but the test is here for now
    "7881_LP1F_REDACTED.pdf": {
        "lpa_uid": "700000000111",
        "expected_collection_started_response": {
            "uId": "700000000111",
            "status": "COLLECTION_NOT_STARTED",
            "signedUrls": {},
        },
        "expected_collection_in_progress_response": {
            "uId": "700000000111",
            "status": "COLLECTION_IN_PROGRESS",
            "signedUrls": {},
        },
        "expected_collection_completed_response": {
            "uId": "700000000111",
            "status": "COLLECTION_ERROR",
            "signedUrls": {},
        },
    },
    "8327_LP1H_redacted.pdf": {
        "lpa_uid": "700000000112",
        "expected_collection_started_response": {
            "uId": "700000000112",
            "status": "COLLECTION_NOT_STARTED",
            "signedUrls": {},
        },
        "expected_collection_in_progress_response": {
            "uId": "700000000112",
            "status": "COLLECTION_IN_PROGRESS",
            "signedUrls": {},
        },
        "expected_collection_completed_response": {
            "uId": "700000000112",
            "status": "COLLECTION_COMPLETE",
            "signedUrls": {
                "iap-700000000112-instructions": "",
                "iap-700000000112-preferences": "",
            },
        },
    },
    "9979_LP1H_redacted.pdf": {
        "lpa_uid": "700000000113",
        "expected_collection_started_response": {
            "uId": "700000000113",
            "status": "COLLECTION_NOT_STARTED",
            "signedUrls": {},
        },
        "expected_collection_in_progress_response": {
            "uId": "700000000113",
            "status": "COLLECTION_IN_PROGRESS",
            "signedUrls": {},
        },
        "expected_collection_completed_response": {
            "uId": "700000000113",
            "status": "COLLECTION_COMPLETE",
            "signedUrls": {
                "iap-700000000113-instructions": "",
                "iap-700000000113-preferences": "",
            },
        },
    },
    "LP1F_redacted.pdf": {
        "lpa_uid": "700000000114",
        "expected_collection_started_response": {
            "uId": "700000000114",
            "status": "COLLECTION_NOT_STARTED",
            "signedUrls": {},
        },
        "expected_collection_in_progress_response": {
            "uId": "700000000114",
            "status": "COLLECTION_IN_PROGRESS",
            "signedUrls": {},
        },
        "expected_collection_completed_response": {
            "uId": "700000000114",
            "status": "COLLECTION_COMPLETE",
            "signedUrls": {
                "iap-700000000114-instructions": "",
                "iap-700000000114-preferences": "",
            },
        },
    },
    "lp1Fredacted.pdf": {
        "lpa_uid": "700000000115",
        "expected_collection_started_response": {
            "uId": "700000000115",
            "status": "COLLECTION_NOT_STARTED",
            "signedUrls": {},
        },
        "expected_collection_in_progress_response": {
            "uId": "700000000115",
            "status": "COLLECTION_IN_PROGRESS",
            "signedUrls": {},
        },
        "expected_collection_completed_response": {
            "uId": "700000000115",
            "status": "COLLECTION_COMPLETE",
            "signedUrls": {
                "iap-700000000115-instructions": "",
                "iap-700000000115-preferences": "",
            },
        },
    },
    "redacted_LPAF_2.pdf": {
        "lpa_uid": "700000000116",
        "expected_collection_started_response": {
            "uId": "700000000116",
            "status": "COLLECTION_NOT_STARTED",
            "signedUrls": {},
        },
        "expected_collection_in_progress_response": {
            "uId": "700000000116",
            "status": "COLLECTION_IN_PROGRESS",
            "signedUrls": {},
        },
        "expected_collection_completed_response": {
            "uId": "700000000116",
            "status": "COLLECTION_COMPLETE",
            "signedUrls": {
                "iap-700000000116-instructions": "",
                "iap-700000000116-preferences": "",
            },
        },
    },
    "LPC-perspective-ocr-recovery": {
        "lpa_uid": "700000000117",
        "expected_collection_started_response": {
            "uId": "700000000117",
            "status": "COLLECTION_NOT_STARTED",
            "signedUrls": {},
        },
        "expected_collection_in_progress_response": {
            "uId": "700000000117",
            "status": "COLLECTION_IN_PROGRESS",
            "signedUrls": {},
        },
        "expected_collection_completed_response": {
            "uId": "700000000117",
            "status": "COLLECTION_COMPLETE",
            "signedUrls": {
                "iap-700000000117-instructions": "",
                "iap-700000000117-preferences": "",
                "iap-700000000117-continuation_instructions_1": "",
                "iap-700000000117-continuation_instructions_2": "",
            },
        },
    },
}

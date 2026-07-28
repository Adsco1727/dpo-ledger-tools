import pytest

from dpo_ledger_tools.errors import RowValidationError, UnsupportedSheetError
from dpo_ledger_tools.validators import normalize_row_for_write


def test_ingestion_row_gets_auto_timestamps():
    inserted = normalize_row_for_write(
        "INGESTION_QUEUE",
        {
            "batch_id": "ingest-001",
            "source_repo": "Adsco1727/legal-tech-class",
            "source_path": "docs/",
            "ingestion_type": "custom",
            "priority": 2,
            "status": "pending",
            "operator": "DPO",
            "notes": "seed",
        },
    )

    assert inserted["created_at"].endswith("Z")
    assert inserted["updated_at"].endswith("Z")



def test_invalid_sheet_raises_clear_error():
    with pytest.raises(UnsupportedSheetError):
        normalize_row_for_write("NOT_A_SHEET", {"id": "1"})



def test_invalid_enum_raises_row_validation_error():
    with pytest.raises(RowValidationError):
        normalize_row_for_write(
            "INGESTION_QUEUE",
            {
                "batch_id": "ingest-001",
                "source_repo": "Adsco1727/legal-tech-class",
                "source_path": "docs/",
                "ingestion_type": "bad-type",
                "priority": 2,
                "status": "pending",
                "operator": "DPO",
                "notes": "seed",
            },
        )

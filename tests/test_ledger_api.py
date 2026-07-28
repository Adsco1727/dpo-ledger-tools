from pathlib import Path

from dpo_ledger_tools.ledger_api import LedgerAPI
from dpo_ledger_tools.sheet_models import SHEET_HEADERS


def test_create_workbook_contains_all_required_sheets(tmp_path: Path):
    ledger = LedgerAPI(tmp_path / "operator_ledger.xlsx")
    path = ledger.ensure_exists()

    assert path.exists()
    assert ledger.list_sheets() == list(SHEET_HEADERS.keys())



def test_append_and_update_repo_state_rows(tmp_path: Path):
    ledger = LedgerAPI(tmp_path / "operator_ledger.xlsx")

    inserted = ledger.append_row(
        "REPO_STATE",
        {
            "repo_name": "dpo-ledger-tools",
            "repo_slug": "Adsco1727/dpo-ledger-tools",
            "wave": 5,
            "enabled": True,
            "status": "OK",
            "notes": "bootstrap",
        },
    )

    assert inserted["enabled"] is True
    assert inserted["wave"] == 5

    rows = ledger.read_rows("REPO_STATE")
    assert len(rows) == 1
    assert rows[0]["repo_slug"] == "Adsco1727/dpo-ledger-tools"

    updated = ledger.update_row(
        "REPO_STATE",
        "repo_slug",
        "Adsco1727/dpo-ledger-tools",
        {
            "status": "NEEDS_UPDATE",
            "notes": "ready for downstream consumers",
        },
    )

    assert updated["status"] == "NEEDS_UPDATE"
    assert updated["last_pull"] == ""

    rows = ledger.read_rows("REPO_STATE")
    assert rows[0]["notes"] == "ready for downstream consumers"

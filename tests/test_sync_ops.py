from pathlib import Path

from dpo_ledger_tools.ledger_api import LedgerAPI
from dpo_ledger_tools.sync_ops import replace_sheet_rows, sync_repo_state


def test_replace_sheet_rows_rewrites_repo_state_deterministically(tmp_path: Path):
    path = tmp_path / "operator_ledger.xlsx"
    LedgerAPI(path).ensure_exists()

    first = replace_sheet_rows(
        "REPO_STATE",
        [
            {
                "repo_name": "dpo-ledger-tools",
                "repo_slug": "Adsco1727/dpo-ledger-tools",
                "wave": 5,
                "enabled": True,
                "status": "OK",
                "notes": "first",
            }
        ],
        path,
    )
    second = replace_sheet_rows(
        "REPO_STATE",
        [
            {
                "repo_name": "dpo-ledger-tools",
                "repo_slug": "Adsco1727/dpo-ledger-tools",
                "wave": 5,
                "enabled": False,
                "status": "NEEDS_UPDATE",
                "notes": "second",
            }
        ],
        path,
    )

    rows = LedgerAPI(path).read_rows("REPO_STATE")
    assert len(rows) == 1
    assert first[0]["repo_slug"] == second[0]["repo_slug"]
    assert rows[0]["enabled"] is False
    assert rows[0]["notes"] == "second"



def test_sync_repo_state_projects_repo_payload_to_sheet_schema(tmp_path: Path):
    path = tmp_path / "operator_ledger.xlsx"
    synced = sync_repo_state(
        path,
        [
            {
                "repo_name": "dpo-ledger-tools",
                "repo_slug": "Adsco1727/dpo-ledger-tools",
                "wave": 5,
                "enabled": True,
                "status": "OK",
                "notes": "bootstrap",
            }
        ],
    )

    assert synced[0]["repo_name"] == "dpo-ledger-tools"
    assert LedgerAPI(path).read_rows("REPO_STATE")[0]["status"] == "OK"

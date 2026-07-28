"""Deterministic sheet synchronization helpers."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from .ledger_api import LedgerAPI, validate_headers
from .sheet_models import SHEET_HEADERS
from .validators import normalize_row_for_write, require_sheet


def replace_sheet_rows(sheet_name: str, rows: list[dict[str, Any]], path: str | Path) -> list[dict[str, Any]]:
    require_sheet(sheet_name)
    ledger = LedgerAPI(path)
    wb = ledger.load()
    ws = wb[sheet_name]
    validate_headers(ws, sheet_name)

    if ws.max_row > 1:
        ws.delete_rows(2, ws.max_row - 1)

    normalized_rows: list[dict[str, Any]] = []
    for row in rows:
        normalized = normalize_row_for_write(sheet_name, row)
        ws.append([normalized[h] for h in SHEET_HEADERS[sheet_name]])
        normalized_rows.append(normalized)

    wb.save(ledger.path)
    return normalized_rows


def sync_repo_state(path: str | Path, repos: list[dict[str, Any]]) -> list[dict[str, Any]]:
    rows = []
    for repo in repos:
        rows.append(
            {
                "repo_name": repo["repo_name"],
                "repo_slug": repo["repo_slug"],
                "wave": repo["wave"],
                "enabled": repo["enabled"],
                "last_pull": repo.get("last_pull", ""),
                "last_commit": repo.get("last_commit", ""),
                "status": repo.get("status", "OK"),
                "notes": repo.get("notes", ""),
            }
        )
    return replace_sheet_rows("REPO_STATE", rows, path)

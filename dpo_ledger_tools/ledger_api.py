"""Public workbook API for deterministic local ledger operations."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from openpyxl import Workbook, load_workbook

from .errors import HeaderMismatchError
from .sheet_models import SHEET_HEADERS
from .validators import normalize_row_for_write, require_sheet


def create_ledger_workbook(path: str | Path) -> Path:
    ledger_path = Path(path)
    ledger_path.parent.mkdir(parents=True, exist_ok=True)

    wb = Workbook()
    first_sheet = True
    for sheet_name, headers in SHEET_HEADERS.items():
        if first_sheet:
            ws = wb.active
            ws.title = sheet_name
            first_sheet = False
        else:
            ws = wb.create_sheet(title=sheet_name)
        ws.append(headers)

    wb.save(ledger_path)
    return ledger_path


class LedgerAPI:
    """Strict local workbook reader/writer for DPO queue ledgers."""

    def __init__(self, path: str | Path):
        self.path = Path(path)

    def ensure_exists(self) -> Path:
        if not self.path.exists():
            return create_ledger_workbook(self.path)
        return self.path

    def load(self):
        self.ensure_exists()
        return load_workbook(self.path)

    def list_sheets(self) -> list[str]:
        return list(self.load().sheetnames)

    def read_rows(self, sheet_name: str) -> list[dict[str, Any]]:
        require_sheet(sheet_name)
        wb = self.load()
        ws = wb[sheet_name]
        validate_headers(ws, sheet_name)
        headers = SHEET_HEADERS[sheet_name]
        rows: list[dict[str, Any]] = []
        for values in ws.iter_rows(min_row=2, values_only=True):
            if all(v is None for v in values):
                continue
            rows.append({headers[i]: values[i] for i in range(len(headers))})
        return rows

    def append_row(self, sheet_name: str, row_dict: dict[str, Any]) -> dict[str, Any]:
        require_sheet(sheet_name)
        wb = self.load()
        ws = wb[sheet_name]
        validate_headers(ws, sheet_name)

        normalized = normalize_row_for_write(sheet_name, row_dict)
        ws.append([normalized[h] for h in SHEET_HEADERS[sheet_name]])
        wb.save(self.path)
        return normalized

    def update_row(self, sheet_name: str, key_column: str, key_value: Any, updates: dict[str, Any]) -> dict[str, Any]:
        require_sheet(sheet_name)
        wb = self.load()
        ws = wb[sheet_name]
        validate_headers(ws, sheet_name)

        headers = SHEET_HEADERS[sheet_name]
        if key_column not in headers:
            raise ValueError(f"key column '{key_column}' not found in {sheet_name}")

        key_index = headers.index(key_column)
        match_row_index = None
        for row_index, row in enumerate(ws.iter_rows(min_row=2, values_only=True), start=2):
            if row[key_index] == key_value:
                match_row_index = row_index
                break

        if match_row_index is None:
            raise KeyError(f"no row found in {sheet_name} where {key_column}={key_value}")

        current = {headers[i]: ws.cell(row=match_row_index, column=i + 1).value for i in range(len(headers))}
        merged = dict(current)
        merged.update(updates)
        normalized = normalize_row_for_write(sheet_name, merged)

        for i, header in enumerate(headers, start=1):
            ws.cell(row=match_row_index, column=i, value=normalized.get(header, ""))

        wb.save(self.path)
        return normalized


def validate_headers(ws, sheet_name: str) -> None:
    expected = SHEET_HEADERS[sheet_name]
    actual = [cell.value for cell in ws[1]]
    if actual != expected:
        raise HeaderMismatchError(
            f"sheet header mismatch for {sheet_name}; expected {expected}, found {actual}"
        )

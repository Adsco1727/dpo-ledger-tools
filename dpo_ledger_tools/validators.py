"""Normalization and validation helpers for workbook writes."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from .errors import RowValidationError, UnsupportedSheetError
from .sheet_models import AUTO_NOW_FIELDS, BOOL_FIELDS, ENUM_FIELDS, INT_FIELDS, SHEET_HEADERS, TIMESTAMP_FIELDS


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def validate_enum(allowed_set: set[str], value: str, column_name: str) -> None:
    if value not in allowed_set:
        raise RowValidationError(
            f"Invalid value '{value}' for column '{column_name}'. Allowed: {allowed_set}"
        )


def normalize_timestamp(value: Any) -> str:
    if isinstance(value, datetime):
        dt = value if value.tzinfo else value.replace(tzinfo=timezone.utc)
        return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    if isinstance(value, str):
        raw = value.strip()
        if not raw:
            raise RowValidationError("timestamp string must not be empty")
        if raw.endswith("Z"):
            raw = raw[:-1] + "+00:00"
        try:
            dt = datetime.fromisoformat(raw)
        except ValueError as exc:
            raise RowValidationError(f"invalid ISO timestamp: {value}") from exc
        dt = dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)
        return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    raise RowValidationError(f"unsupported timestamp type: {type(value).__name__}")


def to_bool(value: Any) -> bool:
    if isinstance(value, bool):
        return value
    if isinstance(value, str):
        norm = value.strip().lower()
        if norm in {"true", "1", "yes", "y"}:
            return True
        if norm in {"false", "0", "no", "n"}:
            return False
    if isinstance(value, int) and value in {0, 1}:
        return bool(value)
    raise RowValidationError(f"cannot coerce to bool: {value}")


def require_sheet(sheet_name: str) -> None:
    if sheet_name not in SHEET_HEADERS:
        raise UnsupportedSheetError(f"unsupported sheet: {sheet_name}")


def normalize_row_for_write(sheet_name: str, row: dict[str, Any]) -> dict[str, Any]:
    require_sheet(sheet_name)
    headers = SHEET_HEADERS[sheet_name]
    output: dict[str, Any] = {}

    for key in headers:
        value = row.get(key, "")
        output[key] = "" if value is None else value

    id_col = headers[0]
    if not str(output[id_col]).strip():
        raise RowValidationError(f"{id_col} is required for {sheet_name}")

    for field in BOOL_FIELDS.get(sheet_name, set()):
        output[field] = to_bool(output[field])

    for field in INT_FIELDS.get(sheet_name, set()):
        value = output[field]
        if value == "":
            raise RowValidationError(f"{field} is required for {sheet_name}")
        try:
            output[field] = int(value)
        except Exception as exc:
            raise RowValidationError(f"{field} must be int for {sheet_name}: {value}") from exc

    for field in AUTO_NOW_FIELDS.get(sheet_name, set()):
        if output[field] in {"", None}:
            output[field] = utc_now_iso()

    for field in TIMESTAMP_FIELDS.get(sheet_name, set()):
        value = output[field]
        if value in {"", None}:
            continue
        output[field] = normalize_timestamp(value)

    for field, allowed in ENUM_FIELDS.get(sheet_name, {}).items():
        value = output[field]
        if value in {"", None}:
            raise RowValidationError(f"{field} is required for {sheet_name}")
        value_str = str(value)
        validate_enum(allowed, value_str, f"{sheet_name}.{field}")
        output[field] = value_str

    return output

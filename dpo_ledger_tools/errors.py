"""Package-specific errors for dpo-ledger-tools."""

from __future__ import annotations


class LedgerToolsError(Exception):
    """Base class for ledger tool errors."""


class UnsupportedSheetError(LedgerToolsError, ValueError):
    """Raised when a caller requests an unknown worksheet."""


class HeaderMismatchError(LedgerToolsError, RuntimeError):
    """Raised when a worksheet header drifts from the canonical schema."""


class RowValidationError(LedgerToolsError, ValueError):
    """Raised when a row payload cannot be normalized for write."""

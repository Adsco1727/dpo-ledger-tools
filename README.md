# dpo-ledger-tools

Shared ledger schema, validation, and deterministic workbook helpers for the DPO ecosystem.

This repo is the first reusable Wave 5 dependency because it centralizes the control-plane spreadsheet contract already used by DPO operator workflows.

## Scope

- Canonical ledger sheet headers and enum rules
- Local workbook bootstrap for new repos and test fixtures
- Deterministic append and update helpers for queue/state rows
- Read-only health checks for runtime consumers such as Docassemble

## Non-goals

- No network calls
- No notebook UI
- No ingestion execution
- No external service orchestration

## Python compatibility

- Baseline package target: Python 3.9+
- Docassemble or Solidity-connected consumers should stay pinned to Python 3.9.11

## Package layout

- `dpo_ledger_tools/ledger_api.py`: workbook bootstrap, row reads, append, update
- `dpo_ledger_tools/sheet_models.py`: canonical sheet schema and enum sets
- `dpo_ledger_tools/validators.py`: row normalization and field validation
- `dpo_ledger_tools/sync_ops.py`: deterministic sheet rewrite and sync helpers
- `dpo_ledger_tools/errors.py`: package-specific exceptions
- `dpo_ledger_tools/runtime_boundary.yaml`: promotion and deployment rules

## Quick start

```bash
python -m pip install -e .[dev]
pytest
```

## Downstream intent

This package is designed to be imported by:

- `dpo-interview-suite`
- `dpo-admin-tools`
- `dpo-casework`
- `dpo-automation-suite`
- `dpo-integrations`

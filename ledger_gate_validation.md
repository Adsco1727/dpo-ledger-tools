# Repo #1 Gate Validation — dpo-ledger-tools

## Gate A — Repo Contract Validation
Pass only if all of the following are true:
- repo root is confirmed
- working directory matches active repo
- required directories exist
- required files exist
- runtime assumptions align with actual repo layout

## Gate B — Artifact Validation
Pass only if all of the following are true:
- source directory exists
- config directory exists
- required files exist
- required files are readable
- artifact state is not empty or placeholder-only

## Stop condition
If either Gate A or Gate B fails:
- stop execution immediately
- do not proceed to workflow logic
- fix the issue and rerun

## Approval logic
- APPROVE: Gate A PASS and Gate B PASS
- HOLD: any missing path, file, or artifact state issue
- REWORK: repo contract is broken or inconsistent

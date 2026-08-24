# Repo #1 Artifact Manifest — dpo-ledger-tools

## Objective
This manifest defines the artifact state required before the first repo is approved for production rollout.

## Required repo paths
- repo_root
- source_dir: dpo_ledger_tools/
- config_dir: config/
- tests_dir: tests/

## Required files
- pyproject.toml
- setup.cfg
- README.md

## Required artifact state
- each required directory exists
- each required file exists
- each required file is readable
- no path drift between runtime and repo layout
- no placeholder or empty artifact state

## Validation rule
A repo is production-ready only when all required paths and files are present and readable.

## Hold condition
Any missing directory, missing file, unreadable file, or path mismatch triggers a hold.

## Final status logic
- PASS: all artifacts present and readable
- HOLD: any artifact missing or invalid
- FAIL: repo contract is broken and cannot be validated

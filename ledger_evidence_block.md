# Repo #1 Evidence Block — dpo-ledger-tools

## Required evidence fields
- timestamp
- repo_name
- repo_root
- gate_a_status
- gate_b_status
- required_dirs_ok
- required_files_ok
- artifact_ready
- approval_decision
- next_action

## Example evidence payload
```json
{
  "timestamp": "2026-08-22T00:00:00Z",
  "repo_name": "dpo-ledger-tools",
  "repo_root": "C:/Users/Gary/Documents/GitHub/legal-tech-class/dpo-ledger-tools",
  "gate_a_status": "PASS",
  "gate_b_status": "PASS",
  "required_dirs_ok": true,
  "required_files_ok": true,
  "artifact_ready": true,
  "approval_decision": "APPROVE",
  "next_action": "Proceed to production workflow"
}
```

## Evidence rules
- always capture timestamp
- always capture repo name
- always capture gate state
- always capture artifact state
- always capture final decision
- never approve without evidence

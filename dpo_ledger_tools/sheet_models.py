"""Canonical sheet models and enum constraints."""

from __future__ import annotations

REPO_STATUS = {"OK", "FAIL", "NEEDS_UPDATE"}
INGESTION_TYPES = {"case_law", "contracts", "scholarly", "crm", "custom"}
TASK_STATUS = {"pending", "running", "complete", "failed"}
CLAUSE_ENGINES = {"Atticus", "ClauseX", "HermesLegal"}
ANALYSIS_TYPES = {"classification", "deviation", "scoring", "fallback"}
CRM_ACTIONS = {"email", "campaign", "update", "classify", "enrich"}
GOV_ACTIONS = {"validate", "approve", "reject", "update"}

SHEET_HEADERS: dict[str, list[str]] = {
    "REPO_STATE": [
        "repo_name",
        "repo_slug",
        "wave",
        "enabled",
        "last_pull",
        "last_commit",
        "status",
        "notes",
    ],
    "INGESTION_QUEUE": [
        "batch_id",
        "source_repo",
        "source_path",
        "ingestion_type",
        "priority",
        "status",
        "created_at",
        "updated_at",
        "operator",
        "notes",
    ],
    "CLAUSE_QUEUE": [
        "clause_task_id",
        "contract_id",
        "clause_engine",
        "analysis_type",
        "priority",
        "status",
        "created_at",
        "updated_at",
        "operator",
        "notes",
    ],
    "CRM_QUEUE": [
        "crm_task_id",
        "lead_id",
        "action_type",
        "priority",
        "status",
        "created_at",
        "updated_at",
        "operator",
        "notes",
    ],
    "GOVERNANCE_QUEUE": [
        "governance_id",
        "interview_name",
        "action_type",
        "priority",
        "status",
        "created_at",
        "updated_at",
        "operator",
        "notes",
    ],
    "OPERATOR_LOG": [
        "log_id",
        "timestamp",
        "operator",
        "notebook",
        "action",
        "target",
        "status",
        "notes",
    ],
}

ENUM_FIELDS: dict[str, dict[str, set[str]]] = {
    "REPO_STATE": {"status": REPO_STATUS},
    "INGESTION_QUEUE": {"ingestion_type": INGESTION_TYPES, "status": TASK_STATUS},
    "CLAUSE_QUEUE": {"clause_engine": CLAUSE_ENGINES, "analysis_type": ANALYSIS_TYPES, "status": TASK_STATUS},
    "CRM_QUEUE": {"action_type": CRM_ACTIONS, "status": TASK_STATUS},
    "GOVERNANCE_QUEUE": {"action_type": GOV_ACTIONS, "status": TASK_STATUS},
    "OPERATOR_LOG": {"status": {"ok", "fail"}},
}

BOOL_FIELDS: dict[str, set[str]] = {
    "REPO_STATE": {"enabled"},
}

INT_FIELDS: dict[str, set[str]] = {
    "REPO_STATE": {"wave"},
    "INGESTION_QUEUE": {"priority"},
    "CLAUSE_QUEUE": {"priority"},
    "CRM_QUEUE": {"priority"},
    "GOVERNANCE_QUEUE": {"priority"},
}

TIMESTAMP_FIELDS: dict[str, set[str]] = {
    "REPO_STATE": {"last_pull"},
    "INGESTION_QUEUE": {"created_at", "updated_at"},
    "CLAUSE_QUEUE": {"created_at", "updated_at"},
    "CRM_QUEUE": {"created_at", "updated_at"},
    "GOVERNANCE_QUEUE": {"created_at", "updated_at"},
    "OPERATOR_LOG": {"timestamp"},
}

AUTO_NOW_FIELDS: dict[str, set[str]] = {
    "INGESTION_QUEUE": {"created_at", "updated_at"},
    "CLAUSE_QUEUE": {"created_at", "updated_at"},
    "CRM_QUEUE": {"created_at", "updated_at"},
    "GOVERNANCE_QUEUE": {"created_at", "updated_at"},
    "OPERATOR_LOG": {"timestamp"},
}

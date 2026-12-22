"""Prototype of an environment binding for this agent organization.

The library holds meanings. The build document holds duties. This module
holds instance facts, and it checks the failure modes those two documents
already name.

Run: python3 environment-binding/binding_prototype.py

The README in this folder says how to run this module.
Blank blackboard records live in environments/templates/.
The README there is the fill order.
"""

from __future__ import annotations

import copy
from datetime import date
from typing import Any


SECTION_WRITERS = {
    "identity": "data_product_owner",
    "connections": "platform_engineer",
    "guardrails": "data_product_owner",
    "name_map": "architect",
    "object_directory": "platform_engineer",
    "quality": "reliability_engineer",
    "sql_standards": "analytics_engineer",
    "retention": "data_product_owner",
    "query_log": "platform_engineer",
    "metric_store": "metric_steward",
    "reader_registry": "metric_steward",
    "alarm_routes": "reliability_engineer",
    "scaling": "platform_engineer",
    "audit_log": "platform_engineer",
    "incident_index": "reliability_engineer",
}
OBSERVED = {"object_directory", "query_log", "metric_store", "reader_registry", "incident_index"}

QUALITIES = {
    "completeness",
    "accuracy",
    "consistency",
    "uniqueness",
    "validity",
    "timeliness",
}

MEASUREMENTS = {
    "warehouse_load",
    "spill_bytes",
    "bytes_scanned",
    "concurrency",
    "queue_depth",
    "consumer_lag",
    "credits_vs_quota",
    "partitions_scanned_ratio",
}

# Build document already fixes these routes. Channel ids are filled later.
REQUIRED_ROUTES = {
    "error_budget_exhausted": {
        "destination": "pagerduty",
        "target": "data_product_owner",
        "action": "halt_new_gold_promotion",
        "keeps": "serving_refresh_and_healthy_grain",
    },
    "burn_before_breach": {
        "destination": "pagerduty",
        "target": "reliability_engineer",
        "action": "alert_only",
    },
    "delay_catalog_opened": {
        "destination": "owner_notice",
        "target": "data_product_owner",
        "action": "notify_once",
    },
    "stale_nl_answer": {"destination": "none", "action": "withhold_value"},
    "ambiguous_kpi": {"destination": "none", "action": "ask_asker"},
    "physical_layout_dissent": {"destination": "none", "action": "record_only"},
    "nrt_lag_daily_healthy": {
        "destination": "pagerduty",
        "target": "reliability_engineer",
        "action": "alert_only",
        "keeps": "healthy_grain",
    },
}

SECRET_KEYS = {"password", "passwd", "secret", "token", "api_key", "private_key"}
CARD_RANK = {"low": 0, "medium": 1, "high": 2}


def valid_binding() -> dict[str, Any]:
    return {
        "revision": "env-example.1",
        "identity": {
            "status": "declared",
            "writer": "data_product_owner",
            "environment_id": "domain-example",
            "nonprod_catalog": "domain_nonprod",
            "prod_catalog": "domain_prod",
            "dialect": "snowflake",
            "timezone": "America/Chicago",
            "week_start": "monday",
            "clock_source": "query_run_time",
        },
        "connections": {
            "status": "declared",
            "writer": "platform_engineer",
            "blackboard_ref": "blackboard://domain-example",
            "items": [
                {
                    "name": "warehouse",
                    "dialect": "snowflake",
                    "host_ref": "account://example",
                    "secret_handle": "secret://warehouse/role",
                    "credential_scope": "unassigned",
                }
            ],
        },
        "guardrails": {
            "status": "declared",
            "writer": "data_product_owner",
            "cost_limit": "10 credits",
            "row_limit": 10000,
            "statement_timeout_s": 120,
        },
        "name_map": {
            "status": "declared",
            "writer": "architect",
            "entries": [
                {
                    "business_name": "customer",
                    "physical_column": "customer_id",
                    "conformed": True,
                    "cardinality": "high",
                },
                {
                    "business_name": "event_date",
                    "physical_column": "event_date",
                    "conformed": False,
                    "cardinality": "low",
                },
            ],
        },
        "object_directory": {
            "status": "observed",
            "writer": "platform_engineer",
            "watermark": "2026-12-16T00:00:00Z",
            "objects": [
                {
                    "name": "service_event",
                    "layer": "gold",
                    "released": True,
                    "definition_ref": "metric-store://service_event_count",
                    "contract_ref": "contract://service_event@3",
                    "columns": ["event_date", "customer_id", "event_id"],
                    "stats_watermark": "2026-12-16T00:00:00Z",
                }
            ],
        },
        "quality": {
            "status": "declared",
            "writer": "reliability_engineer",
            "playbook_ref": "playbook://volume-anomaly",
            "sampling": {
                "max_rows": 100,
                "payload": "ids_only",
                "warehouse_class": "quality",
            },
            "checks": [
                {
                    "clause_id": "contract://service_event@3#event_id_unique",
                    "dimension": "uniqueness",
                    "threshold": "duplicate_count == 0",
                    "baseline_window": "7d",
                    "action": "quarantine",
                }
            ],
        },
        "sql_standards": {
            "status": "declared",
            "writer": "analytics_engineer",
            "linter": "sqlfluff",
            "dialect": "snowflake",
            "rules": [
                {"rule_id": "capitalisation.keywords", "setting": "lower"},
                {"rule_id": "ST05", "setting": "cte_over_subquery"},
            ],
        },
        "retention": {
            "status": "declared",
            "writer": "data_product_owner",
            "query_history_days": 90,
            "time_travel_days": 30,
            "quarantine_days": 14,
        },
        "query_log": {
            "status": "observed",
            "writer": "platform_engineer",
            "preferred_source": "access_history",
            "watermark": "2026-12-16T00:00:00Z",
            "change_window": "tue,thu 06:00-08:00 America/Chicago",
            "cadence": "weekly_maintenance",
        },
        "metric_store": {
            "status": "observed",
            "writer": "metric_steward",
            "watermark": "2026-12-16T00:00:00Z",
            "entries": [
                {
                    "metric_id": "service_event_count",
                    "approved_id": "metric://service_event_count@3",
                    "served_text": "Count of service events.",
                    "cited_text": "Count of service events.",
                    "served_glossary": "A service event is one completed visit.",
                    "cited_glossary": "A service event is one completed visit.",
                }
            ],
        },
        "reader_registry": {
            "status": "observed",
            "writer": "metric_steward",
            "watermark": "2026-12-16T00:00:00Z",
            "readers": [
                {
                    "caller": "nl-agent",
                    "caller_version": "prompt@12",
                    "metric_id": "service_event_count",
                    "approved_id": "metric://service_event_count@3",
                    "surface": "gold.service_event",
                }
            ],
        },
        "alarm_routes": {
            "status": "declared",
            "writer": "reliability_engineer",
            "payload": "ids_only",
            "routes": [
                {
                    "symptom": "error_budget_exhausted",
                    "destination": "pagerduty",
                    "destination_ref": "service-example",
                    "target": "data_product_owner",
                    "action": "halt_new_gold_promotion",
                    "keeps": "serving_refresh_and_healthy_grain",
                },
                {
                    "symptom": "burn_before_breach",
                    "destination": "pagerduty",
                    "destination_ref": "service-example",
                    "target": "reliability_engineer",
                    "action": "alert_only",
                },
                {
                    "symptom": "delay_catalog_opened",
                    "destination": "owner_notice",
                    "destination_ref": "channel-example",
                    "target": "data_product_owner",
                    "action": "notify_once",
                },
                {
                    "symptom": "stale_nl_answer",
                    "destination": "none",
                    "action": "withhold_value",
                },
                {
                    "symptom": "ambiguous_kpi",
                    "destination": "none",
                    "action": "ask_asker",
                },
                {
                    "symptom": "physical_layout_dissent",
                    "destination": "none",
                    "action": "record_only",
                },
                {
                    "symptom": "nrt_lag_daily_healthy",
                    "destination": "pagerduty",
                    "destination_ref": "service-example",
                    "target": "reliability_engineer",
                    "action": "alert_only",
                    "keeps": "healthy_grain",
                },
            ],
        },
        "scaling": {
            "status": "declared",
            "writer": "platform_engineer",
            "quota_is_promise": False,
            "quota_credits_per_day": 100,
            "measurements": sorted(MEASUREMENTS),
            "pools": [
                {"workload_class": "natural_language", "warehouse": "wh_query", "min": 1, "max": 3},
                {"workload_class": "ad_hoc", "warehouse": "wh_query", "min": 1, "max": 2},
                {"workload_class": "calendar_refresh", "warehouse": "wh_query", "min": 1, "max": 2},
                {"workload_class": "nrt_readers", "warehouse": "wh_nrt", "min": 1, "max": 2},
                {"workload_class": "transform", "warehouse": "wh_transform", "min": 1, "max": 4},
                {"workload_class": "quality", "warehouse": "wh_quality", "min": 1, "max": 1},
            ],
        },
        "audit_log": {
            "status": "declared",
            "writer": "platform_engineer",
            "destination": "log://agent-audit",
        },
        "incident_index": {
            "status": "observed",
            "writer": "reliability_engineer",
            "watermark": "2026-12-16T00:00:00Z",
            "ref": "blackboard://incident-memory",
        },
    }


def _walk(node: Any, path: str = ""):
    if isinstance(node, dict):
        for key, value in node.items():
            child = f"{path}.{key}" if path else str(key)
            yield child, key, value
            yield from _walk(value, child)
    elif isinstance(node, list):
        for index, value in enumerate(node):
            yield from _walk(value, f"{path}[{index}]")


def validate_binding(doc: dict[str, Any], sources: dict[str, str] | None = None) -> list[str]:
    errors: list[str] = []
    unavailable = set()

    def error(path, reason):
        section, dot, field = path.partition(".")
        if section in unavailable:
            return
        if sources and section in sources:
            path = f"{sources[section]}: body{dot}{field}"
        errors.append(f"{path}: {reason}")

    def text(row, path, *fields):
        for field in fields:
            value = row.get(field)
            if not isinstance(value, str) or not value.strip():
                error(f"{path}.{field}", "nonempty string required")

    def integers(row, path, *fields):
        for field in fields:
            if type(row.get(field)) is not int:
                error(f"{path}.{field}", "integer required")

    def strings(row, path, field):
        values = row.get(field)
        if not isinstance(values, list) or not values:
            error(f"{path}.{field}", "nonempty list of strings required")
            return []
        for index, value in enumerate(values):
            if not isinstance(value, str) or not value.strip():
                error(f"{path}.{field}[{index}]", "nonempty string required")
        return [value for value in values if isinstance(value, str)]

    def rows(section, field):
        values = doc[section].get(field)
        if not isinstance(values, list) or not values:
            error(f"{section}.{field}", "nonempty list required")
            return
        for index, row in enumerate(values):
            path = f"{section}.{field}[{index}]"
            if isinstance(row, dict):
                yield path, row
            else:
                error(path, "mapping required")

    # Directory assembly already checks every record's revision.
    if sources is None and (not isinstance(doc.get("revision"), str) or not doc["revision"].strip()):
        error("revision", "nonempty string required")

    # Isolate malformed sections so checks on other records can still run.
    doc = doc.copy()
    for section, writer in SECTION_WRITERS.items():
        body = doc.get(section)
        if not isinstance(body, dict):
            error(section, "mapping required" if section in doc else "missing required section")
            unavailable.add(section)
            doc[section] = {}
            continue
        if body.get("writer") != writer:
            error(f"{section}.writer", f"required writer is {writer}")
        status = "observed" if section in OBSERVED else "declared"
        if body.get("status") != status:
            error(f"{section}.status", f"required status is {status}")
        # PyYAML converts unquoted timestamps to date or datetime objects.
        if status == "observed" and not isinstance(body.get("watermark"), date):
            text(body, section, "watermark")

    for path, key, value in _walk(doc):
        if not isinstance(key, str):
            error(path, "string key required")
            continue
        if key.lower() in SECRET_KEYS and isinstance(value, str) and not value.startswith("secret://"):
            error(path, "raw secret")
        if isinstance(value, str) and (
            "-----BEGIN" in value or value.startswith(("sk-", "ghp_", "xoxb-"))
        ):
            error(path, "raw secret material")
        if key == "credential_scope" and value != "unassigned":
            error(path, "must stay unassigned")
        if key in {"formula", "metric_sql"}:
            error(path, "inlined metric definition")
        if key == "is_cluster_key":
            error(path, "cluster decision stored on the name map")
        if key == "applied" and value is True:
            error(path, "derived layout marked applied")

    identity = doc["identity"]
    text(
        identity, "identity", "environment_id", "nonprod_catalog", "prod_catalog",
        "dialect", "timezone", "week_start", "clock_source",
    )
    standards = doc["sql_standards"]
    text(standards, "sql_standards", "linter", "dialect")
    dialects = [row["dialect"] for row in (identity, standards) if row.get("dialect")]
    if len(dialects) == 2 and dialects[0] != dialects[1]:
        error("sql_standards.dialect", "must match identity.dialect")
    for path, rule in rows("sql_standards", "rules"):
        text(rule, path, "rule_id", "setting")

    text(doc["connections"], "connections", "blackboard_ref")
    for path, item in rows("connections", "items"):
        text(item, path, "name", "dialect", "host_ref", "secret_handle", "credential_scope")
        if any(item.get("dialect") != dialect for dialect in dialects):
            error(f"{path}.dialect", "must match identity.dialect and sql_standards.dialect")
        if not str(item.get("secret_handle")).startswith("secret://"):
            error(f"{path}.secret_handle", "secret:// handle required")

    text(doc["guardrails"], "guardrails", "cost_limit")
    integers(doc["guardrails"], "guardrails", "row_limit", "statement_timeout_s")
    for path, entry in rows("name_map", "entries"):
        text(entry, path, "business_name", "physical_column", "cardinality")
        if not isinstance(entry.get("conformed"), bool):
            error(f"{path}.conformed", "Boolean required")

    for path, obj in rows("object_directory", "objects"):
        text(obj, path, "name", "layer", "definition_ref", "contract_ref")
        strings(obj, path, "columns")
        if not isinstance(obj.get("stats_watermark"), date):
            text(obj, path, "stats_watermark")
        if not isinstance(obj.get("released"), bool):
            error(f"{path}.released", "Boolean required")
        if obj.get("layer") == "gold" and obj.get("released") is True:
            if not str(obj.get("definition_ref")).startswith("metric-store://"):
                error(f"{path}.definition_ref", "released gold requires a metric-store:// reference")

    served = {}
    for path, entry in rows("metric_store", "entries"):
        text(
            entry, path, "metric_id", "approved_id", "served_text", "cited_text",
            "served_glossary", "cited_glossary",
        )
        metric_id = entry.get("metric_id")
        approved = entry.get("approved_id")
        if isinstance(approved, str) and approved.startswith("bootstrap://"):
            if not isinstance(metric_id, str) or approved != f"bootstrap://{metric_id}":
                error(f"{path}.approved_id", "bootstrap id must name this metric_id")
        if isinstance(metric_id, str) and metric_id.strip():
            if metric_id in served:
                error(f"{path}.metric_id", "duplicate served metric_id")
            served[metric_id] = entry
        if (
            isinstance(entry.get("served_text"), str)
            and isinstance(entry.get("cited_text"), str)
            and entry["served_text"].strip()
            and entry["cited_text"].strip()
            and entry["served_text"] != entry["cited_text"]
        ):
            error(f"{path}.served_text", "served copy must match the cited text")
        if (
            isinstance(entry.get("served_glossary"), str)
            and isinstance(entry.get("cited_glossary"), str)
            and entry["served_glossary"].strip()
            and entry["cited_glossary"].strip()
            and entry["served_glossary"] != entry["cited_glossary"]
        ):
            error(f"{path}.served_glossary", "served glossary must match the cited glossary")

    for path, obj in rows("object_directory", "objects"):
        ref = obj.get("definition_ref")
        if obj.get("layer") == "gold" and obj.get("released") is True and isinstance(ref, str):
            if ref.startswith("metric-store://"):
                metric_id = ref.split("metric-store://", 1)[1]
                if metric_id not in served:
                    error(f"{path}.definition_ref", "released gold requires a served metric-store entry")

    quality = doc["quality"]
    text(quality, "quality", "playbook_ref")
    sampling = quality.get("sampling")
    if not isinstance(sampling, dict):
        error("quality.sampling", "mapping required")
    else:
        integers(sampling, "quality.sampling", "max_rows")
        text(sampling, "quality.sampling", "warehouse_class")
        if sampling.get("payload") != "ids_only":
            error("quality.sampling.payload", "ids_only required")
    for path, check in rows("quality", "checks"):
        text(check, path, "clause_id", "threshold", "baseline_window")
        dimension = check.get("dimension")
        if not isinstance(dimension, str) or dimension not in QUALITIES:
            error(f"{path}.dimension", "one of the six quality dimensions required")
        if check.get("action") not in ("quarantine", "fail_task", "page"):
            error(f"{path}.action", "quarantine, fail_task or page required")

    integers(doc["retention"], "retention", "query_history_days", "time_travel_days", "quarantine_days")
    text(doc["query_log"], "query_log", "change_window", "cadence")
    if doc["query_log"].get("preferred_source") != "access_history":
        error("query_log.preferred_source", "access_history required")
    for path, reader in rows("reader_registry", "readers"):
        text(reader, path, "caller", "caller_version", "metric_id", "approved_id", "surface")
        approved = reader.get("approved_id")
        metric_id = reader.get("metric_id")
        if isinstance(approved, str) and approved.startswith("bootstrap://"):
            if not isinstance(metric_id, str) or approved != f"bootstrap://{metric_id}":
                error(f"{path}.approved_id", "bootstrap id must name this metric_id")
        if isinstance(metric_id, str) and metric_id.strip():
            entry = served.get(metric_id)
            if entry is None:
                error(f"{path}.metric_id", "reader requires a served metric-store entry")
            elif isinstance(approved, str) and entry.get("approved_id") != approved:
                error(f"{path}.approved_id", "must match the served metric-store approved_id")
    text(doc["audit_log"], "audit_log", "destination")
    text(doc["incident_index"], "incident_index", "ref")

    if doc["alarm_routes"].get("payload") != "ids_only":
        error("alarm_routes.payload", "ids_only required")
    symptoms = set()
    for path, route in rows("alarm_routes", "routes"):
        text(route, path, "symptom", "destination", "action")
        symptom = route.get("symptom")
        if not isinstance(symptom, str):
            continue
        symptoms.add(symptom)
        if route.get("destination") != "none":
            text(route, path, "destination_ref")
        for field, value in REQUIRED_ROUTES.get(symptom, {}).items():
            if route.get(field) != value:
                error(f"{path}.{field}", f"{symptom} requires {value}")
    for symptom in sorted(REQUIRED_ROUTES.keys() - symptoms):
        error("alarm_routes.routes", f"required route {symptom} is missing")

    scaling = doc["scaling"]
    if not isinstance(scaling.get("quota_is_promise"), bool):
        error("scaling.quota_is_promise", "Boolean required")
    if type(scaling.get("quota_credits_per_day")) not in (int, float):
        error("scaling.quota_credits_per_day", "number required")
    present = set(strings(scaling, "scaling", "measurements"))
    missing = MEASUREMENTS - present
    if missing:
        error("scaling.measurements", "missing " + ", ".join(sorted(missing)))
    warehouses: dict[str, set[str]] = {}
    for path, pool in rows("scaling", "pools"):
        text(pool, path, "warehouse", "workload_class")
        integers(pool, path, "min", "max")
        if isinstance(pool.get("warehouse"), str) and isinstance(pool.get("workload_class"), str):
            warehouses.setdefault(pool["warehouse"], set()).add(pool["workload_class"])
    for warehouse, classes in warehouses.items():
        if "natural_language" in classes and "transform" in classes:
            error("scaling.pools", f"{warehouse} runs natural language and transform together")
        if "quality" in classes and "transform" in classes:
            error("scaling.pools", f"{warehouse} runs anomaly sampling and transform together")

    return errors


def resolve_name(column: str, name_map: list[dict[str, Any]]) -> str:
    for entry in name_map:
        if column in {entry["business_name"], entry["physical_column"]}:
            return entry["physical_column"]
    return column


def propose_layout(
    obj: dict[str, Any],
    name_map: list[dict[str, Any]],
    query_rows: list[dict[str, Any]],
    logical_model_accepted: bool,
    grain_requires_partition_on: str | None = None,
) -> dict[str, Any]:
    """Cluster and partition proposal.

    Access history outranks SQL text. The name map is a prior used when that
    object has no access history. Nothing returned here is applied.
    """
    withheld = {
        "status": "withheld",
        "applied": False,
        "evidence": "none",
        "cluster_keys": [],
        "partition": None,
        "cliff": False,
        "cliff_reason": None,
    }
    if not logical_model_accepted:
        withheld["reason"] = "physical layout waits until the question set has two answers"
        return withheld

    columns = {resolve_name(column, name_map) for column in obj["columns"]}
    card = {entry["physical_column"]: entry["cardinality"] for entry in name_map}
    access = [
        row
        for row in query_rows
        if row["object"] == obj["name"] and row["source"] == "access_history"
    ]
    text = [
        row
        for row in query_rows
        if row["object"] == obj["name"] and row["source"] == "sql_text"
    ]
    evidence_rows = access or text
    evidence = "access_history" if access else ("sql_text_degraded" if text else "prior_only")

    scores: dict[str, float] = {}
    for row in evidence_rows:
        for column in row.get("filter_columns", []):
            physical = resolve_name(column, name_map)
            if physical in columns:
                scores[physical] = scores.get(physical, 0) + row["full_scan_bytes"]
        for column in row.get("join_columns", []):
            physical = resolve_name(column, name_map)
            if physical in columns:
                scores[physical] = scores.get(physical, 0) + 0.5 * row["full_scan_bytes"]

    if scores:
        top = max(scores.values())
        chosen = [column for column, score in scores.items() if score >= 0.4 * top]
        chosen.sort(key=lambda column: (CARD_RANK.get(card.get(column, "high"), 2), -scores[column]))
        cluster = chosen[:3]
    else:
        conformed = [
            entry["physical_column"]
            for entry in name_map
            if entry.get("conformed")
            and (
                entry["physical_column"] in columns
                or entry["business_name"] in obj["columns"]
            )
        ]
        cluster = conformed[:1]
        evidence = "prior_only"

    partition = next((column for column in cluster if card.get(column) == "low"), None)
    cliff = False
    cliff_reason = None
    if grain_requires_partition_on:
        required = resolve_name(grain_requires_partition_on, name_map)
        if card.get(required, "high") == "high":
            cliff = True
            cliff_reason = "high-cardinality partition the grain needs to stay correct"
            if partition == required:
                partition = None

    return {
        "status": "derived",
        "applied": False,
        "evidence": evidence,
        "cluster_keys": cluster,
        "partition": partition,
        "cliff": cliff,
        "cliff_reason": cliff_reason,
        "scores": scores,
        "reason": None,
    }


def relative_bytes(queries: list[dict[str, Any]], cluster_keys: list[str], match_fraction: float = 0.15) -> int:
    """Toy prune model. Only the leading cluster key is credited."""
    leading = cluster_keys[0] if cluster_keys else None
    total = 0
    for query in queries:
        base = query["full_scan_bytes"]
        if leading and leading in query["filter_columns"]:
            total += int(base * match_fraction)
        else:
            total += base
    return total


def slice_for_natural_language(doc: dict[str, Any]) -> dict[str, Any]:
    directory = doc["object_directory"]
    visible = [
        obj
        for obj in directory["objects"]
        if obj.get("layer") == "gold" and obj.get("released") is True
    ]
    return {
        "dialect": doc["identity"]["dialect"],
        "clock_source": doc["identity"]["clock_source"],
        "timezone": doc["identity"]["timezone"],
        "guardrails": {
            "cost_limit": doc["guardrails"]["cost_limit"],
            "row_limit": doc["guardrails"]["row_limit"],
            "statement_timeout_s": doc["guardrails"]["statement_timeout_s"],
        },
        "sql_standards": doc["sql_standards"]["rules"],
        "objects": visible,
        "name_map": doc["name_map"]["entries"],
    }


def propose_scale(used_credits: float, add_credits: float, quota: float, quota_is_promise: bool) -> dict[str, Any]:
    projected = used_credits + add_credits
    if projected > quota:
        return {
            "status": "cliff",
            "applied": False,
            "reason": "cost past the FinOps quota",
            "promise_change": quota_is_promise,
        }
    return {"status": "maintenance", "applied": False, "projected": projected, "promise_change": False}


def workload(object_name: str, date_queries: int, customer_queries: int, bytes_each: int) -> list[dict[str, Any]]:
    rows = []
    for _ in range(date_queries):
        rows.append(
            {
                "object": object_name,
                "source": "access_history",
                "filter_columns": ["event_date"],
                "join_columns": [],
                "full_scan_bytes": bytes_each,
            }
        )
    for _ in range(customer_queries):
        rows.append(
            {
                "object": object_name,
                "source": "access_history",
                "filter_columns": ["customer_id"],
                "join_columns": [],
                "full_scan_bytes": bytes_each,
            }
        )
    return rows


def main() -> None:
    binding = valid_binding()
    errors = validate_binding(binding)
    print(f"valid binding errors: {len(errors)}")
    for error in errors:
        print(f"  {error}")
    if errors:
        raise SystemExit(1)

    mutants: list[tuple[str, Any]] = []

    def add(label: str, mutate) -> None:
        doc = copy.deepcopy(binding)
        mutate(doc)
        mutants.append((label, validate_binding(doc)))

    add("inline password", lambda doc: doc["connections"]["items"][0].__setitem__("password", "hunter2"))
    add(
        "invented credential scope",
        lambda doc: doc["connections"]["items"][0].__setitem__("credential_scope", "transform_worker_writes_prod"),
    )
    add(
        "inlined metric",
        lambda doc: doc["object_directory"]["objects"][0].__setitem__("formula", "count(*)"),
    )
    add("prose sql standard", lambda doc: doc["sql_standards"].__setitem__("rules", [{"text": "use CTEs"}]))
    add("dialect drift", lambda doc: doc["sql_standards"].__setitem__("dialect", "spark"))
    add(
        "name map decides clustering",
        lambda doc: doc["name_map"]["entries"][0].__setitem__("is_cluster_key", True),
    )
    add(
        "page on stale answer",
        lambda doc: _route(doc, "stale_nl_answer").update(
            {"destination": "pagerduty", "target": "data_product_owner", "action": "page"}
        ),
    )
    add(
        "error budget stops serving refresh",
        lambda doc: _route(doc, "error_budget_exhausted").__setitem__("keeps", "nothing"),
    )
    add(
        "shared warehouse",
        lambda doc: doc["scaling"]["pools"][0].__setitem__("warehouse", "wh_transform"),
    )
    add(
        "watch it quality action",
        lambda doc: doc["quality"]["checks"][0].__setitem__("action", "watch"),
    )
    add("stale observation", lambda doc: doc["query_log"].__setitem__("watermark", None))
    add("sixth seat", lambda doc: doc["query_log"].__setitem__("writer", "environment_steward"))
    add(
        "sql text as preferred source",
        lambda doc: doc["query_log"].__setitem__("preferred_source", "sql_text"),
    )
    add("one retention clock", lambda doc: doc["retention"].pop("quarantine_days"))
    add(
        "missing approved id",
        lambda doc: doc["reader_registry"]["readers"][0].pop("approved_id"),
    )
    add(
        "bootstrap id mismatch",
        lambda doc: doc["reader_registry"]["readers"][0].__setitem__(
            "approved_id", "bootstrap://other_metric"
        ),
    )
    add(
        "served text mismatch",
        lambda doc: doc["metric_store"]["entries"][0].__setitem__(
            "served_text", "Count of service events plus returns."
        ),
    )
    add(
        "missing cited text",
        lambda doc: doc["metric_store"]["entries"][0].__setitem__("cited_text", ""),
    )
    add(
        "reader store id mismatch",
        lambda doc: doc["reader_registry"]["readers"][0].__setitem__(
            "approved_id", "metric://service_event_count@2"
        ),
    )

    caught = 0
    print("mutants:")
    for label, found in mutants:
        ok = bool(found)
        caught += int(ok)
        print(f"  {'caught' if ok else 'MISSED'}  {label}")
        if not ok:
            raise SystemExit(1)
    print(f"mutants caught: {caught}/{len(mutants)}")

    name_map = binding["name_map"]["entries"]
    new_object = {"name": "new_fact", "columns": ["customer", "amount"]}
    prior = propose_layout(new_object, name_map, [], logical_model_accepted=True)
    print(
        f"new object prior: keys={prior['cluster_keys']} evidence={prior['evidence']} "
        f"partition={prior['partition']} applied={prior['applied']}"
    )
    if prior["cluster_keys"] != ["customer_id"] or prior["evidence"] != "prior_only" or prior["applied"]:
        raise SystemExit("prior resolution failed")
    if prior["partition"] is not None:
        raise SystemExit("prior assigned a high-cardinality partition")

    waited = propose_layout(new_object, name_map, [], logical_model_accepted=False)
    print(f"before logical model: status={waited['status']} keys={waited['cluster_keys']}")
    if waited["status"] != "withheld" or waited["cluster_keys"]:
        raise SystemExit("layout escaped the question set")

    rows = workload("service_event", 80, 20, 1_000_000)
    rows.append(
        {
            "object": "service_event",
            "source": "sql_text",
            "filter_columns": ["customer_id"],
            "join_columns": [],
            "full_scan_bytes": 1_000_000,
        }
    )
    lived = {"name": "service_event", "columns": ["event_date", "customer_id", "event_id"]}
    evidence = propose_layout(lived, name_map, rows, logical_model_accepted=True)
    print(
        f"lived object: keys={evidence['cluster_keys']} partition={evidence['partition']} "
        f"evidence={evidence['evidence']} applied={evidence['applied']}"
    )
    if evidence["cluster_keys"][:1] != ["event_date"] or evidence["evidence"] != "access_history":
        raise SystemExit("access history lost to the name map or to SQL text")

    text_only = [row for row in rows if row["source"] == "sql_text"]
    degraded = propose_layout(lived, name_map, text_only, logical_model_accepted=True)
    print(f"sql text only: keys={degraded['cluster_keys']} evidence={degraded['evidence']}")
    if degraded["evidence"] != "sql_text_degraded" or degraded["cluster_keys"] != ["customer_id"]:
        raise SystemExit("degraded mode did not label itself")

    cliff = propose_layout(
        lived,
        name_map,
        rows,
        logical_model_accepted=True,
        grain_requires_partition_on="customer_id",
    )
    print(f"grain needs customer partition: cliff={cliff['cliff']} partition={cliff['partition']}")
    if not cliff["cliff"] or cliff["partition"] == "customer_id":
        raise SystemExit("high-cardinality partition was treated as physical layout")

    date_only = [row for row in rows if row["source"] == "access_history" and row["filter_columns"] == ["event_date"]]
    customer_only = [
        row for row in rows if row["source"] == "access_history" and row["filter_columns"] == ["customer_id"]
    ]
    cost_rows = date_only + customer_only
    prior_bytes = relative_bytes(cost_rows, ["customer_id"])
    evidence_bytes = relative_bytes(cost_rows, ["event_date"])
    print(
        f"relative bytes on 80 date + 20 customer queries, "
        f"leading-key prune at 15%: prior={prior_bytes} evidence={evidence_bytes}"
    )
    if evidence_bytes >= prior_bytes:
        raise SystemExit("evidence policy did not beat the prior on this workload")

    scale = propose_scale(90, 20, binding["scaling"]["quota_credits_per_day"], False)
    print(f"scale past quota: status={scale['status']} applied={scale['applied']}")
    if scale["status"] != "cliff" or scale["applied"]:
        raise SystemExit("auto-scale crossed the quota")

    visible = slice_for_natural_language(binding)
    blob = str(visible)
    if "secret://" in blob or "credential_scope" in blob or "hunter2" in blob:
        raise SystemExit("natural-language slice saw a credential")
    print(f"natural-language slice objects: {[obj['name'] for obj in visible['objects']]}")
    print("prototype passed")


def _route(doc: dict[str, Any], symptom: str) -> dict[str, Any]:
    for route in doc["alarm_routes"]["routes"]:
        if route["symptom"] == symptom:
            return route
    raise KeyError(symptom)


if __name__ == "__main__":
    main()

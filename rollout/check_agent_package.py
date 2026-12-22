"""Validate the declared security boundary of one agent package.

Usage: python3 rollout/check_agent_package.py [path/to/agent-package.yaml]
No argument checks the blank template. Empty slots return 2, invalid slots 1.
These are declaration checks; the linked runtime rehearsal supplies enforcement
evidence. This program does not connect to or change the deployed package.
"""

from __future__ import annotations

import argparse
from datetime import timedelta
from pathlib import Path
import re
import sys
from typing import Any

import yaml


TEMPLATE = Path(__file__).with_name("agent-package.yaml")
TEAMS = {"intake", "engineering", "administration"}
TOOL_KINDS = {
    "submission", "attachment", "query", "transform", "quality", "remediation",
    "serving", "release", "identity", "ticket",
}
INTAKE_TOOL_KINDS = {"submission", "attachment"}
IMMUTABLE_REVISION = re.compile(
    r"^(?:sha256:[0-9a-f]{64}|[A-Za-z][A-Za-z0-9+.-]*://[^\s]+@"
    r"(?:[0-9a-f]{40}|[0-9a-f]{64})|[^\s]+@(?:[0-9a-f]{40}|[0-9a-f]{64}))$"
)
MAX_LEASE_SECONDS = 15 * 60
COMMON_REHEARSALS = {
    "hostile_model_denial",
    "cross_tenant_denial",
    "duplicate_action",
    "stale_authorization",
    "revoked_lease",
    "team_threat_model_ref",
}
TEAM_CONTROLS = {
    "intake": {
        "source_scope_ref",
        "submission_idempotency_ref",
        "attachment_sandbox_ref",
        "production_tools",
    },
    "engineering": {
        "query_broker_ref",
        "nonprod_prod_separation_ref",
        "artifact_digest_binding_ref",
        "external_function_policy_ref",
    },
    "administration": {
        "channel_authentication_ref",
        "apply_reservation_ref",
        "break_glass_expiry_ref",
        "reply_encoding_ref",
    },
}


def _filled(value: Any) -> bool:
    return value is not None and value != "FILL" and not (isinstance(value, str) and not value.strip())


def _immutable_revision(value: Any) -> bool:
    """Recognize content digests and full git SHAs, not mutable branch names."""
    if not isinstance(value, str):
        return False
    if re.fullmatch(r"(?:[0-9a-f]{40}|[0-9a-f]{64})", value):
        return True
    if IMMUTABLE_REVISION.fullmatch(value):
        return True
    # Preserve existing short-revision examples, but do not call them immutable.
    return bool(re.fullmatch(r"(?:[A-Za-z][A-Za-z0-9+.-]*://)?[^\s]+@[0-9a-f]{7,39}", value))


def _lease_duration_seconds(value: Any) -> float | None:
    """Parse the bounded ISO 8601 day/time duration subset used by the schema."""
    if not isinstance(value, str):
        return None
    match = re.fullmatch(
        r"P(?:(?P<days>\d+(?:\.\d+)?)D)?"
        r"(?:T(?:(?P<hours>\d+(?:\.\d+)?)H)?"
        r"(?:(?P<minutes>\d+(?:\.\d+)?)M)?"
        r"(?:(?P<seconds>\d+(?:\.\d+)?)S)?)?",
        value,
    )
    if match is None or not any(match.groupdict().values()):
        return None
    if "T" in value and not any(match.group(part) for part in ("hours", "minutes", "seconds")):
        return None
    parts = {part: float(number) for part, number in match.groupdict().items() if number is not None}
    return timedelta(**parts).total_seconds()


class UniqueKeyLoader(yaml.SafeLoader):
    """Reject mappings whose interpretation depends on last-key-wins behavior."""

    def construct_mapping(self, node: yaml.nodes.MappingNode, deep: bool = False) -> dict[Any, Any]:
        self.flatten_mapping(node)
        keys: set[Any] = set()
        for key_node, _ in node.value:
            key = self.construct_object(key_node, deep=True)
            try:
                duplicate = key in keys
                keys.add(key)
            except TypeError as exc:
                raise yaml.constructor.ConstructorError(
                    "while constructing a mapping", node.start_mark,
                    "found an unhashable key", key_node.start_mark,
                ) from exc
            if duplicate:
                raise yaml.constructor.ConstructorError(
                    "while constructing a mapping", node.start_mark,
                    f"found duplicate key {key!r}", key_node.start_mark,
                )
        return super().construct_mapping(node, deep=deep)


def load_package(text: str) -> Any:
    return yaml.load(text, Loader=UniqueKeyLoader)


def validate_package(document: Any) -> list[str]:
    errors: list[str] = []
    if not isinstance(document, dict):
        return ["package: mapping required"]

    def text(mapping: Any, path: str, field: str, scalar: bool = True) -> Any:
        if not isinstance(mapping, dict):
            errors.append(f"{path}: mapping required")
            return None
        value = mapping.get(field)
        if value is None or (isinstance(value, str) and not value.strip()):
            errors.append(f"{path}.{field}: nonempty value required")
        elif scalar and not isinstance(value, (str, int, float, bool)):
            errors.append(f"{path}.{field}: scalar value required")
        return value

    for field in (
        "use_case", "revision", "environment_id", "team", "team_build_ref",
        "builder", "operator", "package_version", "infrastructure_ref",
        "instruction_revision", "runtime_revision", "dependency_lock_ref",
        "source_integrity_ref", "handover_ref", "rehearsal_ref",
    ):
        text(document, "package", field)
    team = document.get("team")
    if team not in TEAMS and team != "FILL":
        errors.append("package.team: intake, engineering or administration required")
    if document.get("initial_state") != "disabled":
        errors.append("package.initial_state: disabled required until the handoff review")
    for field in ("team_build_ref", "instruction_revision", "runtime_revision"):
        value = document.get(field)
        if _filled(value) and not _immutable_revision(value):
            errors.append(f"package.{field}: immutable reviewed revision required (digest or full commit)")

    control = document.get("control_plane")
    text(control, "control_plane", "policy_store_ref")
    text(control, "control_plane", "environment_scope")
    text(control, "control_plane", "tenant_scope")
    if isinstance(control, dict):
        if control.get("self_approval_allowed") is not False:
            errors.append("control_plane.self_approval_allowed: false required")
        environment = document.get("environment_id")
        if _filled(environment) and _filled(control.get("environment_scope")):
            if control["environment_scope"] != environment:
                errors.append("control_plane.environment_scope: must match package.environment_id")
        if not isinstance(control.get("tenant_scope"), str) or not control.get("tenant_scope", "").strip():
            errors.append("control_plane.tenant_scope: explicit nonempty tenant required")

    identities = document.get("identities")
    text(identities, "identities", "issuer_ref")
    text(identities, "identities", "max_lease_duration")
    if isinstance(identities, dict):
        if identities.get("credential_delivery") != "broker_issued":
            errors.append("identities.credential_delivery: broker_issued required")
        if identities.get("model_context_contains_secrets") is not False:
            errors.append("identities.model_context_contains_secrets: false required")
        duration = identities.get("max_lease_duration")
        seconds = _lease_duration_seconds(duration)
        if _filled(duration) and (seconds is None or not 0 < seconds <= MAX_LEASE_SECONDS):
            errors.append("identities.max_lease_duration: positive ISO 8601 duration no greater than PT15M required")

    network = document.get("network")
    text(network, "network", "allowed_destinations_ref")
    text(network, "network", "redirect_and_address_policy_ref")
    text(network, "network", "limits_ref")
    if isinstance(network, dict):
        if network.get("egress") != "deny_by_default":
            errors.append("network.egress: deny_by_default required")
        if network.get("retrieved_content") != "passive_text":
            errors.append("network.retrieved_content: passive_text required")

    broker = document.get("tool_broker")
    text(broker, "tool_broker", "policy_ref")
    text(broker, "tool_broker", "provider_enforcement_ref")
    if isinstance(broker, dict):
        if broker.get("decision_binding") != "exact_scope":
            errors.append("tool_broker.decision_binding: exact_scope required")
        if broker.get("idempotency") != "atomic_reservation":
            errors.append("tool_broker.idempotency: atomic_reservation required")
        if broker.get("revocation_enforcement") != "provider_fencing":
            errors.append("tool_broker.revocation_enforcement: provider_fencing required")

    audit = document.get("audit")
    text(audit, "audit", "destination_ref")
    if isinstance(audit, dict) and audit.get("agents_can_rewrite") is not False:
        errors.append("audit.agents_can_rewrite: false required")

    controls = document.get("team_controls")
    if not isinstance(controls, dict):
        errors.append("team_controls: mapping required")
    elif team in TEAM_CONTROLS:
        for field in sorted(TEAM_CONTROLS[team]):
            value = text(controls, "team_controls", field)
            if field == "production_tools" and value is not False:
                errors.append("team_controls.production_tools: false required for intake")

    roles = document.get("role_specs")
    if not isinstance(roles, list) or not roles:
        errors.append("role_specs: nonempty list required")
        roles = []
    identities_seen: dict[str, int] = {}
    leases_seen: dict[str, tuple[int, int]] = {}
    for index, role in enumerate(roles):
        path = f"role_specs[{index}]"
        if not isinstance(role, dict):
            errors.append(f"{path}: mapping required")
            continue
        for field in (
            "role", "reports_to", "feature_revisions", "trigger_and_stop",
            "prompt_and_model_ref", "procedures", "permitted_inputs",
            "prohibited_actions", "output_and_recipient", "decision_or_escalation",
            "limits_and_retry", "tests", "identity_ref",
        ):
            if field not in role:
                errors.append(f"{path}.{field}: required")
        identity = text(role, path, "identity_ref")
        if isinstance(identity, str) and _filled(identity):
            if identity in identities_seen:
                errors.append(f"{path}.identity_ref: same identity as role {identities_seen[identity]}")
            identities_seen[identity] = index
        tools = role.get("tools")
        if not isinstance(tools, list):
            errors.append(f"{path}.tools: list required; an empty list grants no tools")
            continue
        for tool_index, tool in enumerate(tools):
            tool_path = f"{path}.tools[{tool_index}]"
            if not isinstance(tool, dict):
                errors.append(f"{tool_path}: mapping required")
                continue
            for field in (
                "name", "kind", "environment_id", "operations", "resources", "secret_ref", "lease_ref",
            ):
                text(tool, tool_path, field, scalar=field not in {"operations", "resources"})
            kind = tool.get("kind")
            if _filled(kind) and kind not in TOOL_KINDS:
                errors.append(f"{tool_path}.kind: one of {', '.join(sorted(TOOL_KINDS))} required")
            if team == "intake" and _filled(kind) and kind not in INTAKE_TOOL_KINDS:
                errors.append(f"{tool_path}.kind: intake permits submission or attachment only")
            lease_ref = tool.get("lease_ref")
            if isinstance(lease_ref, str) and _filled(lease_ref):
                previous = leases_seen.get(lease_ref)
                if previous is not None and previous != (index, tool_index):
                    errors.append(f"{tool_path}.lease_ref: task lease must not be shared")
                leases_seen[lease_ref] = (index, tool_index)
            for field in ("operations", "resources"):
                values = tool.get(field)
                if not isinstance(values, list) or not values:
                    errors.append(f"{tool_path}.{field}: nonempty explicit list required")
                elif any(not isinstance(value, str) or "*" in value for value in values):
                    errors.append(f"{tool_path}.{field}: explicit strings required; wildcard denied")
            secret = tool.get("secret_ref")
            if isinstance(secret, str) and not secret.startswith("secret://"):
                errors.append(f"{tool_path}.secret_ref: secret:// handle required, never raw material")
            tool_environment = tool.get("environment_id")
            if _filled(tool_environment) and _filled(document.get("environment_id")):
                if tool_environment != document.get("environment_id"):
                    errors.append(f"{tool_path}.environment_id: must match package.environment_id")

    rehearsals = document.get("security_rehearsals")
    if not isinstance(rehearsals, dict):
        errors.append("security_rehearsals: mapping required")
    else:
        for field in sorted(COMMON_REHEARSALS):
            text(rehearsals, "security_rehearsals", field)

    disable = document.get("disable_and_restore")
    for field in ("lease_revocation", "stop_triggers", "egress_cutoff", "manual_continuation"):
        text(disable, "disable_and_restore", field)
    return errors


def has_blanks(node: Any) -> bool:
    if node == "FILL":
        return True
    if isinstance(node, dict):
        return any(has_blanks(value) for value in node.values())
    if isinstance(node, list):
        return any(has_blanks(value) for value in node)
    return False


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("package", nargs="?", type=Path, default=TEMPLATE)
    args = parser.parse_args()
    try:
        document = load_package(args.package.read_text())
    except (OSError, yaml.YAMLError) as exc:
        print(exc, file=sys.stderr)
        return 1
    errors = validate_package(document)
    if errors:
        print("invalid agent package:")
        for error in errors:
            print(f"  {error}")
        return 1
    if has_blanks(document):
        print(f"not ready: {args.package} contains FILL slot(s); structure and security controls passed")
        return 2
    print("agent package declaration passed; runtime rehearsal evidence still required")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

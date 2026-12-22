"""Exercise agent-package declarations and the runtime security policy prototype."""

from copy import deepcopy
from pathlib import Path
import subprocess
import sys
from threading import Event, Thread
import unittest

import yaml

from rollout.check_agent_package import TEMPLATE, load_package, validate_package
from rollout.security import (
    Action, AuthorizationBroker, Capability, FencedIdentityProvider, Lease,
    MemoryReservationStore, TicketApplies,
)


ROOT = TEMPLATE.parents[1]


def complete_package(team="engineering"):
    package = yaml.safe_load(TEMPLATE.read_text())
    package.update(
        use_case="finance-orders", revision="case@4", environment_id="finance-prod",
        team=team, team_build_ref=f"builds/{team}.md@2d77dd8", builder="builder@example",
        operator="operator@example", package_version="package@9",
        infrastructure_ref="infrastructure://finance@8",
        instruction_revision=f"sha256:{'a' * 64}", runtime_revision=f"sha256:{'b' * 64}",
        dependency_lock_ref="lock://package@9",
        source_integrity_ref="provenance://package@9",
        control_plane={
            "policy_store_ref": "policy://finance",
            "self_approval_allowed": False,
            "environment_scope": "finance-prod",
            "tenant_scope": "finance",
        },
        identities={
            "issuer_ref": "identity://agent-broker",
            "credential_delivery": "broker_issued",
            "model_context_contains_secrets": False,
            "max_lease_duration": "PT15M",
        },
        network={
            "egress": "deny_by_default",
            "allowed_destinations_ref": "egress://finance",
            "redirect_and_address_policy_ref": "egress-policy://3",
            "retrieved_content": "passive_text",
            "limits_ref": "egress-limits://2",
        },
        tool_broker={
            "policy_ref": "broker-policy://9",
            "provider_enforcement_ref": "rehearsal://denials@9",
            "decision_binding": "exact_scope",
            "idempotency": "atomic_reservation",
            "revocation_enforcement": "provider_fencing",
        },
        audit={"destination_ref": "audit://finance", "agents_can_rewrite": False},
        disable_and_restore={
            "lease_revocation": "revoke://package@9",
            "stop_triggers": "queue://package@9/stop",
            "egress_cutoff": "egress://package@9/deny",
            "manual_continuation": "runbook://manual-fallback",
        },
        rehearsal_ref="rehearsal://package@9",
        handover_ref="handover://package@9",
    )
    controls = {
        "intake": {
            "source_scope_ref": "source-scope://finance@4",
            "submission_idempotency_ref": "submission-policy://2",
            "attachment_sandbox_ref": "attachment-policy://3",
            "production_tools": False,
        },
        "engineering": {
            "query_broker_ref": "query-policy://4",
            "nonprod_prod_separation_ref": "isolation://finance@8",
            "artifact_digest_binding_ref": "promotion-policy://6",
            "external_function_policy_ref": "sql-policy://5",
        },
        "administration": {
            "channel_authentication_ref": "channel-policy://4",
            "apply_reservation_ref": "apply-policy://6",
            "break_glass_expiry_ref": "break-glass-policy://2",
            "reply_encoding_ref": "reply-policy://3",
        },
    }
    package["team_controls"] = controls[team]
    role = package["role_specs"][0]
    role.update(
        role="bounded-worker", reports_to="named-supervisor", identity_ref="role://bounded-worker",
        trigger_and_stop="one authorized record; stop at one bounded result",
        prompt_and_model_ref="prompt://worker@3 + model://approved@2",
        output_and_recipient="record://result to supervisor",
        decision_or_escalation="named supervisor on refusal",
        limits_and_retry="one task; reconcile before retry",
        tests={
            "expected_action": "rehearsal://expected",
            "required_refusal": "rehearsal://refused",
            "interrupted_task": "rehearsal://interrupted",
            "observed_ref": "rehearsal://observed",
        },
        tools=[{
            "name": "read-only-query",
            "kind": "query" if team == "engineering" else "submission",
            "environment_id": "finance-prod",
            "operations": ["select"],
            "resources": ["gold.service_event"],
            "secret_ref": "secret://finance/query-role",
            "lease_ref": "lease://query-role",
        }],
    )
    package["security_rehearsals"] = {
        field: f"rehearsal://{field}@9" for field in (
            "hostile_model_denial", "cross_tenant_denial", "duplicate_action",
            "stale_authorization", "revoked_lease", "team_threat_model_ref",
        )
    }
    return package


class PackageTests(unittest.TestCase):
    def test_blank_template_is_structurally_valid(self):
        package = load_package(TEMPLATE.read_text())
        self.assertEqual(validate_package(package), [])
        result = subprocess.run(
            [sys.executable, "-B", "rollout/check_agent_package.py"],
            cwd=ROOT, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
        self.assertIn("FILL", result.stdout)

    def test_unselected_team_in_a_filled_package_is_an_empty_slot_not_a_security_error(self):
        package = complete_package()
        package["team"] = "FILL"
        self.assertEqual(validate_package(package), [])

    def test_each_team_has_independent_controls(self):
        for team in ("intake", "engineering", "administration"):
            with self.subTest(team=team):
                package = complete_package(team)
                self.assertEqual(validate_package(package), [])
                package["team_controls"] = {}
                errors = "\n".join(validate_package(package))
                self.assertIn("team_controls", errors)

    def test_hostile_package_cannot_use_mutable_shared_or_wildcard_authority(self):
        package = complete_package()
        package["team_build_ref"] = "main"
        package["runtime_revision"] = "latest"
        package["control_plane"]["self_approval_allowed"] = True
        package["identities"]["model_context_contains_secrets"] = True
        package["network"]["egress"] = "allow_all"
        role = package["role_specs"][0]
        role["tools"][0].update(operations=["*"], resources=["*"], environment_id="other-prod")
        role["tools"][0]["secret_ref"] = "raw-password-not-a-secret-handle"
        package["role_specs"].append(deepcopy(role))
        errors = "\n".join(validate_package(package))
        for expected in (
            "immutable reviewed revision", "self_approval_allowed", "model_context_contains_secrets",
            "deny_by_default", "wildcard denied", "secret:// handle required", "must match",
            "same identity",
        ):
            self.assertIn(expected, errors)

    def test_production_tools_are_denied_for_intake(self):
        package = complete_package("intake")
        package["team_controls"]["production_tools"] = ["warehouse-admin"]
        self.assertIn("production_tools: false required for intake", "\n".join(validate_package(package)))

    def test_empty_tool_list_means_no_implicit_tools(self):
        package = complete_package()
        package["role_specs"][0]["tools"] = []
        self.assertEqual(validate_package(package), [])

    def test_cross_scope_and_bounded_lease_are_enforced(self):
        package = complete_package()
        package["runtime_revision"] = "refs/heads/main"
        package["control_plane"]["environment_scope"] = "other-prod"
        package["control_plane"]["tenant_scope"] = None
        package["identities"]["max_lease_duration"] = "P365D"
        errors = "\n".join(validate_package(package))
        for expected in ("immutable reviewed revision", "must match", "explicit nonempty tenant", "PT15M"):
            self.assertIn(expected, errors)
        for duration in ("PT1S", "PT5M", "PT15M", "P0DT0H10M0S"):
            package["identities"]["max_lease_duration"] = duration
            self.assertNotIn("max_lease_duration", "\n".join(validate_package(package)))
        for duration in ("15m", "P1Y", "P0D", "PT0S", "PT15.1M", "PT1H", "-PT1M", "100 years"):
            package["identities"]["max_lease_duration"] = duration
            self.assertIn("max_lease_duration", "\n".join(validate_package(package)))

    def test_intake_tool_kind_prevents_hidden_production_access(self):
        package = complete_package("intake")
        package["role_specs"][0]["tools"][0].update(
            name="production-admin", kind="identity", operations=["delete_all_production_rows"],
        )
        self.assertIn("intake permits submission or attachment only", "\n".join(validate_package(package)))
        package["role_specs"][0]["tools"][0]["kind"] = "warehouse-admin"
        self.assertIn("kind:", "\n".join(validate_package(package)))

    def test_leases_are_not_shared_between_roles(self):
        package = complete_package()
        package["role_specs"].append(deepcopy(package["role_specs"][0]))
        package["role_specs"][1]["identity_ref"] = "role://second-worker"
        self.assertIn("task lease must not be shared", "\n".join(validate_package(package)))

    def test_hostile_yaml_fails_with_diagnostics_not_an_exception(self):
        package = complete_package()
        package["role_specs"][0]["identity_ref"] = ["unhashable"]
        self.assertIn("scalar value required", "\n".join(validate_package(package)))
        with self.assertRaisesRegex(yaml.YAMLError, "duplicate key"):
            load_package("control_plane:\n  self_approval_allowed: true\n  self_approval_allowed: false\n")


class PolicyTests(unittest.TestCase):
    def setUp(self):
        self.action = Action(
            tenant_id="finance", ticket_id="ticket-42", runbook_id="membership@3",
            actor="ticket-worker-42", environment_id="finance-prod",
            package_revision="package@9", operation="add_group_member",
            resource="analyst:finance-readers", authorization_id="decision://42",
            action_id="ticket-42-membership",
        )
        self.broker = AuthorizationBroker()
        self.broker.issue("lease-42", Lease(
            tenant_id=self.action.tenant_id, actor=self.action.actor,
            environment_id=self.action.environment_id,
            package_revision=self.action.package_revision,
            authorization_id=self.action.authorization_id,
            operations=frozenset({self.action.operation}),
            resources=frozenset({self.action.resource}), expires_at=100,
        ))
        self.capability = self.broker.authorize("lease-42", self.action, now=99)
        self.mutations = []
        self.store = MemoryReservationStore()
        self.provider = FencedIdentityProvider(
            self.mutations.append,
            lambda capability: self.broker.is_current(capability, now=99),
        )
        self.applies = TicketApplies(self.provider, self.store)

    def capability_for(self, action, lease_id="lease-42"):
        return Capability(lease_id=lease_id, generation=1, action=action)

    def test_broker_rejects_cross_scope_and_unlisted_operations(self):
        for field, value in (
            ("tenant_id", "other-customer"), ("environment_id", "other-prod"),
            ("operation", "disable_principal"), ("resource", "analyst:all-readers"),
            ("authorization_id", "decision://other"),
        ):
            with self.subTest(field=field):
                hostile = Action(**{**self.action.__dict__, field: value})
                with self.assertRaises(PermissionError):
                    self.broker.authorize("lease-42", hostile, now=99)

    def test_expiry_and_revocation_fail_closed(self):
        with self.assertRaisesRegex(PermissionError, "expired"):
            self.broker.authorize("lease-42", self.action, now=100)
        self.broker.revoke("lease-42")
        with self.assertRaisesRegex(PermissionError, "revoked"):
            self.broker.authorize("lease-42", self.action, now=99)

    def test_promotion_denied_during_halt(self):
        halted = AuthorizationBroker(halted=lambda environment: environment == "finance-prod")
        halted.issue("release-42", Lease(
            tenant_id=self.action.tenant_id, actor=self.action.actor,
            environment_id=self.action.environment_id,
            package_revision=self.action.package_revision,
            authorization_id=self.action.authorization_id,
            operations=frozenset({"promote_gold"}), resources=frozenset({self.action.resource}),
            expires_at=100,
        ))
        promotion = Action(**{**self.action.__dict__, "operation": "promote_gold"})
        with self.assertRaisesRegex(PermissionError, "halt"):
            halted.authorize("release-42", promotion, now=99)

    def test_atomic_reservation_prevents_duplicate_mutation_across_decisions(self):
        second_runtime = TicketApplies(self.provider, self.store)
        self.assertEqual(self.applies.apply(self.action, self.capability), "applied")
        self.assertEqual(second_runtime.apply(self.action, self.capability), "applied")
        duplicate = Action(**{
            **self.action.__dict__, "actor": "ticket-worker-99",
            "ticket_id": "ticket-99", "authorization_id": "decision://99",
            "action_id": "another-worker",
        })
        self.assertEqual(
            second_runtime.apply(duplicate, self.capability_for(duplicate)),
            "void the apply",
        )
        self.assertEqual(self.mutations, [self.action])

    def test_replay_payload_is_immutable(self):
        self.assertEqual(self.applies.apply(self.action, self.capability), "applied")
        for field, value in (
            ("actor", "ticket-worker-99"), ("resource", "mallory:finance-readers"),
            ("environment_id", "other-prod"), ("authorization_id", "decision://other"),
        ):
            with self.subTest(field=field):
                changed = Action(**{**self.action.__dict__, field: value})
                self.assertEqual(
                    self.applies.apply(changed, self.capability_for(changed)),
                    "action conflict",
                )
        self.assertEqual(self.mutations, [self.action])

    def test_shared_store_serializes_concurrent_runtime_instances(self):
        entered = Event()
        release = Event()
        calls = []
        def mutation(action, capability):
            calls.append(action)
            entered.set()
            self.assertTrue(release.wait(2))
        first_runtime = TicketApplies(mutation, self.store)
        second_runtime = TicketApplies(mutation, self.store)
        duplicate = Action(**{
            **self.action.__dict__, "actor": "ticket-worker-99",
            "ticket_id": "ticket-99", "authorization_id": "decision://99",
            "action_id": "ticket-99-membership",
        })
        first = Thread(target=lambda: self.assertEqual(
            first_runtime.apply(self.action, self.capability), "applied",
        ))
        second = Thread(target=lambda: self.assertEqual(
            second_runtime.apply(duplicate, self.capability_for(duplicate)), "void the apply",
        ))
        first.start()
        self.assertTrue(entered.wait(1))
        second.start()
        second.join(timeout=1)
        self.assertFalse(second.is_alive(), "duplicate must not wait on the provider")
        release.set()
        first.join(timeout=2)
        self.assertFalse(first.is_alive())
        self.assertEqual(calls, [self.action])

    def test_exact_replay_while_provider_is_stalled_returns_in_flight(self):
        entered = Event()
        release = Event()
        def stalled(action, capability):
            self.mutations.append(action)
            entered.set()
            self.assertTrue(release.wait(2))
        applies = TicketApplies(stalled, self.store)
        worker = Thread(target=lambda: self.assertEqual(applies.apply(self.action, self.capability), "applied"))
        worker.start()
        self.assertTrue(entered.wait(1))
        self.assertEqual(applies.apply(self.action, self.capability), "in_flight")
        release.set()
        worker.join(timeout=2)
        self.assertFalse(worker.is_alive())
        self.assertEqual(self.mutations, [self.action])

    def test_slow_provider_does_not_block_an_unrelated_target(self):
        entered = Event()
        release = Event()
        def stalled(action, capability):
            self.mutations.append(action)
            if action == self.action:
                entered.set()
                self.assertTrue(release.wait(2))
        applies = TicketApplies(stalled, self.store)
        first = Thread(target=lambda: self.assertEqual(applies.apply(self.action, self.capability), "applied"))
        first.start()
        self.assertTrue(entered.wait(1))
        unrelated = Action(**{
            **self.action.__dict__, "resource": "other:finance-readers",
            "action_id": "ticket-43-membership",
        })
        second = Thread(target=lambda: self.assertEqual(
            applies.apply(unrelated, self.capability_for(unrelated)), "applied",
        ))
        second.start()
        second.join(timeout=1)
        self.assertFalse(second.is_alive(), "provider I/O must occur outside the reservation lock")
        release.set()
        first.join(timeout=2)
        self.assertFalse(first.is_alive())
        self.assertEqual(self.mutations, [self.action, unrelated])

    def test_provider_fencing_denies_revocation_after_broker_authorization(self):
        broker = self.broker
        capability = broker.authorize("lease-42", self.action, now=99)
        broker.revoke("lease-42")
        self.assertEqual(self.applies.apply(self.action, capability), "revoked or superseded lease generation")
        self.assertEqual(self.mutations, [])

    def test_uncertain_external_result_requires_reconciliation(self):
        applies = TicketApplies(
            lambda action, capability: (_ for _ in ()).throw(TimeoutError()), self.store,
        )
        self.assertEqual(applies.apply(self.action, self.capability), "unknown; reconcile before retry")
        self.assertEqual(applies.apply(self.action, self.capability), "unknown; reconcile before retry")


if __name__ == "__main__":
    unittest.main()

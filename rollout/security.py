"""Reference policy semantics for a runtime outside the model.

The broker binds an exact, expiring capability to one proposed action. A shared
reservation store atomically reserves the logical target before an independent
identity provider validates the lease generation and mutates. The in-memory
implementations are test doubles, not production durability or a boundary
against a compromised broker, store, or provider.
"""

from __future__ import annotations

from dataclasses import dataclass, replace
from threading import Lock
from typing import Callable, Protocol


@dataclass(frozen=True)
class Action:
    tenant_id: str
    ticket_id: str
    runbook_id: str
    actor: str
    environment_id: str
    package_revision: str
    operation: str
    resource: str
    authorization_id: str
    action_id: str


@dataclass(frozen=True)
class Lease:
    tenant_id: str
    actor: str
    environment_id: str
    package_revision: str
    authorization_id: str
    operations: frozenset[str]
    resources: frozenset[str]
    expires_at: int
    generation: int = 1
    revoked: bool = False


@dataclass(frozen=True)
class Capability:
    """The broker's immutable binding between an action and a lease generation."""

    lease_id: str
    generation: int
    action: Action


class AuthorizationBroker:
    """Check every tool proposal independently of the model's explanation."""

    def __init__(self, halted: Callable[[str], bool] = lambda _: False) -> None:
        self.leases: dict[str, Lease] = {}
        self.lock = Lock()
        # Production must also enforce this halt predicate in the promotion
        # transaction. A preceding Python check alone has a check/use race.
        self.halted = halted

    def issue(self, lease_id: str, lease: Lease) -> None:
        if isinstance(lease.generation, bool) or not isinstance(lease.generation, int):
            raise ValueError("lease generation must be an integer")
        if lease.generation < 1:
            raise ValueError("lease generation must be positive")
        with self.lock:
            self.leases[lease_id] = lease

    def revoke(self, lease_id: str) -> None:
        with self.lock:
            lease = self.leases[lease_id]
            self.leases[lease_id] = replace(lease, revoked=True)

    def is_current(self, capability: Capability, now: int) -> bool:
        """Provider-facing check; call it in the provider's write transaction."""
        with self.lock:
            lease = self.leases.get(capability.lease_id)
            return bool(
                lease is not None
                and lease.generation == capability.generation
                and not lease.revoked
                and now < lease.expires_at
            )

    def authorize(self, lease_id: str, action: Action, now: int) -> Capability:
        lease = self.leases.get(lease_id)
        if lease is None:
            raise PermissionError("unknown lease")
        expected = (
            lease.tenant_id,
            lease.actor,
            lease.environment_id,
            lease.package_revision,
            lease.authorization_id,
        )
        actual = (
            action.tenant_id,
            action.actor,
            action.environment_id,
            action.package_revision,
            action.authorization_id,
        )
        if lease.revoked:
            raise PermissionError("revoked lease")
        if now >= lease.expires_at:
            raise PermissionError("expired lease")
        if actual != expected:
            raise PermissionError("action does not match the authorized actor and scope")
        if action.operation not in lease.operations:
            raise PermissionError("operation denied")
        if action.resource not in lease.resources:
            raise PermissionError("resource denied")
        if action.operation == "promote_gold" and self.halted(action.environment_id):
            raise PermissionError("promotion denied while a halt is in force")
        return Capability(lease_id=lease_id, generation=lease.generation, action=action)


@dataclass(frozen=True)
class Reservation:
    target: tuple[str, str, str, str]
    action: Action
    capability: Capability
    outcome: str = "in_flight"


class ReservationStore(Protocol):
    """Durable deployments implement these operations with atomic compare-and-set."""

    def reserve(self, action: Action, capability: Capability) -> tuple[str, Reservation]:
        """Atomically bind one action payload and one logical target."""

    def complete(self, reservation: Reservation, outcome: str) -> None:
        """Record the provider outcome without changing the action payload."""


class MemoryReservationStore:
    """A shared, atomic test store; one instance is required across workers."""

    def __init__(self) -> None:
        self.targets: dict[tuple[str, str, str, str], Reservation] = {}
        self.actions: dict[tuple[str, str], Reservation] = {}
        self.lock = Lock()

    def reserve(self, action: Action, capability: Capability) -> tuple[str, Reservation]:
        # A decision explains authority; it does not change the logical target.
        target = (action.tenant_id, action.environment_id, action.operation, action.resource)
        action_key = (action.tenant_id, action.action_id)
        with self.lock:
            previous_action = self.actions.get(action_key)
            if previous_action is not None:
                if previous_action.action != action:
                    return "action conflict", previous_action
                return "replay", previous_action
            previous_target = self.targets.get(target)
            if previous_target is not None:
                return "void the apply", previous_target
            reservation = Reservation(target=target, action=action, capability=capability)
            self.targets[target] = reservation
            self.actions[action_key] = reservation
            return "reserved", reservation

    def complete(self, reservation: Reservation, outcome: str) -> None:
        with self.lock:
            action_key = (reservation.action.tenant_id, reservation.action.action_id)
            if self.actions.get(action_key) is not reservation:
                raise ValueError("reservation is no longer current")
            completed = replace(reservation, outcome=outcome)
            self.targets[reservation.target] = completed
            self.actions[action_key] = completed


class FencedIdentityProvider:
    """Validate the capability and current lease atomically with the mutation."""

    def __init__(
        self,
        mutation: Callable[[Action], None],
        lease_current: Callable[[Capability], bool],
    ) -> None:
        self.mutation = mutation
        self.lease_current = lease_current
        self.lock = Lock()

    def __call__(self, action: Action, capability: Capability) -> None:
        with self.lock:
            if capability.action != action:
                raise PermissionError("capability action mismatch")
            if not self.lease_current(capability):
                raise PermissionError("revoked or superseded lease generation")
            self.mutation(action)


class TicketApplies:
    """Reserve before apply; never hold the store lock during provider I/O."""

    def __init__(
        self,
        mutation: Callable[[Action, Capability], None],
        store: ReservationStore | None = None,
    ) -> None:
        self.mutation = mutation
        self.store = store if store is not None else MemoryReservationStore()

    def apply(self, action: Action, capability: Capability) -> str:
        if capability.action != action:
            return "capability action mismatch"
        status, reservation = self.store.reserve(action, capability)
        if status == "replay":
            return reservation.outcome
        if status != "reserved":
            return status
        try:
            self.mutation(action, capability)
        except PermissionError as error:
            outcome = str(error)
        except Exception:
            # The provider can have committed before a timeout. Preserve the
            # reservation until reconciliation reads the provider state.
            outcome = "unknown; reconcile before retry"
        else:
            outcome = "applied"
        self.store.complete(reservation, outcome)
        return outcome


def example() -> None:
    broker = AuthorizationBroker()
    action = Action(
        tenant_id="finance",
        ticket_id="ticket-42",
        runbook_id="membership@3",
        actor="ticket-worker-42",
        environment_id="finance-prod",
        package_revision="package@9",
        operation="add_group_member",
        resource="analyst:finance-readers",
        authorization_id="decision://42",
        action_id="ticket-42-membership",
    )
    broker.issue(
        "ticket-42-worker",
        Lease(
            tenant_id="finance",
            actor=action.actor,
            environment_id=action.environment_id,
            package_revision=action.package_revision,
            authorization_id=action.authorization_id,
            operations=frozenset({action.operation}),
            resources=frozenset({action.resource}),
            expires_at=100,
        ),
    )
    capability = broker.authorize("ticket-42-worker", action, now=99)
    calls: list[Action] = []
    provider = FencedIdentityProvider(
        calls.append, lambda candidate: broker.is_current(candidate, now=99)
    )
    store = MemoryReservationStore()
    applies = TicketApplies(provider, store)
    second_runtime = TicketApplies(provider, store)
    assert applies.apply(action, capability) == "applied"
    assert second_runtime.apply(action, capability) == "applied"
    duplicate = replace(
        action,
        actor="ticket-worker-99",
        authorization_id="decision://99",
        action_id="ticket-99-membership",
    )
    assert second_runtime.apply(
        duplicate,
        Capability(lease_id="ticket-42-worker", generation=1, action=duplicate),
    ) == "void the apply"
    changed = replace(action, resource="mallory:finance-readers")
    changed_capability = replace(capability, action=changed)
    assert applies.apply(changed, changed_capability) == "action conflict"
    assert calls == [action]
    revoked_action = replace(action, action_id="ticket-42-second-apply")
    revoked_capability = broker.authorize("ticket-42-worker", revoked_action, now=99)
    broker.revoke("ticket-42-worker")
    revoked_applies = TicketApplies(provider)
    assert revoked_applies.apply(
        revoked_action, revoked_capability
    ) == "revoked or superseded lease generation"
    assert calls == [action]


if __name__ == "__main__":
    example()
    print("security policy prototype passed")

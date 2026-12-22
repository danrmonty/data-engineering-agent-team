---
id: fulfillment
label: fulfillment
status: in-force
aliases:
  - two records
  - void the apply
retired_aliases: []
source_terms: []
distinguishes:
  - provision-request
  - administration-decision
  - gold-promotion
  - non-prod-authorization
---

# fulfillment

## Definition

Fulfillment executes one approved change to access or creates one empty data space. The worker that applies the change does not approve it.

## Scope in this org

Only the ticket worker performs the apply, and only during the published runbook step. The administration supervisor records the result with the runbook ID, target ID, and time. The permitted cases are:

- A principal matches the written rule of an access group, and that group names a consumer commitment or is marked workspace-only. The group may be a different published group than the one the asker named. When the principal matches and the group record disagrees, the same membership runbook applies again.
- The administration owner approves a workspace-only mismatch under the [administration decision](../support/in-force/administration-decision.md) rule. The runbook requires the decision ID. The group cannot read a published surface.
- The published hygiene runbook verifies that the group has neither a commitment ID nor a workspace-only mark. The ticket worker disables only that group. The target ID is the group ID. This action cannot add a member or disable a principal. An incomplete lookup is not proof that both marks are absent.
- The act is one empty data space inside the recorded quota.
- A leaver disables a principal.
- A mover no longer matches a product group, and the apply removes that membership.
- A provision request names a playbook revoke, a recorded consumer commitment, or a recorded gold-promotion reader list, and the apply is one of the acts above.

Before any fulfillment, T1 splits a mixed ticket into one record per ask. The act name is **two records**. It does not limit a ticket to two asks. One fulfillment record contains one apply.

Two ticket workers never receive the same principal on the same group, or the same data space name. The act is void the apply. The tier that owns the ticket voids the second assignment. The runtime must reserve the target atomically before the identity mutation, independently of the decision ID. A second worker is denied before a second apply. A stable action ID with a changed payload receives action conflict and no new mutation. On an uncertain provider result, reconcile provider state before retrying. A log entry after duplicate mutations does not satisfy this rule.

Fulfillment grants no consumer commitment, raises no quota, applies no schema registry, and registers no catalog entry. It does not halt gold promotion. A missing rule, a missing field, or a failed check withholds the apply.

## Not this term

A provision request asks for the apply. It is not the apply. An administration decision is an exception the administration owner still has to make. Gold promotion and non-prod authorization are data-product acts.

## Source

ITIL service-request fulfillment: a standard request is applied, and a change that widens access is approved first. Saltzer and Schroeder, fail-safe defaults: a missing check does not grant access.

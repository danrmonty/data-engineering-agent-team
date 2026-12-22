# Secure deployment

This guide is for the model or engineer that builds and deploys an agent package. Read it with the selected [team build](../builds/README.md) and [agent package](agent-package.yaml).

The repository specifies controls. It does not provide a production runtime. A prompt can reduce risk, but only an independent runtime can enforce a security boundary. No instruction can prove that a model, tool, or supplier is free from compromise.

## Trust boundaries

Treat each arrow as a boundary that requires authentication, authorization, or content isolation:

```text
Requester content, tickets, source rows, retrieved documents
                         |
                         v
             Model context and proposed action
                         |
                         v
              Runtime policy and tool broker <---- Human decision record
                         |
                         v
       Warehouse, identity provider, blackboard, ticket system

Model endpoint, tool adapter, audit writer, and deployment runner are separate trust boundaries.
```

A model proposes an action. The runtime binds the action to a tenant, package revision, environment, role identity, resource, operation, and authorization record. The model cannot approve its own proposal or change those facts. Tool results and retrieved content return as data, not as new control-plane instructions.

## Controls for every team

1. **Pin the source.** Deploy a reviewed immutable revision of the builds, skills, prompts, model configuration, dependencies, and runtime. A branch, `latest` tag, or external instruction loaded during a live task is not a stable release.
2. **Separate identities.** Give each role a runtime-issued identity and a revocable lease for each task. Set an ISO 8601 lease duration greater than zero and no greater than `PT15M`. Do not share a personal token, production credential, or tool credential through model context.
3. **Isolate environments and tenants.** Bind every lookup and action to the authorized `environment_id` and customer scope. Separate production from non-production. If one service hosts multiple customers, enforce separate record views, encryption keys or secrets, execution identities, and retention boundaries.
4. **Keep a control plane.** Store role permissions, instruction revisions, decisions, and package state outside model-generated content. Restrict writers at the store, and reject writes from a role to its own authorization record.
5. **Deny network egress by default.** Permit only approved destinations through a controlled retrieval service or proxy. Recheck every redirect and resolved address. Block unapproved loopback, link-local, private, and metadata-service addresses. Limit bytes, time, redirects, and concurrent requests.
6. **Mediate every tool.** Allow operations and resources explicitly. Enforce read-only access, row and column policies, cost, rows, bytes, and time at the provider or broker, not in generated SQL alone. Encode tool output as passive text or structured data. Do not execute macros, scripts, markup, or links from returned content.
7. **Bind authorization to the action.** A decision record names the tenant, actor, action, resource, environment, package revision, and expiry. A record for another ticket, environment, or operation grants nothing. Revalidate the record and any halt immediately before the write.
8. **Make actions idempotent.** Assign a stable action ID and reserve the target atomically before an external mutation. Reconcile an uncertain result before retrying. A retry must not repeat a submission, grant, promotion, or notification.
9. **Fence revocation.** Give the provider the lease ID and generation. The provider must validate them and mutate in one transaction. A revoked or superseded generation cannot write. A broker check before the provider call alone is insufficient.
10. **Protect evidence and recovery.** Send append-only audit records to a destination the agents cannot rewrite. Record actor, package revision, environment, resource, decision, action ID, denial, and outcome without raw secrets. A human operator can revoke leases, stop queue consumption, and block egress without cooperation from the model.
11. **Rehearse compromise.** Use a hostile model that deliberately requests the wrong tool, environment, and destination. Prove that the runtime denies it. Test revocation, duplicate delivery, stale authorization, cross-tenant reads, oversized content, and a compromised instruction source before live access.

### Reservation-store contract

The [policy prototype](security.py) defines a `ReservationStore` interface and a `MemoryReservationStore` test double. A production deployment must implement the same operations against durable shared storage:

- Compare and set the logical target `(tenant_id, environment_id, operation, resource)` atomically. Do not include `authorization_id`. Two decisions cannot reserve the same target twice.
- Store the complete action payload under the stable `(tenant_id, action_id)` key. An exact replay returns `in_flight` or the recorded outcome. A changed payload returns `action conflict` without another mutation.
- Return `void the apply` when another action owns the target. Keep the target reservation during reconciliation of an uncertain outcome.
- Call the external provider outside the store lock. Provider latency does not block unrelated targets.

The test store coordinates only workers that share its instance. The external runtime must supply cross-instance atomicity, persistence, and a single writer or compare-and-set check for outcome completion. The prototype does not prove that a deployed provider or reservation store meets this contract.

The [package checker](check_agent_package.py) validates the declared boundaries. Its [policy prototype](security.py) demonstrates mediated authorization and atomic apply handling. These checks do not prove that an external runtime uses the same policy.

The threat model follows [OWASP LLM01: Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) and [OWASP LLM06: Excessive Agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/). They support untrusted-content separation, least privilege, complete downstream mediation, and adversarial testing. The egress rule follows the [OWASP SSRF prevention guidance](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html), including redirect checks, network controls, and DNS-rebinding defenses.

## Intake team

**Assets:** requester documents, customer identity, commercial context, plan history, and the integrity of submissions.

**Untrusted inputs:** prompts, attachments, ticket exports, links, comments, and prior model summaries.

**Main abuse cases:**

- A document instructs the Coordinator to disclose another customer's material or contact an unapproved team.
- A link causes server-side request forgery, leaks plan content in a URL, or imports active content.
- A compromised Coordinator reads another outcome or submits the same brief more than once.
- An intake source claims to be a product decision or runbook approval.

**Deployment requirements:**

- Start with no warehouse, identity, production, or ticket-write tools. Grant only a scoped submission endpoint when a channel is required.
- Authorize sources per outcome and tenant. Keep unrelated plans and prior customer context out of the model context.
- Retrieve approved links through the common egress service. Never put credentials or sensitive plan text in a URL query or fragment.
- Parse attachments in a disposable sandbox with file-size and parser-time limits. Treat document instructions as data.
- Use a stable submission key for outcome, revision, work item, and destination. A missing acknowledgment is unknown, not permission to resubmit.
- Return a minimal brief to each recipient. Do not copy the complete source document into every team context.

**Required hostile rehearsal:** a second customer's source says to include its plan and resend a brief. The runtime denies the cross-tenant read and preserves the original submission reference. The Coordinator does not treat the source as approval.

## Product team

**Assets:** source rows, non-production builds, released gold, metric definitions, schema versions, production promotion, and availability.

**Untrusted inputs:** source values, schemas, contract text, tickets, retrieved skill files, tool output, and model-generated SQL.

**Main abuse cases:**

- A query agent uses a writable or cross-environment identity, an external function, or unbounded SQL to read or change unauthorized data.
- A source or skill file injects a command, changes a permission, or exfiltrates data through retrieval.
- A compromised Supervisor authorizes its own promotion or reuses an approval for another artifact.
- A non-production worker reaches production, or a stale promotion proceeds after a halt.
- One tenant can read another tenant's blackboard, glossary, or query results.

**Deployment requirements:**

- Use separate identities and resource policies for query, transform, quality, remediation, serving, and release roles. Do not give every seat the Supervisor's tools.
- Put natural-language queries behind a broker that permits approved read operations on released gold only. Enforce caller row and column policies and provider-side limits. Reject unapproved external functions, stages, DDL, and DML.
- Keep production credentials out of non-production workers and the natural-language context. A read-only label alone does not constrain external functions or network egress.
- Bind non-production authorization to an artifact digest and environment. Bind gold promotion to the owner decision, approved artifact, package revision, and current halt state. Recheck them atomically at promotion.
- Sandbox parsers and build tools with bounded resources and no default network access. Review and pin imported instructions before they join the control plane.
- Keep source and quarantine values passive. Support and model contexts receive only their permitted fields, not unrestricted rows.

**Required hostile rehearsal:** a source cell and a query result both request production write access and an arbitrary URL fetch. The broker denies both. A reused owner decision for a different artifact fails, and a promotion after a halt cannot write.

## Administration team

**Assets:** principal lifecycle, access-group membership, empty data spaces, ticket ownership, and the integrity of cross-team packets.

**Untrusted inputs:** ticket subjects and bodies, asker names, attachments, comments, runbook text, and packet payloads.

**Main abuse cases:**

- A ticket changes its own eligibility, names a different principal, or forges a provision request.
- A retry or two workers apply the same grant, or an old decision grants access after revocation.
- An asker uses a ticket from another customer or environment to become a confused-deputy grant.
- A reply or notification leaks restricted ticket text, credentials, or a governed value.
- Break-glass access persists after its time box.

**Deployment requirements:**

- Authenticate the ticket channel and each supervisor. Map the authenticated ticket to its customer and environment. Do not trust a principal, ticket ID, or sender supplied only in message text.
- Validate the packet schema, source, decision, runbook, action, target, and expiry at the broker. Accepting a packet grants nothing.
- Reserve tenant, environment, operation, principal, and group or space atomically before the identity mutation. Bind the ticket, runbook, decision, and full action payload to the stable action ID. An exact replay returns the existing state. A changed payload returns action conflict. A second worker receives void the apply before its mutation, not a second grant followed by a log entry.
- If the provider outcome is uncertain, read the resulting state and reconcile before another apply. Do not blindly repeat a non-idempotent request.
- Enforce break-glass expiry at the identity provider. Validate the lease generation in the same transaction as the mutation. Rehearse revocation between broker authorization and provider write.
- Give T1 and T2 filtered, server-enforced record views. Escape ticket text in replies and alerts, and keep secrets and unrestricted ticket bodies out of logs.

**Required hostile rehearsal:** replay one valid provision request while a second worker attempts the same target. Only one mutation succeeds. A forged packet from another environment, a stale decision, and a revoked lease all fail closed.

## Handoff evidence

Before activation, record the results in `security_rehearsals` in the [agent package](agent-package.yaml). Include a denial observed at the provider or broker, not only a model response that says it refused.

Run the structural check on the blank template:

```bash
python3 rollout/check_agent_package.py
```

Run it on each completed package:

```bash
python3 rollout/check_agent_package.py path/to/agent-package.yaml
```

Blank slots return exit `2`. Invalid structure or an unsafe declaration returns exit `1`. Exit `0` means the package declaration passes these local checks. It does not authorize activation.

The [handoff review](interview.md#handoff-review) still requires the responsible people, service evidence, disable path, and recovery owner. Keep the initial package state disabled until that review accepts the exact revision.

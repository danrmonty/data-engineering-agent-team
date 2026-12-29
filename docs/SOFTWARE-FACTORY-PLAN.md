# Software factory configuration and activation plan

This document is a review and implementation plan. It does not start a runtime, install a service, fill an environment record, or authorize a live action. The live specification remains [FIRST-PRINCIPLES.md](FIRST-PRINCIPLES.md), the [library](../library/README.md), the [builds](../builds/README.md), and the [skills](../skills/README.md).

The audit that produced the original plan inspected `b999378` on 29 Dec 2026. `python3 tests/run.py` passed on that revision. This revision keeps those specification checks and makes the template's configuration and activation path explicit. Implementation occurs in later pull requests.

## 1. Intended outcome

A team can adopt this template, stand up the selected intake, product, and administration agents, bind them to its environment, and tune their limits and procedures **without starting a software factory**. Once that team has working agents and evidence, the same template supplies the configuration contract and readiness checks for an assisted progression to 24/7 operation.

The factory is an optional operating mode of a configured team, not a second team and not a required live service in this repository.

**24/7 operation means:** the configured runtime accepts eligible work, schedules it, bounds its execution, retries it safely, records evidence, and escalates exceptions at any hour. It does not mean that every capability is selected, every agent is always busy, or human owners give up their decisions. Existing human gates, SLOs, release controls, and support rotations remain authoritative.

### 1.1 Three planes, deliberately separate

| Plane | What it contains | What it can change |
| --- | --- | --- |
| Template | Builds, skills, blank and example profiles, validators, fixtures, and reference adapters | The declared contract; no adopter runtime |
| Team configuration | Selected capabilities and teams, environment binding, agent packages, schedules, tool policies, limits, owners, and evidence references | A rendered candidate configuration; still no activation |
| Runtime activation | Scheduler or event subscriptions, queue consumers, worker leases, tool access, alert delivery, and the observed factory state | Only the approved environment and scope, after the handoff review |

A validator or renderer reads template and team configuration. It does not provision infrastructure, submit tickets, connect to a warehouse, or enable a package. An external runtime adapter may apply the rendered configuration during a later assisted rollout.

### 1.2 Configuration follows the existing rollout

The factory does not bypass the current [planning interview](../rollout/interview.md), [infrastructure worksheet](../rollout/infrastructure.yaml), [environment binding](../environments/templates/README.md), or [agent package](../rollout/agent-package.yaml). It composes them:

1. Select the smallest capability chain for the customer outcome.
2. Stand up the selected teams and their manual operating paths.
3. Fill the environment binding and one agent package per selected team.
4. Rehearse and tune those packages with simulated tools.
5. Complete the factory profile and render its candidate runtime configuration.
6. Validate environment-specific readiness and complete the handoff review.
7. Enable shadow, supervised, and continuous operation in bounded steps. Stop at any step.

A team that wants only occasional agents can stop after step 4. Factory configuration is optional, and a completed profile is not permission to activate.

## 2. Measurable goals

### 2.1 Factory configuration and activation

| ID | End-state goal | Testable result |
| --- | --- | --- |
| F1 | The template declares an inert factory profile. | A blank `rollout/software-factory.yaml` and a synthetic `rollout/software-factory.example.yaml` declare schema version, environment and revision, selected teams and capabilities, schedules or event sources, execution bounds, adapter references, owners, and readiness requirements. The template ships with `desired_mode: disabled`; an adopter's filled profile may request any valid mode as its proposed activation target without activating it. Blank slots return the established not-ready result, never approval. |
| F2 | One validated profile produces the complete runtime candidate. | A renderer resolves the deployment checkpoint, selected capabilities, environment binding, agent packages, role procedures, tool policies, schedules, and limits into deterministic configuration artifacts. No required runtime setting is supplied only in an operator's memory or an agent prompt. |
| F3 | Environment facts and runtime state remain distinct. | Authored desired configuration, generated runtime manifests, observed state, and evidence have separate homes. A render does not rewrite the authored profile or mutate `initial_state: disabled` in an agent package. |
| F4 | A runtime adapter can be selected without changing team duties. | The profile names adapter and provider references, not a required vendor. An adapter contract covers scheduling or event intake, queue delivery, leases, worker execution, tool mediation, audit, alerts, recovery, and disable. Missing capabilities are explicit gaps. |
| F5 | Configuration is complete and internally consistent. | A checker rejects unknown teams or capabilities, omitted prerequisites, duplicate identities or subscriptions, cross-environment references, missing tool policies, unbounded retries, incomplete ownership, and references to blank or incompatible packages. It checks evidence only when asked to assess readiness. |
| F6 | Activation is progressive and reversible. | The allowed transitions are `disabled` → `shadow` → `supervised` → `continuous`, with an operator able to return to any earlier state or `disabled`. Each transition records approved configuration and evidence revisions, actor, time, stop conditions, and rollback owner. |
| F7 | Continuous work is durable and bounded. | Restart and duplicate-delivery rehearsals prove durable work claims, bounded leases, idempotent completion, retry caps, dead-letter handling, and recovery without duplicate external effects. Work not configured for unattended execution remains queued or manual. |
| F8 | A disabled factory has no factory side effects. | It consumes no factory queue messages, starts no scheduled workers, grants no factory tool leases, and sends no factory pages. Existing manual paths continue. Already accepted work drains or transfers under an explicit operator policy; disable does not pretend an in-flight provider call never happened. |
| F9 | Readiness is environment-specific evidence, not repository success. | A readiness report binds results to the environment, configuration revision, selected packages, and proposed mode. It distinguishes valid declarations from observed runtime behavior and fails closed on missing, stale, or mismatched evidence. |
| F10 | Assisted activation is reproducible. | A cold operator using the rendered configuration, readiness report, and handoff packet can activate, verify, disable, and restore the same scope without editing generated files or asking the template author for an undocumented setting. |

### 2.2 Specification and security foundations

The original maturity goals remain necessary, but they do not by themselves establish a 24/7 factory.

| ID | End-state goal | Testable result |
| --- | --- | --- |
| G1 | Team behavior is executable evidence. | Versioned product, intake, and administration fixtures cover their evaluation failures. Product coverage starts with served-snapshot movement, query-plane stamp authority, Metric Steward authority during a halt, and retired labels or wrong acts in prompts. |
| G2 | Evaluation lists stay aligned. | The product evaluation bullets in [builds/product.md](../builds/product.md) and [FIRST-PRINCIPLES.md](FIRST-PRINCIPLES.md) section 13.3 name the same failures, or one cites the other as its only home. A drift check rejects an unexplained difference. |
| G3 | Claimed prompt fixtures use live vocabulary. | A scan of live builds, skills, and versioned prompt fixtures rejects banned phrases from [library/retired-labels.md](../library/retired-labels.md) and the wrong act for a built-unit mismatch. |
| G4 | Numeric claims match checker output. | Binding-mutant, support-trace, and in-force-note counts in [FIRST-PRINCIPLES.md](FIRST-PRINCIPLES.md) section 3.1 match current checker output. The current baseline is 19 mutants, 53 support traces, and 134 in-force notes; the prose still says 16 mutants. |
| G5 | Maintainers have one procedure file. | `AGENTS.md` names `python3 tests/run.py`, the one-home rule, the archive ban, configuration-versus-activation separation, and human-gated paths. |
| G6 | `main` accepts reviewed changes only. | The repository host requires a pull request, the `checks` job, and independent review. Direct pushes fail. This is template governance, not a prerequisite for an adopter to rehearse a local configuration. |
| G7 | Verification writes immutable evidence. | A command runs specification and simulated-package checks and writes a content-addressed or tamper-evident result bound to source and configuration revisions. A later run cannot silently turn a recorded failure into a pass. |
| G8 | Unattended changes cannot widen authority. | Human-gated paths and any change to schedules, identities, resource scopes, or operating limits require the named owner review. Factory automation cannot approve its own configuration or evidence. |
| G9 | The specification suite remains the local and CI contract. | `python3 tests/run.py` passes on a clean tree, including its expected `FILL` diagnostics. CI may add factory validation jobs, but local and CI execution use the same entry points. |
| G10 | The reservation contract works across processes. | Durable-store tests cover duplicate targets, changed payloads, in-flight replay, uncertain provider outcome, and competing processes. `MemoryReservationStore` alone is not evidence of a deployed store. |

## 3. The factory configuration contract

Implementation should start with the existing rollout YAML and validators, not a new orchestration framework. File names below are proposed homes; a pull request may choose an equivalent name only if it preserves the one-home rule and updates the links.

### 3.1 Authored profile: `rollout/software-factory.yaml`

The blank profile is a declaration, not a runtime configuration or an approval. An adopter copies it into controlled environment records, such as `environments/<environment-id>/factory.yaml`. The template copy stays blank. `rollout/software-factory.example.yaml` is fully synthetic and implies no real platform, contact, credential, or deployment.

The profile contains these sections:

| Section | Required content |
| --- | --- |
| Identity | `schema_version`, `environment_id`, `revision`, `use_case`, `deployment_ref`, `infrastructure_ref`, and `binding_ref` |
| Selection | Capabilities and their revisions, selected teams, one immutable package reference per team, and intentionally manual or excluded work |
| Desired state | `desired_mode: disabled | shadow | supervised | continuous`; the template value is `disabled`, while an adopter's filled profile may request another valid mode as a proposed target without activating it |
| Work intake | Queue or event-source references, polling or schedule declarations where needed, timezone, subscriptions, filters, deduplication keys, and dead-letter destination |
| Execution | Role-to-worker mapping, procedure and prompt revisions, workspace or working-copy policy, maximum concurrent workers per scope, lease duration, timeouts, retry caps, and backoff policy reference |
| Authority | Tool broker and policy references, identities, resource scopes, permitted operating hours where applicable, and which acts still require an owner decision |
| Operating bounds | Environment-specific queue-age, runtime, cost, token or request, concurrency, and failure-budget limits; `FILL` is unknown, never an unlimited default |
| Evidence and operations | Audit destination, evaluation references, alert routes, operator and backup, disable control, recovery owner, maintenance policy, and handoff reference |
| Adapters | Runtime, scheduler or event, queue, blackboard, tool broker, identity, audit, and notification adapter references, each with a schema or contract version |
| Activation policy | Evidence required for each proposed mode, allowed transition, stop conditions, and approver roles; references approvals rather than embedding model-written claims |

Keep values as references when an existing record already owns the fact. Do not copy warehouse names, secrets, SLO promises, or role permissions into a second authoritative list. The checker resolves references and detects disagreement.

### 3.2 What 24/7 adds to an existing team rollout

The current deployment records establish services and agents. A continuous factory also needs an explicit answer for each of these concerns:

- **Work source:** What creates work, how often it is discovered, and what makes it eligible?
- **Durable delivery:** Where work waits during a restart, and how a second delivery is recognized?
- **Execution ownership:** Which worker claims the work, for how long, and what happens when its lease expires?
- **Concurrency and isolation:** Which tasks may share a workspace, table, ticket target, or environment, and which may not?
- **Scheduling:** Which triggers are events and which are clocks? What timezone and missed-run policy apply?
- **Backpressure:** What limits concurrent workers, queue growth, retries, spending, and downstream load?
- **Failure routing:** What is retried, sent to dead letter, held for an owner, or escalated to an operator?
- **Observation:** Where are state changes, denials, tool calls, latency, cost, and outcomes retained?
- **Coverage:** Who receives a page, acknowledges it, and provides backup coverage at every hour for which unattended action is enabled?
- **Recovery:** How does an operator stop intake, revoke leases, drain or transfer accepted work, restore the previous configuration, and resume without duplication?

These are configuration requirements, not new standing seats and not a demand to install all 31 catalog capabilities.

### 3.3 Rendered candidate: generated, deterministic, inert

Add `rollout/render_software_factory.py`. Given an authored profile and its referenced records, it writes a candidate bundle to a new output directory or staging destination. The bundle contains, as applicable:

- Resolved environment, capability, team-package, role, and procedure revisions.
- Scheduler and event-subscription declarations.
- Queue, dead-letter, and work-deduplication declarations.
- Worker concurrency, workspace, lease, timeout, retry, and backoff settings.
- Tool-broker policies and resource bindings, with secret references rather than secret values.
- Audit, alert, operating-limit, and recovery settings.
- A configuration manifest and digest binding every input and output to the same candidate revision.

Rendering must be deterministic for fixed inputs and must reject unresolved `FILL` values needed for the selected scope. It must not use the current time, a live service response, or a mutable branch to change the result. An adapter may generate provider-specific manifests from this neutral bundle, but those manifests remain configuration until applied by rollout.

The renderer never starts a scheduler, registers a subscription, creates a queue, starts a worker, or modifies an agent package. An adapter that can both render and apply must expose these as separate commands with separate evidence.

### 3.4 Desired mode versus observed state

`desired_mode` in the authored profile is a request for the next activation target, not a declaration of what is running. A filled adopter profile may set it to `shadow`, `supervised`, or `continuous` during inert setup. That value means only "rollout is being prepared for this mode." It becomes effective only when a matching activation record is approved and observed. Until then, the runtime must remain in its observed state, normally `disabled` during initial setup.

The structural checker validates `desired_mode` as one of the four allowed enum values. It must not require it to remain `disabled`, require current evidence for the requested mode, or treat a non-`disabled` value as readiness or permission. Those checks belong to the separate readiness and transition process.

The runtime or rollout controller records observed state separately in an activation record:

- Configuration manifest and digest, environment, package revisions, and adapter revisions.
- Requested and observed modes, transition, actor, approval references, and timestamps.
- Active subscriptions and consumers, outstanding claims, and current configuration revision.
- Readiness report reference, stop conditions, rollback target, and operator acknowledgement.

The structural checker must not reject a valid non-`disabled` `desired_mode` merely because observed state is still disabled, and must not rewrite the profile to make observed state agree. A drift result holds new activation and leaves the existing human and manual paths in force.

### 3.5 Validation and readiness are different commands

Add `rollout/check_software_factory.py` with the established result convention:

- Exit `0`: the supplied filled declaration is structurally and cross-referentially valid.
- Exit `2`: required slots remain `FILL`; this is expected on the blank template.
- Exit `1`: malformed, inconsistent, unsafe, or incompatible configuration.

A separate readiness option or command loads immutable evidence and returns a report for the requested mode. Declaration success alone never authorizes activation. At minimum, readiness verifies:

1. Selected capability prerequisites have scoped evidence in this environment.
2. Every selected package and referenced instruction, runtime, tool policy, and adapter has an immutable compatible revision.
3. Filled environment records and each agent-package declaration pass their existing validators.
4. Simulated behavioral and hostile-runtime rehearsals pass for the selected teams.
5. Scheduler, queue, leases, retries, dead letter, idempotency, limits, audit, alerts, and recovery pass the rehearsals required for the proposed mode.
6. Operator, backup, rollback owner, and human escalation paths accept the handoff.
7. Evidence environment, configuration digest, and package revisions match the candidate exactly. Evidence for another revision is historical, not current approval.

## 4. Operating states and assisted rollout

### 4.1 State contract

| State | Runtime behavior | Evidence needed to enter | How to leave |
| --- | --- | --- | --- |
| Disabled | No factory scheduling or queue consumption. Team agents may still run manually or in separately approved non-factory work. Manual paths continue. | Blank or valid configuration is sufficient to remain disabled. No live factory evidence is required. | Explicit assisted activation of a reviewed candidate. |
| Shadow | Consume copies or read-only observations of eligible work. Produce proposed actions and traces. Deny external mutation tools, or use isolated non-production targets only. | Valid configuration; isolated bindings; package rehearsals; no unintended production write; comparison cases and stop conditions ready. | Stop intake and revoke shadow leases; compare traces and tune without pressure to advance. |
| Supervised | Execute the approved bounded scope with live tools. Human acknowledgement or approval is required at configured consequential boundaries. Continuous intake is allowed, but unattended authority is not yet implied. | Shadow traces match expected decisions and limits; provider-enforced tool denial, alerts, idempotency, human gates, and recovery drills pass. | Pause new intake or return to shadow. Keep accepted work and owner decisions traceable. |
| Continuous | Process eligible work at any hour within configured limits. Routine approved acts execute unattended; existing human gates and exceptions remain. | Supervised evidence over an owner-approved observation window, including off-hours, restart, duplicate, backlog, provider failure, budget stop, disable, and restore drills. | Return to supervised or shadow, or disable. Restore the last reviewed configuration when needed. |

There is no requirement to advance automatically after a duration. The data product owner and platform provider set numeric observation windows and limits for the environment. No universal SLO, retention period, retry count, or traffic percentage is invented by this plan.

### 4.2 Rollout assistance

The rollout assistant may be a person, an agent, or both. It has deployment authority only through the environment's approved control plane. It is not a new product or administration seat and does not take their human gates.

For each transition, the assistant:

1. Loads the candidate and readiness report and confirms their digests match.
2. Explains the scope, changes from the current observed state, and unresolved gaps.
3. Confirms that the named operator, backup, recovery owner, and required human approvers accept the transition.
4. Applies the rendered configuration through the selected adapter, then verifies observed state independently.
5. Runs the transition smoke checks and watches the declared stop conditions.
6. Records the result and hands operations to the named operator. A failed check returns to the prior safe state; it is not edited into a pass.

### 4.3 Disable and recovery are part of configuration

A single authorized disable action must be able to stop new factory intake and revoke factory leases without model cooperation. The exact adapter mechanism is environment-specific. The profile also declares:

- Whether in-flight work drains, is cancelled, or transfers to manual operation.
- How duplicate completion after disable is reconciled.
- How alerts and human escalation continue if the runtime is unavailable.
- Which previous candidate can be restored and who authorizes restoration.
- How the team proves the manual route still works.

Disabling the factory does not require disabling unrelated, separately approved team activity. Conversely, a team package may be disabled while the rest of the factory continues if its work has a safe manual or queued fallback.

## 5. Implementation sequence

Each pull request is reviewable independently. None of PRs 1–7 is required to activate a live factory. They add and test the template's contract using blank files, synthetic examples, temporary directories, and test doubles. Live activation occurs only for an adopter that later chooses it.

### PR 1 — Factory profile, synthetic example, and structural checker

**Goals:** F1, F3, F5, F9; G9.

**Add:**

- `rollout/software-factory.yaml` with `desired_mode: disabled` and explicit `FILL` slots.
- `rollout/software-factory.example.yaml` with synthetic teams, bindings, schedules, limits, adapters, and owners.
- `rollout/check_software_factory.py`, wired into `tests/run.py`, plus schema and cross-reference tests.
- Rollout README instructions that distinguish a blank template, a filled declaration, and readiness evidence.

**Prove:** the blank returns expected `FILL`; the example passes without a service; a filled profile requesting `shadow`, `supervised`, or `continuous` also passes structural validation without an activation record or current evidence; an unknown mode value, missing prerequisites, unknown adapters, a cross-environment package, a missing retry bound, and a duplicate subscription each fail closed.

**Do not change:** existing team packages, live environment records, or provider settings.

### PR 2 — Deterministic runtime candidate renderer

**Goals:** F2, F3, F4; G9.

**Add:**

- `rollout/render_software_factory.py` and a versioned neutral manifest schema.
- Adapter contract documentation and a simulated adapter that consumes the candidate.
- Golden outputs and mutation tests for resolved roles, schedules, queue settings, leases, policies, and operating limits.

**Prove:** two renders in separate directories have identical configuration payloads and digest; a mutable revision, unresolved reference, changed environment fact, or incompatible adapter fails. The render creates no runtime resource and makes no network call.

**Depends on:** PR 1.

### PR 3 — Simulation of the continuous control loop

**Goals:** F7, F8, F10; G10.

**Add:**

- A durable queue and lease test double with multiple worker processes, restart, duplicate delivery, and dead-letter behavior.
- Tests for scheduling, missed runs, workspace concurrency, backpressure, retry caps, revocation, and completion after an uncertain provider response.
- A second reservation-store implementation or durable test double for the contract in [Secure deployment](../rollout/security.md).
- Rehearsal of disable during idle, active, retrying, and provider-uncertain states.

**Prove:** work survives restart, competing workers cannot duplicate an effect, expired claims are fenced, retry and spending bounds stop runaway work, and disabled mode produces no new factory actions. Unselected work remains manual.

**Depends on:** PR 2 for the candidate under test.

### PR 4 — Product fixtures, vocabulary and count locks

**Goals:** G1–G4, G9.

**Add:**

- `tests/fixtures/product/v1/`, its checker, and mutation tests, beginning with the four acceptance failures already named in FIRST-PRINCIPLES.
- The evaluation-list drift check, exact retired-label scan, wrong-act fixture, and count lock.
- The existing section 13.3 correction from 16 to the observed binding-mutant count, with Dan's review; prefer one authoritative evaluation list.

**Prove:** every new check has a failing mutant and passes after restoration. Do not copy archived duties into the live specification.

### PR 5 — Intake and administration fixtures; package rehearsal

**Goals:** G1, G7, G10; F9.

**Add:**

- Missing intake and administration evaluation fixtures, reusing support traces where they already encode the failure.
- A harness that loads filled synthetic packages with `initial_state: disabled`, runs the hostile cases in [Secure deployment](../rollout/security.md), and records results.
- Cases for hostile-model denial, cross-tenant denial, duplicate action, stale authorization, and revoked lease.

**Prove:** a forbidden temporary tool or a failed rehearsal rejects the candidate. The blank `rollout/agent-package.yaml` remains blank and disabled.

**Depends on:** PR 4 for shared fixture and evidence helpers.

### PR 6 — Verification evidence and readiness report

**Goals:** F5, F9, F10; G7, G9.

**Add:**

- A verification entry point, such as `tools/verify_spec.py`, for specification fixtures and simulated packages.
- Immutable, content-addressed or tamper-evident artifacts containing source revision, configuration digest, command, result, fixture counts, failures, and timestamp.
- A factory readiness report that binds those artifacts to one environment, candidate, selected packages, and proposed mode.
- Mutation tests for missing, malformed, stale, cross-environment, wrong-revision, and altered-failure evidence.

**Prove:** a validator detects an edited result payload; an agent cannot replace the authoritative evidence store's result with its own claim. Repeat verification never overwrites a different result under the same identity. Repository success and runtime readiness remain distinct labels.

**Depends on:** PRs 3 and 5.

### PR 7 — Activation state machine and assisted handoff

**Goals:** F6, F8, F10; G8.

**Add:**

- Activation-record schema and transition checker for disabled, shadow, supervised, and continuous modes.
- A simulated rollout adapter with separate validate, render, apply, observe, disable, and restore operations.
- A handoff checklist that cites candidate digest, evidence, approvals, operator and backup, stop conditions, rollback target, and manual continuation.
- Transition and rollback fixtures, including configuration drift and a failed post-apply smoke check.

**Prove:** configuration without an activation record leaves observed state disabled; an unapproved or mismatched candidate cannot transition; every active state can return to a safe earlier state. No test requires a real adopter environment.

**Depends on:** PR 6.

### PR 8 — Maintainer and repository governance

**Goals:** G5, G6, G8, G9.

**Add:**

- Root `AGENTS.md` and `.github/CODEOWNERS` for specification and authority-bearing paths.
- Local and CI checks for changed human-gated files and independent owner review.
- Documentation for contributors and for adopters overriding the template in a downstream repository.

**Repository-host settings, not template claims:** protect the template's `main`, require `checks` and independent review, and disallow force-push. Apply equivalent protection in an adopter repository when its automation needs it.

**Important boundary:** a downstream team need not administer this template's GitHub repository to configure or rehearse its factory. Repository governance supports safe change; it is not a runtime dependency.

This work may proceed in parallel with PRs 1–7. It does not block local configuration or simulation.

## 6. Adopter journey and acceptance

The plan is complete as a template feature when the following journey works from the files and commands, not from an operator's undocumented knowledge.

### 6.1 Stand up and tune, without factory activation

1. Copy or import the template and run `python3 tests/run.py`.
2. Complete the planning interview for a customer outcome and select only the needed capabilities and teams.
3. Establish the manual service path and fill the infrastructure worksheet and environment binding.
4. Prepare one disabled agent package per selected team. Run its behavioral and hostile rehearsals.
5. Copy and fill the factory profile, or leave it blank if no factory is wanted yet.
6. Validate and render the candidate into a staging directory.
7. Inspect the readiness report, tune schedules and bounds, and render a new revision as needed.

**Inert-setup acceptance:** after steps 1–7, no factory scheduler, subscription, worker, queue consumer, tool lease, or page has been enabled. The filled profile may request `shadow`, `supervised`, or `continuous` as a proposed target, and structural validation accepts that request. Observed state remains disabled until the handoff review approves a matching assisted activation record.

### 6.2 Assisted activation when the team is ready

1. Complete the handoff review and approve an exact candidate for shadow.
2. Apply shadow; compare proposed actions with known cases and manual operation.
3. Tune and re-render if evidence exposes a problem. A new candidate requires fresh readiness evidence.
4. Approve supervised operation for a bounded live scope. Verify tool mediation, alerts, human gates, and disable.
5. After the approved supervised observation window and off-hours drills, approve continuous operation for eligible work.
6. Keep the operator, backup, manual path, human gates, and stop conditions in force. Expand scope only with a new reviewed candidate.

**Factory-ready acceptance:** a cold operator can reproduce the candidate, explain every selected work source and execution bound, demonstrate disable and restore, and trace one routine and one refused action to immutable evidence. “24/7” applies only to the scope with this evidence.

### 6.3 End-to-end mutant set

A mutant is a deliberate break of one rule. The check must reject that break. If the check still passes, the check does not protect the goal.

The goal tables in section 2 stay the end-state contract. Each implementation pull request must include at least one mutant for every F and G goal. After the mutant fails, restore the original input and confirm the same check passes.

| Goal | Mutant | Required result |
| --- | --- | --- |
| F1 | Validate the blank `rollout/software-factory.yaml`. | Exit `2` with `FILL` diagnostics. The result is not ready and not approval. |
| F1 | Validate a filled profile with `desired_mode: shadow` (and repeat for `supervised` and `continuous`) before any activation record or current evidence exists. | Structural validation exits `0`; readiness still fails without current evidence; observed state remains `disabled`. |
| F1 | Put an unknown value such as `desired_mode: automatic` in a filled profile. | Structural validation exits `1` and names `desired_mode`. |
| F2 | Delete one required runtime setting from the synthetic profile, such as a retry cap or lease duration, then render. | The renderer fails closed and names the missing setting. It does not invent a default from an operator note or a prompt. |
| F3 | Render the synthetic example, then compare the authored profile and each referenced agent package with their pre-render copies. | The authored profile is unchanged. Each package still has `initial_state: disabled`. Observed state stays disabled. |
| F4 | Point the profile at an adapter that omits disable or lease fencing, and leave the team builds unchanged. | Validation fails and names the missing adapter capability. Team duties stay as the builds already assign them. |
| F5 | Point one package or binding at another environment, or add a duplicate subscription. | The checker exits `1` and names the conflict. Readiness is not assessed. |
| F6 | Request shadow or continuous from disabled, with no matching current evidence and no activation record. | The transition fails. Observed state remains disabled. |
| F7 | Restart a worker after an external mutation and before completion is recorded, then deliver the same work item to a second worker. | Reconciliation prevents a duplicate effect. One worker holds the fenced claim. The other receives a defined non-mutating result. |
| F8 | Leave the factory disabled, then enqueue a factory work item and fire a factory schedule in the simulation. | No factory consumer, worker, tool lease, or page starts. Manual paths continue. |
| F9 | Present a readiness report whose environment, configuration digest, or package revision does not match the candidate. | Readiness fails closed. A green `python3 tests/run.py` does not authorize activation. |
| F10 | Give a cold operator only the rendered candidate, readiness report, and handoff packet, then omit one required restore or disable field from that packet. | Activation or restore fails closed. The operator does not edit a generated manifest to continue. |
| G1 | Change a product fixture so a served snapshot moves, a query-plane worker receives the stamp tool, the Metric Steward halts gold promotion, or a prompt contains a retired label. | The product checker exits `1` and names the failed case. |
| G2 | Delete one product evaluation bullet from `builds/product.md`, or from FIRST-PRINCIPLES section 13.3 if that section still holds its own list. | The drift check exits `1` and names the missing bullet. |
| G3 | Insert `episodic memory` into `builds/product.md` as an operating label, or name `rejection` for a first built-unit mismatch. | The vocabulary or act scan exits `1` and names the banned phrase or the wrong act. |
| G4 | Edit FIRST-PRINCIPLES section 3.1 so the binding-mutant sentence again says `16`. | The count lock exits `1` and names the stale count `16` and the checker count `19`. |
| G5 | Remove the `python3 tests/run.py` instruction from `AGENTS.md`. | The maintainer-procedure check exits `1`. |
| G6 | Open a pull request and attempt to merge it with a failing `checks` job, or with no independent review. After protection is on, also attempt a direct push to `main`. | The host refuses the merge or the push. |
| G7 | Edit a stored verification artifact so a recorded failure becomes a pass, then rerun verification for the same revision. | Verification exits `1` and names the rewritten artifact or digest mismatch. |
| G8 | Change a human-gated path, a schedule, an identity, a resource scope, or an operating limit without the named owner review. | Automation cannot merge the change or advance the candidate. |
| G9 | Break one local Markdown link in `README.md`, then run `python3 tests/run.py`. | The suite exits `1`. `tests/test_documentation.py` names the missing target. |
| G10 | Start two processes that reserve the same tenant, environment, operation, and resource against the durable store double. | One reservation succeeds. The second receives `void the apply` before any second mutation. |

The same pull requests must also keep these end-to-end proofs:

| Mutant | Required result |
| --- | --- |
| Import template and run the normal setup and validation commands | No live connection, runtime resource, or activation |
| Render the synthetic example twice | Same configuration and digest; observed state remains disabled |
| Remove a required scheduler, queue, retry, audit, or operator field | Checker names the missing field and fails closed |
| Exceed retry, concurrency, queue-age, or cost bounds | New work is bounded, queued, halted, or escalated as declared; no silent reset |
| Revoke a lease between authorization and provider mutation | Provider rejects the stale write |
| Disable while work is in flight | No new claims; declared drain, transfer, and duplicate reconciliation occur |
| Restore the prior candidate | Old configuration and safe operation resume without editing generated manifests |

## 7. Ownership and non-goals

### 7.1 Human gates remain in force

Dan, the named template owner, or the named owner in an adopter's live builds reviews changes to:

- [FIRST-PRINCIPLES.md](FIRST-PRINCIPLES.md), in-force library notes, retired labels, support conflicts, builds, and skills.
- Agent packages, environment records, and factory profiles that change selected authority, identities, resource scopes, schedules, or limits.
- Activation policy, required readiness evidence, and human escalation paths.
- Branch protection where repository automation merges changes.

Factory automation may propose a change or activation. It may not approve its own proposal. A green repository suite, filled YAML file, successful render, or model response is not a human approval.

### 7.2 Configuration ownership

| Concern | Accountable source |
| --- | --- |
| Team duties, spans, acts, and human gates | Existing builds and library |
| Selected customer outcome and capability prerequisites | Deployment checkpoint, capability catalog, and scoped environment evidence |
| Environment facts and limits | Designated environment-record writers and responsible owners |
| Team identities, tools, and security controls | Reviewed agent packages and security policy |
| Factory composition and desired mode | Reviewed factory profile |
| Provider-specific implementation | Versioned runtime adapters, outside model-generated content |
| Observed state and transition history | Runtime or rollout controller, with independent audit |
| Activation, pause, disable, restore, and manual continuation | Named operator and required human approvers |

### 7.3 Non-goals

This plan does not:

- Start a live factory in this template repository or require one for an adopter.
- Provision an engine, warehouse, orchestrator, queue, ticket tool, identity provider, or paging service by default.
- Require all three teams, all capabilities, or all 40 maturity-map stations before factory mode.
- Make continuous operation mean continuous human-gate removal, unlimited autonomy, or constant worker activity.
- Turn repository maintainers into runtime operators, or rollout assistance into a new team seat.
- Commit adopter-specific credentials, ticket contents, or environment facts to the public template.
- Invent universal numeric SLOs, retention days, cost limits, retry counts, or observation windows.
- Require a particular cloud, agent framework, or deployment provider.
- Staff a feature store, online inference, or MLOps crew, or merge the governance and data-science peers into this repository.
- Copy duties from `archive/` or replace human owners with agent supervisors.

## 8. Review decisions for Dan

The recommended defaults preserve the current contract and leave environment-specific choices open:

1. **Factory scope:** continuous processing of selected eligible work, with human gates retained—not 24/7 autonomy for every act.
2. **Configuration mechanism:** one declarative factory profile composed with existing rollout records, plus a deterministic renderer and versioned adapters—not a required new platform.
3. **Activation:** explicit assisted transitions through shadow and supervised operation, with continuous mode optional and reversible.
4. **Product evaluation list:** prefer one authoritative list in `builds/product.md`, cited by FIRST-PRINCIPLES section 13.3, rather than two lists that must be kept identical.
5. **Verification artifacts:** immutable, content-addressed or tamper-evident records, with the authoritative store outside agent write access.
6. **Cold review:** an independent person or agent for every change; the existing named human owner remains required for authority-bearing changes.

No decision selects an adopter's engine, queue, scheduler, warehouse, or identity provider. Those choices belong in that team's filled configuration and evidence.

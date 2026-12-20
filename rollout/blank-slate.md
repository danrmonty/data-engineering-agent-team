# Start with no services

For a guided conversation, start with [Plan 003](../execution-plans/003-guided-deployment.md).
Use this feature plan for the dependencies behind each selected outcome. Return unresolved decisions to the [checkpoint](deployment.yaml).

A **feature buildout** is a capability that a customer, partner or operator needs.
It uses the [intake interview](../skills/intake-use-case.md). The [Limestone map](../skills/cover-use-case.md) is a guideline for that interview.
The required intersections are handoffs and recommendations. Other stations are worth considering.
Do not run a six-stage deployment plan for each feature. Keep human gates, access rules and live controls mandatory.
The [buildout list](buildouts.yaml) describes proposed outcomes, not installed services. A role description states a duty. It does not prove that anyone can perform it.

## First conversation

Start with a person. No agent runtime, queue, platform, catalog or record store is necessary for this discussion.

> Which decision fails today? Who relies on it? What result would show an improvement?

1. Ask the requester to identify the first customer and sponsor. Use `mandate` to identify decision makers and missing partners.
2. Use a non-sensitive example. If no approved record location exists, give the draft to the requester for review.
3. Ask the sponsor how to retain the initial decision. Use `project-records` to establish controlled storage for ongoing work.
4. If you cannot retain evidence, leave the decision unverified. Do not invent a reference to proceed.

The sponsor can convene these discussions together. A blocked dependency does not prevent an interview.

For help from an agent with repository access, use this prompt:

> Follow `intake-agent-build.current.md` for a blank environment. Finance needs to know whether yesterday's order totals are current.
> Start with `mandate` and trace `freshness-stamps`. Ask me about the decision before you recommend work for either team.
> Show the missing prerequisites and draft the first use case. Do not submit requests.

## Select the smallest set for the customer

From the repository root, use the [local setup](../README.md#run-the-checks). The commands only print plans and records.

```bash
python3 -m rollout.buildouts
python3 -m rollout.buildouts --target freshness-stamps
python3 -m rollout.buildouts --case mandate
```

The first command lists all proposed buildouts in prerequisite order. Without evidence, only `mandate` has no blockers.
The second limits the list to the selected outcome and its prerequisites. The third prints the first interview plan.
A buildout's position in the list is a dependency order. It is not a rollout stage.

- **Foundations:** establish responsibilities, records, shared infrastructure, source agreements and support contacts with their providers.
- **Controls:** establish permissions, audit records, change control and shared team records. Prove the runtime and agent behavior before automation.
- **Data:** agree on contracts, ingest a feed, and establish the catalog, metrics, lineage, quality controls, models and snapshots.
- **Operations:** prove service targets, freshness, quarantine, replay, incident recovery, maintenance, release controls and support procedures.
- **Customer delivery:** select the required reports, streaming or governed answers. A periodic report does not require a conversational agent.

For each request, compare its needs with the list. Include infrastructure, data models, deployment, maintenance and operations.
Use the [infrastructure rollout plan](../execution-plans/002-infrastructure-rollout.md) to identify the provider, service and proof for each selected dependency.
Run `python3 -m rollout.infrastructure --target freshness-stamps` for an example interview. Keep the worksheet with the customer case.
Link the existing case for each shared outcome. For a missing outcome, add a buildout with a stable ID, source, question, trial and prerequisites.
For a new buildout, add its infrastructure questions and gap instructions to the [worksheet](infrastructure.yaml) under the same ID.
Use `manual` for human or provider work. Otherwise name each team's contribution and the existing entry route (`product` by default).
Do not assign shared storage, compute or shared models to product staff.

## Draft a feature

```bash
python3 -m rollout.buildouts --environment pilot-east --case freshness-stamps
python3 -m rollout.buildouts --environment pilot-east --case freshness-stamps --draft
```

`pilot-east` is an example ID. The first command prints an ordinary [intake plan](intake.yaml).
The second prints an optional [coverage sheet](use-case.yaml). Keep both under the same case ID, environment and revision.
If the interview changes the plan, use `python3 rollout/plan_intake.py path/to/plan.yaml --draft` for the initial sheet.
For an existing case, update the current records. Do not replace evidence with a draft.

1. Ask the case question. Compare the proposed trial with the customer's baseline, deadline and failure cost.
2. Agree on the target with the team, partners and customers. Replace the proposal with that target and cite the agreement.
3. In `requires`, link other case IDs to their revisions. In `work[].depends_on`, use only work IDs from this plan.
4. If a prerequisite lacks evidence, hold dependent work. Continue discovery and independent trials within their permitted scope.
5. If a delivery channel does not exist, give the brief to the requester. Never create a queue through itself.
6. Use the listed stations as interview prompts. Record a handoff or recommendation when the work crosses a team or provider.
7. Record the real workflow and version in `applies_to`. For manual work, cite the versioned decision or procedure.

For **freshness stamps**, the proposed calendar path needs snapshots, service objectives and quarantine.
Engineering proposes how the serving worker records a watermark and status for each surface, grain and window.
Administration rehearses a lookup and escalation. It cannot write a stamp.
The trial covers a fresh window, a missing stamp, a delay, a halt and recovery. A healthy daily window must stay unchanged.
A statistics watermark and a synthetic ticket do not demonstrate this behavior.

## Verify a dependency before reuse

Keep one current `<use_case>.yaml` sheet per feature in the controlled directory for that environment and customer scope.
Keep older revisions separately. The initial catalog revision is `"1"`. For a material change, set a new quoted `revision` on the affected entry.
Revisit dependent cases when a handoff, recommendation or shared control changes. Update their links only after review.

1. Confirm the sheet matches this environment, case ID, revision and prerequisite revisions.
2. Compare the observed result with the agreed target. Review the evidence with the responsible people.
3. For an accepted result, start `review.recommendation` with `Maintain:` or `Expand:` and give the reason.
4. Cite the actual trial in `review.verification_ref` and the responsible decision in `review.decision_ref`.
5. Only for a verified capability in this scope, set `review.available` to `true`.
6. For a failed, disputed, expired or withdrawn result, set it to `false`. Leave it null for an unknown result.
7. Before reuse or submission, repeat the inventory with the current records. Reconcile holds in the existing intake plan.

Use `python3 rollout/check_use_case.py path/to/feature.yaml` only when you claim full coverage of a customer outcome.

```bash
python3 -m rollout.buildouts --target freshness-stamps --environment pilot-east --records path/to/current
```

The planner counts a feature only for the matching environment, case, revision and prerequisite revisions.
It requires scoped evidence: the agreed target, the observed result, the workflow version, a positive review, both references and the full chain of verified prerequisites.
It does not require 40 completed stations.
It cannot inspect the cited results or decide whether they apply to another customer, data source or window.
The Coordinator must verify that scope with the owners. A changed dependency can invalidate later results.

Availability means the reviewed scope can support planning. It grants no access, approval or permission to deploy.
Before live work, verify the actual channel, credentials, [environment records](../environments/templates/README.md) and required human decisions.
Use isolated rehearsals until then. A role, sample, test fixture or `released` flag alone proves none of these.

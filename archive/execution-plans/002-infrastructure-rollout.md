# 002 — Infrastructure rollout plan

**Status:** Reusable plan. No environment assessed.

**Working record:** [Infrastructure worksheet](../rollout/infrastructure.yaml). Make one copy per environment and customer case revision.

For a new deployment, start with [Plan 003](003-guided-deployment.md). Resume from the [deployment checkpoint](../rollout/deployment.yaml).
Use `python3 -m rollout.deployment path/to/checkpoint.yaml --infrastructure` to print the selected questions and prerequisites.
Ask one question at a time during the guided interview. Record skipped items as unknown and return the next action to the checkpoint.

Use this plan to answer three questions: What supplies each required capability here? Who operates it? What stops without it?
The [feature catalog](../rollout/buildouts.yaml) describes customer outcomes. The worksheet identifies the services, controls and people each outcome needs.
One service can meet several needs. A separate question does not mean a separate purchase.
The [Limestone map](../skills/cover-use-case.md) is a guideline for each infrastructure item. Do not open a six-stage deployment plan for each row.
Keep handoffs, recommendations, human gates, access rules and live controls in force.

## Start the interview

Give the prompter this starting point. Replace the words in brackets.

> Follow `intake-agent-build.current.md` and `execution-plans/002-infrastructure-rollout.md`.
> In [environment], [customer] needs [outcome] by [deadline]. Here is what we know: [notes or document].
> Resume our worksheet or draft one for the smallest relevant set of buildouts.
> Ask up to three questions at a time. Separate reported tools from demonstrated results.
> Show the next missing piece, who can supply it, what must wait and how to prove the fix. Do not submit or deploy anything.

If no environment or tool exists, start with a conversation. Ask who needs the result, who can authorize work and where decisions can be retained.
Use a non-sensitive example. Until a controlled location exists, return the draft to the requester.

## What the builds rely on

The [engineering build](../data-agent-build.current.md#operating-loops) includes pipeline operations, deployment, maintenance, recovery and incident command.
The [administration build](../data-administration-build.current.md#operating-loops) covers on-call support, research and permitted fulfillment. It does not take over pipeline operations.
The review identified 50 infrastructure checks across 31 feature buildouts. These checks describe needs, not findings about a live installation.

- **Shared foundation:** provider accounts, network routes, isolated compute, durable storage, backups, identity, secret management and audit history. The product team consumes shared infrastructure and models.
- **Agent coordination:** the project archive, blackboard, metric store and ticket queue serve different audiences. A chat transcript cannot replace them. Verify filtered reads, durable decisions, bounded workers and versioned evaluations.
- **Engineering:** source connectors, orchestration, schema registry, catalog, lineage, quality checks, quarantine and snapshot storage. A catalog entry does not establish lineage. A statistics watermark does not prove freshness for a reporting window.
- **Operations:** monitors, paging, incident records, release controls, replay, maintenance windows and cost history. A configured destination does not prove receipt. A backup does not prove recovery within the customer deadline.
- **Administration:** queue ownership, shift coverage, published runbooks, restricted research views, identity events and empty-space tools. A ticket ID does not prove authority to act. Verify duplicate prevention and the fulfillment log.
- **Between teams:** verify the [supervisor exchange](../data-administration-build.current.md#cross-team-protocol) in both directions. A handoff packet and a provision request have different writers. Neither is an approval.

The [environment templates](../environments/templates/README.md#record-order) cover 14 binding sections and a separate layout proposal.
They do not supply a runtime, create a queue, staff a shift, or prove a recovery drill.
The worksheet links related records in `records`. Keep other evidence in controlled project records. Do not add new binding sections.

## 1. Select the work

- [ ] Identify the environment, customer outcome, case ID and revision. Distinguish non-production evidence from production evidence.
- [ ] Identify the smallest set of [buildouts](../rollout/blank-slate.md#select-the-smallest-set-for-the-customer) the outcome needs.
- [ ] Include the operating path. For example, a stamp lookup and a staffed ticket response need both `freshness-stamps` and `support-runbooks`.
- [ ] For automated work, include the runtime, agent evaluation and applicable environment binding. Do not assume a framework is installed.
- [ ] Record deferred services and their review triggers in the case. For example, defer `streaming` until a measured deadline rules out batch.

Without Python, copy the [worksheet](../rollout/infrastructure.yaml). Set `targets` to the selected IDs, such as `[support-entry]`.
Follow `requires` in the feature catalog back to `mandate`. Complete each group once.

With the [local setup](../README.md#run-the-checks), run one of these commands from the repository root:

```bash
python3 -m rollout.infrastructure --target mandate
python3 -m rollout.infrastructure --target support-entry
python3 -m rollout.infrastructure --target freshness-stamps --target support-runbooks
```

Each command prints a new worksheet with prerequisites in dependency order. Save the output in a **new** controlled file.
For an existing case, merge new questions into the current copy. Preserve evidence, unresolved gaps and prior revisions.

## 2. Fill the worksheet

1. Set `environment_id`, `use_case` and `revision` to the customer case values. Quote numeric revisions.
2. Start with the earliest unresolved group that affects the next decision. Use `source` to locate the rule.
3. Ask the person named in `ask`. If that person is unknown, ask the sponsor for a contact.
4. Fill `answer.service` with the actual service or permitted procedure, a safe reference and its version or scope.
5. Fill `answer.owner` with the accountable operator or contact. A suggested role is not a confirmed assignment.
6. Use `verify` to agree on an authorized trial. Record the date, evidence reference and observed result in `answer.evidence`.
7. Set `answer.state` using the rules below. Leave unknown facts as `FILL`.
8. In `answer.next`, name the action, linked case or decision, and review date or trigger. After verification, name the retest trigger.

Never paste secrets, raw rows, private ticket text or personal details. Cite controlled records by ID.
Use isolated trials and approved test destinations. An interview cannot authorize a trial, a production change or a new data path.

## 3. Resolve gaps

- **`unknown` — no reliable answer.** Ask for the source record or operator. Keep the dependency open. Do not equate unknown with absent.
- **`missing` — confirmed absent.** Use the row's `gap` instruction. Ask the provider for an existing alternative or identify a buildout.
- **`partial` — incomplete coverage or proof.** State the working limit and the missing test. Hold only work that needs the missing part.
- **`failed` — the trial failed or evidence no longer applies.** Preserve the failure. Withhold dependent use and arrange a retest. Follow the existing incident path for a live failure.
- **`verified` — evidence supports the stated scope.** Cite the result and its limits. Revisit it after an operator, version, policy, route or workload change.

For each gap:

1. Use the inventory group as the candidate buildout ID. Look for its existing plan and references before opening work.
2. For an existing feature, record the gap there. For a new outcome, use the [intake process](../skills/intake-use-case.md#identify-missing-capabilities).
3. For an external dependency, identify the provider with the sponsor. If no queue exists, use the `support-entry` interview outside the queue.
4. In the customer intake, link prerequisite case revisions in `requires`. Do not link a case to itself.
   Mark unsubmitted dependent work `held` with the row ID and reason. For existing requests, retain the reference and report the blocker.
5. Continue interviews and unrelated authorized work. For a temporary manual alternative, record its scope, owner, limits, expiry and replacement test.
6. Repeat the failed trial. Ask the responsible people to review the result before they remove the hold.

An alternative cannot waive a human gate, access rule, runbook check or retention policy.
If the scope changes, preserve the old revision. Do not delete a required question to clear a gap.

### Example: the queue works but nobody receives the handoff

The following answer is synthetic. It belongs under `support-entry` → `duty-roster`.

```yaml
answer:
  state: partial
  service: "Pilot roster v2, weekday coverage"
  owner: "Pilot administration lead"
  evidence: "Drill 17, 2026-12-15: the queue retained the ticket, but the backup received no notice."
  next: "support-entry revision 1: correct the backup route and repeat the shift drill before the pilot."
```

Continue the queue interview. Hold the promise of shift coverage.
For the retest, demonstrate receipt by the backup and continuity of ticket ownership. Retain both drill references.
Do not treat the retest as evidence for product paging or membership fulfillment.

## 4. Review and hand over

Run the gap report on the working copy:

```bash
python3 -m rollout.infrastructure path/to/infrastructure.yaml
```

Exit `2` lists gaps or incomplete answers. Exit `1` reports invalid data or a file error.
Exit `0` means every selected answer and prerequisite has a documented verification. The report cannot inspect the service or authenticate the evidence.
It does not edit records, change feature availability or authorize a release.

- [ ] Return the verified scope, unresolved rows, held work, next contact and review trigger to the requester.
- [ ] Link the worksheet revision in the [use-case sheet](../rollout/use-case.yaml) under `impact.infrastructure`. Record effects on models, deployment, maintenance and operations.
- [ ] Record the handoff and recommendation for each affected team or provider. Use the [map](../skills/cover-use-case.md#review-the-six-stages) as a guideline for stations that change the next decision.
- [ ] Ask the designated writers to update applicable environment records. Keep `credential_scope: unassigned` and the layout proposal separate and unapplied.
- [ ] Before binding publication, [validate the full environment directory](../environments/templates/README.md#prove-the-records). A scoped worksheet cannot substitute for missing sections.
- [ ] Repeat the [availability review](../rollout/blank-slate.md#verify-a-dependency-before-reuse) for the same environment and revisions. Only the responsible decision makers can accept the result.

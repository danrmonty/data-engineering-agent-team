# Cover a use case

Use this procedure for a customer outcome at team rollout, for each new customer outcome, and after a change to an existing one.
One use case is one customer outcome. A pipeline, a dashboard and a support runbook can serve the same outcome.

Limestone Digital's [AI Transformation Map](https://limestonedigital.com/ai-transformation-map) has six lines and 40 stations. See the [saved image](../rollout/source-map.png).
The [editable record](../rollout/use-case.yaml) keeps the original station names. Each ID combines the line letter and station number.
The reviews below translate the map into data engineering work.

For a feature buildout or an infrastructure item, the map is a guideline. Use the listed stations as interview prompts.
The required intersections are [handoffs](../library/in-force/handoff-packet.md) and recommendations.
A recommendation is not a commitment. Other stations are worth considering when they change the next decision.
Do not open a six-stage deployment plan for each feature or infrastructure item.
Keep [human gates](../library/data-eng/in-force/human-gate.md), access rules and live controls mandatory.
Feature reuse depends on [scoped evidence](../docs/FIRST-PRINCIPLES.md#211-no-service-is-available-by-default), not on 40 completed stations.

## Start or reuse a record

For a customer deployment, link the [Plan 003 checkpoint](../rollout/deployment.yaml) in `impact.deployment` and the infrastructure worksheet in `impact.infrastructure`.
Use the [handoff checklist](../rollout/interview.md#handoff-review) before live use. A deferral is not a station exception.
Include each agent package and version in `applies_to` once it exists. Keep future pilot results unknown until observed.
A feature or infrastructure record can keep the same sheet. Fill only the stations that change the next decision.

1. At rollout, identify required capabilities with the first customer. Follow [no service is available by default](../docs/FIRST-PRINCIPLES.md#211-no-service-is-available-by-default) for each unverified capability.
2. For a new outcome, start a record with a stable ID. Include internal and partner-supplied features.
3. For a change, start a new revision. Keep the prior evidence only where the scope and assumptions still match.
4. List each workflow, job, contract or runbook ID and version in `applies_to`. Link the work to the use-case ID and revision.
5. With the team, each partner and each customer group, agree on one outcome and one measurable target.
6. Record each representative's commitment and the reference to their agreement. Include internal customers, such as operators of shared infrastructure.
7. For each impact area, state what changes or why the current arrangement still works.
8. Where available, compare catalog entries, schedules, release plans and published runbooks with `applies_to`. Identify gaps for the responsible owner.

Routine runs, tickets and incidents use the existing procedures. Do not delay an incident response for this review.
After containment, revisit the affected stations. A gap in coverage is work for the responsible owner, not a new ticket step.

## Record the evidence

- For each station, name the person or existing role responsible for the evidence. Cite a specific record and its finding.
- For a shared control, cite the version and its scope. For example, cite the platform's supplier review for the service in use.
- For work without AI, review the equivalent automation. For example, verify the permissions of a scheduled job.
- For a station outside scope, keep the owner and evidence. Add `reason` and `revisit` to explain the exception and its expiry trigger.
- For missing or disputed evidence, leave `FILL` in place. Record the next action, owner and review date in `review.next_review`.
- Keep sensitive details in the original records. Share only the outcome, commitments and results each audience can read.

Coverage grants no access or approval. It adds no agent tool, blackboard source or cross-team message.
Use the existing [human gates](../library/data-eng/in-force/human-gate.md), [administration decisions](../library/support/in-force/administration-decision.md) and [packet routes](route-seam.md).
An exception cannot waive a required control.

## Review the six stages

These are review points, not a sequence of permissions. Apply controls before the work they protect.
The `+` sign marks a shared stop on the map. If one decision changes, revisit every station at that stop.
Follow the affected line to other dependent decisions.

### 01 Frame

- **A01, A02:** Name the customer's task and its trigger. Describe the cost of a late, wrong or unavailable result.
- **B08 + F34:** Name who owns the business outcome and who operates the service. Record the escalation path.
- **C14:** Agree on the business terms, units and time window. Cite the served glossary or metric ID. A missing published id uses the bootstrap rule.
- **D20:** List the approved tools and data paths. Identify any unofficial exports or AI services.

### 02 Understand

- **A03:** List the discovery outputs: scope, assumptions, source owners, consumers, baseline and acceptance test.
- **B09 + C16:** Turn a domain expert's example into a rule. Include a counterexample and the expected result.
- **C15:** Reconcile conflicting sources with their owners. Record which source wins and why.
- **D21, D22:** Cite supplier terms, data classification, retention and masking rules. Identify what can leave the platform.

### 03 Prove

- **A04 + F35:** Trace one real request from source to customer. Compare the simplest existing tool with the proposed change.
- **B10:** Rehearse the task with each role. Include the person who responds to failure.
- **C17:** Test grain, keys, joins, time rules and quality against the [design debate](../builds/product.md#design-debate) or existing contract.
- **D23:** Demonstrate isolation in non-prod. Include the limits on data and tools.
- **A05 + E28 + B11:** Compare the target with the baseline. Show users a correct result, an AI limitation and a safe alternative.

### 04 Harden

- **C18 + D24:** Trace the approved sources through lineage. Match each reader and worker to the minimum permitted actions.
- **D25, D26:** Test [untrusted input](read-as-data.md) and cost limits. Record what stops at each limit.
- **E29, E30:** Exercise late, duplicate, missing and incompatible inputs. Cite the review of generated SQL, code and configuration.
- **E31:** Trace a failure to its cause. Add a regression test or contract clause.
- **F36, F37:** Rehearse fallback without a silent rewrite. Verify monitors, alert routes, maintenance windows and recovery ownership.

### 05 Adopt

- **A06 + D27:** Match each required decision to its record. Trace who approved, who acted and what changed.
- **C19, E32:** Verify the deployment across system boundaries. Compare actual actions and denied actions with the approved scope.
- **E33 + B12 + F38:** Pilot the task with real customers. Capture their result, concerns and ability to recognize stale or incorrect data.

### 06 Expand

- **B13:** Review disputes with the affected groups. Cite the resolution or record the disagreement.
- **F39:** Repeat the contract, recovery and customer tests after changes to dependencies, logic, prompts or infrastructure.
- **A07 + F40:** Compare the observed result with the target. Name the next operator, support route and maintenance schedule before wider use.

## Review the result together

Run the checker from the repository root. Replace the [synthetic example](../rollout/daily-close.example.yaml) with the path to your customer record.

```bash
python3 rollout/check_use_case.py rollout/daily-close.example.yaml
```

Exit `0` means that the required fields and all 40 stations have entries. The checker cannot verify the cited evidence or agreement.
If the check fails, correct the reported gaps before you claim full coverage of a customer outcome.
A failed coverage check does not by itself block feature reuse. Reuse uses the [availability review](../docs/FIRST-PRINCIPLES.md#211-no-service-is-available-by-default).

Review the evidence with the representatives. Record the recommendation, its reason and the next review.
If the target fails or a disagreement remains, do not recommend expansion.
In the example, Finance meets the cutoff on 19 of 20 days. The record covers all stations, but the target requires 20.

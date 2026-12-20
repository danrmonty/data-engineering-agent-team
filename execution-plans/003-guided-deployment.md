# 003 — Plan a deployment

**Start here before a new deployment or a change to a live service.** This is a planning guide, not permission to deploy.

## Start with one sentence

Tell a person or an agent with access to this repository:

> Follow Plan 003 as the Intake Coordinator. Help me plan a rollout. Here is what I know: …
> Use my notes first. Ask one question at a time. Offer a recommendation if I am unsure.
> Let me skip any question. Show what we can do now, what must wait and who can help.
> Give me a checkpoint I can resume. Do not send requests, run trials or deploy anything.

You can start with a prompt, document, ticket or an empty page. You do not need Python, a platform, a team roster or an AI runtime.

**First question:** What do you want someone to be able to do?

- **“Not sure.”** Describe the last time the work went wrong. The Coordinator proposes an outcome and the simplest alternative, including a manual one.
- **“Skip.”** Leave the fact unknown. Name a person or event that can resolve it later. Continue with another independent question.
- **“Recommend.”** The Coordinator suggests a feature, team or test and explains why. A suggestion is not a commitment.
- **“Pause.”** Take a short summary and the [optional checkpoint](../rollout/deployment.yaml). If no approved storage exists, keep a non-sensitive copy yourself.
- **“Resume.”** Supply that copy or its authorized location. Start with what changed. Keep existing evidence and open requests. Do not repeat answered questions.

Every interview answer is optional. **A skipped answer never counts as evidence.** Hold only the work that needs it.
For a live incident or routine ticket, follow the existing response path immediately. Review any rollout gap separately.

## What you get back

After each conversation, the Coordinator returns five short lines:

1. **Goal:** first customer, task and proposed success measure.
2. **How it works:** trigger, normal result and safe response to failure.
3. **People:** who will build, operate, decide and cover an absence. Separate proposed roles from confirmed contacts.
4. **Can continue / must wait:** independent work, missing services and blocked actions.
5. **Next:** one decision, its owner and a date or event to resume.

The Coordinator maintains the detail below. The requester does not need to fill every worksheet or learn the station IDs.

## 1. Frame the first outcome

Ask: **Who needs the result first? How will they know it helped?**

Use the [intake interview](../skills/intake-use-case.md) to extract facts, sources, conflicts and contact limits.
Ask where engineering or support can help only if it changes the work. If the requester has no preference, propose the smallest team.

Keep one [intake plan](../rollout/intake.yaml) and [evidence sheet](../rollout/use-case.yaml) per outcome. For a customer outcome, that sheet can hold the full coverage review.
Use their case ID and revision in the checkpoint. Keep separate copies for each environment. Never use a test result as proof for production.
If nobody can identify the owner, start the [mandate conversation](../rollout/blank-slate.md#first-conversation). Do not assume a queue exists.

## 2. Understand the feature and its dependencies

Ask: **What starts the task? What should the customer see when it works or fails?**

For each selected outcome, put a short walkthrough in `features`. Use the [feature catalog](../rollout/buildouts.yaml) for the proposed result and trial.
Identify the input and its permitted use, the rule or transformation, the output and its audience. Include one counterexample.
Name the delivery lead, operator and decision owner. List separate decisions separately. Keep the actual agreement in the evidence sheet.

Follow the [feature plan](../rollout/blank-slate.md#select-the-smallest-set-for-the-customer) through the prerequisites. Reuse matching evidence. Do not start every buildout.
Do not force this six-stage walkthrough onto each feature or infrastructure item. For those items, keep the handoff, the recommendation and the live controls.
Use [Plan 002](002-infrastructure-rollout.md) to ask the operator which service supplies each need, how it is isolated and how it recovers.
Record the actual service, owner, test and next action in the [infrastructure worksheet](../rollout/infrastructure.yaml).
An untested tool name is a lead, not proof.

If a dependency is missing, link its existing case or draft one. Name the affected action and the test that will clear the gap.
Keep `requires` for other cases and `depends_on` for local work. Do not create a second ticket for an existing request.
Before storage, access or deployment decisions, verify the relevant controls with their providers.

## 3. Prove the workflow and build the agents

Ask: **Which steps should people keep? Which tasks need an agent?**

First walk through a normal case, a refusal and a failure with people. Use non-sensitive examples.
Agree on the expected actions, who can decide exceptions and what must never happen. Keep a manual route if it meets the need.

**Who does what**

- The requester and customer define success. The sponsor identifies responsible people and missing partners.
- The [Intake Coordinator](../intake-agent-build.current.md#deployment-planning) maintains the checkpoint and prepares scoped briefs. It cannot direct either delivery team.
- The provider supplies shared infrastructure and models. Security and the provider resolve permissions. The sponsor identifies the actual runtime implementer.
- The [engineering team](../data-agent-build.current.md#deployment-and-agent-build) designs and operates the product. The data product owner keeps [human decisions](../library/data-eng/in-force/human-gate.md).
- The [administration team](../data-administration-build.current.md#deployment-and-agent-build) operates the queue. The administration owner keeps the rotation and [administration decisions](../library/support/in-force/administration-decision.md).

**Build sequence for each selected team**

1. Name the builder, supervising role, operator and backup. Distinguish a person who implements an agent from the agent's operating role.
2. Use the team build to prepare one [agent package](../rollout/agent-package.yaml) per team and version. Add one entry per selected role or temporary worker.
3. Link feature revisions, permitted inputs, outputs, tool limits, refusal rules and escalation. Start with no tools. Leave undecided credential scopes unassigned.
4. Identify the runtime, blackboard, audit and evaluation dependencies. Verify the controls needed for each trial before it starts.
5. In an authorized sandbox, the named builder implements the versioned prompts, model configuration and adapters. Start with simulated tools.
6. Rehearse a permitted task, a prohibited action, an interruption and a safe stop. Preserve failures. Fix and repeat before wider access.
7. Rehearse the [two-supervisor exchange](../skills/route-seam.md) for work across teams. Verify that the original ticket and owner survive the handoff.
8. Link the package and results in `agents`. Keep it disabled outside the approved trial. Building an agent does not activate it.

Design and isolated rehearsals do not require a live product. They cannot substitute for authorization to use real tools or data.
If no runtime or builder exists, keep the specifications and continue the human walkthrough. Do not report an agent as built.

## 4. Harden before a pilot

Ask: **What would make us stop? How will the customer keep working?**

Record the proposed audience, window, version, ordered steps, monitoring, stop conditions, fallback and recovery test in `pilot`.
Rehearse rollback in isolation. If no previous version exists, define how to stop safely and notify customers.

### Handoff checklist

Before any live action, the responsible people review the following for the exact scope. A missing answer holds the affected action.

- [ ] **Scope:** customer, permitted inputs, agreed target, affected readers, version and environment match the case.
- [ ] **Dependencies:** each required feature has a [current availability decision](../rollout/blank-slate.md#verify-a-dependency-before-reuse). Each required infrastructure check has evidence.
- [ ] **Controls:** operators verify isolation, access, spending limits, audit, recovery and live alert delivery. Designated writers validate the [environment records](../environments/templates/README.md#prove-the-records) before publication.
- [ ] **Agents:** each selected package has a named builder and operator, version, test results, approved boundaries and a tested disable path.
- [ ] **Operations:** an operator and backup accept the shift, escalation path, maintenance schedule, support procedures and recovery duties.
- [ ] **Decisions:** cite each applicable owner decision, first-pass review and release authorization in its original record. Verify no conflicting halt is in force.

If any required control fails, keep the affected action on hold. Record the gap, resolver and retest. A deadline cannot waive a control.
Do not demand future pilot observations before a pilot. Leave those fields open until the trial produces them.

## 5. Adopt with a limited pilot

After the required decisions, the authorized operator verifies the exact version and restores a known baseline if needed.
For product publication, only the Release worker executes the approved promotion. The Metric Steward then announces the version.
For agent activation, use the authorized runtime operator and the approved package. Do not infer deployment rights from a team role.

1. Start with the agreed audience and window. Observe a known request, its result, the audit record and the support route.
2. Compare quality, freshness, cost, response time and customer feedback with the agreed limits.
3. On a stop condition, suspend affected use through the authorized operator. Preserve logs and pending work. Use the rehearsed fallback.
4. During a product incident, the Reliability Engineer commands recovery. The Supervisor broadcasts status. Support tracks tickets without taking command.
5. Verify recovery against the failed case and a healthy case. Obtain any required new decision before resuming. Never silently rewrite published history.

## 6. Expand, maintain, revise or stop

Review the measured result with the customer, partners and teams. Resolve disagreements or record them.
For the customer case, use the [map](../skills/cover-use-case.md#review-the-six-stages) as the coverage review.
For each applicable feature or infrastructure item, keep the handoff, the recommendation and the scoped availability evidence.
Do not require a six-stage plan or 40 completed stations for each of those items.
Record the recommendation, handover evidence and next review. A complete form does not justify expansion after a failed trial.
After a material change, preserve the previous revision. Revisit affected dependencies, agent tests and connected stations.

## Example: a late Finance report

**Requester:** “Can Finance tell whether yesterday's total is current? We haven't chosen a platform.”

**Coordinator:** “I suggest showing the reporting date and freshness beside the total. A missing stamp must never mean fresh.
We can walk through a late day now. The provider still needs to identify a test environment. What time does Finance make the decision?”

If Finance skips the cutoff, record who can supply it. Continue the failure walkthrough.
The [example checkpoint](../rollout/deployment.example.yaml) shows the questions that remain open.
Engineering handles the stamp and monitoring. Support can cite it, but cannot change it or report a governed number.

## Optional local helper

After [setup](../README.md#run-the-checks), run these commands from the repository root. They only print guidance or new drafts.

```bash
python3 -m rollout.deployment
python3 -m rollout.deployment rollout/deployment.example.yaml
python3 -m rollout.deployment --draft --target freshness-stamps --team engineering --team administration
python3 -m rollout.deployment rollout/deployment.example.yaml --infrastructure
```

The first two commands suggest one question. To skip it, put the displayed question ID and a follow-up in `deferred`.
For a new draft, repeat `--target` for each requested feature. Add `--intake path/to/intake.yaml` to reuse reported goals from a valid intake.
Select `--team` only for agents you intend to build. Participation alone does not require an agent package.

The infrastructure draft includes shared prerequisites once. An empty scope starts with `mandate`.
Agent builds add `agent-evaluation` and its runtime dependencies. Engineering adds `environment-binding` for live product integration. Administration adds `support-runbooks`.
These are eventual needs, not conditions for an interview. For other integrations, add their required features explicitly.

Save new drafts only in approved locations. To resume, edit the existing checkpoint and rerun the second command with its path.
Merge changes into existing worksheets rather than overwriting answers. Run `python3 -m rollout.infrastructure path/to/worksheet.yaml` for the gap report.
The helper neither evaluates readiness nor reads linked evidence. Use the handoff checklist with the decision makers.

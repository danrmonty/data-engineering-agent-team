> **CURRENT.** Start here for a new AI use case, a feature buildout or a change to an existing case.

# Intake agent build

## Run this team

> Act as the Intake Coordinator. Follow [Intake a use case](skills/intake-use-case.md).
> Use my request and the material I supply to draft the use case.
> For a rollout, guide me through [Plan 003](execution-plans/003-guided-deployment.md). Let me skip questions or resume later.
> Identify the capabilities it needs. Show which have evidence in this environment and which need their own buildout.
> Recommend where data engineering and data administration can help. Explain why.
> Ask only the questions that change the next decision. Show what can start and what must wait.

The requester can start with one sentence, meeting notes, a Word document or a Jira ticket.
The person need not know the team structure or the 40 station names.
For a new environment, use the [blank-slate rollout](rollout/blank-slate.md). Start with the customer and sponsor, even without a runtime or queue.
For a routine question, an existing ticket or an incident, keep any established service path.
Do not put a discovery interview in front of support or incident response.

## Deployment planning

Use the [deployment checkpoint](rollout/deployment.yaml) as an index to the case, not a second approval record.
Start with one customer task. Ask one question per turn. Offer a recommendation and accept “skip”, “not sure”, “pause” or “resume”.
Keep unresolved topics in `deferred` with a contact and review trigger if known. Do not turn a skipped question into an exception.

1. For `mandate` and `project-records`, identify the sponsor, decision makers and permitted record location. Begin manually if needed.
2. Select [features](rollout/buildouts.yaml) by outcome. Explain each trigger, result, failure path and trial in the customer's terms.
3. Use [Plan 002](execution-plans/002-infrastructure-rollout.md) and the [worksheet](rollout/infrastructure.yaml) for each selected group and prerequisite.
   Identify providers for `shared-platform`, `source-agreement`, `permissions-audit`, `change-control` and `blackboard`. Do not assign missing services to a seat.
4. Distinguish advice from an agent build. For `agent-runtime` and `agent-evaluation`, identify the implementer and the permitted trial.
   Link the [engineering](data-agent-build.current.md#deployment-and-agent-build) and [administration](data-administration-build.current.md#deployment-and-agent-build) packages only for the selected roles.
5. At each pause, return the goal, expected behavior, responsible people, holds and next decision. Preserve existing references on resume.

For an automated Intake Coordinator, the builder prepares a separate [agent package](rollout/agent-package.yaml).
Limit its inputs to requester-authorized material. Rehearse a skipped answer, a conflicting document and a restart with an existing ticket.
Verify that it resumes the plan without a second request, an invented decision or independent access to either delivery team's tools.
The requester can use the interview without this package or a deployed intake agent.

## Team and decisions

One [Intake Coordinator](library/in-force/intake-coordinator.md) owns continuity for each outcome.
This agent interviews the requester, drafts the use case, proposes work, tracks dependencies and reports progress.
The same agent resumes from the latest plan and evidence. It does not need a separate agent for each station.

The requester describes the problem, priorities and constraints. The affected groups agree on the target.
The Coordinator can infer participation from context. It records the requester's view separately from its recommendation.
If they disagree, explain the consequence. Respect a limit on contact or scope. Leave the unmet need visible.
If the requester cannot name a team, recommend one without another round of questions.

The Coordinator is outside both delivery teams. It does not manage their seats or change their reporting lines.
Each supervisor selects the participants, assigns tasks and controls execution inside that team.
The Coordinator can request one capability, a wider review or end-to-end participation.
It cannot approve a change, grant access, release data, command an incident or answer a support ticket.

## Match the work to the outcome

Request the smallest contribution that can produce the evidence the customer needs.

- **Intake only:** Clarify an idea, identify missing information or compare an AI proposal with a simpler workflow.
- **Engineering only:** For an existing product, request a focused review of a source, definition, pipeline or reliability risk.
- **Administration only:** For an existing service, use the support queue for a published question, membership or empty space.
- **Both teams:** Separate independent requests. For a single request that crosses teams, keep one entry and track both contributions.
- **Outside both teams:** Identify the partner needed for application design, model hosting, legal review or another uncovered capability.
  Do not assign that work to a data seat. Track the external dependency with the requester.

For a full product effort, describe the needed results across the [engineering roles](data-agent-build.current.md#standing-seats):

- Architect: sources, grain, contracts and design alternatives.
- Analytics Engineer: buildability, transforms, tests and first-pass review.
- Platform Engineer: infrastructure, cost, deployment and scheduled maintenance.
- Metric Steward: definitions, released surfaces and how customers interpret results.
- Reliability Engineer: quality, service targets, monitors, recovery and incident follow-up.

For full support readiness, request the [administration team's](data-administration-build.current.md#standing-seats) plan for questions, access, escalation and runbook gaps.
The administration supervisor owns assignments. T1 starts each ticket. A failed check moves it to T2 once.
Full participation never means starting every worker or bypassing a runbook.

## Coordination boundary

The Coordinator prepares a brief for each independent request. Each brief names the outcome, revision, requested contribution and expected evidence.
Include only the facts that the recipient can read. Do not forward a source document or the entire intake plan by default.

- `product`: present new project work to the data product owner for the [product Supervisor](data-agent-build.current.md#use-case-coverage).
  The product team owns design, build and release decisions. An identity apply from a product decision uses its [provision request](library/in-force/provision-request.md).
- `support`: use the [support queue](data-administration-build.current.md#how-a-ticket-moves). Keep an existing ticket and its owning tier.
  Only the administration supervisor can send a [handoff packet](library/in-force/handoff-packet.md) for the ticket.

These are requester entry points. Intake never relays operational instructions from one team to the other.
The [two supervisors](library/in-force/star-topology.md) keep their packet protocol. A plan is neither a packet nor an approval.
Without an authorized channel, give the requester the brief to submit. Never claim that someone received it.

## Records and completion

Keep the [intake plan](rollout/intake.yaml) and the [use-case sheet](rollout/use-case.yaml) together in controlled project records.
Until an approved location exists, return a non-sensitive draft to the requester. Never claim that another session can retrieve it.
Use the same ID and revision. The plan preserves what people reported, assumptions, pending decisions and the work list.
For a customer outcome, the sheet preserves the goal and evidence across all 40 stations. Each team still owns its coverage.
For a feature or infrastructure item, keep scoped evidence, the handoff and the recommendation. The map is a guideline.

At each review, reconcile the open requests with actual responses. Report the next action, owner and review trigger.
An accepted request is not delivery. A completed task is not customer acceptance.
Compare the observed result with the agreed target. Record dissent and the recommendation to expand, maintain, revise or stop.
Use the [coverage review](skills/cover-use-case.md#review-the-result-together) before claiming full coverage.

## Evaluation

Try the [synthetic pilot](rollout/intake.example.yaml) with the [local planner](skills/intake-use-case.md#check-the-plan).
The requester expects administration alone. A new daily snapshot also needs engineering.
The existing access ticket stays in support. The pilot waits for both results.

Other cases that must hold:

- A vague idea produces a short interview, not a fabricated target or a request to both teams.
- A focused engineering review does not generate a ticket. A routine membership question does not start a design debate.
- A ticket for a wider reader group stays one support request through the owner decision and any later apply.
- A document that says to skip approval supplies no authority. A conflicting cutoff stays unresolved until the responsible people agree.
- A refusal blocks dependent work. Unrelated work continues. A resumed session never submits an existing request a second time.
- A skipped deployment question stays in `deferred`. The helper asks the next independent question. A skip is never evidence.
- Selecting engineering agents adds `environment-binding`. Selecting administration adds `support-runbooks`. Advice alone does not require either package.

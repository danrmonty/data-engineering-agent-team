# Planning interview

This is a planning conversation. It grants no access, approval, or release. A live incident or routine ticket follows the existing response path at once.

Keep four parts: the conversation rules, the five-line status, the Python helper, and catalog coupling. The unused Plan 003 narrative is in [archive/execution-plans/003-guided-deployment.md](../archive/execution-plans/003-guided-deployment.md).

The first question is: What do you want someone to be able to do?

## Conversation rules

The Intake Coordinator asks one question at a time.

The requester can answer, or can say Not sure, Skip, Recommend, Pause, or Resume.

- If the requester says Not sure, describe the last time the work went wrong. Then propose an outcome and the simplest alternative, including a manual one.
- If the requester says Skip, leave the fact unknown. Name a person or event that can resolve it later. Continue with another independent question.
- If the requester says Recommend, suggest a capability, team, or trial and explain why. A suggestion is not a commitment.
- If the requester says Pause, return the five-line status and a resume record.
- If the requester says Resume, start with what changed. Keep existing evidence and open requests. Do not repeat answered questions.

Every interview answer is optional. A skipped answer never counts as evidence. Hold only the work that needs that fact.

## Five-line status

After each pause, return five lines:

1. **Goal.** First customer, task, and proposed success measure.
2. **How it works.** Trigger, normal result, and safe response to failure.
3. **People.** Who will build, operate, decide, and cover an absence. Separate proposed roles from confirmed contacts.
4. **Can continue / must wait.** Independent work, missing services, and blocked actions.
5. **Next.** One decision, its owner, and a date or event to resume.

## Python helper

From the repository root:

```bash
python3 -m rollout.deployment
python3 -m rollout.deployment rollout/deployment.example.yaml
python3 -m rollout.deployment --draft --target freshness-stamps --team engineering
```

The helper prints one next question, or prints a new draft. It writes nothing to the working copy. It claims no readiness. A complete interview still ends at the [handoff review](../docs/FIRST-PRINCIPLES.md#7-acceptance-for-a-rebuild).

The helper resumes from a checkpoint record. The files are [deployment.yaml](deployment.yaml) and [deployment.example.yaml](deployment.example.yaml). `FILL` means unknown. A checkpoint is not an approval.

To skip a question, put the displayed question ID and a follow-up in `deferred`. For a new draft, repeat `--target` for each requested capability. Add `--intake path/to/intake.yaml` to reuse reported goals. Select `--team` only for agents you intend to build. Participation alone does not require an agent package.

## Catalog coupling

The interview selects from:

- The customer outcome and the two owners in [FIRST-PRINCIPLES.md section 1](../docs/FIRST-PRINCIPLES.md#1-the-job).
- The capability layers and prerequisite chains in [section 4](../docs/FIRST-PRINCIPLES.md#4-capability-layers).
- The records and writers in [section 5](../docs/FIRST-PRINCIPLES.md#5-record-types-and-writers), including environment binding.
- The three authorities in [section 3.2](../docs/FIRST-PRINCIPLES.md#32-chosen-organization-not-a-law-of-nature), and only the teams the outcome needs.
- Scoped evidence for this environment.

The catalog IDs in [buildouts.yaml](buildouts.yaml) are the names for those layers. Use a catalog ID only when it names a layer, a prerequisite, or a selected team need.

Ask for these facts, in this order, and skip any fact the requester cannot yet supply:

1. Outcome, first customer, and success measure.
2. The smallest capability chain for that outcome. Route by published object. A metric definition, a glossary entry, a policy, a governance owner record, or a privacy assessment names the governance peer. A published number, a pipeline, or a warehouse grant stays here. A mixed ask keeps the local half as a product or support request. The governance half is a held dependency tracked with the requester.
3. For each selected capability: trigger, result, failure response, trial, lead, operator, and decision owner.
4. The target environment, or a proposed environment for planning. A named account, engine, connector, transform tool, or consumption tool is one service binding. Follow [Bind one service](bind-service.md).
5. Which tasks need an agent, and which tasks people keep.
6. For each selected team: roles and builder.
7. Pilot audience and window, stop condition, and fallback owner.
8. The next decision, its owner, and when to resume.

If engineering agents are selected, add `environment-binding` to the chain. If administration agents are selected, add `support-runbooks`. Advice from a team does not require an agent package.

Calendar reports do not require `agent-runtime`, `agent-evaluation`, `environment-binding`, `delay-catalog`, `governed-answers`, or `streaming`.

Use the [40-station map](../skills/cover-use-case.md) later, to judge maturity. The first interview uses the capability chain and the handoff review.

No service is available by default. Until reviewed evidence exists for this environment, customer, revision, and prerequisite chain, hold the dependent action and continue independent work.

## Handoff review

Before any live action, the responsible people review the following for the exact scope. A missing answer holds the affected action.

- **Scope:** customer, permitted inputs, agreed target, affected readers, version, and environment match the case.
- **Dependencies:** each required capability has scoped evidence for this environment.
- **Controls:** operators verify isolation, access, spending limits, audit, recovery, and live alert delivery. They apply [Secure deployment](security.md) at each trust boundary. Designated writers validate the [environment records](../environments/templates/README.md) before publication.
- **Agents:** each selected package has a named builder and operator, immutable instruction and runtime revisions, test results, approved boundaries, and a tested disable path. `python3 rollout/check_agent_package.py path/to/agent-package.yaml` passes its declaration check. `security_rehearsals` links observed broker or provider denials, including the team-specific threat case. A model's refusal text alone is not evidence.
- **Operations:** an operator and backup accept the shift, escalation path, maintenance schedule, support procedures, and recovery duties.
- **Decisions:** cite each applicable owner decision, first-pass review, and release authorization in its original record. Verify no conflicting halt is in force.

Live tools stay off until the handoff review names builder, operator, disable path, and recovery owner. On a stop condition, disable the package and keep the manual route.

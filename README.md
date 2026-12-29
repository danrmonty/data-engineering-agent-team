# Data engineering agent team

This repository specifies three teams. The intake team turns an AI idea into a use case and coordinates the work. The data engineering (product) team publishes numbers, pipelines, releases and incidents. The administration team answers questions and runs published procedures. Metric meaning and the business glossary stay with the governance peer. The two peers keep separate blackboards, stores, and ticket paths. They share named published ids. When this environment has no published id, a bootstrap id may stand under the serve rule.

For a machine-learning or data-science agent team, use [data-science-agent-team](https://github.com/danrmonty/data-science-agent-team). For policies, standards, ownership, metric governance, and privacy compliance, use [data-governance-agent-team](https://github.com/danrmonty/data-governance-agent-team).

The Markdown files define the operating rules. The Python programs check intake plans, use-case coverage, vocabulary, environment records and recorded ticket actions. They do not start agents, submit requests, connect to a warehouse or change access. An external runtime must supply the agents, tools and shared record store (the **blackboard**).

This repository was rebuilt from [FIRST-PRINCIPLES.md](docs/FIRST-PRINCIPLES.md). Use the live [builds](builds/README.md), [skills](skills/README.md), [library](library/README.md), and [planning interview](rollout/interview.md). A later rebuild still starts from docs/FIRST-PRINCIPLES.md. Do not copy files from [archive/](archive/README.md).

## Plan a deployment

Start with the [planning interview](rollout/interview.md). No setup or completed forms are necessary.

> Help me plan a rollout. Ask one question at a time. Let me skip details and resume later.

The Coordinator explains how each capability works, which services it needs and who will operate it.
The [example checkpoint](rollout/deployment.example.yaml) shows a partial plan.
The [agent package](rollout/agent-package.yaml) describes what to build and rehearse before any agent gets live tools.
Read [Secure deployment](rollout/security.md) for the independent intake, product, and administration threat models. It specifies runtime-enforced controls, not only prompt instructions.
After [setup](#run-the-checks), `python3 -m rollout.deployment` suggests the first question.

## Start with an empty environment

Start with the first customer's decision and the sponsor who can name the owners. See [FIRST-PRINCIPLES.md section 4](docs/FIRST-PRINCIPLES.md#4-capability-layers).
Each [capability](rollout/buildouts.yaml) uses intake and scoped evidence. The [Limestone map](skills/cover-use-case.md) is a guideline for features and infrastructure. No service is available by default.

After [setup](#run-the-checks), run `python3 -m rollout.buildouts` for the full list or `python3 -m rollout.buildouts --target freshness-stamps` for one dependency chain.
Use `python3 -m rollout.buildouts --case mandate` for the first interview.

Fill the [worksheet](rollout/infrastructure.yaml) with the operator, service, trial result and next action for each gap.
When the requester names a platform or a tool, bind that one service with [Bind one service](rollout/bind-service.md).
For a first support interview, run `python3 -m rollout.infrastructure --target support-entry`.

## Start a use case

Give an agent with repository access the [intake build](builds/intake.md) and your prompt, document or ticket. For example:

> Follow `builds/intake.md`. Finance wants an AI assistant for daily orders. I think we only need administration. What can we reuse, and who else needs to help?

The [intake interview](skills/intake-use-case.md) produces a draft, a recommendation for each team's involvement and a list of requests and dependencies. You can leave the team choice to the Coordinator.

Try `python3 rollout/plan_intake.py rollout/intake.example.yaml` after [setup](#run-the-checks). Add `--draft` to print the initial use-case sheet. The [example](rollout/intake.example.yaml) keeps one existing ticket and identifies separate engineering work.

At team rollout, [map every customer outcome](skills/cover-use-case.md) to a shared result. Use the map as a guideline for features and infrastructure. Keep handoffs and recommendations as the required intersections.
The [source map](rollout/source-map.png) connects 40 decisions across six stages, from Frame to Expand.

Copy the [use-case record](rollout/use-case.yaml) once per outcome. Agree on the target with the team, partners and customers.
Cover infrastructure, data models, deployment, maintenance and operations. Reuse the reviewed revision for routine runs and tickets.

The [daily close example](rollout/daily-close.example.yaml) shows why full coverage does not guarantee success. Finance missed one cutoff, so the recommendation is to revise the schedule before expansion.

## Run the checks

Use Python 3.11 and a virtual environment. From the repository root:

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 tests/run.py
```

The last command runs the same checks as [continuous integration](.github/workflows/checks.yml). Exit `0` means all checks passed. For a failure, run the command above the error separately.

- `python3 library/check_coverage.py` checks term ownership, entry structure, and registry destinations.
- `python3 environment-binding/binding_prototype.py` exercises the example binding and its failure cases.
- `python3 environments/templates/check_templates.py` checks blank templates and a filled copy in memory.
- `python3 tests/check_support.py` checks each [support case](tests/fixtures/support/) against the written ticket. It then compares synthetic traces with those cases. It does not evaluate a live agent.
- `python3 -m rollout.deployment` suggests the next planning question. It does not authorize a release.
- `python3 rollout/check_agent_package.py` checks the blank agent-package structure and security controls. It returns exit `2` for the remaining `FILL` slots. Supply a completed package path for exit `0`.
- `python3 -m unittest discover -s tests` runs the regression tests.

Each command above expects exit `0`. The suite also runs `python3 environments/templates/check_templates.py --dir environments/templates`. That directory contains blanks, so the expected result is exit `2` with `FILL` diagnostics. For a filled directory, exit `1` means the records failed validation. Only exit `0` means the records are ready.

For a customer outcome, run `python3 rollout/check_use_case.py rollout/daily-close.example.yaml` with your record path. Exit `0` means the record covers all stations. It does not authorize a release. Feature reuse uses scoped evidence, not that coverage check.

## Find the rule

1. **Meaning:** Read the [vocabulary library](library/README.md). An in-force scope note defines the local meaning. A recognized term grants no authority.
2. **Responsibility:** Use the [intake build](builds/intake.md), [product build](builds/product.md) or [administration build](builds/administration.md). A seat is a standing role. A worker performs a bounded task.
3. **Procedure:** Follow the [skill for the trigger](skills/README.md). A skill tells the assigned seat how to act. It cannot add a permission.
4. **Environment:** The designated writers supply the [environment records](environments/templates/README.md). The [binding prototype](environment-binding/README.md) provides a test example, not production configuration.
5. **Evidence:** Compare the [support cases](tests/fixtures/support/v1/) with the [trace fixtures](tests/fixtures/support/v1/traces.yaml).
6. **Rollout:** Start with the [planning interview](rollout/interview.md). Use the capability catalog and infrastructure worksheet for the selected scope.

If the documents disagree, follow the [conflict procedure](library/README.md#precedence). Archived plans and prior builds live in [archive/](archive/README.md). They do not assign operating permissions.

## Example: a department needs access

In ticket 2, an analyst asks to add a department to a published data product. The existing rule excludes that department.

1. T1 stops at the failed check and sends the ticket to T2 once.
2. T2 identifies a [request for wider access](skills/route-seam.md#membership-requests). The administration supervisor sends a [handoff packet](library/in-force/handoff-packet.md) to the data-product Supervisor.
3. The data product owner decides whether to widen the consumer commitment. Acceptance of the packet alone grants nothing.
4. On approval, the data-product Supervisor sends a [provision request](library/in-force/provision-request.md) with the commitment and open ticket IDs. T2 keeps the ticket.
5. After acceptance and successful runbook checks, the ticket worker changes membership. The administration supervisor records the [fulfillment](library/in-force/fulfillment.md). T2 replies with the group ID and time, then closes.

On refusal by the owner, T2 cites the decision and closes without a grant. No provision request follows. If the analyst only requests existing access, T2 checks eligible groups before a failed-clause reply.

Compare the [five ticket 2 branches](tests/fixtures/support/v1/02.yaml) with the [synthetic traces](tests/fixtures/support/v1/traces.yaml). Run the approval branch alone:

```bash
python3 tests/check_support.py --case T02-wider-approved
```

To validate a recorded trace, add `--traces path/to/trace.yaml`. Use the same case ID as the synthetic trace. Each trace has `events` and `final`. Each event names the seat, action, evidence, and writes. Event order matters. The order of IDs in one evidence list does not. Supply a recorded trace.

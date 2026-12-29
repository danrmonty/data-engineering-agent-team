# Rollout map

Start with the [planning interview](interview.md).
Describe one task. Skip unknowns and resume from the [checkpoint](deployment.yaml) or try the [example checkpoint](deployment.example.yaml).
For each team that needs agents, prepare an [agent package](agent-package.yaml) before the pilot.
Follow [Secure deployment](security.md) for the trust boundaries, per-team threats, and hostile rehearsals.
Run `python3 rollout/check_agent_package.py path/to/agent-package.yaml` to validate the package declaration. Runtime evidence is still required.

**Source:** Limestone Digital, [AI Transformation Map](https://limestonedigital.com/ai-transformation-map).
The [saved image](source-map.png) is a screenshot of that map.

For a new environment, start with [no service available by default](../docs/FIRST-PRINCIPLES.md#211-no-service-is-available-by-default).
The [capability list](buildouts.yaml) supplies candidates for intake and scoped evidence. The map is a guideline for those capabilities. It is not a service inventory.
Use the [worksheet](infrastructure.yaml) to identify services, verify evidence and route gaps.
Bind one named account, engine, connector, transform tool, or consumption tool per pass with [Bind one service](bind-service.md).

For a new request, start with the [Intake Coordinator](../builds/intake.md).
The [intake plan](intake.yaml) tracks source claims, questions and who needs to contribute.
The [AI pilot example](intake.example.yaml) shows how to coordinate a new product request with an existing support ticket.

The team adapted the map for data engineering in the [use-case playbook](../skills/cover-use-case.md).
The [coverage template](use-case.yaml) keeps the original station names and numbers. The [daily close example](daily-close.example.yaml) shows a full review.

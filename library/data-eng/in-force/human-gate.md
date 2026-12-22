---
id: human-gate
label: human gate
status: in-force
aliases:
  - approval gate
  - human in the loop
retired_aliases: []
source_terms:
  - Human-in-the-loop (HITL)
  - Approval gates
  - Human oversight
distinguishes:
  - non-prod-authorization
  - gold-promotion
---

# Human gate

## Definition

A human gate stops an automated workflow until a named person decides. The agent can prepare the packet. The agent must not take the decision.

## Scope in this org

The data product owner decides every human gate. The packet is one decision. A binding, grain, snapshot, SLO, commitment, architecture, cliff, gold, schema, or remediation packet carries the ledger, both logical models, the playback records, the buildability record, the dissent, and the consequence of each side. A first served-copy packet names the metric id, the cited id, the text to serve, and the requester source. That packet is a serving authorization. It is not certification. It is not a change to metric meaning.

The gate list is:

- Published grain, or what one row means to a consumer.
- Binding a published number to a served metric definition, or serving a KPI hierarchy of served metric ids. Each served id cites an approved id or a bootstrap id. The first served copy of a definition, including a bootstrap copy, is this gate. A bootstrap id on that tree or binding stays unapproved. Which event types a named metric counts is metric meaning. Name the governance peer.
- Whether a served snapshot can move after the organization has served it.
- An architecture standard.
- A shared-model contract, a new consumer commitment, or a narrower path that a department already uses.
- An SLO change or an error-budget change, including a change proposed so that a model can pass playback.
- Acceptance of a scale cliff inside 10x.
- Permission for a published number to move while its stamp says fresh.
- A split that remains, after the revision, between the Steward and Reliability on a number that a decision maker will see.
- Gold promotion. The packet names that execution. The Release worker registers the catalog entry. The Metric Steward then sends the version announcement.
- A schema evolution. While a halt is in force, the packet names a registry apply. The Release worker updates the schema registry. The halt stays in force. The catalog entry and the version announcement wait for a later gold promotion. Published metrics keep the last good version. Outside a halt, a schema change that consumers will see is a gold promotion. The file is `library/data-eng/in-force/schema-evolution.md`.
- Remediation that rewrites silver or gold, or that replays history into a published surface.

A non-prod authorization does not satisfy a human gate. The owner can overturn a non-prod authorization when the gold-promotion packet arrives. The support term Change management opens `library/support/in-force/administration-decision.md`. A change on the list above stays this gate.

## Not this term

- Non-prod authorization is the Supervisor permission to build where no consumer can see the result.
- A send-back is a return for a missing input. It is not an owner decision.
- More than one fitting KPI is a prompt to the question asker. A stale requested window is the notice in `answer-shape.md`. Neither is a human gate.
- A break that can be repaired without a promise change is one send-back. It is not a human gate.
- A unit repair and a unit hold are not human gates. The files are `library/data-eng/in-force/unit-repair.md` and `library/data-eng/in-force/unit-hold.md`.

## Source

Human-in-the-loop practice and approval gates in agent orchestration. The gate list is local.

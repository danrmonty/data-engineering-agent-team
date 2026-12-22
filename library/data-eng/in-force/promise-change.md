---
id: promise-change
label: promise change
status: in-force
aliases: []
retired_aliases: []
source_terms: []
distinguishes:
  - condition
  - human-gate
---

# Promise change

## Definition

A promise change is a revision that alters a promise. It is a product decision. It is not an implementation detail.

## Scope in this org

Each of these acts is a promise change and a human gate:

- A new published grain.
- A change to the binding of a published number, or to the served KPI hierarchy of served metric ids. Each served id cites an approved id or a bootstrap id. A bootstrap id stays unapproved. A change to metric meaning names the governance peer.
- An SLO change or an error-budget change, including a change made so that playback can pass.
- A new consumer commitment, or a narrower consumer commitment.
- An architecture-standard change.
- Permission for a served snapshot to move.
- Permission for a published number to move while its stamp says fresh.

Two conditions that contradict are a promise change. One example is a served month that both restates and stays fixed. The Supervisor does not choose between those two conditions. The Supervisor does not author a third logical model.

If a repair changes a promise, the packet comes to the owner as one packet. If the team accepts a cliff, the packet comes to the owner as one packet. A built unit whose repair needs a promise change is that same packet. A quiet SQL edit does not change a promise. The Supervisor does not reject that packet and does not authorize non-prod. A break that can be repaired without a promise change is not this term. It is one send-back. A unit that does not match the decision record, and can be repaired without a promise change, is a unit repair. The file is `library/data-eng/in-force/unit-repair.md`. The debate stays closed.

## Not this term

- A condition is only a test or a contract clause.
- Physical layout, clustering, and incremental strategy are not promise changes when the promises still stand.

## Source

Local term. It is the boundary of human-gate approval in this organization.

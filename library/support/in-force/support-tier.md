---
id: support-tier
label: support tier
status: in-force
aliases:
  - T1
  - T2
  - to T2
  - ticket worker
  - Knowledge base
  - Knowledge base / wiki
retired_aliases: []
source_terms:
  - "On-call rotation"
  - "Primary on-call"
  - "Secondary on-call"
  - "Tier 1 (T1 / frontline / help desk / service desk)"
  - "Tier 2 (T2 / technical support)"
distinguishes:
  - query-plane
  - natural-language-data-agent
  - incident-commander
  - reliability-engineer
---

# support tier

## Definition

A support tier is a response level on one queue. T1 executes a published runbook when the inputs match. T2 researches the published product knowledge when that runbook does not close, then executes a published runbook or prepares an escalation. On-call means one tier holds the live ticket.

## Scope in this org

The administration supervisor's span is T1 and T2. A ticket worker is spawned for one ticket under the tier that owns it. The worker is released when the ticket closes. The worker is not a standing seat. A third standing seat is not allowed.

The on-call rotation names who is T1 and who is T2 for a shift. Primary on-call is that shift's T1. Secondary on-call is that shift's T2. The administration owner sets the rotation. The supervisor assigns from it. The rotation does not add a seat.

T1 runs the published runbook and stops when a check fails. The act to T2 moves that ticket once. T1 does not write a handoff packet and does not add a step.

T2 reads only the sources named on the research runbook: released catalog entries, the served glossary and the served metric definitions, released contracts, consumer commitments, incident memory, lineage records, the last failure time of the task a lineage record names, access-group records and the failed clause on a rule, data-space records, freshness stamps, contract-check results, quarantine reasons, query-plane refusal records, decision records for a closed human gate, the blackboard record on an accepted handoff packet, and published runbooks. A closed human gate is cited as the decision and the metric id. Playback, draft SQL, and dissent stay unread. A contract-check result is pass or fail, the quality dimension, and the check id. A refusal record carries a reason and no value. Every claim in the reply cites a record id. The procedure is `skills/cite-record.md`. T2 selects a published runbook whose checks pass, or lists those record ids for a handoff packet. T2 reads a freshness stamp and does not write one. T2 reads a quarantine reason and does not drain the store. T2 reads a task failure and does not retry the task. T2 may draft a runbook proposal. The administration supervisor records it. The draft does not fulfill the ticket. T2 does not record an approved runbook during a ticket.

A complaint that a governed number is wrong uses `skills/route-seam.md`. The tier does not calculate a replacement value.

The support term list names Knowledge base and Knowledge base / wiki. Those bullets are recorded in `library/support/recognized/tiers.md`. They do not define a second glossary or a second metric store. Lookup opens this file. The knowledge base for this queue is the published runbooks plus the product records the research runbook may cite. A wiki is one implementation. The tool is a parameter. A sentence that contradicts an in-force note loses. The served glossary and the served metric definitions are `library/data-eng/in-force/metric-store.md`. The approved versions live with the governance peer.

Neither tier emits a governed metric value. The owning tier keeps rejected candidate IDs only in the internal research record. A reply can name matching metric IDs only. No match means no metric ID. One match identifies the metric, surface, access status, and [natural-language path](../../data-eng/in-force/natural-language-data-agent.md). Multiple matches remain a choice for the asker. The procedure is [bind one metric](../../../skills/bind-metric.md).

Neither tier holds incident command. A product playbook is not a support runbook. The file is `library/data-eng/in-force/reliability-engineer.md`.

The ticket worker's production writes are the steps of the runbook on its ticket. An apply step exists only while that step is running.

## Not this term

The query plane states a governed number. Lookup of Tier 0 opens `library/data-eng/in-force/query-plane.md`. Incident command belongs to the Reliability Engineer. A product playbook is remediation. The five standing seats of the data-product org are not these tiers. Tier 0 and Tier 3 are not seats on this span. Lookup of Tier 3 opens `library/in-force/handoff-packet.md`.

## Source

ITIL service desk practice: tier 1 executes a known procedure, and tier 2 diagnoses from the knowledge base before escalating. The readable sources are local.

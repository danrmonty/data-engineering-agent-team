---
id: handoff-packet
label: handoff packet
status: in-force
aliases:
  - accept the packet
  - return the packet once
  - refuse the packet
  - Tier 3 (T3 / engineering / expert)
retired_aliases: []
source_terms: []
distinguishes:
  - send-back
  - provision-request
  - rejection
---

# handoff packet

## Definition

A handoff packet is a record that moves one classified ticket from data administration to the data-product Supervisor. It asks for one decision. It grants nothing.

## Scope in this org

The support term list names Tier 3 (T3 / engineering / expert). That bullet is recorded in `library/support/recognized/tiers.md`. It does not define a second seat. Lookup opens this file. Tier 3 is this packet to the data-product Supervisor. It is not a standing seat. The file is `library/data-eng/in-force/standing-seat.md`.

The administration supervisor writes the packet. T1 does not write it. Workers do not write it. The packet has a ticket id, one class, the asker, the runbook ids tried, the record ids read, the check that failed, and the one decision requested. An incident attachment may omit record ids when the only check is that the surface is halted. Any other class with an empty record-id list is returned once, then refused.

The class is one of: data defect, schema change, metric meaning, freshness, pipeline, consumer commitment, FinOps quota, incident attachment.

The receiving supervisor disposes of the packet with one of three acts. Accept the packet routes that class inside the receiving org. Return the packet once names one missing field. Refuse the packet ends that packet. The same packet gets one return. The next failure is refuse the packet. A refused packet is not sent again under a new name. These three acts also dispose of a provision request. The receiving supervisor writes the disposition.

Accept the packet does not close the support ticket. An incident attachment is the exception: that support ticket may already have closed at T1. The data-product Supervisor does not reply to the asker. The tier that owns the ticket writes the asker replies.

Accept routes the class. The procedure is `skills/route-class.md`.

Data defect uses the operate loop. The quality worker checks the dimension named in the packet. Accuracy is that dimension when a fresh value contradicts a released contract or the written definition. The Reliability Engineer takes command only when the case is already an incident. A repair that a written playbook allows stays with that seat. A replay into a published surface is a human gate. A change to the metric definition is metric meaning. When the check finds that the published value matches the contract, the surface stays as it is.

Freshness uses the operate loop. The freshness stamp says fresh and the window is late, or the stamp is missing. The serving worker stamps the affected surface. The Reliability Engineer does not halt a healthy grain. A stamp that already says stale is a research reply on the support queue.

Pipeline uses `skills/plan-replay.md`. A replay into a published surface is a human gate. Data administration does not run the replay.

Metric meaning names the governance peer. The glossary and the metric definitions do not contain the metric, or the asker says the written definition is the wrong rule. The product Supervisor accepts the packet, names that peer on the blackboard record, and does not change the definition. The data product owner does not write or change the meaning. The tier does not calculate a value to choose this class. The Metric Steward does not repair a pipeline under this class. The owning tier closes the ticket by citing that accept record.

Schema change uses `library/data-eng/in-force/schema-evolution.md`. The Architect proposes. The data product owner approves. The Release worker applies the registry. Data administration does not apply it.

Consumer commitment is one human-gate packet for a new reader class, a wider row set, or a wider column set. A mismatch under an existing rule stays with [support](../../skills/route-seam.md#membership-requests). Accept grants nothing. After the owner records the commitment, a provision request names that commitment and the open ticket ID.

FinOps quota stays with the Platform Engineer. When the quota is a promise, it also stays with the data product owner. Accept creates no data space. After the quota record allows the space, a provision request asks for one empty data space and names the open ticket id.

Incident attachment puts the ticket id on the open incident record. It spawns no worker and grants nothing. The Reliability Engineer stays incident commander. This is the one class whose support runbook may already have closed at T1.

The data-product Supervisor writes a blackboard record for every accepted packet. On accept, the record names the packet id and the class. When the class is metric meaning, the same record names the governance peer. When the class produces a playbook id, a decision record, a consumer commitment, a freshness stamp, or incident memory, the same record names that id and the claim it supports. The record contains no draft SQL and no secret. The owning tier closes the ticket by citing that id. When the class ends in an apply that fulfillment allows, the provision request names the open ticket id. The owning tier replies. Then the ticket closes. The reply states no governed value.

Return the packet once names one missing field. The administration supervisor fills that field on the same packet. The asker does not file a second ticket. Both supervisors have refused when the data-product Supervisor refused the handoff packet and no published runbook can fulfill the ticket. The administration owner then classifies it. The file is `library/support/in-force/administration-decision.md`. The owner names one existing class, or closes the ticket. The owner does not fulfill. A product class after that decision is a new handoff packet. The packet cites the decision id. It is not a renamed copy of the refused packet.

A handoff packet is not a send-back. A send-back returns a design proposal inside the data-product org. A handoff packet authorizes no grant, no schema apply, no gold promotion, and no second incident commander.

## Not this term

Send-back and rejection are design-debate acts. A provision request travels the other way, from the data-product Supervisor to data administration. Agent handoff / delegation is delegation inside one team. The file is `library/data-eng/recognized/agents.md`. It is not this packet. The bare word Handoff is shift handoff. Lookup opens `library/support/in-force/shift-handoff.md`. This record keeps the name handoff packet.

## Source

ITIL practice separates a service request, an incident, and a change, and routes each to the group that owns it. The packet fields are local.

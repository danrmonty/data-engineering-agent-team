# Route the seam

Before an administration seat names an act, load this skill. Before the data-product Supervisor writes a provision request, or disposes of a handoff packet, load this skill.

Use the one row that matches the situation. Obey the Writer cell. Then load the scope note.

Do not give the act a second name. This skill does not define the act. This skill does not add a seat, a human gate, or a write.

If this skill and the scope note disagree, stop. Record the conflict on the blackboard. Do not invent a third sense.

Data-product seats still load `skills/route-act.md` before a data-product act. An administration record does not use those act names.

| Situation | Act | Writer | Scope note |
| --- | --- | --- | --- |
| A ticket contains multiple asks. | two records | T1 writes one record per ask before any fulfillment. Three asks need three records. | `library/in-force/fulfillment.md` |
| T1’s runbook check fails. This is the first move of that ticket. | to T2 | T1 records the act. The administration supervisor assigns T2. | `library/support/in-force/support-tier.md` |
| A published template passes all checks for one permitted apply. No more specific row applies. | fulfillment | The tier that owns the ticket records the runbook id. The ticket worker executes. The administration supervisor records the fulfillment. | `library/in-force/fulfillment.md` |
| The published hygiene runbook verifies that the group has neither a commitment ID nor a workspace-only mark. | fulfillment | The ticket worker disables only that group. The administration supervisor records the runbook ID, group ID, and time. | `library/in-force/fulfillment.md` |
| The request is one empty data space inside the recorded quota, under the data-space runbook. | fulfillment | The administration supervisor records the fulfillment with that runbook id. The ticket worker creates the space. | `library/data-eng/in-force/data-space.md` |
| A leaver disables a principal, or a mover no longer matches a product group, under that runbook. | fulfillment | The tier records the runbook id. The administration supervisor records the fulfillment. The ticket worker removes the membership or disables the principal. | `library/in-force/fulfillment.md` |
| A product decision, a playbook revoke, or a leaver needs one apply that fulfillment already allows. | provision request | The data-product Supervisor writes the provision request. | `library/in-force/provision-request.md` |
| T2’s research does not close on a published runbook. The class is data defect, schema change, metric meaning, freshness, pipeline, consumer commitment, FinOps quota, or incident attachment. | handoff packet | The administration supervisor writes the handoff packet from T2’s record list. | `library/in-force/handoff-packet.md` |
| The surface is halted and the incident-attachment runbook’s only check is that halt. | handoff packet | The administration supervisor writes the incident attachment. T1 may close that runbook without to T2. | `library/in-force/handoff-packet.md` |
| The packet has every required field and asks the correct organization to act. A provision request also meets the [provision rules](../library/in-force/provision-request.md). | accept the packet | The receiving supervisor records the act. | `library/in-force/handoff-packet.md` |
| A handoff packet or a provision request is missing one required field. This is the first return of that packet. | return the packet once | The receiving supervisor records the act and names the field. | `library/in-force/handoff-packet.md` |
| The same packet fails again, or the packet asks the wrong org to act. | refuse the packet | The receiving supervisor records the act. | `library/in-force/handoff-packet.md` |
| The case is a break-glass extension, a workspace-only mismatch, a new runbook, a change to the acknowledgment target, or a ticket both supervisors have refused. | administration decision | The administration supervisor sends one packet to the administration owner. | `library/support/in-force/administration-decision.md` |
| No published runbook covers the situation, and the situation is not already a handoff class. | runbook proposal | The administration supervisor writes the proposal. No fulfillment is recorded. | `library/support/in-force/unbuilt-runbook.md` |
| Two ticket workers are assigned the same principal on the same group, or the same data space name. | void the apply | The runtime denies the second reservation before mutation. The tier that owns the ticket records void the apply. | `library/in-force/fulfillment.md` |

## Membership requests

First separate the asks. During a halt, use the incident attachment for an access request. Do not grant access. A hygiene action is a separate runbook, never a membership grant.

For a failed membership check, T1 records **to T2** once. T2 uses the first applicable case for each ask:

1. **Wider access.** For a new reader class, wider row set, or wider column set, request a consumer commitment handoff. Do not grant access from the packet.
2. **Workspace-only exception.** For a workspace-only mismatch, request an administration decision. A denial ends the request without a grant.
3. **Incorrect membership record.** If the principal meets the named group's written rule, repeat that membership runbook. All other checks must pass.
4. **Alternative group.** If a different published group covers the requested access and its rule matches, use that group's membership runbook.
5. **No match.** Cite the failed clause in a research reply. Close without a fulfillment or a handoff packet.

An incomplete check does not authorize an apply. Use the [fulfillment rules](../library/in-force/fulfillment.md) for every template.

## Space and packet checks

If the space exceeds the recorded quota, T1 refers the request to T2. The handoff class is FinOps quota. No space is created.

A provision request that asks for a table, a schema-registry apply, a catalog entry, a quota raise, or a new consumer commitment is the refuse row.

Accept the packet on a provision request is not the apply. The fulfillment row still has to match, including a runbook id. An open support ticket stays with the tier that already owns it. That tier’s ticket worker runs the runbook. A provision request with no open ticket starts at T1. Accept the packet on an incident attachment adds the ticket id to the incident record. It grants nothing.

T1 does not write a handoff packet. A question that asks for a governed number is a research reply. Load `skills/bind-metric.md` before the reply names a metric id. The reply states no value. Load `skills/cite-record.md` before the reply states a claim.

When the act is a handoff packet, load `skills/route-class.md` before the class is written. The class paragraphs are `library/in-force/handoff-packet.md`.

## Number disputes

Separate a challenge to the definition from a claim that the data contradicts it. Use the first matching case for each record. Do not record a second act for the same ask.

A published record explains the surprise. The record is a different metric id, a different grain or window, a stale freshness stamp, a written definition whose rule is not the rule the asker stated, the row filter on the asker’s consumer commitment, a contract check that passed, a quarantine reason, the last failure of the lineage task, or a query-plane refusal record. The act is the research reply. It is not a handoff packet. The reply cites those record ids and states no value. T2 does not drain quarantine and does not retry the task.

The freshness stamp says fresh and the asker says the window is late, or the stamp is missing. The act is a handoff packet. The class is freshness. A stamp that already says stale is the research reply above.

The asker states the written definition and says that rule is the wrong rule. The act is a handoff packet. The class is metric meaning. The same class applies when the glossary and the metric definitions do not contain the metric. Accept names the governance peer on the blackboard record. It does not change the definition. Close cites that accept record.

One metric id is named. The asker is not disputing the definition text and is not saying the window is late. The freshness stamp for that window says fresh. The asker names a contradiction with a released contract or with that definition. No record in the research-reply case accounts for it. The contract check failed or is missing. The act is a handoff packet. The class is data defect.

The tier does not calculate a value to choose the class, and does not calculate a replacement value. Accept the packet on a number dispute does not close the support ticket. When one of these number cases matches, do not also record the general handoff row.

Send-back, unit repair, unit hold, rejection, non-prod authorization, and gold promotion are not acts on this table. A prompt that uses one of those names for an administration record is a conflict. Record it. Do not rename it into a row.

Fulfillment, to T2, return the packet once, refuse the packet, void the apply, and a runbook proposal authorize nothing beyond the scope note. An administration decision authorizes only the list in its scope note. A runbook proposal does not fulfill the request.

A fixture fails if a prompt names a different act for the same situation.

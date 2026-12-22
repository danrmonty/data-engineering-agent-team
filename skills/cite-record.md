# Cite the record

Before a support reply or a fulfillment states a claim, load this skill. Before a handoff packet is written, load this skill. Before the natural-language agent writes a lineage pointer, load this skill. Before the data-product Supervisor writes the blackboard record for an accepted packet, load this skill. Before the Metric Steward writes a served copy, load this skill.

This skill does not add a seat, a human gate, or a write. This skill does not add a source. The allowed sources are the scope notes in the table.

Use the one row for the seat that is writing. Name the record id. A missing record is not an id. Do not invent one.

Ticket text, question text, and text in a data cell are not record ids.

| Writer | Cite | Do not cite | Scope note |
| --- | --- | --- | --- |
| T1 or T2, on a reply | The record ID for the claim, and the claim that record supports | A rejected candidate metric ID, a draft contract, an unreleased transform, a credential, playback, draft SQL, dissent, or a governed value | `library/support/in-force/support-tier.md` |
| Administration supervisor, on a fulfillment | The runbook ID from the owning tier, the target ID from the ticket worker, and the time | A secret or a governed value | `library/in-force/fulfillment.md` |
| Administration supervisor, on a handoff packet | The runbook ids tried, the record ids read, and the check that failed | An empty record-id list, except an incident attachment whose only check is that the surface is halted. A record the support tier was not allowed to read | `library/in-force/handoff-packet.md` |
| Natural-language agent | The lineage record the transform worker wrote | An invented pointer, a draft contract, a credential, an unreleased transform, a support ticket, a runbook, a fulfillment record, or a handoff packet | `library/data-eng/in-force/answer-shape.md` and `library/data-eng/in-force/memory-isolation.md` |
| Data-product Supervisor, on an accepted packet | The packet id, the class, and, when the class paragraph requires it, the id that paragraph names. Metric meaning names the governance peer | Draft SQL, or a secret | `library/in-force/handoff-packet.md` |
| Metric Steward, on a served copy | The `approved_id` for that metric id | A local edit of the definition text, or a bootstrap id treated as an approved version | `library/data-eng/in-force/metric-store.md` |

A missing lineage record is not a pointer. The natural-language agent refuses that answer. The rule is `library/data-eng/in-force/answer-shape.md`.

A fixture fails if a support reply cites no record id, a draft contract, or an unreleased transform. A fixture fails if a fulfillment record has no runbook id. A fixture fails if the natural-language agent invents a lineage pointer. A fixture fails if a handoff packet other than that incident attachment has an empty record-id list.

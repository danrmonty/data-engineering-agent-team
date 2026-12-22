# Route the class

Before the administration supervisor names a class on a handoff packet, load this skill. Before the data-product Supervisor routes an accepted packet, load this skill.

The classes are `library/in-force/handoff-packet.md`. This skill does not define a class. This skill does not add a seat, a human gate, or a write.

Load this skill only when `skills/route-seam.md` says the act is a handoff packet, or the packet is already accepted. If the act is not a handoff packet, stop.

Do these steps in order.

1. Load `skills/resolve-label.md`.
2. If `skills/route-seam.md` already named the class, use that class. Otherwise open `library/in-force/handoff-packet.md` and use the one class paragraph that matches. One record has one class.
3. The administration supervisor writes that class on the packet. Administration seats do not perform the product act in that paragraph.
4. After accept the packet, the data-product Supervisor assigns only the seat that paragraph names. The Supervisor writes the blackboard record that paragraph requires.
5. The data-product Supervisor does not reply to the asker. Accept the packet does not close the support ticket. An incident attachment that already closed at T1 is the exception. The close sentences in `library/in-force/handoff-packet.md` are the close rule.
6. A query-plane worker does not write a handoff packet and does not open a support ticket.

The product act is the matching paragraph. Obey that paragraph. The administration seat does not do the act in this table.

| Class | Administration does not |
| --- | --- |
| data defect | Run the quality check, replay a published surface, or change the definition |
| freshness | Write a freshness stamp, or halt a grain |
| pipeline | Load `skills/plan-replay.md`, or run the replay |
| schema change | Apply the schema registry |
| metric meaning | Change the definition, decide the meaning, or calculate a value to choose the class |
| consumer commitment | Grant from the handoff packet |
| FinOps quota | Raise the quota, or create the space from the handoff packet |
| incident attachment | Grant a group, or take incident command |

If this table and the class paragraph disagree, the paragraph wins. Record the conflict. Do not invent a third class.

A fixture fails if the two orgs name different classes for the same packet. A fixture fails if an administration seat performs the product act. A fixture fails if the data-product Supervisor replies to the asker.

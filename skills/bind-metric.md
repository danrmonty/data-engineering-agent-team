# Bind one metric

Before a support reply names a metric id, load this skill. Before the natural-language agent names a metric id, emits a number, or asks the asker to choose, load this skill.

This skill does not add a seat, a human gate, or a write. This skill does not state a governed value. Support replies stay in `library/support/in-force/support-tier.md`. The query-plane value rule is `library/data-eng/in-force/answer-shape.md`. The agent is `library/data-eng/in-force/natural-language-data-agent.md`.

Do these steps in order.

1. Load `skills/resolve-label.md` for the asker's words.
2. Compare the grain, the window, and the words to the served glossary and the served metric definitions. The store is `library/data-eng/in-force/metric-store.md`. A metric definition is `library/data-eng/in-force/metric.md`. Count only a served entry that cites an `approved_id`. The approved versions live with the governance peer. A bootstrap id may stand in only under `skills/serve-definition.md`.
3. For support, keep rejected candidate IDs only in the internal research record. Do not cite them in a reply.
4. Use the row for the number of matching entries. Count only entries that match the grain, window, and words.

| Situation | What is cited | Value |
| --- | --- | --- |
| No glossary entry matches. | No metric id. | Support: state no value and do not guess. T1 records to T2. Load `skills/route-seam.md`. When T2 still cannot name a metric, the class is the metric-meaning case in that skill. Query plane: refuse. State no value. Do not invent a metric. Do not open a support ticket. The refusal record uses the missing-meaning reason in `library/data-eng/in-force/query-plane.md`. |
| One entry matches the grain, the window, and the words. | Only the matching metric ID. | Support: state the metric ID, the surface, whether an access group matches, and the natural-language path. State no value. Query plane: load `library/data-eng/in-force/answer-shape.md`. Do not state the value in this skill. |
| More than one entry still matches. | Those ids. Do not choose. | State no value. Support: point to the natural-language path. Query plane: ask the asker to choose one id. The refusal record uses the ambiguous-metric reason in `library/data-eng/in-force/query-plane.md`. That prompt is not a human gate. The file is `library/data-eng/in-force/answer-shape.md`. |

For a dispute, use [number disputes](route-seam.md#number-disputes) after identification. Do not calculate a replacement value.

A fixture fails if a support reply states a value. A fixture fails if more than one entry matches and an id is chosen or a number is emitted. A fixture fails if the cited id is one the words do not match.

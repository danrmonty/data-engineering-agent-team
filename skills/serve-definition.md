# Serve one definition

Before the Metric Steward writes a served copy into the metric store, load this skill. Before a reader-registry row names a metric id, load this skill.

This skill does not add a seat or a write. This skill does not certify a definition. This skill does not change metric meaning. The store is `library/data-eng/in-force/metric-store.md`. A metric definition is `library/data-eng/in-force/metric.md`. The first served copy uses the human gate in `library/data-eng/in-force/human-gate.md`. Binding the published number stays that same gate of the data product owner.

Do these steps in order.

1. Load `skills/resolve-label.md` for the metric id and the glossary words.
2. Cite one id for that served copy. The id is an approved artifact id or a metric id from the governance peer. The cited artifact must already be in this environment. When this environment has no such published id, use the bootstrap rule below. When a published id exists and the cited text is absent, withhold the number and name the governance peer.
3. Copy the cited definition text and glossary text into the metric store. Do not edit the measure, the dimensions, or the filters.
4. Write the same `approved_id` on the served entry and on each reader-registry row for that metric id. Write the served text, the cited text, and the glossary copies on the metric-store record. The metric store is `environments/templates/14-metric-store.yaml`. The reader registry is `environments/templates/15-reader-registry.yaml`.
5. Leave the first served copy and the binding of the published number to the data product owner. Load `library/data-eng/in-force/human-gate.md`.
6. If the served copy disagrees with the cited approved artifact, withhold the number and name the governance peer.

## Bootstrap

Use this rule only when this environment has no approved id from the governance peer.

The requester names the definition the first customer already uses. The data product owner authorizes that served copy. That authorization is a serving decision. It is not certification. It is not a change to metric meaning. The Metric Steward writes the copy and sets `approved_id` to `bootstrap://` plus the metric id. An agent does not write the bootstrap text.

A bootstrap id may stand on the served KPI tree and on the binding of a published number after that first-copy gate. The tree and the promise stay unapproved.

A request for a new meaning, or a disputed rule, still names the governance peer. Load `skills/route-seam.md`.

When the peer later publishes an approved id, replace the bootstrap id with that published id. If the served copy then disagrees, withhold the number.

A served metric with no `approved_id` fails evaluation. A bootstrap copy treated as an approved version fails evaluation. An agent that writes the bootstrap text fails evaluation.

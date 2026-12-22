---
id: metric-store
label: metric store
status: in-force
aliases: []
retired_aliases:
  - single source of truth
source_terms:
  - "Metric Store"
  - "Single Source of Truth for Metrics"
distinguishes:
  - "semantic-layer"
  - "blackboard"
---

# metric store

## Definition

A metric store serves governed metric definitions for many consumers. “Single source of truth” here means one served definition per metric id, not one copy of every table.

## Scope in this org

The metric store serves the approved metric definitions and glossary text. Reports, serving surfaces, and natural-language answers read it. The approved versions live with the governance peer. This store keeps the served copy and the binding to a query. Each served copy cites one `approved_id`. That id is an approved artifact id or a metric id from the governance peer. The cited artifact must already be in this environment. The environment record is `environments/templates/14-metric-store.yaml`. The served text must match the cited text. The procedure is `skills/serve-definition.md`. A local edit of that text is not a definition change. If the served copy disagrees with the approved artifact, withhold the number and name the peer. If a published id exists and the cited text is absent, withhold the number and name the peer. When this environment has no published id from that peer, the first served copy may cite `bootstrap://` plus the metric id after the data product owner authorizes that copy. That authorization is a serving decision. A bootstrap copy is not an approved version. A bootstrap id may stand on the served KPI tree and on the binding of a published number. The tree and the promise stay unapproved. The support knowledge base is not this store. Lookup of Knowledge base opens `library/support/in-force/support-tier.md`. The KPI hierarchy is the tree of metric ids. The Metric Steward serves that tree through the semantic layer. The blackboard keeps the decision record and the metric id. It does not keep a second copy of the glossary or the tree. Unqualified “single source of truth” is retired.

## Not this term

A KPI hierarchy organizes metric ids. It is not the store.

## Source

Metric stores as implemented by semantic-layer products (MetricFlow and peers).

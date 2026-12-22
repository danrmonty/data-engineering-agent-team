---
id: semantic-layer
label: semantic layer
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Semantic Layer"
distinguishes: []
---

# semantic layer

## Definition

A semantic layer is a governed model of business metrics and dimensions. It sits above physical tables. Tools and agents then share definitions. They do not re-code those definitions. Headless BI is that layer without one visualization product attached.

## Scope in this org

The Metric Steward serves the semantic layer. Query-plane answers and reports read it through the metric store. The glossary text served there is the approved glossary from the governance peer, or one bootstrap copy under `skills/serve-definition.md`. Each served entry cites one `approved_id`. The Steward does not rewrite that text. A bootstrap copy stays unapproved.

## Not this term

The metric store is the served form of the definitions. The gold layer is the tables.

## Source

BI semantic layers (Business Objects universes, LookML, MetricFlow, and the same idea under other product names).

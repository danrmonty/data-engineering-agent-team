---
id: gold-layer
label: gold layer
status: in-force
aliases: []
retired_aliases:
  - gold
source_terms: []
distinguishes:
  - gold-promotion
  - serving-refresh
  - silver-layer
  - bronze-layer
---

# Gold layer

## Definition

In the medallion layout popularized by Databricks, gold is the business-level layer: star schemas, aggregates, and other tables shaped for a consumer. Bronze holds raw data. Silver holds cleaned, conformed, integrated data. Gold does not mean “already promoted” and does not mean “the live stream.”

## Scope in this org

Service-unique data is published as a star schema and aggregates in the gold layer. Near-real-time gold and calendar gold are different surfaces. They do not share one mutable fact table. One grain per published metric. The gold layer can hold many servings of one silver.

Say gold layer, gold promotion, or serving refresh. Unqualified “gold” is retired.

## Not this term

- Gold promotion is the human gate that exposes a new gold-layer version to consumers.
- Serving refresh is an update of an already promoted near-real-time surface.
- The metric store holds the served copy of a number's definition. The gold layer is the table that number reads.
- An information mart is this gold layer. The Data Vault glossary is `library/data-eng/recognized/data-vault.md`. An error mart, a raw mart, and a quality mart are not this layer.

## Source

Databricks medallion architecture: bronze, silver, and gold as successive layers of refinement.

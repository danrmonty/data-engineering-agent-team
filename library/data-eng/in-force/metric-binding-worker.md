---
id: metric-binding-worker
label: metric-binding worker
status: in-force
aliases: []
retired_aliases: []
source_terms: []
distinguishes: []
---

# metric-binding worker

## Definition

Binding attaches a physical query to a governed metric definition so the query cannot silently redefine the measure.

## Scope in this org

Spawned when a table serves a governed metric. Fails when the SQL only works if the approved definition changes.

## Not this term

The governance peer holds the approved definition. The Metric Steward serves it. The transform worker builds the table.

## Source

Local role. Binding is the semantic-layer idea of a metric mapped onto a model.

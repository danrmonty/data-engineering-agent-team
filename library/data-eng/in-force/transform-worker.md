---
id: transform-worker
label: transform worker
status: in-force
aliases: []
retired_aliases: []
source_terms: []
distinguishes:
  - "unit-of-work"
---

# transform worker

## Definition

A transform worker builds one output table from declared inputs using the versioned SQL for that table.

## Scope in this org

One transform worker per unit of work, and the unit is one table including all partitions. When the table lands, this worker writes the lineage record on the blackboard. That record is not a warehouse write. A missing record is a unit that does not match the decision record. The worker does not change grain, allowed lateness, or the approved metric definition. A quiet SQL edit does not change a promise. Overwrite-by-partition does not touch a served snapshot. Conformed dimensions are inputs.

## Not this term

The test worker checks the table. The Analytics Engineer reviews it. The Reliability Engineer reads the lineage record and does not write it.

## Source

Local role under the functional-data-engineering rules.

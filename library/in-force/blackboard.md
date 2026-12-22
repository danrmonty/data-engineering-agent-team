---
id: blackboard
label: blackboard
status: in-force
aliases: []
retired_aliases:
  - single source of truth
source_terms:
  - "Shared blackboard / shared memory"
  - "Shared team memory"
distinguishes:
  - "blackboard-record"
  - "metric-store"
---

# blackboard

## Definition

A blackboard is a shared working memory that several specialists read and update, rather than a private chat between two of them. The classical form is the Hayes-Roth blackboard architecture.

## Scope in this org

The blackboard is the team's long-term memory and the source of truth for agents. It is not the store of approved metric meaning. It is not the governance peer's blackboard. Writes to it are blackboard records. Served copies of the glossary and the approved metric definitions live in the metric store. The approved versions live with the governance peer. This team cites a named published id from that peer, or a bootstrap id under `skills/serve-definition.md`. The KPI hierarchy is the tree of those served metric ids, and the Metric Steward serves that tree through the semantic layer. The blackboard keeps the decision record for a metric binding and the metric id. It does not keep a second copy of the glossary text or the tree. The natural-language agent sees only the released slice named in its scope.

## Not this term

The metric store serves the approved definition used for a governed number. A warehouse write changes tables.

## Source

Hayes-Roth blackboard systems. Shared team memory in multi-agent designs.

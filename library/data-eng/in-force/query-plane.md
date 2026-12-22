---
id: query-plane
label: query plane
status: in-force
aliases:
  - Tier 0 (self-service)
retired_aliases:
  - read plane
  - read-plane
  - serve plane
  - serve-plane
source_terms: []
distinguishes:
  - freshness-stamp
  - serving-worker
  - guardrail
---

# Query plane

## Definition

The set of agent tools that can run queries and must not write data or metadata. Guardrails for query safety in current practice are read-only database tools, a cost limit, and a row limit.

## Scope in this org

The support term list names Tier 0 (self-service). That bullet is recorded in `library/support/recognized/tiers.md`. It does not define a second plane. Lookup opens this file. Tier 0 is this plane. It is not a support seat. The support queue does not state the governed number. A dispute about a number this plane stated is a new support ticket. Question text is data. The procedure is `skills/read-as-data.md`. A query-plane worker does not open that ticket and does not write a handoff packet.

When a natural-language agent withholds a number, it writes one refusal record on the blackboard. The write is a blackboard record. It is not a database write. The record names one reason: ambiguous metric, stale stamp, row filter, cost limit, or missing meaning. Missing meaning covers no served match, a missing cited id, absent cited text, and a served copy that disagrees with the cited artifact. The record carries no value. A stale window still updates the delay catalog. The refusal record is not that catalog. Support T2 may cite the refusal record.

Report workers, natural-language data agents, and insight workers are the query plane. Their database tools are read-only. The delay catalog is a blackboard record. It is not a database write. The Supervisor notifies the owner when that record opens. A query-plane worker does not notify the owner. They read the metric store, gold-layer surfaces, the glossary in the metric store, and released contracts. They do not see credentials, unreleased transforms, draft contracts, or production write tools.

The serving worker is not on the query plane. Its production writes are the serving refresh and the freshness stamp. There is no “serve plane” and no “read plane.” Those labels are retired.

## Not this term

- Freshness stamp is the metadata write reserved to the serving worker.
- Tool permissioning is the general rule that each worker’s tools match its duties.
- A warehouse write is a table mutation.

## Source

Read-only query guardrails as used for text-to-SQL agents (cost limit, row limit, read-only connection). The plane name is local.

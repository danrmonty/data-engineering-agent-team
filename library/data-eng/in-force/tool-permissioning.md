---
id: tool-permissioning
label: tool permissioning
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Tool permissioning"
  - "Tool Calling for Database Access"
distinguishes:
  - "guardrail"
  - "query-plane"
---

# tool permissioning

## Definition

Tool permissioning gives each agent only the tools its task needs. Least privilege is the security principle: a process holds the minimum authority that still lets it do the job. Tool calling for database access is one of those tools, and it is not automatically a write. An external runtime binds each role to its allowed operations and resources. A prompt list alone does not revoke a tool.

## Scope in this org

Query-plane database tools are read-only. The serving worker’s only production writes are the serving refresh of one already promoted near-real-time surface, and the freshness stamp. During an incident, the serving worker stamps the affected surface stale or halted. Remediation has playbook tools only. The model critic has no write tools.

Transform, test, and metric-binding workers write non-prod artifacts only. The Analytics Engineer has no production promotion tool. Only the Release worker has that tool, and only after gold promotion is approved. During an incident, the Reliability Engineer orders the halt, and the Release worker uses that tool to stop gold promotion. The Metric Steward does not halt gold promotion.

## Not this term

A guardrail is a limit on a tool that is already granted, such as a row cap. Permissioning decides whether the tool exists. Credential scope for workers other than the query plane is not decided here. Do not invent it. The decision is made with security and least privilege. Fulfillment of an access group or a data space uses the ticket worker’s apply step. The tool exists only while that runbook step is running. This note does not grant that tool to a data-product seat. The file is `library/in-force/fulfillment.md`.

## Source

Saltzer and Schroeder, least privilege. Agent frameworks implement it as per-agent tool lists.

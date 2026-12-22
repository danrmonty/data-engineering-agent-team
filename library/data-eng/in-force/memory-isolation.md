---
id: memory-isolation
label: memory isolation
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Memory isolation vs shared memory"
distinguishes: []
---

# memory isolation

## Definition

Memory isolation keeps one agent’s context, tools, and secrets out of another agent’s prompt. Shared memory is the opposite: a store several agents read. The design choice is which facts are shared and which are isolated.

## Scope in this org

The natural-language agent is isolated from credentials, unreleased transforms, draft contracts, and production write tools. That agent also does not see access-group records, fulfillment records, data-space records, handoff packets, or provision requests. Administration seats do not see credentials, unreleased transforms, draft contracts, or production write tools of the data-product org. A draft contract is visible only to a preview audience during a phased rollout, not through the natural-language agent. Credential scope for data-product workers stays unnamed. Do not invent that scope. The decision is made with security and least privilege. The blackboard is the shared store. Isolation is a filter on that store, not a second blackboard. The runtime enforces that filter with separate identities, tenant and environment bindings, and server-side record policies. Do not rely on a prompt that tells an agent which parts of an unfiltered record to ignore.

## Not this term

Incident memory is shared on purpose. Short-term memory is private to the in-flight task.

## Source

Agent security practice: isolate tools and secrets per agent. The draft-contract rule is local.

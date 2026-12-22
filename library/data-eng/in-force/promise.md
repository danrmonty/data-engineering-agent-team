---
id: promise
label: promise
status: in-force
aliases: []
retired_aliases: []
source_terms: []
distinguishes:
  - promise-change
  - condition
  - consumer-commitment
---

# Promise

## Definition

A standing commitment a consumer or a later agent is allowed to rely on. In service practice, a promise is what the provider will keep, as distinct from an internal target used to manage the work.

## Scope in this org

A promise is one of: published grain, the binding of a published number to a served metric definition, an SLO, a consumer commitment, an architecture standard, or served-snapshot immutability. That served definition cites an approved id or a bootstrap id. A bootstrap binding stays unapproved. Metric meaning and a cited glossary definition are promises of the governance peer. Non-prod authorization is valid only when every current promise still stands. A playback or a build that needs a promise to change cannot be authorized by the Supervisor.

## Not this term

- A condition is a test or a contract clause. The condition does not change a promise.
- A consumer commitment is one kind of promise: the external agreement with another department.
- An SLO is one kind of promise: the numeric target.

## Source

Local term. It bundles the commitments this org refuses to let an agent revise quietly. The service idea of a promise follows SRE usage of an explicit commitment, as distinct from an unstated hope.

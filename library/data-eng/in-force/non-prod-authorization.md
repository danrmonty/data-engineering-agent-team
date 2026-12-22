---
id: non-prod-authorization
label: non-prod authorization
status: in-force
aliases:
  - non-prod authorisation
retired_aliases:
  - supervisor close
  - process close
source_terms: []
distinguishes:
  - send-back
  - rejection
  - human-gate
  - gold-promotion
---

# Non-prod authorization

## Definition

Non-prod authorization is permission to implement a revision where no consumer can see it. Industry approval gates separate two acts. One act allows a build in a non-production environment. The other act allows publication.

## Scope in this org

The Supervisor can record a non-prod authorization only when all of these conditions hold:

- Every current promise is unchanged. The promises are published grain, the binding of a published number to a served metric definition, SLOs, consumer commitments, architecture standards, and served-snapshot immutability. That served definition cites an approved id or a bootstrap id.
- Every playback record is present. Each record is survive or survive-with-condition. A break blocks authorization. A break that can be repaired without a promise change is one send-back. The next failure of that kind is a rejection. A promise change, or accepting a cliff, comes to the owner as one packet. The Supervisor does not reject that packet and does not authorize non-prod. If a record is missing after the timeout, the act is a send-back. A missing record is not permission.
- Buildability is survive or survive-with-condition.
- Every condition is a test or a contract clause.
- A change to an SLO, an error budget, a grain, a metric binding, a consumer commitment, or a served snapshot is a promise change. That change is a human gate. A change to metric meaning names the governance peer.
- The remaining choice is silver shape, physical layout, incremental strategy, clustering, or a fail-closed test. The logical-model cliff list is not a remaining choice.
- The proposal does not leave a published number able to move while the stamp still says fresh.

The authorization covers non-prod implementation only. It does not include gold promotion. It does not include a schema-registry apply. It does not include any surface that a consumer can see. Send-back and rejection are different acts. They do not authorize implementation.

The Supervisor records the authorization on the blackboard. That record is not a warehouse write.

## Not this term

- Gold promotion is the human gate that lets a consumer see a new gold-layer version.
- Serving refresh updates a near-real-time surface that is already promoted.
- A human gate is the owner decision on a promise.

## Source

Local term for a scoped approval gate. Saltzer and Schroeder, “The Protection of Information in Computer Systems” (1975): decide by permission, not by exclusion.

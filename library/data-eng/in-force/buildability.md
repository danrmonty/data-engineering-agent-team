---
id: buildability
label: buildability
status: in-force
aliases: []
retired_aliases: []
source_terms: []
distinguishes: []
---

# buildability

## Definition

Buildability asks if a design can be built with the construction rules already adopted. The build does not change what the design promised. In construction and in software, a design that only works if a requirement moves is not buildable as specified.

## Scope in this org

The Analytics Engineer files buildability on the revision only, after playback. Survive means pure tasks, one table each, the time policy intact, and the contract tests as the tests that will run. A build that changes grain, allowed lateness, or the approved metric definition is a break. A break that can be repaired without a promise change is one send-back. The next failure of that kind is a rejection. A promise change, or accepting a cliff, comes to the owner as one packet. The Supervisor does not reject that packet and does not authorize non-prod.

## Not this term

Playback asks whether the logical model survives consumption, growth, and faults. Buildability asks whether that revision can be built under the functional rules. A built unit that does not match the decision record does not reopen the debate. That mismatch is one unit repair. The file is `library/data-eng/in-force/unit-repair.md`.

## Source

Local term, in the ordinary sense of constructability under existing rules.

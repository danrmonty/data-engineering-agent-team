---
id: analytics-engineer
label: Analytics Engineer
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - "Analytics engineering"
distinguishes: []
---

# Analytics Engineer

## Definition

Analytics engineering builds maintained, tested, and versioned transformations in the warehouse. The usual form is modular SQL. Analysts and decision makers then share one model. The modern data stack around dbt made the role common.

## Scope in this org

The Analytics Engineer files buildability. The seat splits work into units of one table. The seat spawns transform, test, and metric-binding workers. The seat reviews each unit against the decision record. When a unit does not match that record and can be repaired without a promise change, this seat records the mismatch. The Supervisor records one unit repair. The next mismatch of that kind is a unit hold. The files are `library/data-eng/in-force/unit-repair.md` and `library/data-eng/in-force/unit-hold.md`. A mismatch that needs a promise change comes to the owner as one packet. A quiet SQL edit does not change a promise. Two transform workers assigned the same table are a voided spawn. This seat does not record that spawn as a rejection. The seat has no production promotion tool. The seat does not redefine a metric, a grain, or allowed lateness.

## Not this term

The governance peer holds the approved definition. The Metric Steward serves it. The transform worker writes one table.

## Source

Analytics engineering as practiced in the dbt community (modular SQL, tests, version control).

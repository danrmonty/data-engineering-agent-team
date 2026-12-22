---
id: data-product-owner
label: data product owner
status: in-force
aliases: []
retired_aliases:
  - Staff Data Engineer
source_terms:
  - Data Ownership
distinguishes:
  - trust-ownership
  - consumer-commitment
  - metric-steward
---

# Data product owner

## Definition

The named person accountable for a data product: who can consume it, and whether it is fit to publish. Data mesh practice (Dehghani) puts that accountability in the domain, not in a central backlog. “Data owner” in governance frameworks is a different seat. That ownership record lives with the governance peer.

## Scope in this org

You are the data product owner. The diagram node is DataProductOwner. “Staff data engineer” is not a second role. It can be the job title of the person who holds this seat. Agents do not address a staff-engineer seat beside the owner.

The owner holds trust ownership of the published number and every human gate on grain, binding, the first served copy, SLOs, consumer commitments, architecture standards, and served snapshots. A bootstrap authorization is a serving decision. The owner has one agent report, the Supervisor. The owner joins an incident and does not become the incident commander. Metric meaning and glossary definitions stay with the governance program owner.

## Not this term

- The Metric Steward serves the approved definitions. The Steward must not publish a changed KPI binding without a human gate.
- The Supervisor records non-prod authorization and does not hold trust ownership.
- Named ownership on a data product is this role, written into the product’s contract.
- The governance program owner records the governance owner of an asset. That record does not grant pipeline rights.

## Source

Zhamak Dehghani, data mesh: domain ownership of data products. DAMA-style data ownership: accountability for a data set, distinct from stewardship of definitions.

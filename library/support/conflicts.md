# Name collisions

Each name below has one definition. Lookup opens that file. The other file may keep a term-list bullet and does not define the term.

If a label in `library/registry.md` and `library/support/registry.md` still points at two different files, that pair is not decided. Stop and record it.

## Resolved

**Error budget.** One definition, in `library/data-eng/in-force/service-level.md`. The label is an alias of SLO. The data product owner holds the budget. The Reliability Engineer orders the halt when it is exhausted. The support term-list bullet is recorded in `library/support/recognized/reliability.md` and does not define a second budget. This queue does not spend, widen, or restate it. A toil cap is not this number.

**Incident commander.** One definition, in `library/data-eng/in-force/incident-commander.md`. The Reliability Engineer holds that seat. The support term-list bullet is recorded in `library/support/recognized/incident.md` and does not define a second commander. This queue attaches the ticket and answers the asker from the incident record. A support severity rank does not order the halt.

**Handoff.** One definition, in `library/support/in-force/shift-handoff.md`. The written label is shift handoff. Lookup of the bare word opens that file. The agent writes shift handoff and continues. A handoff packet is a different label, in `library/in-force/handoff-packet.md`. Agent handoff / delegation is a different label, in `library/data-eng/recognized/agents.md`.

**Runbook.** One definition, in `library/support/in-force/runbook.md`. It is the support procedure for a known request or a known question. Lookup of Runbook opens that file.

**Playbook.** One definition, in `library/data-eng/in-force/remediation-worker.md`. It is the Reliability Engineer's remediation procedure. The support term-list bullet is recorded in `library/support/recognized/reliability.md` and does not define a second procedure. Lookup of Playbook opens the remediation-worker note. A runbook does not drain quarantine and does not replay a published surface.

**Acknowledgment SLA.** One definition, in `library/support/in-force/acknowledgment-target.md`. The written label is acknowledgment target. Lookup of the source term opens that file. The agent writes acknowledgment target and continues. The bare word SLA stays retired in `library/retired-labels.md`. Standing alone, it is a consumer commitment or an SLO. This clock is neither, and it is not a data SLO.

**SLO / SLI.** One definition, in `library/data-eng/in-force/service-level.md`. An SLI is the measurement. An SLO is the target on that measurement. The support term-list bullet is recorded in `library/support/recognized/reliability.md` and does not define a second target. Lookup opens the SLO note.

**Data SLO (freshness, volume, completeness).** One definition, in `library/data-eng/in-force/service-level.md`. The data product owner sets freshness, volume, and availability. Completeness on the support bullet is the quality dimension in `library/data-eng/in-force/quality-dimensions.md`. It is not a fourth SLO. A breach ticket is a handoff packet. The support queue does not edit the SLO.

**Auto-remediation.** One definition, in `library/data-eng/in-force/remediation-worker.md`. It changes or isolates bad data without a person in the loop. The support term-list bullet is recorded in `library/support/recognized/on-call.md` and does not define a second repair. Lookup opens the remediation-worker note. The support queue does not spawn that worker and does not drain the store. The only unattended support apply is a published runbook whose checks passed.

**Quarantine / dead-letter handling.** One definition, in `library/data-eng/in-force/quarantine.md`. The support bullet is recorded in `library/support/recognized/reliability.md` and does not define a second store. Lookup opens the quarantine note. Citing the reason closes the ticket. A request to drain the store or to change disposition is a handoff packet. This queue does not drain the store and does not decide disposition.

**Backfill.** One definition, in `library/data-eng/in-force/remediation-worker.md`. A backfill recomputes history for a window. A backfill proposal is not a backfill. The support bullets Backfill and Backfill request are recorded in `library/support/recognized/reliability.md` and `library/support/recognized/tickets.md`. They do not define a second replay. Lookup opens the remediation-worker note. A support backfill request is a handoff packet of class pipeline. This queue does not load `skills/plan-replay.md` and does not run the replay.

**Schema drift.** One definition, in `library/data-eng/in-force/schema-evolution.md`. Schema drift is an unplanned change in fields or types. In this org that change is schema evolution. Schema change request uses the same file. The support bullets are recorded in `library/support/recognized/reliability.md` and `library/support/recognized/tickets.md`. On this queue each one is a handoff packet of class schema change. This queue does not apply the registry.

**Consumer notification.** One definition, in `library/data-eng/in-force/gold-promotion.md`. A note to the asker is ticket status. A request to notify a department of a new promise is a handoff packet of class consumer commitment. The support bullet is recorded in `library/support/recognized/tickets.md` and does not define a second announcement. This queue does not send the version announcement.

**Status page.** One definition, in `library/data-eng/in-force/gold-promotion.md`. It is a tool parameter. A notice to an asker is ticket status. The support bullet is recorded in `library/support/recognized/tools.md`. It is not the version announcement and not a consumer commitment.

**Version announcement.** One definition, in `library/data-eng/in-force/gold-promotion.md`. The Metric Steward sends it after the Release worker executes a gold promotion.

**Severity levels (SEV1, SEV2, SEV3, SEV4).** One definition, in `library/support/in-force/escalation-path.md`. SEV1 is the highest rank. The rank orders the support queue. The support bullet is recorded in `library/support/recognized/incident.md` and does not define a second rank. The rank does not order a halt, does not exhaust an error budget, and does not skip a runbook. Incident command stays `library/data-eng/in-force/incident-commander.md`.

**Tier 0 (self-service).** One definition, in `library/data-eng/in-force/query-plane.md`. It is the path that states a governed number. The support bullet is recorded in `library/support/recognized/tiers.md` and does not define a second plane. Tier 0 is not a support seat. This queue does not state the governed number.

**Tier 3 (T3 / engineering / expert).** One definition, in `library/in-force/handoff-packet.md`. It is a handoff packet to the data-product Supervisor. The support bullet is recorded in `library/support/recognized/tiers.md` and does not define a second seat. Tier 3 is not a standing seat.

**Single point of contact.** One definition, in `library/in-force/star-topology.md`. Askers enter through the support queue. The administration supervisor is the center of the support star. The data-product Supervisor remains the center of the product star. The support bullet is recorded in `library/support/recognized/tiers.md` and does not define a second center. One door does not merge the two supervisors.

**Knowledge base.** One definition, in `library/support/in-force/support-tier.md`. It is the published runbooks plus the product records the research runbook may cite. Knowledge base / wiki is the same store. A wiki is a tool parameter. The support bullets are recorded in `library/support/recognized/tiers.md` and do not define a second glossary or a second metric store. The served copies stay in `library/data-eng/in-force/metric-store.md`. The approved versions live with the governance peer.

**Burn-rate alerting.** One definition, in `library/data-eng/in-force/service-level.md`. A burn alert fires before an error budget is exhausted. The Reliability Engineer uses that alert. The support bullet is recorded in `library/support/recognized/reliability.md`. This queue does not add a second alert and does not clear one.

**Downstream impact / lineage.** One definition, in `library/data-eng/in-force/lineage.md`. The support bullet is recorded in `library/support/recognized/tickets.md` and does not define a second graph. T2 may cite the record and does not write it.

**Change management.** One definition, in `library/support/in-force/administration-decision.md`. A support change that adds a step, an apply, or a readable source is that decision. A product change that a consumer will see stays a human gate in `library/data-eng/in-force/human-gate.md`. The support bullet is recorded in `library/support/recognized/practice.md`. This queue does not run the product change as a runbook step.

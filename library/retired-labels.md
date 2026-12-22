# Retired labels

Do not write these labels into a prompt, a blackboard record, a contract, or a tool argument. Resolve the retired label. Then use the preferred label.

The build document can name a retired label only inside this file’s twin list in its buildout section, as a ban.

If the preferred column names more than one label, stop. Choose the preferred label that matches the act. Do not keep the retired label.

| Retired label | Preferred label | Id |
| --- | --- | --- |
| process close | send-back | `send-back` |
| close, when the proposal returns for an open question set or a missing record | send-back | `send-back` |
| close, when the proposal is discarded | rejection | `rejection` |
| close, when non-prod implementation is allowed | non-prod authorization | `non-prod-authorization` |
| supervisor close | non-prod authorization | `non-prod-authorization` |
| gold, unqualified | gold layer, gold promotion, or serving refresh | `gold-layer`, `gold-promotion`, `serving-refresh` |
| serve plane, serve-plane | serving worker, and only for a freshness stamp | `serving-worker` |
| read plane, read-plane | query plane | `query-plane` |
| the model, in a debate, unqualified | grain, logical model, or physical layout | `grain`, `logical-model`, `physical-layout` |
| the five, unqualified | question set or five Vs | `question-set`, `five-vs` |
| partition group, as a second worker on one table | unit of work | `unit-of-work` |
| write, for the Supervisor, unqualified | warehouse write or blackboard record | `warehouse-write`, `blackboard-record` |
| systems design, as the work that the owner keeps | trust ownership | `trust-ownership` |
| Staff Data Engineer, as a second role | data product owner | `data-product-owner` |
| episodic memory, for the incident timeline | incident memory | `incident-memory` |
| single source of truth, unqualified | metric store or blackboard | `metric-store`, `blackboard` |
| SLA, as a synonym of SLO | consumer commitment or SLO | `consumer-commitment`, `service-level` |
| condition, when it changes an SLO, a grain, a metric, a consumer, or a served snapshot | promise change | `promise-change` |
| checkpoint, unqualified | stream checkpoint or agent-state checkpoint | `stream-checkpoint` |
| DAG, unqualified | pipeline DAG or agent DAG | `pipeline-dag` |
| overwrite when the served snapshot must not move | overwrite-by-partition, and only on a partition that is not a served snapshot | `overwrite-by-partition`, `served-snapshot` |

Agent-state checkpoint and agent DAG stay recognized. The running words in this organization are stream checkpoint and pipeline DAG.

The support source term Acknowledgment SLA is acknowledgment target. The file is `library/support/in-force/acknowledgment-target.md`. It is not a consumer commitment and not an SLO. The bare word SLA stays on the row above.

The metric store serves the approved definitions. The blackboard is the source of truth for agents. The approved metric meaning lives with the governance peer. Do not write “single source of truth” with no qualifier.

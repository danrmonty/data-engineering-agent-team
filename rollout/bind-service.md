# Bind one service

Use this procedure when a requester names an account, engine, connector, transform tool, or consumption tool they use or plan to use.

One pass records one worksheet row. The row id is the port. The service name is the requester's word. This repository does not create the account or install an adapter for that product. An external runtime supplies the tools. The [agent package](agent-package.yaml) stays disabled until the [handoff review](interview.md#handoff-review).

An unlisted product uses the same pass. Absence from the worked examples below does not reject it.

## One pass

1. Start from the working copy of [infrastructure.yaml](infrastructure.yaml). Select the capability chain that needs this service. Leave every other row's `service` as `FILL` on this pass.
2. Put the service name, a safe locator, and a version in `service` on exactly one row. That row's id is the port.
3. If the row lists `records`, edit only those files in the environment copy. Follow the [fill order](../environments/templates/README.md). Leave `credential_scope` as `unassigned`. A credential is a `secret://` handle.
4. A service with no SQL dialect does not become a connection item.
5. If this service has a SQL dialect and identity `dialect` is already a different value, stop. Copy the templates to a new environment id. The binding rejects a second dialect on the same identity.
6. Add a tool to the [agent package](agent-package.yaml) only after this row's trial has been rehearsed with a simulated tool. The tool name is this row id. The tool locator is the handle. Declare its explicit operations, resources, environment, and short-lived lease. The broker retains its secret. Seats that are not the designated writers of the listed records do not receive the tool.
7. Run only this row's `verify` text. `state: verified` requires that observation in `evidence`. The same evidence text cannot verify a second row. The checker reports `same trial`. Include a denied operation and an unapproved network destination in the security rehearsal. Follow [Secure deployment](security.md).
8. Open [public skill repos](../reference/public-skill-repos.md) only after the engine port is verified, and only for that dialect. A skill pack does not add a seat or a write. Review and pin its immutable revision before importing an instruction. Do not fetch instructions from a branch during a live task.

Library entries named Snowflake Schema and Data Fabric are modeling and architecture terms. They do not bind Snowflake or Microsoft Fabric.

## Worked passes

Each heading is its own pass. The same product may return on a later pass, on a different port, with a new trial.

### AWS account

The provider operates the account. This pass records the customer side and the isolation trial.

Port: `environment-boundary`

Write the account locator, region, and the production and non-production catalogs. Leave `dialect` empty until an engine pass. `host_ref` may be `account://` plus the locator. Add no connection item when the account has no SQL endpoint.

No tool is added. A later `identities-and-tools` pass is the one that can allow an account inspection.

Untouched: `compute-pools` `storage-retention` `feed-landing` `report-distribution`

### Snowflake

Port: `environment-boundary`

Set identity `dialect` to `snowflake`. Add one connection item with that same dialect, the account locator, and a `secret://` handle. The Analytics Engineer sets the same dialect on the SQL standards record before publication. Warehouse names belong to a later pass.

Port: `compute-pools`

The scaling record then names a different pool for transform, quality, and natural-language work. The account pass does not name those pools.

After `environment-boundary` is verified, a SQL seat may open the Snowflake skill. The natural-language agent does not load that skill from this pass. Query-plane tools stay read-only, and only after `identities-and-tools` shows an allowed read and a denied write.

Untouched: `feed-landing` `transformation-workspace` `promotion-and-halt` `report-distribution`

### Databricks

Port: `environment-boundary`

Set `dialect` to `databricks`. The catalog fields hold the Unity Catalog names for non-production and production. A SQL warehouse or a cluster is a pool name on the later `compute-pools` pass, written into the scaling `warehouse` field.

Untouched: `feed-landing` `transformation-workspace` `promotion-and-halt` `report-distribution`

### BigQuery

Port: `environment-boundary`

Set `dialect` to `bigquery`. The catalog fields hold the project and the dataset. A reservation or slot pool is the later `compute-pools` pass. The daily quota in the scaling record is the owner's number.

Untouched: `feed-landing` `transformation-workspace` `metric-service` `report-distribution`

### Microsoft Fabric

Fabric crosses ports. Verify each port with its own trial.

Port: `environment-boundary`

Record the tenant or capacity as the account boundary. Set `dialect` only when the SQL endpoint is chosen. Fabric warehouse SQL is recorded as `tsql` when that is the endpoint. If the endpoint is still undecided, leave `dialect` empty.

Port: `compute-pools`

Record the capacity as the pool name.

Port: `storage-retention`

Record the lake locations and the retention rules.

Power BI delivery stays on the Power BI pass, including when it is sold with Fabric.

Untouched: `feed-landing` `promotion-and-halt` `report-distribution`

### Dremio

Ask which job Dremio holds. Bind one answer.

If Dremio is the dialect of record:

Port: `environment-boundary`

The operator supplies the dialect string. Identity, the connection item, and SQL standards must all use it. The template linter is `sqlfluff`. SQLFluff's published dialect list has no Dremio dialect, so a passing sqlfluff run does not prove this dialect. Record a linter only when that linter actually ran.

If Dremio is the read API in front of another engine:

Port: `read-only-query`

Leave identity `dialect` as the other engine set it. The trial is this row's verify text: a permitted answer, a refusal, and the row, cost, and timeout limits.

Untouched: `feed-landing` `transformation-workspace` `report-distribution`

### Tableau

Port: `report-distribution`

Name the site or server locator. The Metric Steward adds the caller on the reader registry. Add no connection item and no dialect.

After the trial, the Metric Steward may receive a distribution tool. The trial delivers one test report to an eligible reader and withholds it from an excluded reader. The natural-language agent does not receive a Tableau query tool.

Untouched: `environment-boundary` `compute-pools` `read-only-query` `metric-service`

### Alteryx

Ask which job Alteryx holds. Bind one answer.

If Alteryx lands a feed:

Port: `feed-landing`

Record the connector and the landing path. Add no connection item and no dialect.

If Alteryx is the non-production transform workspace:

Port: `transformation-workspace`

The tool stays in non-production. It does not become the release tool.

Untouched: `environment-boundary` `promotion-and-halt` `report-distribution`

### Fivetran

Port: `feed-landing`

Record the connector locator and the destination already named by an engine pass. The destination dialect stays whatever that engine pass set. Fivetran is not a connection item.

No transform worker receives a Fivetran tool from this pass.

Untouched: `environment-boundary` `compute-pools` `transformation-workspace` `promotion-and-halt`

### dbt

Port: `transformation-workspace`

Wait until an engine pass has set `dialect`. dbt does not choose a second dialect. The Analytics Engineer copies that dialect into the SQL standards record.

The tool, after rehearsal, is available to the Analytics Engineer and the transform worker in non-production. The Release worker does not receive a production dbt command as gold promotion. A dbt model version is not `promotion-and-halt`.

Open the dbt skills for this transform slot only. Do not load `answering-natural-language-questions-with-dbt` on the natural-language agent. A MetricFlow semantic layer is a later `metric-service` pass. The metric store serves the approved definitions. It does not approve them.

Untouched: `environment-boundary` `feed-landing` `promotion-and-halt` `read-only-query`

### Power BI

Port: `report-distribution`

Use the Tableau shape. A Power BI dataset is not the metric store on this pass. A completed Fabric account pass does not verify this row.

Untouched: `environment-boundary` `metric-service` `read-only-query` `compute-pools`

### Looker

Ask which job Looker holds. Bind one answer.

If Looker publishes reports:

Port: `report-distribution`

LookML is not the metric store on this pass.

If Looker is the governed query endpoint:

Port: `read-only-query`

The trial refuses an unpublished explore and enforces the row, cost, and timeout limits. Support does not paste the governed number.

Untouched: `environment-boundary` `transformation-workspace` `metric-service` `promotion-and-halt`

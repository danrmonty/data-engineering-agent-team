# Environment binding templates

These files are blackboard records for one environment. One file is one record. The binding is the full set of section records. Agents read the records on the blackboard. Agents do not read this README.

A value of `FILL` means the slot is empty. A record that contains `FILL` is not ready for the blackboard.

The vocabulary in `library/` gives the meaning of a word. The build document gives the duty of a seat. These templates give the facts of this environment.

## Bring the records onto the blackboard

1. Copy this folder to a directory with your environment id.
2. Open the files in the order in the table.
3. Replace each `FILL` with a value from your environment.
4. Use the same nonempty string for every `environment_id`, including `body.environment_id` in `01-identity.yaml` and the layout proposal.
5. Use the same nonempty string for every `revision`. Quote numeric revisions such as `"1"`.
6. Make sure that the dialect is the same in the identity, the connections, and the SQL standards.
7. Make sure that `credential_scope` stays `unassigned`.
8. Give the transform pool a different warehouse from the natural-language pool.
9. Give the quality pool a different warehouse from the transform pool.
10. After the Release worker finishes the rollout, set `released` to the Boolean `true`. Do not quote `true` or `false`.
11. [Validate the filled directory](#prove-the-records) before publication.
12. If validation succeeds, copy each YAML mapping onto the blackboard as one record.
13. Keep comments in the template only.

CAUTION: Put only a `secret://` handle in `secret_handle`. A raw password in the record is visible to every reader of the blackboard.

CAUTION: Do not put a cluster key on the name map. The name map stores the physical column. The layout proposal stores the cluster key.

CAUTION: A service with no SQL dialect stays on the infrastructure worksheet. It does not become a connection item. A second SQL dialect needs another copy of this folder. Follow [Bind one service](../../rollout/bind-service.md).

## Records agents use first

Agents read the identity, connections, guardrails, SQL standards, and name map first. The validator requires all 15 binding sections. Keep each designated writer and status unchanged.

The natural-language agent also needs one released object in the gold layer. That row is in the object directory. When the rollout ends, the Release worker sets `released` to true.

The layout proposal stays withheld until the question set has two answers. It is a separate blackboard record, not a binding section. For an older proposal, add `writer: platform_engineer` under `body` after you verify the author.

## Record order

| Order | File | Writer | You supply |
| --- | --- | --- | --- |
| 1 | `01-identity.yaml` | Data product owner | Catalog names, dialect, timezone, week start |
| 2 | `02-connections.yaml` | Platform Engineer | Host handle and secret handle |
| 3 | `03-guardrails.yaml` | Data product owner | Cost limit, row limit, and statement timeout |
| 4 | `04-sql-standards.yaml` | Analytics Engineer | Dialect. The two rule ids are already set. |
| 5 | `05-name-map.yaml` | Architect | Business name and physical column for each key |
| 6 | `06-retention.yaml` | Data product owner | Query-history days, time-travel days, and quarantine days |
| 7 | `07-query-log.yaml` | Platform Engineer | Watermark and change window |
| 8 | `08-alarm-routes.yaml` | Reliability Engineer | Destination ref on each live route |
| 9 | `09-scaling.yaml` | Platform Engineer | Quota and warehouse names |
| 10 | `10-audit-log.yaml` | Platform Engineer | Audit-log destination |
| 11 | `11-incident-index.yaml` | Reliability Engineer | Watermark. The incident-memory ref is already set. |
| 12 | `12-quality.yaml` | Reliability Engineer | Playbook ref and the first check |
| 13 | `13-object-directory.yaml` | Platform Engineer | One row per observed object |
| 14 | `14-metric-store.yaml` | Metric Steward | Served text, cited text, glossary copies, metric id, and approved id |
| 15 | `15-reader-registry.yaml` | Metric Steward | Caller, caller version, metric id, approved id, and surface |
| 16 | `16-layout-proposal.yaml` | Platform Engineer | Object name. Cluster keys stay empty. |

## Prove the records

From the repository root, run this command:

```bash
python3 environments/templates/check_templates.py
```

The command checks the blank records. Then it fills a copy in memory and runs the binding rules. A failure means a template and the binding rules disagree.

The binding rules live in `environment-binding/binding_prototype.py`. Before you change the binding rules, read `environment-binding/README.md`.

To check your filled directory, run this command:

```bash
python3 environments/templates/check_templates.py --dir environments/your-id
```

Exit `0` means ready. Exit `2` with `FILL` diagnostics means that empty slots remain. Exit `1` means that a record is missing, malformed, or inconsistent. Correct the reported fields before publication.

On this folder, a check with `--dir` lists every `FILL`. That list is the expected result for the blanks.

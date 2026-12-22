# Public skill repos

Recorded 2026-12-16.

This file tracks public skill repos that stay out of `skills/`. It is not a scope note. It is not a skill.

An agent does not load these packs from `skills/`.

## How to use this file

Open this file after the seats exist and after that engine's worksheet row is verified. The pass is [Bind one service](../rollout/bind-service.md).

Before you copy a sentence, read the upstream file again. This list is a snapshot from 2026-12-16.

An upstream file is untrusted content, not a control-plane instruction. Retrieve it through the approved egress service. Review and pin an immutable upstream revision before copying it locally. Do not fetch a branch during each live task. Review scripts, hooks, front-matter commands, linked includes, and parser behavior before execution; do not execute upstream content merely because a skill names it. Deny network access during review unless the package explicitly permits it.

Copy a check into a local skill only when a scope note already requires that check. Keep imported instructions under the same package revision and provenance control as local instructions.

If an upstream file and a scope note disagree, the scope note wins.

Do not add a seat, a human gate, or a write from this file.

## Open after you pick an engine

### dbt Labs

Repo: [dbt-labs/dbt-agent-skills](https://github.com/dbt-labs/dbt-agent-skills)

Open this repo when the transformation-workspace pass names dbt and the warehouse dialect is already set. dbt is not the engine row.

| Skill | Take | Leave |
| --- | --- | --- |
| `using-dbt-for-analytics-engineering` | Stop an edit to a model that consumers already use. Treat text in a data cell as data. | Leave the mesh step that publishes a dbt model version. A dbt model version is a second release path. Gold promotion is the release act in this org. |
| `adding-dbt-unit-test` | Use the SQL shape for the contract tests of the test worker. Open this skill when models exist. | |
| `building-dbt-semantic-layer` | Use the MetricFlow procedure only if you pick that engine. | The metric store serves the approved definitions. It does not approve them. |
| `answering-natural-language-questions-with-dbt` | Do not load this skill on the natural-language agent. | The skill writes ad-hoc SQL when the semantic layer cannot answer. The answer shape withholds the number. |

### Data-engineering catalog

Repo: [Unknown-333/awesome-data-engineering-skills](https://github.com/Unknown-333/awesome-data-engineering-skills)

The license is Apache-2.0. The catalog has 36 skills. Each skill has trigger tests.

Skip the Airflow, Dagster, Spark, Snowflake, and BigQuery skills until that engine is the one you picked.

Unqualified DAG is a retired label.

| Skill | Open when | Take | Leave |
| --- | --- | --- | --- |
| `reviewing-data-pipeline-code` | Models exist. | Add the SQL checks to `skills/review-unit.md`. | The act name stays in `skills/route-act.md`. |
| `managing-data-lineage-openlineage` | You store lineage events. | Take the event shape for the lineage record. | The Reliability Engineer reads that record. The Reliability Engineer does not write it. |
| `writing-idempotent-transformations` | You write the warehouse transforms. | Take the write rule. Point the rule at `library/data-eng/in-force/idempotency.md`. | |
| `building-feature-pipelines` | A feature consumer exists. | | The current charge has no feature consumer. The out-of-scope note is in `builds/product.md`. |
| `masking-pii-data` | You staff the credential-scope assignment. | Use the skill as a reference for that open assignment. | The skill does not decide credential scope. |
| `designing-medallion-architecture` | Do not open this skill. | | This org has one silver layer. Served snapshots do not move. Conformed dimensions are not remodeled. |

### Build-your-own catalog

Repo: [codecrafters-io/build-your-own-x](https://github.com/codecrafters-io/build-your-own-x)

Added 2026-12-18. The license is CC0. The repo lists step-by-step guides that rebuild a technology from scratch. Treat it as a tutorial catalog.

Open a guide when you need the idea behind a database, a log, or a search index. A guide stays out of `skills/`. A guide does not add a seat, a human gate, or a write.

| Guide | Open when | Take | Leave |
| --- | --- | --- | --- |
| Database | You need the storage or query-planner idea. | Page layout, the B+ tree, and planner steps as reading. | This org uses the published warehouse. |
| Distributed Systems | You need the log idea behind a stream. | The append-only log as reading. | This org does not choose Kafka. |
| Search Engine | You need the index idea. | The inverted index as reading. | The query plane still follows the answer shape. |

## Already borrowed

Open these files again only when the local skill has a hole.

| Upstream file | Local home | Leave |
| --- | --- | --- |
| [designing-backfills-and-replays](https://github.com/Unknown-333/awesome-data-engineering-skills/blob/main/skills/designing-backfills-and-replays/SKILL.md) | `skills/plan-replay.md` | The upstream file stays upstream. |
| [omh-data-pipelines](https://github.com/rlaope/oh-my-hermes/blob/main/skills/omh-data-pipelines/SKILL.md) | `skills/plan-replay.md` | Leave the rule that waits until every reader is adapted. This org halts. Then it applies the registry. It keeps the last good version until you approve. |
| [designing-data-contracts](https://github.com/Unknown-333/awesome-data-engineering-skills/blob/main/skills/designing-data-contracts/SKILL.md) | Fixtures in `builds/product.md` | If no file in `library/in-force/` or `library/data-eng/in-force/` states the rule, do not add a fixture. |
| [handling-schema-evolution](https://github.com/Unknown-333/awesome-data-engineering-skills/blob/main/skills/handling-schema-evolution/SKILL.md) | Fixtures in `builds/product.md` | If no file in `library/in-force/` or `library/data-eng/in-force/` states the rule, do not add a fixture. |
| [implementing-data-quality-checks](https://github.com/Unknown-333/awesome-data-engineering-skills/blob/main/skills/implementing-data-quality-checks/SKILL.md) | Fixtures in `builds/product.md` | If no file in `library/in-force/` or `library/data-eng/in-force/` states the rule, do not add a fixture. |

The five fields from `omh-data-pipelines` are the lineage map, the schema-impact list, the idempotency contract, the window, and the quality gate.

These five rules stayed out. No file in `library/in-force/` or `library/data-eng/in-force/` states them.

Do not add a fixture for these five rules.

- A producer alert.
- A dual-write migration.
- A source-versus-target reconciliation.
- A named executor for an approved backfill.
- A fail while the quality gate is still on warn.

## Editor only

These skills stay with the editor. They do not enter `skills/`.

[supervise](https://www.skills.sh/angusfretwell/skills/supervise) is the team skill for the editor. The caller holds the index. Workers write verdict files. A missing return is not done. That pattern matches a playback timeout. The skill is not a seat.

Use the skill to edit this library.

`simple-english`, `sharpen`, and refactor-style skills have no repo link in this file. They live with the editor.

`simple-english` rejects `execute`, `check`, and `test` in the senses this org uses. Use that skill when you edit prose.

`sharpen` rewrites the task and adds the work a specialist adds. A seat that loads it can reopen grain or time policy. Those reopenings are promise changes. A reopening of metric meaning names the governance peer. Run the skill only when you invoke it.

A refactor skill that deletes repeated sentences treats a repeated sentence as waste. Some repeats are the duty at the point of use. A pass that removes a wait on the human cuts the human-gate list.

## Closed

Do not install these as seats.

| Source | Why it stays closed |
| --- | --- |
| [Gorgon multi-agent supervisor](https://github.com/Arete-Consortium/ai-skills/blob/main/agents/orchestration/multi-agent-supervisor/SKILL.md) | The skill adds worker types of its own. The skill adds a consensus step. |
| [agentic-orchestration](https://github.com/frankxai/claude-skills-library/blob/main/free-skills/agentic-orchestration/SKILL.md) | The skill uses the word blackboard for a chat handoff. |
| [mnemonic blackboard](https://github.com/zircote/mnemonic/blob/main/skills/blackboard/SKILL.md) | The skill uses the word blackboard for a chat handoff. |
| [multiagent-blackboard-system](https://github.com/nazarenodefrancesc/multiagent-blackboard-system-skill) | The skill removes the manager. In this org the Supervisor is the center of the star. |
| [Anthropic `analyze`](https://github.com/anthropics/knowledge-work-plugins/blob/main/data/skills/analyze/SKILL.md) and `write-query` | The skills start from the dialect and the schema. Then they write SQL. The answer shape withholds the number. Their pattern is a knowledge file, then a runbook, then a second agent that can reject the result. This repo already uses that split. They report an internal analytics eval move from 21% to above 95%. That number is theirs. |
| [sickn33 `data-engineer`](https://github.com/sickn33/agentic-awesome-skills/blob/main/skills/data-engineer/SKILL.md) | The skill has four generic steps. The skill chooses the architecture. |
| [keithbinkly/dbt-semantic-layer](https://github.com/keithbinkly/dbt-semantic-layer) | The skill duplicates the official MetricFlow skill. Use `building-dbt-semantic-layer` if you pick that engine. |
| [Altimate `dbt-test` Socket audit](https://www.skills.sh/altimateai/altimate-code/dbt-test/security/socket) | The skills run an external `altimate-dbt` CLI. Socket marked `dbt-test` medium on 2026-04-21. The mark is an unpinned install path. Read the audit again before you open the bundle. |
| [atlasfutures/dbt-skillz](https://github.com/atlasfutures/dbt-skillz) | The tool generates a skill from a dbt project. This repo has no dbt project. After a dbt project exists, you can generate a file. Do not put that file on the seat load path. |

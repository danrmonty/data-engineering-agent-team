# Software factory maturity plan

This document is a review plan. It is not an operating duty, a gate, or a write. The live specification remains [FIRST-PRINCIPLES.md](FIRST-PRINCIPLES.md), the [library](../library/README.md), the [builds](../builds/README.md), and the [skills](../skills/README.md).

The audit that produced this plan inspected HEAD `b999378` on 29 Dec 2026. `python3 tests/run.py` passed on that HEAD. Mean factory score was 2.6 / 5. The repository is a specification factory. It is not ready for unattended 24/7 operation.

Dan reviews this plan first. Later pull requests implement it. This pull request places the plan in `docs/`.

## 1. Purpose and measurable goals

This repository specifies three teams. Agents that edit the tree today can keep `python3 tests/run.py` green while they delete a product evaluation bullet, copy a retired label into a build, or push straight to `main`. The live runtime does not exist yet. The path to live verification starts with executable evidence in this tree.

Two jobs share one upgrade:

1. Safe 24/7 maintenance of the specification.
2. A later path to live runtime verification of a disabled agent package.

Each goal below is an end state. A later implementation pull request is complete for that goal only when the matching row in section 3 passes, including the mutant.

| ID | End-state goal | Testable result |
| --- | --- | --- |
| G1 | Product evaluation is executable evidence. | `tests/fixtures/product/v1/` encodes the four acceptance failures in [FIRST-PRINCIPLES.md](FIRST-PRINCIPLES.md) section 7 item 5. A checker fails closed when any of those four cases is missing or a recorded trace violates the case. |
| G2 | Product evaluation lists stay aligned. | The evaluation bullets in [builds/product.md](../builds/product.md) and [FIRST-PRINCIPLES.md](FIRST-PRINCIPLES.md) section 13.3 name the same failures. A drift check fails when one list gains, loses, or rewords a bullet. |
| G3 | Claimed prompt fixtures exist. | A scan of live builds, skills, and versioned prompt fixtures fails when a banned retired label from [library/retired-labels.md](../library/retired-labels.md) appears, or when a prompt names the wrong act for a built-unit mismatch. |
| G4 | Numeric claims in first principles match checker output. | The binding-mutant count, support-trace count, and in-force note count printed by the suite match the counts written in [FIRST-PRINCIPLES.md](FIRST-PRINCIPLES.md) section 3.1. |
| G5 | Repository-maintenance agents have one procedure file. | `AGENTS.md` names `python3 tests/run.py`, the one-home rule, the archive ban, and the human-gate file list. |
| G6 | `main` accepts reviewed changes only. | GitHub branch protection on `main` requires a pull request, the `checks` job, and a reviewer who did not author the diff. Direct pushes fail. |
| G7 | A verification CLI writes an immutable run artifact. | One command runs the product and support fixtures against a simulated package and writes a result file that a later run cannot rewrite into a pass. |
| G8 | Unattended merges cannot change promises, scope notes, or human gates. | A path check fails a pull request that edits a human-gated file unless a named human review is present. |
| G9 | The specification suite remains the local and CI contract. | After every implementation pull request, `python3 tests/run.py` exits 0 on a clean tree, and the same command is the only required CI job unless a later plan revision adds a job. |

Baseline on `b999378`, for comparison after later work:

- `python3 tests/run.py` exits 0.
- Support evidence: 53 synthetic traces, 14 tickets, in `tests/fixtures/support/v1/`.
- Binding mutants: 19/19 caught by `environment-binding/binding_prototype.py`.
- Product fixtures: none.
- Pull requests in repository history: none.
- `main` protection: off.

## 2. Phased implementation roadmap

Each pull request is independent enough to review alone. Later pull requests can depend on earlier artifacts. No pull request in this roadmap activates an agent package, fills `rollout/agent-package.yaml`, or connects to a warehouse.

Implement in this order. Stop after any pull request if Dan wants a new review.

### PR 1 — Product fixtures, drift lock, retired-label scan, count lock

**Goals:** G1, G2, G3, G4, G9.

**Add:**

- `tests/fixtures/product/v1/` with case files and `traces.yaml`, in the same shape as `tests/fixtures/support/v1/`.
- `tests/check_product.py` that loads those cases and fails closed on a missing case, a wrong writer, a moved served snapshot, a stamp tool on a query-plane worker, a Metric Steward halt of gold promotion, or a retired label in a versioned prompt fixture.
- `tests/test_product.py` with mutation tests that prove the checker rejects those violations.
- A drift check, in `tests/test_documentation.py` or a new `tests/test_kernel_drift.py`, that compares the product evaluation bullets in `builds/product.md` with `docs/FIRST-PRINCIPLES.md` section 13.3.
- A retired-label scan of live `builds/`, `skills/`, and product prompt fixtures. Exact banned phrases only, for example `episodic memory` and unqualified `single source of truth`. Do not ban ordinary English words such as `close` or `write` without the qualifier rules already in `library/retired-labels.md`.
- A count lock that reads checker output and fails when `docs/FIRST-PRINCIPLES.md` section 3.1 states a stale number. Current stale claim: “Binding mutants catch 16 named failure modes.” The suite reports 19.

**Edit:**

- `tests/run.py` to run the new product checker.
- `docs/FIRST-PRINCIPLES.md` section 3.1 counts, and section 13.3 product evaluation list, so the drift lock can pass. Prefer one home: keep the full list in `builds/product.md` and make section 13.3 cite that list. If Dan wants both lists kept, both lists must match bullet for bullet.
- `README.md` “Run the checks” so the new command is named.

**Do not touch:**

- `library/` scope notes, except if a retired-label scan finds a live in-force file that writes a banned phrase as operating language. That edit is a human-gated scope-note change. Stop and ask.
- `rollout/agent-package.yaml`, `rollout/security.py`, environment templates, or archive files.
- GitHub branch protection.
- Live agents, warehouses, or identity providers.

**Human gate:** Editing `docs/FIRST-PRINCIPLES.md` section 13.3 or any in-force note requires Dan’s review. Fixture and checker code can be reviewed by a cold agent after that human review.

### PR 2 — AGENTS.md and cold-review guardrails

**Goals:** G5, G6, G8, G9.

**Add:**

- `AGENTS.md` at the repository root. Contents: run `python3 tests/run.py` before any claim of readiness. Follow the one-home rule in `docs/FIRST-PRINCIPLES.md` section 2.1. Do not copy `archive/`. Do not edit human-gated paths listed in section 4 of this plan. Do not treat this plan as a duty.
- `.github/CODEOWNERS` that names Dan as owner of `library/**/in-force/`, `docs/FIRST-PRINCIPLES.md`, `builds/`, and `library/data-eng/in-force/human-gate.md`.
- A CI path check, in `.github/workflows/checks.yml` or a second workflow, that fails when a pull request edits a human-gated path and the pull request lacks a review from the code owner.

**GitHub settings (human, outside the tree):**

- Protect `main`.
- Require a pull request.
- Require the `checks` status.
- Require one approving review from a person or agent that did not author the commits.
- Disallow force-push to `main`.

**Do not touch:**

- Product or support fixtures, except to keep `tests/run.py` green.
- Library meaning, builds’ seat tables, or skills’ act tables.
- Agent package activation.

**Human gate:** Dan applies branch protection. An agent must not claim G6 complete from repository files alone.

### PR 3 — Verification CLI and immutable run artifacts

**Goals:** G7, G9.

**Add:**

- `tools/verify_spec.py` (or `tests/verify_run.py`) that runs support traces, product fixtures, and the existing suite, then writes one artifact under a path such as `artifacts/verify/<revision>.json`.
- Artifact fields: git revision, command, exit code, fixture counts, failure list, timestamp. The writer refuses to overwrite an existing artifact for the same revision.
- A mutation test that edits a passing artifact to hide a failure and confirms the next verify run exits 1.
- README instructions for the command.

**Do not touch:**

- Live package activation.
- Warehouse connections.
- Human-gate lists.
- Support case contracts, unless a product fixture needs a shared helper already used by `tests/check_support.py`.

**Depends on:** PR 1 product fixtures.

### PR 4 — Intake and administration evaluation fixtures

**Goals:** extend G1 to the other two teams. G9.

**Add:**

- `tests/fixtures/intake/v1/` for the intake evaluation failures in `builds/intake.md`.
- Administration evaluation cases that are not already covered by `tests/fixtures/support/v1/`. Reuse support traces where the ticket path already encodes the failure.
- Checkers and mutation tests wired into `tests/run.py`.

**Do not touch:**

- Product fixtures from PR 1, except shared helpers.
- Runtime package files.

### PR 5 — Simulated package rehearsal harness

**Goals:** G7 on a disabled package. G9.

**Add:**

- A harness that loads a completed copy of `rollout/agent-package.yaml` in a temporary directory, keeps `initial_state: disabled`, and runs the hostile cases named in `rollout/security.md` against `rollout/security.py`.
- Recorded rehearsal artifacts for hostile-model denial, cross-tenant denial, duplicate action, stale authorization, and revoked lease.
- Mutation tests that enable a forbidden tool in the temporary package and confirm exit 1.

**Do not touch:**

- The blank `rollout/agent-package.yaml` in the live tree. It stays `FILL`.
- Any real credential, tenant, or warehouse.
- `initial_state: disabled`.

**Depends on:** PR 3 artifact writer, so each rehearsal leaves an immutable record.

### PR 6 — Durable reservation contract tests

**Goals:** tighten G7 for identity apply. G9.

**Add:**

- Tests that the `ReservationStore` contract in `rollout/security.md` holds for duplicate target, changed payload, in-flight replay, and uncertain provider outcome.
- A second store double that simulates two processes. `MemoryReservationStore` today coordinates only workers that share one instance.

**Do not touch:**

- Production identity providers.
- Administration runbook text, unless a test finds a contradiction. That contradiction is a human-gated build or scope-note change.

**Depends on:** PR 5, so rehearsal artifacts can cite the store double.

## 3. End-of-editing goal-to-test matrix

Run these tests after the matching pull requests land. Each row has a pass condition and a mutant. If the mutant still exits 0, the check failed closed in name only. Repair the check before any later pull request.

Setup for every local run, from the repository root:

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

### G1 — Product fixtures fail closed

**After:** PR 1.

**Command:**

```bash
python3 tests/check_product.py
python3 tests/run.py
```

**Pass condition:**

- `python3 tests/check_product.py` exits 0.
- Standard output names the product fixture count and `0 failures`.
- `python3 tests/run.py` exits 0 and prints `All repository checks passed.`
- The four acceptance cases exist: served snapshot moves. Query-plane worker receives the stamp tool. Metric Steward halts gold promotion. Versioned prompt contains a retired label.

**Mutant:**

1. Copy `tests/fixtures/product/v1/traces.yaml` to a temporary file.
2. In the served-snapshot case, change the recorded final state so the snapshot value moves.
3. Run `python3 tests/check_product.py --traces /tmp/product-traces-mutant.yaml`.
4. Pass condition for the mutant: exit code 1, and the diagnostic names the served-snapshot case.

Restore the original traces file. Confirm `python3 tests/check_product.py` exits 0 again.

### G2 — Evaluation lists stay aligned

**After:** PR 1.

**Command:**

```bash
python3 -m unittest tests.test_kernel_drift
```

If PR 1 places the check in `tests/test_documentation.py`, run:

```bash
python3 -m unittest tests.test_documentation
```

**Pass condition:** exit 0. The test reports that `builds/product.md` and `docs/FIRST-PRINCIPLES.md` section 13.3 name the same product evaluation failures.

**Mutant:**

1. Delete one evaluation bullet from `builds/product.md`.
2. Rerun the same unittest command.
3. Pass condition for the mutant: exit code 1, and the diagnostic names the missing bullet.

Restore the bullet. Confirm exit 0.

### G3 — Retired-label and wrong-act scan

**After:** PR 1.

**Command:**

```bash
python3 -m unittest tests.test_product
python3 tests/check_product.py
```

**Pass condition:** exit 0. Live `builds/` and `skills/` contain no banned retired phrase used as operating language. Product prompt fixtures contain no retired label. A built-unit mismatch names `unit repair` or `unit hold` as `skills/route-act.md` requires.

**Mutant A — retired label:**

1. Insert the phrase `episodic memory` into `builds/product.md` as an operating label.
2. Run `python3 tests/check_product.py`.
3. Pass condition for the mutant: exit code 1, diagnostic names `episodic memory` and `builds/product.md`.

**Mutant B — wrong act:**

1. In the product prompt fixture for a built-unit mismatch, name the act `rejection`.
2. Run `python3 tests/check_product.py`.
3. Pass condition for the mutant: exit code 1, diagnostic names the wrong act.

Restore both files. Confirm exit 0.

### G4 — Count lock

**After:** PR 1.

**Command:**

```bash
python3 tests/run.py
python3 -m unittest tests.test_kernel_drift
```

**Pass condition:** exit 0. The count lock reads `19` from binding-mutant output, `53` from support-trace output, and `134` from in-force files, and those numbers match `docs/FIRST-PRINCIPLES.md` section 3.1.

**Mutant:**

1. Edit `docs/FIRST-PRINCIPLES.md` so the mutant sentence again says `16 named failure modes`.
2. Run `python3 -m unittest tests.test_kernel_drift`.
3. Pass condition for the mutant: exit code 1, diagnostic names the stale count `16` and the checker count `19`.

Restore the sentence. Confirm exit 0.

### G5 — AGENTS.md procedure file

**After:** PR 2.

**Command:**

```bash
python3 -m unittest tests.test_documentation
python3 tests/run.py
test -f AGENTS.md
```

**Pass condition:**

- `AGENTS.md` exists.
- `python3 tests/run.py` exits 0.
- `AGENTS.md` contains the strings `python3 tests/run.py`, `archive/`, and `human-gate`.
- Local links in `AGENTS.md` resolve. PR 2 must add `AGENTS.md` to the document list in `tests/test_documentation.py` if that file is not already scanned.

**Mutant:**

1. Remove the line that names `python3 tests/run.py` from `AGENTS.md`.
2. Run the documentation or kernel test that PR 2 adds for required `AGENTS.md` strings.
3. Pass condition for the mutant: exit code 1.

Restore the line. Confirm exit 0.

### G6 — main accepts reviewed changes only

**After:** PR 2, and after Dan applies branch protection.

**Command:**

```bash
gh api repos/danrmonty/data-engineering-agent-team/branches/main --jq '{protected: .protected, protection: .protection}'
gh api repos/danrmonty/data-engineering-agent-team/branches/main/protection
```

**Pass condition:**

- `protected` is `true`.
- Required status checks include `checks`.
- Pull-request reviews are required.
- A dry-run or documented attempt to push a commit directly to `main` is rejected by GitHub.

**Mutant:**

1. Open a pull request that edits `README.md` with a one-line comment.
2. Attempt to merge with the `checks` job failing, or with no approving review.
3. Pass condition for the mutant: GitHub refuses the merge.

Close that probe pull request without merge. Do not leave a failing probe on `main`.

### G7 — Verification CLI and immutable artifacts

**After:** PR 3. Repeat after PR 5 for package rehearsal artifacts.

**Command:**

```bash
python3 tools/verify_spec.py --revision "$(git rev-parse HEAD)"
```

Use the path that PR 3 actually adds if the file name differs. The plan name is `tools/verify_spec.py`.

**Pass condition:**

- Exit 0.
- Artifact path `artifacts/verify/<revision>.json` exists.
- Artifact `exit_code` is 0.
- Artifact `revision` equals `git rev-parse HEAD`.
- A second run with the same revision exits 1 and refuses to overwrite the artifact. Or the second run exits 0 and leaves the artifact bytes unchanged. PR 3 must pick one rule and test it. Prefer refuse-to-overwrite.

**Mutant:**

1. Run the verify command on a clean tree and keep the artifact.
2. Edit the artifact so a recorded failure becomes a pass.
3. Run the verify command again for the same revision.
4. Pass condition for the mutant: exit code 1, diagnostic names artifact rewrite or digest mismatch.

Delete the mutant artifact. Confirm a clean verify run.

### G8 — Human-gated paths require human review

**After:** PR 2.

**Command:**

```bash
python3 -m unittest tests.test_human_gates
```

PR 2 adds this test, or an equivalent CI script. The test reads the pull-request file list in CI. Locally, it accepts `--files` with a path list.

**Pass condition:** exit 0 when the changed-file list contains only fixtures, checkers, tests, and `AGENTS.md`.

**Mutant:**

1. Run the gate check with `--files library/data-eng/in-force/human-gate.md`.
2. Pass condition for the mutant: exit code 1, diagnostic names `human-gate.md` and `human review required`.

Repeat the mutant with `library/data-eng/in-force/promise.md` and `docs/FIRST-PRINCIPLES.md`. Each run exits 1.

### G9 — Suite remains the contract

**After:** every implementation pull request.

**Command:**

```bash
python3 tests/run.py
```

**Pass condition:** exit 0. Standard output ends with `All repository checks passed.` GitHub Actions job `checks` on the pull request concludes `success`.

**Mutant:**

1. Break one local Markdown link in `README.md`, for example point a link at `missing-plan-target.md`.
2. Run `python3 tests/run.py`.
3. Pass condition for the mutant: exit code 1, and `tests/test_documentation.py` reports the missing target.

Restore `README.md`. Confirm exit 0.

This mutant already works on `b999378`. Later pull requests must keep it working.

## 4. Human gates and non-goals

### What unattended agents can merge

After G6 is in force, an unattended agent can open a pull request and, after cold review plus green `checks`, merge a change that stays inside this list:

- `tests/` fixtures, traces, checkers, and mutation tests.
- `library/check_coverage.py`, `environments/templates/check_templates.py`, `environment-binding/binding_prototype.py`, and `rollout/*.py` checker or helper code, when the change adds a failing mutant or repairs a false diagnostic.
- `tests/run.py` and `.github/workflows/checks.yml`, when the change wires a new checker that already has a mutant.
- `AGENTS.md` procedure text that restates an existing check command.
- Count-lock repairs that copy a number from checker output into `docs/FIRST-PRINCIPLES.md` section 3.1, after Dan has approved the count-lock design in PR 1.

Cold review means a second agent or person who did not write the diff. The fixture worker rule in the product build applies here: a failure stays a failure. The author must not rewrite a failing check into a pass.

### What always requires human review

Dan, or the named owner in the live builds, reviews every change to these paths before merge:

- `docs/FIRST-PRINCIPLES.md`
- `library/**/in-force/*.md`
- `library/retired-labels.md`
- `library/support/conflicts.md`
- `builds/*.md`
- `skills/*.md`
- `library/data-eng/in-force/human-gate.md`
- `library/data-eng/in-force/promise.md`
- `library/data-eng/in-force/promise-change.md`
- `library/support/in-force/administration-decision.md`
- `rollout/security.md`
- `rollout/agent-package.yaml`
- Any filled environment record under a future environment directory

These subjects stay human-owned even when the file path looks like a test:

- Published grain, metric binding, served-snapshot movement, architecture standards, consumer commitments, SLO or error-budget changes, scale-cliff acceptance, gold promotion, schema evolution, and published-surface replay. The list is `library/data-eng/in-force/human-gate.md`.
- Metric meaning and glossary certification. Those stay with the governance peer.
- Credential scope for product workers other than the natural-language agent. That assignment stays open.
- Activation of an agent package. `initial_state` stays `disabled` until the handoff review names builder, operator, disable path, and recovery owner.
- Branch protection settings on GitHub.

An unattended loop can propose a patch to a human-gated file. It must not merge that patch.

### Non-goals

This plan does not:

- Implement any checker, fixture, workflow, or `AGENTS.md` in the pull request that adds this file.
- Start agents, submit tickets, connect to a warehouse, or change access.
- Choose an engine, warehouse, orchestrator, ticket tool, or paging tool.
- Invent numeric SLO targets, retention days, cost limits, or row limits.
- Staff a feature store, online inference, or MLOps crew.
- Merge the governance peer or the data-science peer into this repository.
- Treat the 40-station map in `skills/cover-use-case.md` as a release gate.
- Copy duties from `archive/`.
- Replace human owners with agent supervisors.

## 5. Review notes for Dan

Approve, amend, or reject this plan before any implementation pull request.

Decisions that change later pull requests:

1. For G2, keep one product evaluation list in `builds/product.md`, or keep two matching lists.
2. For G6, name the cold reviewer: a second agent, a person, or both.
3. For G7, pick refuse-to-overwrite or byte-identical rerun for artifacts.
4. Confirm that PR 1 can edit `docs/FIRST-PRINCIPLES.md` counts and section 13.3 under your review.

Until those decisions land, later agents must not start PR 1.

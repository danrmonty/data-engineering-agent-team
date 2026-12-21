# 001 — Repository clarity and reliability

**Status:** Implemented and verified locally · **Review and execution:** 2026-12-18

The goal is a specification that gives one outcome for each request. The repository checks must detect changes that break those outcomes.

This plan covers the specification, the Python prototypes, and their tests. It does not select an agent framework or authorize production changes.

## Execution record

Run `python3 tests/run.py` from the repository root. The [contributor guide](../README.md#run-the-checks) lists the prerequisites. Each section below records the evidence for its checklist.

The migration is staged separately from the implementation. No commit or push was part of this run. The local suite uses synthetic action traces. It does not establish live agent behavior or a hosted CI result.

## Baseline

The working tree passed all three checks during the review. The vocabulary check covered 583 unique product terms and 76 support terms. The binding prototype caught all 14 built-in mutations. The template check found 88 empty slots.

Run these commands from the repository root with Python 3 and PyYAML:

```bash
python3 library/check_coverage.py
python3 environment-binding/binding_prototype.py
python3 environments/templates/check_templates.py
```

Run this negative test separately:

```bash
python3 environments/templates/check_templates.py --dir environments/templates
```

The first three commands must exit with code `0`. The negative test must list the remaining `FILL` slots and exit with code `2`. The counts describe the review snapshot. They are not permanent limits.

## 0. Keep the library migration complete

**Priority:** Before the next commit. **Responsible:** Repository maintainer.

The staged snapshot moved 128 files. Its registry still referenced missing paths in 714 of 741 rows. The working tree contained the updated paths.

- [x] Compare `git status --short` with `git diff --cached --stat`.
- [x] Include the related moves, registries, term lists, scope notes, skills, build documents, and checker changes in the same migration.
- [x] Exclude unrelated local changes.
- [x] Export the proposed Git index to an empty temporary directory with `git checkout-index --all --prefix=<absolute-directory>/`.
- [x] Run the baseline commands from the exported directory.

**Evidence:** The complete migration includes 176 files. The separate index export passed with exit codes `0`, `0`, `0`, `2`. All 870 registry destinations resolved.

## 1. Resolve conflicting instructions

**Priority:** High. **Depends on:** 0. **Decision owners:** Administration owner and data product owner, within their existing duties.

- [x] **Membership:** In [route-seam](../skills/route-seam.md#membership-requests), separate wider access from requests under existing rules.
- [x] For existing rules, evaluate the named group and eligible alternatives before the failed-clause reply.
- [x] Cover a matching alternative, inconsistent group record, genuine miss, and wider request in [ticket 2](../tests/fixtures/support/v1/02.yaml).
- [x] **Metric citations:** Separate the selected metric from rejected candidates in [bind-metric](../skills/bind-metric.md) and [support-tier](../library/support/in-force/support-tier.md).
- [x] Record the decision on rejected IDs: internal research record only. See `T06-one` and `T08-one`.
- [x] **Group hygiene:** Reconcile the [runbook](../library/support/in-force/runbook.md) with the permitted actions in [fulfillment](../library/in-force/fulfillment.md).
- [x] Record the explicit decision: only the ticket worker can disable an unmarked group under the published hygiene runbook. See `T01-hygiene`.
- [x] Update both build documents, affected scope notes, skills, and evaluation examples together.

**Evidence:** The requester selected both policies during execution. The [support tests](../tests/test_support.py) reject a leaked candidate ID, a missing fulfillment detail, and a prohibited write.

## 2. Reject inconsistent environment records

**Priority:** High. **Depends on:** 0. **Files:** [Binding prototype](../environment-binding/binding_prototype.py) and [template checker](../environments/templates/check_templates.py).

- [x] Create a valid set of filled records in a temporary directory.
- [x] Add one failing test per defect before you change the validator.
- [x] Require a nonempty environment ID and revision on each record, including the separate layout proposal.
- [x] Compare each ID with the identity body. Compare all revisions across records.
- [x] Compare every connection dialect with the identity and SQL standards.
- [x] Validate each section against its designated writer and required fields.
- [x] Reject a missing `row_limit` before the query code reads it.
- [x] Require a Boolean `released` field. Include only gold objects with `released is True` in the query results.
- [x] Report the file, field, and reason for each invalid record.

**Evidence:** The [binding tests](../tests/test_binding.py) pass. The filled directory exits `0`. Invalid variants exit `1` with field diagnostics. The string `"false"` fails validation. Boolean `false` passes validation but excludes the object. The original 14 mutations still fail as intended.

## 3. Verify registry destinations

**Priority:** High. **Depends on:** 0. **Files:** [Coverage checker](../library/check_coverage.py), [product registry](../library/registry.md), and [support registry](../library/support/registry.md).

- [x] Define the lookup rules for capitalization, aliases, and retired labels in [resolve-label](../skills/resolve-label.md).
- [x] Resolve `Episodic memory` and `episodic memory` without losing the source term or its required rewrite.
- [x] Compare each registry destination and status with its vocabulary entry.
- [x] Preserve explicit redirects from support terms to shared or product definitions.
- [x] Verify each recognized heading in its target file.
- [x] Add isolated tests for a wrong existing file, missing heading, incorrect status, and ambiguous capitalization.

**Evidence:** The [registry tests](../tests/test_registry.py) accept valid redirects and reject `access group` → `metric.md` and nonexistent headings. The diagnostics identify the label and destination.

## 4. Add a contributor entry point

**Priority:** Medium. **Depends on:** 1–3.

- [x] Create `README.md` at the repository root.
- [x] Explain which parts are specifications, which are runnable prototypes, and which require an external runtime.
- [x] Link both build documents, the library, skills, environment templates, and this plan.
- [x] Explain who defines meanings, assigns duties, performs procedures, and supplies environment facts.
- [x] Document the prerequisites, baseline commands, and expected exit codes.
- [x] Walk through ticket 2 from the initial request to the final support reply.

**Evidence:** The [walkthrough](../README.md#example-a-department-needs-access) identifies the owner, writer, and closing evidence. `python3 tests/check_support.py --case T02-wider-approved` passed.

## 5. Make the 14 support tickets executable

**Priority:** High. **Depends on:** 1. This task can start before task 4.

- [x] Create [versioned cases](../tests/fixtures/support/v1/) for all [14 tickets](../data-administration-build.current.md#illustrative-tickets).
- [x] Give each branch a stable ID, including tickets 2, 5, 10, and 14.
- [x] Record the input, initial state, responsible seat, action, permitted writes, prohibited writes, evidence IDs, and final state.
- [x] Compare each case with the [product handoffs](../data-agent-build.current.md#illustrative-handoffs).
- [x] Build a [local runner](../tests/check_support.py) that compares an actual action trace with the expected outcome.
- [x] Keep [synthetic traces](../tests/fixtures/support/v1/traces.yaml) separate from the expected outcomes.
- [x] Record traces as named events. A case file must fail when it is supplied as a trace.
- [x] Check each case against the written ticket in [support_spec.py](../tests/support_spec.py).
- [x] Add invalid traces for a premature close, a wrong writer, missing evidence, and a second packet return.

**Evidence:** The runner passed all 14 tickets. The case checker rejected a miss that added a handoff and a reply that cited a rejected metric ID. A copied case file failed as a trace. Each invalid trace in the [negative tests](../tests/test_support.py) failed for the expected reason. Diagnostics include the branch ID.

## 6. Automate the checks

**Priority:** Medium. **Depends on:** 2–5.

- [x] Declare PyYAML in [requirements.txt](../requirements.txt). The test framework is Python's `unittest`.
- [x] Add [one local command](../tests/run.py) for the baseline, negative tests, and ticket cases.
- [x] Add a [continuous integration workflow](../.github/workflows/checks.yml) for pull requests and changes to `main`.
- [x] Use the same command locally and in continuous integration.
- [x] Update the root README with the installation and test commands.

**Evidence:** A clean Git export passed in a fresh virtual environment. A wrong registry target and a wrong trace writer each made the suite exit `1`. The blank directory produced exit `2` and `FILL` diagnostics.

## 7. Remove duplicate policy text

**Priority:** Medium. **Depends on:** 6.

- [x] Keep definitions and local constraints in `library/`.
- [x] Keep duties and decision rights in the two build documents.
- [x] Keep ordered procedures in `skills/` and environment facts in `environments/`.
- [x] Replace duplicate rules with links to the authoritative sections.
- [x] Retain illustrative tickets and link them to their fixture IDs.
- [x] Run the full suite after each group of edits.

**Evidence:** The builds link to the [skill triggers](../skills/README.md), [shared names](../library/support/conflicts.md), and scope notes. The [documentation test](../tests/test_documentation.py) verifies local Markdown links and headings. The ticket traces cover both policy decisions.

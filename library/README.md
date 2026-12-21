# Vocabulary library

The [product registry](registry.md) lists [data engineering](data-eng/) and [shared](in-force/) terms. The [support registry](support/registry.md) lists [support](support/) terms. Agents use [Resolve a label](../skills/resolve-label.md) before a plan, record, prompt, or tool call.

## Two statuses

**In force.** A term that a build document uses as a duty, a gate, a write, or a banned synonym. Data-eng files are `library/data-eng/in-force/<id>.md`. Support files are `library/support/in-force/<id>.md`. Shared notes, including the [Intake Coordinator](in-force/intake-coordinator.md), use `library/in-force/<id>.md`. The scope note is the local meaning. Inside these organizations, the scope note overrides the industry paragraph.

**Recognized.** A term from a term list that an agent can need to understand. A recognized term does not by itself create a seat, a gate, or a write. Data-eng entries live in `library/data-eng/recognized/<facet>.md`. Support entries live in `library/support/recognized/<facet>.md`. A recognized note both teams use would live in `library/recognized/<facet>.md`. None does today. Engine names, tool names, and modeling alternatives live in the data-eng recognized files on purpose.

## Precedence

1. The in-force scope note defines the local meaning. The industry definition applies only where that note is silent.
2. The [intake build](../builds/intake.md), [product build](../builds/product.md) and [administration build](../builds/administration.md) assign duties. Neither a recognized term nor a skill assigns a seat.
3. If a build document or skill conflicts with a scope note, stop the affected action. Delivery teams record the conflict on the blackboard. Intake flags the conflict in the plan for the responsible owner. The data product owner corrects scope notes, skills or the product build. The administration owner corrects the administration build.
4. For registry disagreements and retired names, follow [Resolve a label](../skills/resolve-label.md). The [resolved names](support/conflicts.md) explain the decisions. Do not infer a third meaning.

## File shape

An in-force file uses YAML front matter and four sections.

The front matter keys are `id`, `label`, `status`, `aliases`, `retired_aliases`, `source_terms`, and `distinguishes`.

The four sections are Definition, Scope in this org, Not this term, and Source.

Definition is the industry consensus, in paraphrase. Scope is the rule in this organization. Source names the work that the definition follows. Source is not a quotation.

A recognized entry starts with a heading and YAML metadata: `id`, `status`, and `source_terms`. A blank line separates the metadata from the definition. The entry ends with a Source line.

An optional `redirect` names the ID of the canonical definition. The original entry still owns the source term. The registry uses the destination's status and exact file or heading. A redirect cannot point to another redirect.

## What this library does not do

The library does not staff a feature store. It does not choose Kafka or a warehouse. It does not add a seat because a word appears on a source list. Those lists are inventories.

## Validate the registries

Install PyYAML with the [repository setup instructions](../README.md#run-the-checks). From the repository root, run `python3 library/check_coverage.py`.

The checker verifies references, not the meaning of the prose. Exit `0` means these checks passed:

- Each bullet in `terms/term-list-data-engineering.md` and `terms/term-list-ai-agent-team.md` is owned by exactly one data-eng or shared entry.
- Each bullet in `terms/term-list-on-call-support.md` is owned by exactly one support entry, and by no data-eng or shared entry.
- Each `id` is unique across the registries and both statuses.
- Each in-force file has the required front matter keys and the four sections.
- Each registry row has the expected status and destination. A recognized destination includes its exact heading.
- After case folding, all matches agree on status, file path, and exact heading. A conflict record cannot make an ambiguous lookup pass.

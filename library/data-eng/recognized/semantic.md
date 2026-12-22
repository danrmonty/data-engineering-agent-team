# semantic

Recognized terms. They do not create a seat, a human gate, or a write. An in-force scope note wins where the same idea is also defined there.

## Headless BI

id: headless-bi
status: recognized
source_terms:
  - "Headless BI"

Headless BI serves a semantic layer to many tools through an API. The metrics are not locked inside one dashboard product.

The Metric Steward services it. It is not a second metric store.

Source: Headless-BI product category.

## Business Glossary

id: business-glossary
status: recognized
source_terms:
  - "Business Glossary"

A business glossary defines business terms in words a domain expert accepts, and links them to the data that carries them.

The governance peer holds the approved glossary. The Metric Steward serves the approved copy and cites its `approved_id`. A bootstrap copy may stand under `skills/serve-definition.md`. The natural-language agent can read it.

Source: DAMA and catalog products.

## Progressive complexity

id: progressive-complexity
status: recognized
source_terms:
  - "Progressive complexity"

Progressive complexity presents a simple certified asset first and reveals joins, grains, and filters only as the user goes deeper.

Personas stay distinct. Depth does not invent a new metric.

Source: Analytics-engineering practice.

## Modular SQL modeling

id: modular-sql-modeling
status: recognized
source_terms:
  - "Modular SQL modeling"

Modular SQL splits transformations into small models with explicit inputs, instead of one long script.

The Analytics Engineer’s standard.

Source: dbt style guides.

## dbt-style transformation workflows

id: dbt-style-transformation-workflows
status: recognized
source_terms:
  - "dbt-style transformation workflows"

A dbt-style workflow is versioned SQL models, tests, documentation, and a graph of refs, built in the warehouse. In this org that graph is a pipeline DAG.

A way to implement functional transforms. The tool is a parameter.

Source: dbt.

## Version-controlled analytics code

id: version-controlled-analytics-code
status: recognized
source_terms:
  - "Version-controlled analytics code"

Version-controlled analytics code stores models and tests in git or an equivalent, so a change is reviewable and reversible.

Required. It is part of reproducibility.

Source: Analytics engineering.

## Refactors and incremental model design

id: refactors-and-incremental-model-design
status: recognized
source_terms:
  - "Refactors and incremental model design"

A refactor changes the shape of a model. The metric meaning stays the same. Incremental design chooses which slices are recomputed.

A refactor that changes grain, lateness, or the approved metric definition is a break, not a refactor.

Source: dbt and analytics engineering.

## Derived Metrics

id: derived-metrics
status: recognized
source_terms:
  - "Derived Metrics"

A derived metric is computed from other governed metrics, not from raw columns chosen in the moment.

It has its own metric id and definition. It is not an insight.

Source: Semantic-layer practice.

## Compound Metrics

id: compound-metrics
status: recognized
source_terms:
  - "Compound Metrics"

A compound metric combines measures, often as a ratio or a weighted sum, under one definition.

The filters and the numerator and denominator are part of the definition. A quarantine that shrinks only the denominator while the stamp says fresh is a break.

Source: Semantic-layer practice.

## Rolling Windows

id: rolling-windows
status: recognized
source_terms:
  - "Rolling Windows"

A rolling window aggregates a fixed lookback that moves with time, such as the last 28 days.

The window is part of the metric definition and of the answer shape.

Source: BI and metric practice.

## Period-over-Period

id: period-over-period
status: recognized
source_terms:
  - "Period-over-Period"

Period-over-period compares a metric to the prior comparable period. Both sides need the same grain and the same definition.

The report worker can emit it from served snapshots. It is not a new grain.

Source: BI practice.

## Cohort Analysis

id: cohort-analysis
status: recognized
source_terms:
  - "Cohort Analysis"

Cohort analysis groups entities by a shared start event and follows them forward.

A metric family. It does not appear until a consumer needs it. It still needs a grain and a metric id.

Source: Product analytics.

## Funnel Analysis

id: funnel-analysis
status: recognized
source_terms:
  - "Funnel Analysis"

Funnel analysis counts how many entities reach each step of a process, and where they drop.

Same rule as cohort: a defined metric, or it is not published.

Source: Product analytics.

## Retention

id: retention
status: recognized
source_terms:
  - "Retention"

Retention is the share of a cohort still active after a stated interval.

A governed metric when a consumer exists. Not an ad-hoc ratio.

Source: Product analytics.

## Churn

id: churn
status: recognized
source_terms:
  - "Churn"

Churn is the share of entities that end a relationship in a window. The definition of “end” is the whole metric.

Changing what counts as churn is a human gate.

Source: Subscription analytics.

## LTV

id: ltv
status: recognized
source_terms:
  - "LTV"

Lifetime value is an estimate of the future or cumulative contribution of a customer. The formula, the horizon, and the discount are the definition.

Not published without a metric id. An insight block can discuss it. The block is not the number.

Source: Customer analytics.

## Attribution Models

id: attribution-models
status: recognized
source_terms:
  - "Attribution Models"

An attribution model assigns credit for an outcome across earlier touchpoints. Different models produce different numbers from the same events.

Which model a named metric uses is a human gate.

Source: Marketing analytics.

## Self-service BI

id: self-service-bi
status: recognized
source_terms:
  - "Self-service BI"

Self-service BI lets a non-engineer explore governed data in a tool, within permissions, without a new pipeline for each question.

It reads the semantic layer. It does not create metrics.

Source: BI practice.

## Ad-hoc Analysis

id: ad-hoc-analysis
status: recognized
source_terms:
  - "Ad-hoc Analysis"

Ad-hoc analysis is an unscheduled investigation. It is allowed to be exploratory and not allowed to publish a second official number.

The analyst persona. Results that become official go through the metric store.

Source: Analyst practice.

## Exploratory Data Analysis (EDA)

id: exploratory-data-analysis-eda
status: recognized
source_terms:
  - "Exploratory Data Analysis (EDA)"

Exploratory data analysis looks at distributions and outliers to form a hypothesis, before a confirmatory definition.

Not a published metric.

Source: Tukey’s exploratory data analysis.

## Business Intelligence

id: business-intelligence
status: recognized
source_terms:
  - "Business Intelligence"

Business intelligence is the practice. It turns warehouse data into regular reports and dashboards for decisions.

Reports come from the metric store and served snapshots.

Source: The BI field.

## Dashboarding

id: dashboarding
status: recognized
source_terms:
  - "Dashboarding"

A dashboard is a fixed visual arrangement of metrics. It is a consumer of definitions, not a place to invent them.

Personas stay distinct on the page.

Source: BI practice.

## Drill-down / Drill-through

id: drill-down-drill-through
status: recognized
source_terms:
  - "Drill-down / Drill-through"

Drill-down moves from a summary grain to a finer grain. Drill-through opens the underlying rows. Both require the finer grain to exist and to be permitted.

Steward playback includes analyst drill-down. The finer grain is not a second official total.

Source: OLAP practice.

## Cross-filtering

id: cross-filtering
status: recognized
source_terms:
  - "Cross-filtering"

Cross-filtering applies a selection in one visual to the others on the page.

It must not mix grains into one unlabeled total.

Source: BI tools.

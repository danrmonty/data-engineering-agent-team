# ontology

Recognized terms. They do not create a seat, a human gate, or a write. An in-force scope note wins where the same idea is also defined there.

## Ontology

id: ontology
status: recognized
source_terms:
  - "Ontology"

An ontology is a formal account of the concepts in a domain, their properties, and the relations that must hold. It is stricter than a glossary.

The metric ontology is the governed slice the Steward keeps. A general ontology is not a second metric store.

Source: Gruber’s definition of an ontology as a specification of a conceptualization. W3C OWL practice.

## Taxonomy

id: taxonomy
status: recognized
source_terms:
  - "Taxonomy"

A taxonomy is a hierarchy of broader and narrower terms. It does not by itself state the rules an ontology states.

Source: ANSI/NISO Z39.19.

## Knowledge Graph

id: knowledge-graph
status: recognized
source_terms:
  - "Knowledge Graph"

A knowledge graph stores entities and typed relationships as a graph, so questions can follow edges rather than only join tables.

Not required for publish. The star schema remains the gold-layer shape.

Source: Industry knowledge-graph practice.

## Graph Schema

id: graph-schema
status: recognized
source_terms:
  - "Graph Schema"

A graph schema names the node types, edge types, and properties a knowledge graph is allowed to contain.

Source: Property-graph practice.

## RDF

id: rdf
status: recognized
source_terms:
  - "RDF"

RDF represents statements as subject, predicate, and object triples, and is the W3C model under OWL and SPARQL.

Source: W3C RDF.

## SPARQL

id: sparql
status: recognized
source_terms:
  - "SPARQL"

SPARQL is the query language for RDF graphs.

Source: W3C SPARQL.

## Property Graphs (Cypher, Gremlin)

id: property-graphs-cypher-gremlin
status: recognized
source_terms:
  - "Property Graphs (Cypher, Gremlin)"

A property graph stores nodes and edges that can both carry properties. Cypher and Gremlin are two query languages for that model.

Source: openCypher and Apache TinkerPop.

## Ontology Alignment

id: ontology-alignment
status: recognized
source_terms:
  - "Ontology Alignment"

Ontology alignment maps concepts in one ontology onto concepts in another when two domains name the same thing differently.

Shared conformed dimensions are the alignment this org actually enforces.

Source: Ontology-matching research.

## Semantic Web Standards

id: semantic-web-standards
status: recognized
source_terms:
  - "Semantic Web Standards"

Semantic Web standards are the W3C stack: RDF, OWL, SKOS, and SPARQL.

Source: W3C.

## Domain Ontologies

id: domain-ontologies
status: recognized
source_terms:
  - "Domain Ontologies"

A domain ontology formalizes one business area, such as orders or care, rather than all of knowledge.

The domain boundary says what this org is accountable for. It is not required to publish an OWL file.

Source: Ontology engineering.

## Upper Ontologies

id: upper-ontologies
status: recognized
source_terms:
  - "Upper Ontologies"

An upper ontology defines very general categories (event, agent, place) that domain ontologies specialize.

Source: BFO, DOLCE, and similar systems.

## Feature Ontology

id: feature-ontology
status: recognized
source_terms:
  - "Feature Ontology"

A feature ontology names feature concepts and their relations for machine-learning features.

Out of scope with the feature store.

Source: Applied ontology for features.

## Metric Ontology

id: metric-ontology
status: recognized
source_terms:
  - "Metric Ontology"

A metric ontology names metrics, their grain, their dimensions, and the relations among them, so a question can be mapped to a metric id.

The governance peer holds the approved metric meaning. The Metric Steward serves the ontology of those approved ids. Natural-language agents use it. They do not extend it in an answer.

Source: Semantic-layer and ontology practice.

## Data Product Ontology

id: data-product-ontology
status: recognized
source_terms:
  - "Data Product Ontology"

A data product ontology names products, owners, ports, and contracts so a catalog can treat products as entities.

Useful for the catalog. After the owner approves a release, the Release worker registers the product.

Source: Data-mesh vocabulary work.

## Canonical Data Models

id: canonical-data-models
status: recognized
source_terms:
  - "Canonical Data Models"

A canonical data model is one enterprise-wide schema that every system maps into. It often becomes a bottleneck.

Not the plan. Conformed dimensions are the shared pieces. Service-owned facts stay in the domain.

Source: Enterprise integration.

## Metadata Graphs

id: metadata-graphs
status: recognized
source_terms:
  - "Metadata Graphs"

A metadata graph connects assets, owners, terms, and lineage as nodes and edges.

The blackboard holds the slices this org writes. The catalog can display them.

Source: Data catalogs.

## Active Metadata

id: active-metadata
status: recognized
source_terms:
  - "Active Metadata"

Active metadata is metadata that drives an action, such as a block on a broken contract, rather than a description someone can read.

Quality gates and contracts are the active metadata this org runs.

Source: Gartner’s active-metadata usage.

## Data Catalog (Alation, Collibra, DataHub, Amundsen)

id: data-catalog-alation-collibra-datahub-amundsen
status: recognized
source_terms:
  - "Data Catalog (Alation, Collibra, DataHub, Amundsen)"

A data catalog inventories assets, owners, terms, and often lineage. Alation, Collibra, DataHub, and Amundsen are four products.

The platform can provide one. After the owner approves a release, the Release worker registers this domain’s product in it.

Source: Those products.

## Business Glossary Integration

id: business-glossary-integration
status: recognized
source_terms:
  - "Business Glossary Integration"

Glossary integration links glossary terms to columns, metrics, and catalog entries so the word and the field stay attached.

The approved glossary from the governance peer is the source. Integration does not create a second definition.

Source: Catalog products.

## Search over Metadata

id: search-over-metadata
status: recognized
source_terms:
  - "Search over Metadata"

Search over metadata finds tables and terms by name and description. The search does not scan business data.

Source: Catalog search.

## Semantic Search over Data Assets

id: semantic-search-over-data-assets
status: recognized
source_terms:
  - "Semantic Search over Data Assets"

Semantic search ranks assets through embedding similarity to a question, not only through a keyword.

A discovery aid. The answer still has to bind to a metric id.

Source: Catalog and RAG practice.

## Entity Resolution

id: entity-resolution
status: recognized
source_terms:
  - "Entity Resolution"

Entity resolution decides which records are the same real-world entity when keys do not match.

Not an unattended merge. Exact keys on published facts stay contract tests.

Source: Record-linkage literature.

## Entity Linking

id: entity-linking
status: recognized
source_terms:
  - "Entity Linking"

Entity linking maps a mention in text to a canonical entity id.

The natural-language agent links to metric ids and conformed keys. It does not mint entities.

Source: NLP and knowledge graphs.

## Semantic Parsing

id: semantic-parsing
status: recognized
source_terms:
  - "Semantic Parsing"

Semantic parsing maps language onto a formal meaning, such as a query or a logical form. The source list names it twice. It is one idea.

Text-to-SQL is the instance this org runs.

Source: NLP.

## Intent Classification for Queries

id: intent-classification-for-queries
status: recognized
source_terms:
  - "Intent Classification for Queries"

Intent classification labels a question as a metric lookup, a comparison, a definition request, or something the agent must refuse.

The natural-language worker does this before SQL. Two metric intents become a human gate, not a blend.

Source: Conversational analytics.

## Ambiguity Resolution in NL Queries

id: ambiguity-resolution-in-nl-queries
status: recognized
source_terms:
  - "Ambiguity Resolution in NL Queries"

Ambiguity resolution picks among readings of a question, or asks a clarifying question when more than one metric or grain fits.

If it does not resolve to one metric, the executive answer is a human gate.

Source: Text-to-SQL systems.

## Context-aware Query Rewriting

id: context-aware-query-rewriting
status: recognized
source_terms:
  - "Context-aware Query Rewriting"

Context-aware rewriting uses the conversation or the user’s filters to turn a follow-up into a full query.

The rewritten query still has to match one metric definition.

Source: Conversational BI.

## Intent Understanding

id: intent-understanding
status: recognized
source_terms:
  - "Intent Understanding"

Intent understanding is the broader task. It decides what the user tries to do. Intent classification is the labeled form of that task.

Same rule as intent classification.

Source: Dialogue systems.

## Context Window Management for Schema

id: context-window-management-for-schema
status: recognized
source_terms:
  - "Context Window Management for Schema"

Context-window management chooses which tables and columns fit in the model’s prompt. A dropped join key silently changes the query.

A schema the agent can no longer link is a Platform playback cliff, not a reason to guess.

Source: Text-to-SQL practice.

## Schema Linking

id: schema-linking
status: recognized
source_terms:
  - "Schema Linking"

Schema linking maps words in a question to tables and columns.

Failure at scale is a cliff. The agent does not invent a column.

Source: Text-to-SQL research.

## Column Description Enrichment

id: column-description-enrichment
status: recognized
source_terms:
  - "Column Description Enrichment"

Column description enrichment adds text to a column so a model can link natural language to it. The text has to match the real definition.

Enrichment that contradicts the glossary is a defect.

Source: Text-to-SQL practice.

## Few-shot Examples for Query Generation

id: few-shot-examples-for-query-generation
status: recognized
source_terms:
  - "Few-shot Examples for Query Generation"

Few-shot examples are question-and-SQL pairs included in the prompt so the model imitates them.

Examples must use the governed metric. A few-shot that teaches a second formula is a broken prompt.

Source: In-context learning.

## Chain-of-Thought for Data Reasoning

id: chain-of-thought-for-data-reasoning
status: recognized
source_terms:
  - "Chain-of-Thought for Data Reasoning"

Chain-of-thought asks the model to write intermediate steps before the answer. Those steps are not the governed number.

Any arithmetic that matters is in the metric SQL. The prose is an insight block or it is omitted.

Source: Wei et al. on chain-of-thought prompting.

## Agent Workflows for Data Analysis

id: agent-workflows-for-data-analysis
status: recognized
source_terms:
  - "Agent Workflows for Data Analysis"

An agent workflow for analysis chains tools: look up a metric, query, check freshness, and answer. The chain is not free to add a metric.

The natural-language worker is that workflow, on the query plane, with the answer shape.

Source: Data-agent practice.

## Multi-agent Data Pipelines

id: multi-agent-data-pipelines
status: recognized
source_terms:
  - "Multi-agent Data Pipelines"

A multi-agent data pipeline assigns pipeline steps to different agents. It is an implementation of a pipeline DAG, not a new architecture, and not an agent DAG.

This org’s pipeline is the standing seats and spawned workers, not a peer mesh.

Source: Current agent experiments.

## Data Agent Memory

id: data-agent-memory
status: recognized
source_terms:
  - "Data Agent Memory"

Data-agent memory is what a data agent retains between questions: schema notes, prior filters, or retrieved docs.

Short-term memory is the in-flight question. The blackboard is the team’s long-term memory. A private memory does not override the metric store.

Source: Data-agent designs.

## Visualization Generation from Queries

id: visualization-generation-from-queries
status: recognized
source_terms:
  - "Visualization Generation from Queries"

Visualization generation picks a chart for a query result. The chart encodes the same grain and metric, or it misleads.

Optional. It does not replace the answer shape.

Source: BI assistants.

## Causal Inference Support

id: causal-inference-support
status: recognized
source_terms:
  - "Causal Inference Support"

Causal inference estimates the effect of an intervention, not a correlation. It needs an explicit assumption set.

If offered, it sits in the insight block and names its assumptions. It is not a governed metric.

Source: Pearl and the applied causal-inference literature.

## Counterfactual Generation

id: counterfactual-generation
status: recognized
source_terms:
  - "Counterfactual Generation"

A counterfactual states what happens under a different condition. It is an argument. It is not a measurement, unless the model and the assumptions are themselves governed.

Insight block only.

Source: Causal inference.

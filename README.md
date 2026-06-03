# Myth-GraphRAG

> Knowledge Graph-Augmented Retrieval for Literary Question Answering

MythGraphRAG is a research project exploring how **knowledge graphs** can improve question answering over literary texts. Using Homer's *The Odyssey* as the knowledge source, it constructs a graph-based representation of characters, locations, events, and relationships — then benchmarks multiple retrieval strategies for narrative understanding.

---

## Table of Contents

- [Overview](#overview)
- [Architecture](#architecture)
- [Retrieval Methods](#retrieval-methods)
- [Evaluation](#evaluation)
- [Tech Stack](#tech-stack)

---

## Overview

Three retrieval approaches are implemented and compared:

| Method | Description |
|---|---|
| **BaseRAG** | Traditional vector similarity search using text embeddings |
| **GraphRAG Global Search** | Graph-based retrieval leveraging community summaries and global structure |
| **GraphRAG Local Search** | Entity-centric neighborhood exploration for targeted context retrieval |

All three systems are benchmarked on 20 manually curated story-comprehension questions and evaluated across **Relevance**, **Completeness**, and **Faithfulness**.

---

## Architecture

### Data Pipeline

```
The Odyssey (raw text)
        │
        ▼
  Chunking & Preprocessing
        │
        ▼
  LLM Entity & Relationship Extraction
        │
        ├──────────────────────┐
        ▼                      ▼
  Knowledge Graph         Text Embeddings
  (Characters, Locations, (Vector Database)
   Events, Relationships)
   [Neo4j]                 [ChromaDB]
```

### Graph Schema

The knowledge graph encodes the following entity types and relationships:

**Nodes**
- **Person** — mortals and divine figures (e.g., Odysseus, Penelope, Athena, the Cyclops)
- **Location** — physical and mythological places (e.g., Ithaca, Troy, the Island of Aeaea)
- **Event** — key narrative moments (e.g., the blinding of Polyphemus, the trial of the bow)
- **Artifact** — objects of significance (e.g., Odysseus's bow, the bag of winds)
- **Group** — collective entities (e.g., the suitors, the Phaeacians)

**Edges**
- Directed relationships capturing loyalty, conflict, kinship, alliance, and causality between nodes

---

## Retrieval Methods

### BaseRAG

Embedding-based vector search. Retrieves the top-*k* semantically similar text chunks and passes them as context to the LLM for answer generation. Simple and fast, but limited in multi-hop reasoning.

### GraphRAG Global Search

Traverses graph communities and summaries to retrieve information from broader regions of the graph. Best suited for high-level narrative understanding and thematic questions.

### GraphRAG Local Search

Starts from entities relevant to the question, then expands through neighboring nodes and relationships. Produces highly targeted, entity-centric context. Most effective for character and relationship queries.

---

## Evaluation

### Benchmark Dataset

20 manually curated questions covering:

- Character relationships and motivations
- Events and narrative timelines
- Cross-chapter reasoning
- Actions and consequences

### Metrics

Each answer is scored across three dimensions:

- **Relevance** — Does the answer address the question?
- **Completeness** — Does it include all important information?
- **Faithfulness** — Is it grounded in the retrieved context?

### Results

| Method | Wins | Win Rate |
|---|---|---|
| **GraphRAG Local Search** | **15 / 20** | **75%** |
| BaseRAG | 10 / 20 | 50% |
| GraphRAG Global Search | 5 / 20 | 25% |

### Key Findings

- **GraphRAG Local Search** consistently produced the most accurate and context-rich answers, particularly for character-centric and relationship-based questions.
- **BaseRAG** performed competitively on surface-level questions but struggled with multi-hop reasoning across distant narrative events.
- **GraphRAG Global Search** provided broad thematic context but sometimes introduced irrelevant information, reducing precision.

---

## Tech Stack

| Component | Tool |
|---|---|
| Graph Database | Neo4j |
| Vector Database | ChromaDB |
| LLM / Embeddings | OpenAI API |
| Language | Python |

---
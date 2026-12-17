# Batch 87 — Batch 04 Technical and Data Architecture Source Mapping

**Status:** Supporting archive/source inventory checkpoint. The companion BATCH_87_BATCH04_TECHNICAL_DATA_ARCHITECTURE_RECONCILIATION.md contains the full 405/405 source-block disposition register and closes Batch 04 source accounting.  
**Date:** 2026-12-03  
**Scope:** Source inventory/mapping only; not a semantic reconciliation closure or implementation authorization.

## 1. Verified source archive

- Archive: JARVIS_Documentation_Batch_04_Cumulative.zip
- Archive size: 38,975 bytes
- Archive entries: 15
- Archive SHA-256: 22d3a5fdb941f1795348bfecdf46128204fe2b01d9526e2c844dc349ad6f06f8
- Source manifest: 03_TECHNICAL_DATA_ARCHITECTURE/BATCH_MANIFEST.json
- Manifest-declared new files: 14
- Manifest-declared word count: 9,354
- Verified manifest file count: 14/14
- Recomputed word count using the manifest-compatible word-token rule (regular expression word tokens): 9,354
- Non-empty Markdown blocks across the 14 source files: 405

The manifest is an inventory list, not a per-file cryptographic manifest. Archive-level SHA-256 and member paths/count are verified; no per-file SHA-256 claim is made for this batch.

## 2. Source-to-canonical file mapping

| Historical source file | Blocks | Current canonical destination | Mapping status |
|---|---:|---|---|
| 00 Technical Architecture Overview | 33 | 03_TECHNICAL_DATA_ARCHITECTURE/00_TECHNICAL_ARCHITECTURE_OVERVIEW.md | Same-path destination exists; section outline inspected |
| 01 Core Runtime and Process Model | 33 | 03_TECHNICAL_DATA_ARCHITECTURE/01_CORE_RUNTIME_AND_PROCESS_MODEL.md | Same-path destination exists; section outline inspected |
| 02 Service Boundaries and Component Catalog | 25 | 03_TECHNICAL_DATA_ARCHITECTURE/02_SERVICE_BOUNDARIES_AND_COMPONENT_CATALOG.md | Same-path destination exists; section outline inspected |
| 03 Data Architecture and Domain Model | 37 | 03_TECHNICAL_DATA_ARCHITECTURE/03_DATA_ARCHITECTURE_AND_DOMAIN_MODEL.md | Same-path destination exists; section outline inspected |
| 04 Memory, Hindsight and Context Architecture | 34 | 03_TECHNICAL_DATA_ARCHITECTURE/04_MEMORY_HINDSIGHT_AND_CONTEXT_ARCHITECTURE.md | Same-path destination exists; section outline inspected |
| 05 Knowledge Graph and Retrieval Architecture | 32 | 03_TECHNICAL_DATA_ARCHITECTURE/05_KNOWLEDGE_GRAPH_AND_RETRIEVAL_ARCHITECTURE.md | Same-path destination exists; section outline inspected |
| 06 Event-Driven Architecture and Contracts | 27 | 03_TECHNICAL_DATA_ARCHITECTURE/06_EVENT_DRIVEN_ARCHITECTURE_AND_CONTRACTS.md | Same-path destination exists; section outline inspected |
| 07 Model Gateway and Provider Routing | 28 | 03_TECHNICAL_DATA_ARCHITECTURE/07_MODEL_GATEWAY_AND_PROVIDER_ROUTING.md | Same-path destination exists; section outline inspected |
| 08 Agent, Mission and Workflow Contracts | 28 | 03_TECHNICAL_DATA_ARCHITECTURE/08_AGENT_MISSION_AND_WORKFLOW_CONTRACTS.md | Same-path destination exists; section outline inspected |
| 09 API, IPC and Integration Contracts | 27 | 03_TECHNICAL_DATA_ARCHITECTURE/09_API_IPC_AND_INTEGRATION_CONTRACTS.md | Same-path destination exists; section outline inspected |
| 10 Storage, Indexing, Cache and Retention | 28 | 03_TECHNICAL_DATA_ARCHITECTURE/10_STORAGE_INDEXING_CACHE_AND_RETENTION.md | Same-path destination exists; section outline inspected |
| 11 Observability, Telemetry and Diagnostics | 23 | 03_TECHNICAL_DATA_ARCHITECTURE/11_OBSERVABILITY_TELEMETRY_AND_DIAGNOSTICS.md | Same-path destination exists; section outline inspected; headings reorganized |
| 12 Technology Decisions, Benchmarks and Open Items | 21 | 03_TECHNICAL_DATA_ARCHITECTURE/12_TECHNOLOGY_DECISIONS_BENCHMARKS_AND_OPEN_ITEMS.md | Same-path destination exists; section outline inspected |
| 13 Technical Flows and Acceptance Catalog | 29 | 03_TECHNICAL_DATA_ARCHITECTURE/13_TECHNICAL_FLOWS_AND_ACCEPTANCE_CATALOG.md | Same-path destination exists; section outline inspected |
| **Total** | **405** | **14 canonical files** | **14/14 file-level mappings** |

## 3. Section-level coverage observed

The current same-path canonical files retain the corresponding source document identity and major section topics:
- system goals, service ownership, architectural invariants, trust boundaries and non-authorization;
- process topology, startup/shutdown, runtime states, health, workers, IPC, concurrency and failure;
- service ownership, data ownership, interfaces, versioning and deployment profiles;
- canonical entities, relationships, consistency, time, classification, lifecycle and migration;
- memory authority, memory classes, Hindsight adapter, write/recall/context pipelines, conflict, privacy and retention;
- evidence/knowledge ingestion, graph, retrieval, freshness, quality and privacy;
- event envelope, command/event distinction, delivery, ordering, categories, failure, retention and observability;
- model routing inputs, provider profiles, retry/fallback, prompt/tool isolation, cost and evaluation;
- agent/mission/workflow contracts, delegation, disagreement, handoff, cancellation and acceptance;
- API/IPC, command/query separation, adapters, file access, authentication, evolution and lifecycle;
- storage classes, quotas, indexing, cache, retention, deletion, backup and migration;
- telemetry, correlation, privacy-aware logs, metrics, alerts and diagnostics;
- open technology decisions, benchmark principles, resource envelope and ADR workflow;
- end-to-end voice, research, agent, memory, desktop, external connector and recovery flows.

This inventory checkpoint is superseded for source-accounting status by the companion Batch 87 reconciliation report, which provides the 405-block disposition register, cross-cutting authority analysis and explicit closure. Retain this file as archive/manifest and source-volume evidence; use the companion report as the canonical Batch 04 completion record.

## 4. Required semantic reconciliation

The next technical reconciliation pass must compare all 405 source blocks against canonical paragraphs/sections and record one explicit disposition per block:
- preserved;
- expanded/refined;
- relocated;
- superseded by an identified approved decision;
- duplicate with canonical destination;
- rejected with rationale;
- unresolved with owner/decision reference.

Special attention is required for:
- source technology assumptions versus current open ADR/benchmark status;
- runtime/UI separation, singleton/reconnect and startup boundaries;
- data authority, temporal semantics, classification and deletion;
- Hindsight/memory authority and user correction/deletion rights;
- event delivery/idempotency/ordering and API/IPC contracts;
- Model Gateway provider preference, privacy, cost and no silent fallback;
- agent delegation, approval, cancellation and compensation;
- storage retention, backup and recovery;
- telemetry privacy and human attention;
- acceptance IDs and end-to-end technical flow coverage.

## 5. Progress and release status

- Batch 01 source accounting: closed (598/598 blocks).
- Batch 02 source accounting: closed (592/592 blocks dispositioned; 581 resolved; 11 owner decisions remain under OD-031/OD-032).
- Batch 03 source accounting: closed (298/298 blocks dispositioned; manifest 10/10 verified).
- Batch 04: archive/manifest verified and 14/14 file mappings established; 405 paragraph-level semantic dispositions remain pending.
- Batch 05–06 and independent final validation remain open.

Documentation-only. No source code, runtime, provider, host setting, purchase, cloud deployment or permission change was performed. PR #1 remains Draft and unmerged.


**Companion completion record:** BATCH_87_BATCH04_TECHNICAL_DATA_ARCHITECTURE_RECONCILIATION.md. It supersedes the interim pending-semantic-review status in this inventory checkpoint.

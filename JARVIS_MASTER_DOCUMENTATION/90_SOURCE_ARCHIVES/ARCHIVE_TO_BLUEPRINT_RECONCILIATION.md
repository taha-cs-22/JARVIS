# Batch 01–08 Archive-to-Blueprint Reconciliation

**Status:** Registered Batch 01–08 source-to-canonical reconciliation is CLOSED (Batch 01–06 source-block accounting at 2,407/2,407 distinct blocks; Batch 07–08 ten Markdown documents content-reconciled, with formatting/serialization differences only and no byte-identity claim). OD-031 and OD-032 are CLOSED owner decisions (2026-12-04 and 2026-12-05). Independent repository validation remains pending.

**Source archives:** Eight ZIP archives inventoried and SHA-256 recorded in SOURCE_ARCHIVE_REGISTER.md.  
**Archive shape:** 223 ZIP entries across cumulative archives; 110 unique content hashes after deduplication.  
**Raw ZIP import to GitHub:** Not performed. Ten Batch 07–08 Markdown source documents have formatting-normalized text recoveries at their canonical paths. Git blob comparison found all ten byte-different from their original ZIP members; manual full-text comparison confirmed the same substantive content, with observed differences limited to Markdown formatting/serialization. Content reconciliation for these ten documents is complete; byte identity is not claimed.

## Batch 01 — Product and master architecture
Original source groups: product vision; product requirements; functional requirements; non-functional requirements; system context; master architecture; architecture principles; initial ADR register; requirements traceability; entry-point README/index/manifests.

Current target documents: 01_PRODUCT_FOUNDATION/*; 02_MASTER_ARCHITECTURE/*; 15_ARCHITECTURE_DECISIONS/ADR-0001..0009; 18_REQUIREMENT_TRACEABILITY/TRACEABILITY_BASELINE.md; Start Here/OpenCode documents.

Reconciliation note (historical): requirements were expanded and reorganized. At the original checkpoint, the detailed requirement IDs and source paragraphs required line-by-line mapping. That registered source reconciliation is now closed for Batch 01–08; see the closure notes below.

## Batch 02 — Civilization City
Original source groups: Civilization Master Map; spatial hierarchy and registry; district and neighborhood directories; building blueprint standard; Central Citadel blueprint; Intelligence District blueprint; Civilization OS; digital population/agent society; city economy/resource exchange; transit/network systems; living-world events/history; expansion/world-gate governance.

Current target documents: 03_CIVILIZATION_BLUEPRINT/*; DISTRICTS/*; BUILDING_BLUEPRINTS/*; building catalog; city layers/events/transit; special city systems; district-specific blueprints.

Reconciliation note: Batch 02 source-block accounting is CLOSED. All 592 non-empty Markdown blocks across the 13 new source documents and Documentation Index have explicit dispositions (592/592 resolved; OD-031 and OD-032 are CLOSED by owner approval on 2026-12-04 and 2026-12-05). The original Batch_02_MANIFEST.json was verified 13/13 for listed paths and whitespace word counts; the 24 cumulative Markdown count is consistent with Batch 01's 11 plus Batch 02's 13 new documents. See Batch 72–85 completion reports. Source accounting closure did not itself resolve OD-031/OD-032; the owner subsequently closed both decisions. No implementation is authorized.

## Batch 03 — Voice and human experience
Original source groups: assistant identity/persona; Egyptian Arabic voice; wake/audio pipeline; STT/TTS evaluation; dialogue context/conversation runtime; Energy Core visual interaction; desktop workspaces/navigation; universal visual presentation; accessibility/notifications/presence; human-experience acceptance.

Current target documents: 04_VOICE_AND_EXPERIENCE/*; 11_VISUAL_AND_SPATIAL_ENGINE/*; ADR-0003/0005/0006; product and acceptance requirements.

Reconciliation note: Batch 03 source accounting is CLOSED. All 298 non-empty blocks across the ten new voice/human-experience source documents have explicit canonical dispositions; the original BATCH_03_MANIFEST.json was verified 10/10 for path, byte size, word count and SHA-256 (6,860 words). Canonical coverage includes identity/persona, Egyptian Arabic, local wake/audio privacy, STT/TTS benchmark gates, dialogue/context/approval, Energy Core, desktop, Universal Visual Presentation, accessibility/notifications and human acceptance. Engine selection remains benchmark-gated; no provider was selected. See Batch 86 report.

## Batch 04 — Technical and data architecture
Original source groups: technical overview; runtime/process model; service boundaries; domain/data model; Hindsight/memory; knowledge graph/retrieval; events; model gateway; agent/mission/workflow contracts; API/IPC; storage/retention; observability; technology decisions; technical flows.

Current target documents: 03_TECHNICAL_DATA_ARCHITECTURE/00–17; 08_RUNTIME_INTELLIGENCE_AND_AGENT_WORKFORCE/*; 17_SCHEMAS_AND_CONTRACTS/*.

Reconciliation note: Batch 04 source accounting is CLOSED. All 405 non-empty blocks across 14 source members have explicit canonical dispositions; all 14 manifest paths verified. The 9,354 regex-style manifest word count and 10,466 whitespace-token inventory count are reproducible under their respective methods. Canonical files are expanded integrations; byte identity is not claimed. See Batch 87 reconciliation report.

## Batch 05 — Security, governance, reliability
Original source groups: security master architecture; threat model; identity/access; policy/approval; zero-trust tools/agents; secrets/supply chain; privacy/retention; audit; backup/recovery; incident response; security tests; decisions/traceability.

Current target documents: 04_SECURITY_GOVERNANCE_RELIABILITY/*; 08_SECURITY_AND_GOVERNANCE/*; ADR-0008; approval/action-gate contracts; threat protection.

Reconciliation note: governance invariants and approval boundaries are retained in the current blueprint. Original control IDs and exact test cases require detailed reconciliation.

## Batch 06 — Infrastructure and resources
Original source groups: infrastructure master; local and hybrid architecture; compute scheduling; model hosting; Windows runtime; worker infrastructure; storage/database; networking; 3D rendering; device/OS integration; installation/update; scaling; resource/cost; deployment/recovery; infrastructure decisions.

Current target documents: 05_INFRASTRUCTURE_DEPLOYMENT_RESOURCE_ARCHITECTURE/*; 09_INFRASTRUCTURE_AND_RESOURCES/*; device/visual/resource specs; ADR-0002.

Reconciliation note: hardware and Windows startup decisions are represented. Candidate technology and numeric performance assumptions must be revalidated against current measured environment.

## Batch 07 — Repository reuse and adapters
Original source groups: Phase 07 index; reuse strategy; OpenJarvis assessment; external repository register; target architecture/adapters; work packages/dependency graph; incremental roadmap; verification matrix; governance; risks/ADRs; sources/provenance; adaptive visual addendum.

Current target documents: PHASE_07/*; 07_IMPLEMENTATION_BLUEPRINT_AND_DEPENDENCY_SEQUENCING/*; 03_TECHNICAL_DATA_ARCHITECTURE/17_TECHNOLOGY_SELECTION_AND_TOOL_CATALOG.md; ADR-0005/0007/0009.

Reconciliation note: candidate dispositions remain conditional. No technology selection or installation is authorized by this mapping.

## Batch 08 — Implementation and runtime intelligence
Original source groups: implementation blueprint; component adoption; work-package approval standard; quality/runtime acceptance; agent workforce/orchestration; intelligence/model gateway; memory/knowledge; runtime architecture; batch change logs/manifests.

Current target documents: 07_IMPLEMENTATION_BLUEPRINT_AND_DEPENDENCY_SEQUENCING/*; 08_RUNTIME_INTELLIGENCE_AND_AGENT_WORKFORCE/*; 17_SCHEMAS_AND_CONTRACTS/*; OpenCode implementation contract.

Reconciliation note: these documents have been integrated into a broader cumulative blueprint. Full source comparison and original per-file hashes remain a pending task.

## Provenance rules
- Newly authored specifications are not byte-for-byte copies of source files.
- No original source file is described as imported unless its exact bytes/content are present and hash-verified in GitHub.
- Superseded historical assumptions remain visible until a human-approved decision resolves them.
- OpenCode must consult this matrix before claiming that a historical batch has been fully reconciled.


## Expanded integration after the initial baseline

The current repository has since added the following canonical integration targets. This maps source groups and approved conversation decisions into the current blueprint; it does not claim byte-for-byte import of historical files.

| Source group / approved scope | Canonical integration targets |
|---|---|
| Product and system requirements | `01_PRODUCT_FOUNDATION/*`, `02_MASTER_ARCHITECTURE/*`, `18_REQUIREMENT_TRACEABILITY/*`, ADRs |
| City and civilization | `03_CIVILIZATION_BLUEPRINT/*`, all 14 `BUILDING_BLUEPRINTS/*_BUILDINGS.md`, 87-entry `MASTER_BUILDING_CATALOG.md` |
| Voice, persona and presence | `04_VOICE_AND_EXPERIENCE/*`, `11_VISUAL_AND_SPATIAL_ENGINE/*`, relevant ADRs |
| Runtime, service/data contracts | `03_TECHNICAL_DATA_ARCHITECTURE/*`, `08_RUNTIME_INTELLIGENCE_AND_AGENT_WORKFORCE/*`, `17_SCHEMAS_AND_CONTRACTS/*` |
| Security and governance | `04_SECURITY_GOVERNANCE_RELIABILITY/*`, `08_SECURITY_AND_GOVERNANCE/*`, data-classification matrix, approval/action-gate contracts |
| Infrastructure and resource design | `05_INFRASTRUCTURE_DEPLOYMENT_RESOURCE_ARCHITECTURE/*`, `09_INFRASTRUCTURE_AND_RESOURCES/*`, runtime/readiness/operations docs |
| Repository reuse and implementation handoff | `PHASE_07/*`, `07_IMPLEMENTATION_BLUEPRINT_AND_DEPENDENCY_SEQUENCING/*`, OpenCode contract/checklist |
| Runtime intelligence and workforce | `08_RUNTIME_INTELLIGENCE_AND_AGENT_WORKFORCE/*`, mission/work-package docs, tool/API/event contracts |
| Approved 27-capability scope | `00_START_HERE/MASTER_CAPABILITY_REGISTRY.md`, `19_CAPABILITY_DOSSIERS/CAP-001..CAP-027`, capability-specific subsystem specs |
| Approved professional-domain intelligence | Six `DOMAIN_PLAYBOOKS/*_PLAYBOOK.md`, six tool catalogs, benchmark task catalog, dataset governance and evaluation protocol |
| Approved data/evolution capabilities | `07_DATA_MEMORY_AND_KNOWLEDGE/*`, `10_SIMULATION_AND_EVOLUTION/*`, governance and schema contracts |
| OpenCode delivery/readiness | `12_IMPLEMENTATION_ROADMAP/*`, `13_TESTING_AND_ACCEPTANCE/*`, `14_OPERATIONS_AND_RECOVERY/*`, `FINAL_VALIDATION/*` |

## Source archive inventory interpretation
The eight ZIPs contain 223 archive entries, 136 distinct member pathnames and 110 unique content hashes after cumulative duplicates are accounted for. Exact archive-level SHA-256 values remain in SOURCE_ARCHIVE_REGISTER.md. The original ZIP bytes and extracted historical source files are not committed to GitHub. The current repository contains newly authored/expanded integration specifications based on the archive inventory and approved conversation decisions.

## Reconciliation completion criteria
A source item is considered reconciled only when:
1. Its original path and archive provenance are identified.
2. Its requirements/decisions are mapped to a current canonical document and section.
3. Superseded assumptions are identified and linked to the later approved decision/ADR.
4. No material requirement is silently dropped.
5. Remaining ambiguity is recorded in OPEN_DECISIONS_REGISTER.md.

This reconciliation remains IN PROGRESS until paragraph/requirement-level mapping is completed. OpenCode must not treat the source archives as fully reconciled merely because the topic headings appear in the current repository.


## Batch 07–08 source text recovery
Ten source Markdown documents have now been recovered from the extracted cumulative archive and republished at their original paths: five Batch 07 documents and five Batch 08 documents. The current runtime decision addendum and Batch 07–08 reconciliation guide are separate newly authored files. Exact per-file SHA-256 comparison remains pending; do not claim byte-for-byte preservation until that comparison is complete.

## Batch 56 — Batch 07–08 byte-level follow-up

The ten Markdown source documents represented by the small Batch 07 implementation package and the five Batch 08 runtime/intelligence additions were compared using Git blob SHA-1 computed from the original ZIP-member bytes. All ten current GitHub blobs have different hashes from their original ZIP members. A manual full-text comparison of all ten confirmed the same substantive sections, requirements, decisions and acceptance content; observed differences are Markdown serialization/formatting (list indentation, table syntax and line wrapping). Content reconciliation for this ten-document set is complete, but byte identity is not claimed. Paragraph-level reconciliation for Batch 01–06 and any other historical files remains open. Preserve the original archives as historical evidence.


## Batch 57 — Batch 01–06 source inventory baseline

The six registered Batch 01–06 ZIPs were re-materialized from the user's Library and independently rechecked against the archive register. Their byte sizes, entry counts and SHA-256 values matched. The unique source Markdown set was deduplicated by exact member-byte SHA-256 across cumulative archives.

The resulting inventory contains **78 byte-distinct Markdown source files**, **six distinct JSON manifests**, **2,407 non-empty Markdown paragraph blocks**, and **63,661 whitespace-delimited words**. The counts are raw inventory metrics only; headings are included as paragraph blocks, and they do not measure semantic coverage. The per-batch breakdown, archive hashes, method and destination groups are recorded in `BATCH_01_06_SOURCE_INVENTORY_BASELINE.md`.

This inventory and the Batch 01–08 completion reports close registered historical source-to-canonical reconciliation. Batch 01–06 source blocks have explicit dispositions; Batch 07–08 ten Markdown source documents were manually compared in full, with substantive content preserved and formatting/serialization differences only. OD-031 and OD-032 are CLOSED owner decisions (2026-12-04 and 2026-12-05); independent repository validation and contradiction/traceability checks remain open.


**Batch 05 reconciliation note:** Batch 05 source accounting is CLOSED. All 281 non-empty blocks across the 12 new Security/Governance/Reliability source members have explicit canonical dispositions; all 12 manifest paths and the 5,787 regex-style word count were verified. Suggest autonomy, scoped approval, least privilege, privacy, secret protection, audit, recovery and evidence-backed release gates remain normative. See Batch 88 report.


**Batch 06 reconciliation note:** Batch 06 source accounting is CLOSED. All 220 non-empty blocks across the 16 new Infrastructure/Deployment/Resource source members have explicit canonical dispositions; all 16 manifest paths and the 10,140 regex-style word count were verified. The independent inventory reports 10,898 whitespace-delimited words; both counts are reproducible under their own conventions. See Batch 89 report. This does not close independent validation or final release approval.


**Batch 01–08 reconciliation closure:** The registered historical source set has documented source-to-canonical disposition. Batch 01–06 source-block totals and manifest/archive identities are recorded in Batches 59–89; Batch 07–08 ten Markdown source documents were manually compared in full against canonical counterparts, preserving substantive sections, requirements, decisions and acceptance content with formatting/serialization differences only. Byte identity is not claimed. OD-031 and OD-032 are CLOSED owner decisions (2026-12-04 and 2026-12-05). This does not replace full repository link/schema/contract/consistency validation or final human release approval.


**Batch 90 — Batch 03 Documentation Index version:** The distinct updated Batch 03 cumulative archive index contains 13 non-empty blocks, all dispositioned in BATCH_90_BATCH03_DOCUMENTATION_INDEX_VERSION_RECONCILIATION.md. Batch 03 total is 311/311 (298 new specifications plus 13 updated-index blocks). Batch 01–06 source-block accounting is fully accounted for at 2,407/2,407. The eleven Batch 02 owner-decision items are resolved (OD-031 and OD-032 are CLOSED); independent final validation remains pending.

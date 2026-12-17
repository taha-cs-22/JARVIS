# Documentation Index

> **Current-status pointer (2026-12-17):** Canonical repository identity is public `taha-cs-22/JARVIS` (renamed from `taha-cs-22/JARVIS-Master-Blueprint`; rename complete; no second repository), governed by ADR-0019. ADR-0015 is superseded for visibility, hosted identity, repository structure and documentation/schema/test CI. Baseline candidate B1 is `5f3987c`; it is pushed as an ancestor of open Draft PR #2 (`docs/public-identity-adr-0019`) and is not merged, not a release and not implementation authorization. PR #1 remains untouched, Draft and unmerged. See `FINAL_VALIDATION/BASELINE_ACCEPTANCE_2026-12-16.md` and `00_START_HERE/AUTHORITY_TREE_AND_SEQUENCE_RECONCILIATION.md`. This pointer does not authorize implementation.

| Domain | Directory | Focus |
|---|---|---|
| Start | 00_START_HERE | Status, rules, capability registry, OpenCode handoff |
| Product | 01_PRODUCT_FOUNDATION | Vision and detailed requirements |
| Architecture | 02_MASTER_ARCHITECTURE | Detailed planes, service ownership, authority, runtime and data flow |
| Civilization | 03_CIVILIZATION_BLUEPRINT | City, districts, neighborhoods, 87 buildings, digital population, living world/events/history, transit/network systems, expansion/world-gate governance, economy and resource exchange |
| Technical | 03_TECHNICAL_DATA_ARCHITECTURE | Runtime, services, data, memory, APIs, events and failure semantics |
| Voice/experience | 04_VOICE_AND_EXPERIENCE | Egyptian Arabic, voice, presence, Idea Workspace, accessibility, optional speaker recognition design |
| Security | 04_SECURITY_GOVERNANCE_RELIABILITY | Threat model, identity, policy, zero trust, privacy, audit, recovery |
| Intelligence | 05_INTELLIGENCE_AND_AGENTS | Models, workforce, six professional domains, benchmarks |
| Infrastructure | 05_INFRASTRUCTURE_DEPLOYMENT_RESOURCE_ARCHITECTURE | Local/hybrid deployment, compute, Windows runtime, storage, network |
| Missions | 06_MISSIONS_AND_OPERATIONS | Mission lifecycle, Personal OS, attention and user journeys |
| Data | 07_DATA_MEMORY_AND_KNOWLEDGE | Memory, graph, sovereignty, evidence, temporal and context continuity |
| Implementation | 07_IMPLEMENTATION_BLUEPRINT_AND_DEPENDENCY_SEQUENCING | Stages, adoption, work packages and quality gates |
| Runtime intelligence | 08_RUNTIME_INTELLIGENCE_AND_AGENT_WORKFORCE | Runtime, model gateway, agent orchestration, memory |
| Governance | 08_SECURITY_AND_GOVERNANCE | Approval, capability lifecycle, Meta-Architecture |
| Resources | 09_INFRASTRUCTURE_AND_RESOURCES | Resource budgets and adaptive execution |
| Evolution | 10_SIMULATION_AND_EVOLUTION | Digital twins, what-if, reality versioning, systemic risk |
| Visual engine | 11_VISUAL_AND_SPATIAL_ENGINE | Energy Core, avatar, city rendering and accessibility |
| Roadmap | 12_IMPLEMENTATION_ROADMAP | Dependencies and OpenCode phase handoff |
| Testing | 13_TESTING_AND_ACCEPTANCE | Quality, benchmark and acceptance catalogs |
| Operations | 14_OPERATIONS_AND_RECOVERY | Startup, lifecycle and recovery |
| Decisions | 15_ARCHITECTURE_DECISIONS | ADRs |
| Diagrams | 16_DIAGRAMS | Architecture, sequence and data-flow diagrams |
| Contracts | 17_SCHEMAS_AND_CONTRACTS | Conceptual contracts and 47 JSON Schemas |
| Traceability | 18_REQUIREMENT_TRACEABILITY | Requirement and acceptance mapping |
| Capability dossiers | 19_CAPABILITY_DOSSIERS | Canonical dossier for every CAP-001..CAP-027 |
| Repository reuse | PHASE_07 | Candidate evaluation, adapters, dependencies, verification |
| Source provenance | 90_SOURCE_ARCHIVES | Archive register and source reconciliation |
| Validation | FINAL_VALIDATION | Completeness, consistency, schemas, open decisions, release |
| Reports | BATCH_COMPLETION_REPORTS | Published batch completion records |

## OpenCode starting point

The first required file is [OPENCODE_MASTER_HANDOFF.md](OPENCODE_MASTER_HANDOFF.md). It is an orientation document; it does not replace detailed subsystem specifications or implementation approvals.
Read root README, then `00_START_HERE/README.md`, `MASTER_STATUS.md`, `DOCUMENTATION_RULES.md`, `OPENCODE_IMPLEMENTATION_CONTRACT.md`, `OPENCODE_READ_ORDER.md`, `MASTER_CAPABILITY_REGISTRY.md`, and all ADRs before implementation. Continue through subsystem specs, all 27 capability dossiers, contracts, tests and validation.

## Provenance
Original Batch 01–08 archives are recorded in `90_SOURCE_ARCHIVES`. Authored integration documents are not claimed as verbatim archive copies. Batch 01–06 historical source-block accounting is closed at 2,407/2,407 blocks; OD-031 and OD-032 are CLOSED owner decisions (2026-12-04 and 2026-12-05), and all 592 Batch 02 blocks are resolved. Independent repository validation and human release approval remain open.


## Historical source provenance and reconciliation

- `90_SOURCE_ARCHIVES/SOURCE_ARCHIVE_REGISTER.md` — registered original ZIP sizes, entry counts, SHA-256 hashes and cumulative relationships.
- `90_SOURCE_ARCHIVES/SOURCE_TO_CANONICAL_CROSSWALK.md` — source-batch to canonical-document navigation map.
- `90_SOURCE_ARCHIVES/ARCHIVE_TO_BLUEPRINT_RECONCILIATION.md` — reconciliation criteria, source group mappings and current semantic reconciliation status.
- `90_SOURCE_ARCHIVES/BATCH_01_06_SOURCE_INVENTORY_BASELINE.md` — verified Batch 01–06 unique source inventory, raw paragraph volume and Batch 01 identifier checkpoint. Inventory is not paragraph-level completion evidence.
- `90_SOURCE_ARCHIVES/CURRENT_GIT_BLOB_INTEGRITY_MANIFEST.json` — Git blob SHA-1/size inventory; self-excludes its own blob.


## Historical Batch 01 reading order — canonical destinations

The original Batch 01 index is retained as provenance in the Library archive. Its initial reading order maps to the current cumulative canonical documents as follows:

| Historical source document | Current canonical destination |
|---|---|
| README | Start Here README, OpenCode Master Handoff, Documentation Rules and Implementation Contract |
| Product Vision | 01_PRODUCT_FOUNDATION/PRODUCT_VISION_AND_NON_NEGOTIABLES.md |
| Product Requirements | 01_PRODUCT_FOUNDATION/PRODUCT_REQUIREMENTS_DETAILED.md |
| Functional Requirements | 01_PRODUCT_FOUNDATION/FUNCTIONAL_REQUIREMENTS_DETAILED.md |
| Non-Functional Requirements | 01_PRODUCT_FOUNDATION/NON_FUNCTIONAL_REQUIREMENTS_DETAILED.md |
| System Context | 02_MASTER_ARCHITECTURE/SYSTEM_CONTEXT_AND_EXTERNAL_ACTORS.md |
| Master Architecture | 02_MASTER_ARCHITECTURE/MASTER_ARCHITECTURE_DETAILED.md |
| Architecture Principles | 02_MASTER_ARCHITECTURE/ARCHITECTURE_PRINCIPLES_AND_INVARIANTS.md |
| Architecture Decision Records | 15_ARCHITECTURE_DECISIONS/ADR-0001..ADR-0019 and 18_REQUIREMENT_TRACEABILITY/HISTORICAL_BATCH_01_ADR_CROSSWALK.md |
| Requirements Traceability | 18_REQUIREMENT_TRACEABILITY/HISTORICAL_BATCH_01_REQUIREMENT_ID_CROSSWALK.md |

## Batch 01 source reconciliation

Batch 01's 11 historical Markdown members contain 598 non-empty blocks. All 598 have explicit dispositions in Batch 61–71 reports. The original Batch 01 JSON manifest's 11 per-document path, byte-size, whitespace-word-count and SHA-256 entries were recomputed from the ZIP and matched 11/11. Batch 01–06 source-block accounting is complete at 2,407/2,407; OD-031 and OD-032 are CLOSED owner decisions (2026-12-04 and 2026-12-05), and independent final-release validation remains open.


## Digital Population

Read `03_CIVILIZATION_BLUEPRINT/DIGITAL_POPULATION_AND_AGENT_SOCIETY.md` alongside the JVC-04 Civilization blueprint, City Projection Read Models and Agent Workforce and Organization. The population specification governs truthful spatial/social representation; it does not grant runtime or authorization authority.


## City Economy and Resource Exchange

Read 03_CIVILIZATION_BLUEPRINT/CITY_ECONOMY_AND_RESOURCE_EXCHANGE.md with Civilization OS, Resource Budget and Adaptive Execution, Compute Resource Scheduling and Resource Monitoring/Cost Optimization. City Economy is a read-model/accounting contract; Resource Manager/Scheduler and Policy retain enforcement and spending authority.


## Transit and Network Systems

Read 03_CIVILIZATION_BLUEPRINT/TRANSIT_AND_NETWORK_SYSTEMS.md with City Transit and Exploration Experience and Networking and Communication Infrastructure. The City document defines route semantics and World Gate projections; the infrastructure document owns actual communication and egress controls.


## Living World, Events and Civilization History

Read 03_CIVILIZATION_BLUEPRINT/LIVING_WORLD_EVENTS_AND_CIVILIZATION_HISTORY.md with City Activity/Weather/Event Model, Civilization OS and Temporal Intelligence. It defines the canonical time-aware event/history and provenance contract; ambient visuals remain separate from operational truth.


## Expansion and World Gate Governance

Read 03_CIVILIZATION_BLUEPRINT/EXPANSION_AND_WORLD_GATE_GOVERNANCE.md with the JVC-12 World Network blueprint and Transit and Network Systems. It governs proposals, world registration, gate scope, trust, data exchange, revocation and retirement; no connected world inherits unrestricted authority.


## Historical Batch 02 source reconciliation closure

The original Batch 02 Documentation Index and JSON manifest were reconciled in Batch 85. All 11 non-empty index blocks have explicit dispositions. The original Batch_02_MANIFEST.json was verified 13/13 for listed source paths and whitespace word counts. All 592 Batch 02 source blocks now have explicit dispositions (592/592 resolved; OD-031 and OD-032 are CLOSED by owner approval on 2026-12-04 and 2026-12-05). See BATCH_COMPLETION_REPORTS/BATCH_85_BATCH02_DOCUMENTATION_INDEX_AND_MANIFEST_RECONCILIATION.md. The current canonical index and OPENCODE_READ_ORDER.md supersede the historical navigation list for current work.


## Historical Batch 03 source reconciliation closure

Batch 03 introduced ten voice and human-experience specifications. All 298 non-empty blocks across the ten new voice/experience specifications have explicit canonical dispositions, and the original BATCH_03_MANIFEST.json was verified 10/10 for paths, bytes, word counts and SHA-256. The distinct 13-block Batch 03 Documentation Index version was reconciled separately in Batch 90, bringing Batch 03 source accounting to 311/311. See BATCH_COMPLETION_REPORTS/BATCH_86_BATCH03_VOICE_AND_HUMAN_EXPERIENCE_RECONCILIATION.md. STT/TTS selection remains benchmark-gated; the canonical specifications and OpenCode Read Order govern current navigation.


## Batch 03 Documentation Index version reconciliation

The distinct Batch 03 cumulative-archive version of the historical Documentation Index contains 13 non-empty blocks. All 13 have explicit dispositions in BATCH_COMPLETION_REPORTS/BATCH_90_BATCH03_DOCUMENTATION_INDEX_VERSION_RECONCILIATION.md. The Batch 03 total is therefore 311/311 distinct source blocks: 298 across the ten new voice/experience specifications (Batch 86) plus 13 in this updated index version. The current canonical Documentation Index supersedes the historical navigation list.

## Batch 04–06 historical source reconciliation closure

- Batch 04 Technical and Data Architecture: 405/405 source blocks dispositioned (Batch 87).
- Batch 05 Security, Governance and Reliability: 281/281 source blocks dispositioned (Batch 88).
- Batch 06 Infrastructure, Deployment and Resource Architecture: 220/220 source blocks dispositioned (Batch 89).
- Batch 01–06 total: 2,407/2,407 distinct non-empty source blocks accounted for, matching the deduplicated source inventory baseline.
- The eleven Batch 02 owner-decision items were resolved by the owner closures of OD-031 (2026-12-04) and OD-032 (2026-12-05); they are tracked decisions, not unaccounted source blocks.
- Independent repository validation and human release approval remain open.


## Batch 90 — historical source closure and final validation handoff

The registered Batch 01–08 historical source set has completed source-to-canonical reconciliation. Read `BATCH_COMPLETION_REPORTS/BATCH_90_BATCH01_08_SOURCE_RECONCILIATION_AND_FINAL_STATIC_CHECKS.md` for the consolidated source-block totals, bounded JSON Schema/navigation checks, Git integrity evidence and remaining release gates. Batch 03's distinct 13-block Documentation Index version is documented in `BATCH_COMPLETION_REPORTS/BATCH_90_BATCH03_DOCUMENTATION_INDEX_VERSION_RECONCILIATION.md`. The eleven Batch 02 owner-decision items are resolved (OD-031 and OD-032 are CLOSED). Continue independent final validation; do not repeat completed source reconciliation or silently reopen those decisions. See `FINAL_VALIDATION/VALIDATION_RUN_2026-12-03.md` and `00_START_HERE/OPENCODE_READ_ORDER.md`.


## Building Decomposition Register

Read `03_CIVILIZATION_BLUEPRINT/BUILDING_DECOMPOSITION_REGISTER.md` for the normalized 87/87 canonical building records, source descriptions and explicit unresolved fields. Read it with `BUILDING_BLUEPRINT_AND_LIFECYCLE_STANDARD.md`, `MASTER_BUILDING_CATALOG.md` and the 14 grouped building blueprint files. OD-014 remains open; record coverage is not operational readiness.

## Owner Decision — OD-032

Read `FINAL_VALIDATION/OD-032_DECISION_RECORD.md` for the owner-approved and CLOSED canonical ID versus spatial path/alias rule. The decision preserves existing district-scoped IDs, separates spatial paths and allows historical aliases only after individual one-to-one verification. No migration was performed.


## Owner decision — OD-032 (CLOSED)

Read FINAL_VALIDATION/OD-032_DECISION_RECORD.md for the owner-approved rule: current district-scoped building IDs are the only canonical identities; spatial hierarchy is represented separately; historical nested identifiers are compatibility aliases only after individual one-to-one verification. OD-032 is CLOSED. No IDs or schemas were migrated. OD-014 remains open.


## City building decomposition and service ownership

- `03_CIVILIZATION_BLUEPRINT/BUILDING_DECOMPOSITION_REGISTER.md` — 87/87 source-backed normalized building records; explicit unknowns remain blockers.
- `03_CIVILIZATION_BLUEPRINT/BUILDING_TO_SERVICE_OWNERSHIP_CANDIDATE_CROSSWALK.md` — 87-row candidate mapping to existing logical services, with projection boundaries and service-catalog gaps. Candidate mappings are not authoritative runtime bindings.
- `03_CIVILIZATION_BLUEPRINT/BUILDING_BLUEPRINT_AND_LIFECYCLE_STANDARD.md` — mandatory per-building design/lifecycle requirements.
- `FINAL_VALIDATION/BUILDING_DECOMPOSITION_AUDIT.md` — OD-014 findings, closure criteria and current status. OD-014 remains OPEN.


## Additional 87-building design baselines

- `03_CIVILIZATION_BLUEPRINT/BUILDING_TO_SERVICE_OWNERSHIP_CANDIDATE_CROSSWALK.md` — proposed service ownership and catalog gaps.
- `03_CIVILIZATION_BLUEPRINT/BUILDING_DATA_CLASSIFICATION_AND_ACCESS_BASELINE.md` — proposed data-class floors and access boundaries; not enforced ACLs.
- `03_CIVILIZATION_BLUEPRINT/BUILDING_RESOURCE_ENVELOPE_BASELINE.md` — qualitative resource profiles and admission/degradation rules; not measured budgets.

All three cover 87/87 buildings and remain design proposals pending owner/security/architecture validation. OD-014 remains OPEN.


## Complete OD-014 review baseline set

- `BUILDING_TO_SERVICE_OWNERSHIP_CANDIDATE_CROSSWALK.md` — candidate logical service ownership and catalog gaps (87 rows).
- `BUILDING_DATA_CLASSIFICATION_AND_ACCESS_BASELINE.md` — proposed data classes and access boundaries (87 rows; not enforced ACLs).
- `BUILDING_RESOURCE_ENVELOPE_BASELINE.md` — qualitative resource/admission profiles (87 rows; not measured budgets).
- `BUILDING_FAILURE_AND_RECOVERY_BASELINE.md` — safe failure/recovery profiles (87 rows; not tested).
- `BUILDING_STEWARDSHIP_AND_WORKFORCE_ROLE_BASELINE.md` — accountable role and skill proposals (87 rows; no assigned people or staffing counts).

Together with the normalized register and lifecycle standard, these provide the current OD-014 design-review package. OD-014 remains OPEN until owner/service confirmation, facility-level contracts, measured resources, typed dependencies, authoritative health/recovery, accessibility and acceptance evidence are complete.


## Facility enumeration gap register

- `03_CIVILIZATION_BLUEPRINT/BUILDING_FACILITY_INVENTORY_AND_GAP_REGISTER.md` — 87/87 source descriptions checked; 19 explicitly enumerate facilities, 68 require decomposition or a justified projection-only/not-applicable disposition. No facility IDs were invented.


## Proposed facility decomposition for the 68 source gaps

- `03_CIVILIZATION_BLUEPRINT/PROPOSED_FACILITY_DECOMPOSITION_68_BUILDINGS.md` — conceptual facility groupings for all 68 buildings lacking structured source Facilities lists. No IDs or service bindings assigned; owner review required.


## Proposed facility decomposition

- `03_CIVILIZATION_BLUEPRINT/PROPOSED_FACILITY_DECOMPOSITION_68_BUILDINGS.md` — conceptual functional facility groupings for 68 buildings lacking structured source Facilities lists; no IDs or bindings assigned.


## Requirement-to-acceptance traceability

- `18_REQUIREMENT_TRACEABILITY/TRACEABILITY_BASELINE.md` — 35 canonical requirement rows.
- `18_REQUIREMENT_TRACEABILITY/REQUIREMENT_CAPABILITY_ACCEPTANCE_TRACEABILITY_MATRIX.md` — 35/35 requirements mapped to capabilities and acceptance groups; no executable test IDs or passes claimed.


## Service contract and consumer traceability

- `17_SCHEMAS_AND_CONTRACTS/SERVICE_CONTRACT_CONSUMER_TRACEABILITY_MATRIX.md` — 24 logical services mapped to candidate City building consumers; 337 candidate service/building links; SVC-SKL and SVC-WFL have no current building consumer mapping. Logical only; no endpoints or compatibility tests asserted.

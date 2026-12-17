# OpenCode Read Order

> **Current-status pointer (2026-12-17):** Repository identity is public `taha-cs-22/JARVIS` (renamed from `taha-cs-22/JARVIS-Master-Blueprint`; rename complete) under ADR-0019; ADR-0015 is superseded for visibility, hosted identity, repository structure and documentation/schema/test CI. Baseline candidate B1 is `5f3987c`; it is pushed as an ancestor of Draft PR #2 (`docs/public-identity-adr-0019`) and is not merged, not a release and not implementation authorization. Started work must still stop at the gates below and at the host-security/P3 gate. Dated sections are historical checkpoints.

This is a mandatory reading sequence, not a suggestion to skim filenames. Read the full documents and follow their references. When a file is marked summary/index, follow its linked detailed specification.

## 0 — Mandatory master handoff
Read `OPENCODE_MASTER_HANDOFF.md` first, then this entire sequence. It summarizes the product invariants but does not replace subsystem specifications.

## 1 — Authority and product intent
Root README; `00_START_HERE/README.md`; Documentation Index; Master Status; Documentation Rules; OpenCode Implementation Contract; Master Capability Registry; OpenCode First-Run Checklist; ADR-0001 through ADR-0019, plus historical 21-decision ADR crosswalk; `AUTHORITY_TREE_AND_SEQUENCE_RECONCILIATION.md`; `FINAL_VALIDATION/BASELINE_ACCEPTANCE_2026-12-16.md`; Product Vision and Non-Negotiables; Product Requirements Detailed; Functional Requirements and Detailed Requirements; Non-Functional Requirements and Detailed Requirements; requirement traceability.

## 2 — Master architecture and experience
System Context and External Actors; Master System Architecture; JARVIS Master Architecture — Detailed System Blueprint; Architecture Principles and Invariants; Service Ownership and System Boundaries; Cross-Capability Integration Matrix; Voice-First Conversational Experience; Assistant Identity/Persona/Voice Governance; Egyptian Arabic STT/TTS Evaluation; Optional Voice Identity and Speaker Recognition Privacy Design; Wake Word/Audio/Privacy Pipeline; Voice Runtime and Dialogue State Machine; Energy Core and Visual Interaction; Visual Presence and Idea Workspace; Desktop Workspaces and Navigation; Accessibility/Notifications/Presence; Universal Interface and Device Ecosystem. Treat the three visibility modes as locked and the three presentation forms as a separate adaptive layer.

## 3 — Civilization City
Civilization City Master Blueprint v2.0; district/neighborhood directory; all district files in `03_CIVILIZATION_BLUEPRINT/DISTRICTS/`; specifically read detailed blueprints for JVC-00 Central Citadel, JVC-01 Intelligence, JVC-02 Creation, JVC-03 Simulation Worlds and JVC-04 Civilization, then the remaining district blueprints and JVC-Infinity Frontier. Read Building ID/Registry Convention; Building Blueprint and Lifecycle Standard; all 14 files in `BUILDING_BLUEPRINTS/`; City Layers and Spatial Coordinates; City Activity/Weather/Event Model; Living World Events and Civilization History; City Directors/Agent Population/Governance; City Transit/Exploration; Transit and Network Systems; Expansion and World Gate Governance; Civilization OS Economy/Transit/History; Digital Population and Agent Society; City Economy and Resource Exchange; City Projection Read Models; City Building Interaction/Dashboards; Special City Systems; Product Factory. Do not treat the City as execution authority.

## 4 — Capability dossiers
Read all 27 dossiers indexed in `19_CAPABILITY_DOSSIERS/README.md`, CAP-001 through CAP-027. For each, follow the referenced subsystem documents. Pay particular attention to CAP-018 Data Sovereignty, CAP-019 Evidence/Truth Provenance, CAP-024 Context Continuity, CAP-025 Capability Lifecycle/Compatibility and CAP-027 Meta-Architecture. Dossiers do not replace detailed subsystem contracts.

## 5 — Intelligence, agents, missions and specialist worlds
Professional Domain Intelligence Framework and all six domain playbooks/tool catalogs; dataset/reference catalog governance; benchmark task catalog and evaluation protocol; Agent Workforce and Organization; agent roles/team topology/independent review; Model Gateway and Inference Strategy; Mission and Work Package Lifecycle; Personal Operating System; Personal OS goals/projects/commitments; Opportunity Discovery; Business Intelligence/Venture Studio; Engineering/Experimental Lab; Threat Intelligence/Digital Protection; Personal Growth/Mastery; Knowledge Verification; Decision Intelligence; Human Attention Management.

## 6 — Data, memory, knowledge and evolution
Memory/Knowledge Architecture; Universal Knowledge Graph; Evidence Provenance; Temporal Intelligence and Time Model; Personal Data Sovereignty and Memory; Digital Legacy and Knowledge Preservation; Universal Context Continuity; Digital Twin and Continuous Evolution; What-if Scenario Engine; Reality Versioning and Branch Management; Reality Branch Lifecycle and Merge Policy; Systemic Risk and Cascade Analysis; Meta-Architecture. Understand provenance, freshness, confidence, sensitivity, authority and branch isolation.

## 7 — Security, governance and infrastructure
Read all documents under `03_TECHNICAL_DATA_ARCHITECTURE/`, `04_SECURITY_GOVERNANCE_RELIABILITY/`, `05_INFRASTRUCTURE_DEPLOYMENT_RESOURCE_ARCHITECTURE/`, `08_SECURITY_AND_GOVERNANCE/`, and `09_INFRASTRUCTURE_AND_RESOURCES/`. Include identity/access, policy/approval, zero-trust tools, secrets/supply chain, privacy/retention, audit, incident response, backup/recovery, Windows background runtime, Desktop attach/reconnect, workers, storage, network, providers, resource scheduling, installation/update, device integration and rollback.

## 8 — Contracts, diagrams, schemas and validation
Logical API Operation/Event Catalog; API/IPC/Error Contracts; Tool Registry; Event Envelope/Catalog; Policy/Approval/Action Gate; Agent/Mission/Work Package; Memory/Knowledge/Evidence; Device Context/Handoff; Resource Budget/Cost; Capability Version/Compatibility. Read all diagrams and all 47 JSON Schemas plus schema catalog. Read `FINAL_VALIDATION/VALIDATION_RUN_2026-12-03.md` for checks completed and outstanding gates. Read requirement traceability, acceptance catalog, quality gates, building decomposition audit, cross-document validation checklist, completeness/consistency reports, open decisions and release manifest.

## 8.5 — Historical source provenance
Read `90_SOURCE_ARCHIVES/SOURCE_ARCHIVE_REGISTER.md` and `SOURCE_TO_CANONICAL_CROSSWALK.md` to understand which documents are historical, reconstructed, expanded or superseded.

## 9 — Implementation planning and OpenCode gates
Phase 07 repository reuse and candidate assessments; Implementation Blueprint; component adoption strategy; Work Package and Approval Standard; Quality Gates and Runtime Acceptance; Runtime Architecture; Intelligence/Model Gateway; Agent Workforce/Orchestration; Memory/Knowledge Architecture; Master Dependency Sequence; Roadmap; OpenCode Phased Handoff; OpenCode Work Package Execution Protocol; first-run checklist.

## Mandatory behavior
- Read complete relevant documents, not just titles or generated summaries.
- Resolve conflicts using the authority order in the OpenCode Implementation Contract; record unresolved conflicts and ask the human owner.
- Verify current code, repository state, host security and environment before claiming implementation.
- Approved design is not implementation authorization.
- Present exact work-package scope, exclusions, dependencies, data classes, permissions, resource/cost budget, tests, evidence, rollback and stop conditions before coding.
- Stop at security/host safety gates. Do not resume P3/Sandbox until the separate security validation and explicit approval.
- Never silently change locked product decisions, policies, permissions, identity or approval behavior.


### Historical source reconciliation — mandatory before claiming source completeness

Read `90_SOURCE_ARCHIVES/SOURCE_ARCHIVE_REGISTER.md`, `SOURCE_TO_CANONICAL_CROSSWALK.md`, `ARCHIVE_TO_BLUEPRINT_RECONCILIATION.md` and `BATCH_01_06_SOURCE_INVENTORY_BASELINE.md`. Treat the inventory as source-volume evidence only. Registered Batch 01–08 historical source reconciliation is complete: Batch 01–06 source blocks have explicit dispositions (2,407/2,407 distinct blocks, including the separate 13-block Batch 03 Documentation Index version); the ten Batch 07–08 Markdown source documents were manually compared in full with canonical counterparts, with substantive content preserved and formatting/serialization differences only (byte identity is not claimed). OD-031 is CLOSED by owner approval (2026-12-04): JVC-00 is the Central Hub outside the 12 principal districts JVC-01..JVC-12; JVC-∞ remains a separate Expansion Frontier. OD-032 was subsequently CLOSED by owner approval on 2026-12-05; all three source blocks are dispositioned and Batch 02 is 592/592 resolved. Preserve existing IDs; no renumbering or migration occurred. For current source status, read Batch 90 reports and `FINAL_VALIDATION/VALIDATION_RUN_2026-12-03.md`. Do not repeat completed historical reconciliation; proceed to independent final validation. Preserve the explicit host-security/P3 gate and do not import host incident artifacts into this repository.


### Batch 01 closure evidence

Before relying on Batch 01 as reconciled, read Batch Completion Reports 61–71 and Batch 71's manifest verification. All 598 historical Markdown blocks have explicit dispositions; all 11 JSON manifest file records match the original ZIP by path, byte size, whitespace word count and SHA-256. This is source reconciliation evidence, not implementation or final release evidence.


### Batch 90 — current source closure and validation handoff

Before further work, read:
- `BATCH_COMPLETION_REPORTS/BATCH_90_BATCH03_DOCUMENTATION_INDEX_VERSION_RECONCILIATION.md`
- `BATCH_COMPLETION_REPORTS/BATCH_90_BATCH01_08_SOURCE_RECONCILIATION_AND_FINAL_STATIC_CHECKS.md`
- `FINAL_VALIDATION/VALIDATION_RUN_2026-12-03.md`
- `FINAL_VALIDATION/JSON_SCHEMA_VALIDATION_REPORT.md`
- `FINAL_VALIDATION/CROSS_DOCUMENT_VALIDATION_CHECKLIST.md`

Batch 01–08 source reconciliation is complete for the registered source set. Full-repository Markdown link/anchor validation, JSON parsing and independent Draft 2020-12 meta-schema validation (47/47) pass and are automated in the 2026-12-17 documentation validation workflow. Independent final validation still requires global stable IDs and requirement-to-acceptance traceability, dependency cycles and semantic contradictions, positive/negative JSON Schema instance fixtures, API/event consumer compatibility and migration tests, specialist references/benchmarks, license/consent review, reproducible release snapshot and human approval. OD-031 and OD-032 are both CLOSED owner decisions. No implementation or host/P3/Sandbox authorization is implied.



## Finalization audit — 2026-12-04

- Registered Batch 01–08 historical source reconciliation remains CLOSED: 2,407/2,407 distinct Batch 01–06 source blocks dispositioned; the ten Batch 07–08 Markdown source documents were manually compared in full with substantive content preserved (formatting/serialization differences only; byte identity is not claimed).
- Historical verified baseline (2026-12-05): branch `docs/adr-expansion-2026-12-03`; PR #1 remains Draft, open and unmerged. Recursive Git tree checkpoint: 442 tracked files, not truncated; integrity manifest has 441 entries because it excludes itself. The 2026-12-04 audit checkpoint was 430 tracked files / 429 integrity entries. This 442/441 checkpoint was superseded by the Phase 2/3 manifests (444/443) and the 2026-12-17 remediation manifests (446/445).
- Structural coverage reconfirmed: 27 capability dossiers; 87 canonical building registry entries across 14 grouped building-blueprint files; 47 JSON Schemas; six domain playbooks and six tool catalogs.
- All 27 capability dossiers have an acceptance section and identify a mission/scope or equivalent capability contract. This is a structural dossier check, not implementation or test evidence.
- Building decomposition is NOT closed: the 14 grouped files do not consistently provide every mandatory per-building field in the Building Blueprint and Lifecycle Standard (notably named accountable owner, service/interface bindings, data/permission classification, resource envelope, dependencies, lifecycle/health source and failure/recovery evidence). The 87 registry rows are not proof of complete operational blueprints.
- Requirement traceability remains design-level: 35 REQ rows map to design documents and verification descriptions, but component IDs, executable test IDs, evidence artifacts and human acceptance are not populated as completed evidence.
- JSON Schema status: 47/47 files parse, declare Draft 2020-12 and pass independent Draft 2020-12 meta-schema validation; unique IDs and bounded static checks also pass. Positive/negative instance fixtures, cross-field/policy invariants, reference resolution, migration and runtime-consumer tests remain unverified.
- API/event documents define logical operations and delivery semantics, but concrete transport bindings, consumer inventories, compatibility matrices and migration/contract-test evidence remain incomplete.
- Specialist domain framework and playbooks exist; canonical reference entries with verified edition/version, license/terms, retrieval date, checksum and held-out benchmark fixtures are not yet evidenced comprehensively.
- OD-031 is CLOSED: JVC-00 is the Central Hub outside JVC-01..JVC-12; JVC-∞ is the separate Expansion Frontier. OD-032 was subsequently CLOSED by owner approval on 2026-12-05. Existing IDs must not be silently renumbered, merged or migrated. Technology choices, target-hardware measurements, host security/P3 and implementation approvals remain outside this documentation closure.
- Final release remains BLOCKED until the listed validation gates have evidence, a reproducible snapshot is produced, and the owner explicitly approves release. OD-031 and OD-032 are CLOSED; they are not release blockers.

## Work order for remaining closure
1. Complete the per-building decomposition audit and normalize every building record against the mandatory blueprint standard without changing stable IDs.
2. Close requirement-to-component/test/evidence traceability with explicit NOT IMPLEMENTED / NOT TESTED states where evidence does not exist.
3. Run positive/negative JSON Schema instance fixtures and compatibility tests in a controlled validation environment; independent Draft 2020-12 meta-schema validation already passes 47/47.
4. Complete API/event consumer and migration contract tests.
5. Verify all local links/anchors, IDs, ownership, dependency cycles and semantic authority invariants across the full tree.
6. Populate licensed reference records and held-out benchmark fixtures; verify terms before use.
7. Re-measure target hardware and preserve host-security/P3 gates separately.
8. Generate a reproducible release snapshot and obtain explicit owner release approval.


## Building decomposition audit
Before claiming City building readiness, read `FINAL_VALIDATION/BUILDING_DECOMPOSITION_AUDIT.md`. It confirms 87 catalog entries and 14 grouped blueprint files are present, but OD-014 remains open because mandatory per-building fields are not consistently complete. Preserve all IDs under the owner-approved OD-032 rule; no migration is authorized.


## Normalized building records and OD-032 decision
Read `03_CIVILIZATION_BLUEPRINT/BUILDING_DECOMPOSITION_REGISTER.md` in full alongside `03_CIVILIZATION_BLUEPRINT/BUILDING_BLUEPRINT_AND_LIFECYCLE_STANDARD.md`, the master building catalog and all 14 grouped source blueprints. The register contains 87/87 normalized source-backed records; `TBD_*` fields are unresolved blockers, not completed values. OD-014 remains open.

Read `FINAL_VALIDATION/OD-032_DECISION_RECORD.md`. The owner approved Option A on 2026-12-05: district-scoped immutable canonical IDs, separate hierarchy/navigation paths and historical aliases only after verified one-to-one provenance/collision checks. OD-032 is CLOSED; preserve every existing ID and do not migrate.


## Binding building identity decision — OD-032 CLOSED
Read FINAL_VALIDATION/OD-032_DECISION_RECORD.md before modifying any City registry, schema, path or alias. The owner approved district-scoped immutable canonical building IDs, separate typed spatial hierarchy/navigation paths, and historical nested identifiers as aliases only after provenance and collision-free one-to-one verification. OD-032 is CLOSED; no migration or alias bulk promotion is authorized. OD-014 remains OPEN because mandatory per-building semantic/operational fields and evidence are incomplete.


## OD-014 service ownership reconciliation — next work

Read `03_CIVILIZATION_BLUEPRINT/BUILDING_TO_SERVICE_OWNERSHIP_CANDIDATE_CROSSWALK.md` alongside `02_MASTER_ARCHITECTURE/SERVICE_OWNERSHIP_AND_SYSTEM_BOUNDARIES.md` and `03_TECHNICAL_DATA_ARCHITECTURE/02_SERVICE_BOUNDARIES_AND_COMPONENT_CATALOG.md`. The 87-row crosswalk is a candidate mapping, not a binding. Resolve every candidate by owner confirmation, identify missing logical service IDs/contract ownership without creating one service per building, then complete facility-level data/permission/resource/dependency/health/failure/accessibility and acceptance evidence. OD-014 remains OPEN until independently verified.


## OD-014 data and resource baselines

Also read `03_CIVILIZATION_BLUEPRINT/BUILDING_DATA_CLASSIFICATION_AND_ACCESS_BASELINE.md` and `BUILDING_RESOURCE_ENVELOPE_BASELINE.md`. Both contain 87-row proposed design baselines, not enforced ACLs or measured budgets. Complete field-level data flows, exact permissions, numeric target-hardware measurements and benchmark evidence before declaring closure.


## Full OD-014 review package

Read these five 87-row baselines with the normalized register and lifecycle standard: service ownership candidate crosswalk; data classification/access baseline; resource envelope baseline; failure/recovery baseline; stewardship/workforce role baseline. Treat every mapping as a proposal, not an authoritative binding. Confirm owner/service IDs and exact contracts, complete facility-level data and permission maps, measure numeric resource envelopes, validate typed dependencies and health/recovery sources, and run authorized accessibility/acceptance tests. OD-014 remains OPEN until evidence and owner review.


## Facility decomposition

Read `03_CIVILIZATION_BLUEPRINT/BUILDING_FACILITY_INVENTORY_AND_GAP_REGISTER.md`. It identifies the 19 buildings with source-explicit Facilities lists and the 68 buildings that need a structured facility decomposition or justified projection-only/not-applicable decision. Do not invent facility IDs or assume one facility equals one service/process.


## Proposed facility decomposition

Read `03_CIVILIZATION_BLUEPRINT/PROPOSED_FACILITY_DECOMPOSITION_68_BUILDINGS.md` for conceptual functional groupings derived from the 68 source descriptions that lacked a structured Facilities list. Treat every grouping as a proposal only; do not mint facility IDs or assume a new process/service. Review, consolidate/reject, then assign owner/service/contracts only after approval.


## Proposed facility decomposition for the 68 source gaps
Read `03_CIVILIZATION_BLUEPRINT/PROPOSED_FACILITY_DECOMPOSITION_68_BUILDINGS.md` with the facility inventory. Treat all groupings as CONCEPTUAL_ONLY proposals derived from source responsibilities. No facility IDs, service bindings or runtime components are assigned. Obtain owner/architecture review before adopting, merging or splitting them.


## Requirement traceability handoff

Read `18_REQUIREMENT_TRACEABILITY/REQUIREMENT_CAPABILITY_ACCEPTANCE_TRACEABILITY_MATRIX.md` with `TRACEABILITY_BASELINE.md`, `PRODUCT_AND_FUNCTIONAL_ID_TRACEABILITY.md`, `13_TESTING_AND_ACCEPTANCE/CAPABILITY_ACCEPTANCE_MATRIX.md` and `MASTER_ACCEPTANCE_TEST_CATALOG.md`. The matrix maps 35 requirements to capabilities and test themes, but exact executable test IDs, fixtures, evidence and human acceptance are still missing. Do not treat test themes as executed tests.


## Service/API/event contract traceability

Read `17_SCHEMAS_AND_CONTRACTS/SERVICE_CONTRACT_CONSUMER_TRACEABILITY_MATRIX.md` with `03_TECHNICAL_DATA_ARCHITECTURE/02_SERVICE_BOUNDARIES_AND_COMPONENT_CATALOG.md`, `20_API_EVENT_CONTRACTS_AND_FAILURE_SEMANTICS.md`, the event catalog and all relevant schemas. It maps 24 logical services to candidate building consumers but does not define concrete transport endpoints, producer/consumer event bindings or compatibility evidence. Resolve consumer gaps and exact contracts before implementation.


## 2026-12-16 baseline and identity handoff

Read these before using any earlier checkpoint as current:

- `00_START_HERE/AUTHORITY_TREE_AND_SEQUENCE_RECONCILIATION.md` — records the duplicate directory-prefix and conflicting gate-sequence conflicts, the interim authority rule, and the requirement not to renumber or bulk-move anything without a separate owner decision.
- `15_ARCHITECTURE_DECISIONS/ADR-0019-UNIFIED_PUBLIC_REPOSITORY_AND_CONTINUOUS_FEATURE_BRANCH_DELIVERY.md` — single public repository `taha-cs-22/JARVIS` (renamed from `taha-cs-22/JARVIS-Master-Blueprint`; rename complete), continuous feature-branch delivery, review/CI requirements and owner-only merge authority.
- `FINAL_VALIDATION/BASELINE_ACCEPTANCE_2026-12-16.md` — baseline candidate B1 (`5f3987c`), the Batch 67 exclusion rationale, evidence locations and explicit non-claims.

Current non-claims: B1 is not a release, is not merged and is not implementation authorization. B1 is pushed as an ancestor of open Draft PR #2 (`docs/public-identity-adr-0019`, created at head `b1b1e43`), which is unmerged; the separate local `docs/baseline-acceptance-2026-12-16` branch itself has not been pushed as its own remote branch. PR #1 remains untouched, Draft and unmerged. Gate 0 remains blocked, and WP-01 may not begin until Gate 0 passes, the baseline PR is reviewed and merged, and the owner explicitly authorizes implementation.

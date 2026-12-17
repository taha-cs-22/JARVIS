# Historical Source-to-Canonical Documentation Crosswalk

**Status:** Batch 01 paragraph-level reconciliation completed (598/598 blocks); Batch 02 source accounting closed (592/592 blocks dispositioned; 592/592 resolved; OD-031 and OD-032 are CLOSED owner decisions, 2026-12-04 and 2026-12-05); Batch 03 source accounting closed (311/311 distinct blocks: 298 new specs + 13-block index version; source manifest 10/10 verified); Batch 04 source accounting closed (405/405 blocks dispositioned; 14/14 manifest paths verified; 9,354 regex-token and 10,466 whitespace-token counts reproduced). Batch 05 source accounting closed (281/281 blocks dispositioned; manifest 12/12 verified); Batch 06 source accounting closed (220/220 blocks dispositioned; manifest 16/16 verified). Batch 07–08: all ten source Markdown documents manually content-reconciled; substantive content preserved with formatting/serialization differences only. Registered Batch 01–08 source reconciliation is complete; independent final validation remains open.

**Purpose:** Show where each historical Batch 01–08 source group is represented in the current canonical repository.

**Rule:** Current canonical documents are authoritative for new implementation planning. Historical source archives are provenance inputs; conflicts must be recorded, not silently resolved.

**As-of note:** Batch-by-batch notes below retain their original as-of status; the current closure status is the one recorded in the Status line and later closure notes.

## Batch 01 — Product, requirements and master architecture
**Historical source:** `JARVIS_Documentation_Batch_01.zip` (12 entries).  
**Canonical destinations:**
- `01_PRODUCT_FOUNDATION/PRODUCT_VISION_AND_NON_NEGOTIABLES.md`
- `01_PRODUCT_FOUNDATION/PRODUCT_REQUIREMENTS_DETAILED.md`
- `01_PRODUCT_FOUNDATION/FUNCTIONAL_REQUIREMENTS_DETAILED.md`
- `01_PRODUCT_FOUNDATION/NON_FUNCTIONAL_REQUIREMENTS_DETAILED.md`
- `02_MASTER_ARCHITECTURE/SYSTEM_CONTEXT_AND_EXTERNAL_ACTORS.md`
- `02_MASTER_ARCHITECTURE/MASTER_ARCHITECTURE_DETAILED.md`
- `02_MASTER_ARCHITECTURE/ARCHITECTURE_PRINCIPLES_AND_INVARIANTS.md`
- `15_ARCHITECTURE_DECISIONS/ADR-0001..ADR-0009`
- `18_REQUIREMENT_TRACEABILITY/HISTORICAL_BATCH_01_REQUIREMENT_ID_CROSSWALK.md`
**Status:** Reconstructed and expanded from historical source and approved follow-up decisions. All 43 historical `JARVIS-REQ-*` IDs have a design crosswalk. Original FR/NFR ID families are retained in detailed requirement specifications. Code/test evidence remains pending.

**Batch 61 Product Vision paragraph reconciliation:** The original `01_PRODUCT_FOUNDATION/01_PRODUCT_VISION.md` member (79 non-empty Markdown blocks) was compared against `01_PRODUCT_FOUNDATION/PRODUCT_VISION_AND_NON_NEGOTIABLES.md`. All 79/79 blocks now have explicit dispositions in `BATCH_COMPLETION_REPORTS/BATCH_61_BATCH01_PRODUCT_VISION_PARAGRAPH_RECONCILIATION.md`; no block is unaccounted for and no material contradiction was found. The canonical vision was supplemented with the exact north-star statement, initial target-user/usage model, evidence-based success measures, explicit non-goals and responsibility boundary. Batch 01 remains open: 519/598 inventoried Batch 01 blocks still require paragraph-level reconciliation.

**Batch 60 PRD section map:** All 17 historical PRD-01..PRD-17 sections in `01_PRODUCT_FOUNDATION/02_PRODUCT_REQUIREMENTS.md` have explicit canonical destinations in `BATCH_COMPLETION_REPORTS/BATCH_60_BATCH01_PRODUCT_REQUIREMENTS_CROSSWALK.md`. The current detailed Product Requirements specification adds PRD-18..PRD-27 as later approved capabilities.

**Batch 62 Product Requirements paragraph reconciliation:** All 69 non-empty blocks in the original `02_PRODUCT_REQUIREMENTS.md` member have explicit dispositions in `BATCH_COMPLETION_REPORTS/BATCH_62_BATCH01_PRODUCT_REQUIREMENTS_PARAGRAPH_RECONCILIATION.md`. The canonical PRD was refined to make historical details explicit. No historical PRD requirement was rejected or left without a destination. The source's district identifiers are retained; count/taxonomy is deliberately deferred to the Batch 02 City source cross-check. Batch 01 now has 148/598 inventoried blocks reconciled (Batches 61–62); 450 remain.

**Batch 63 Functional Requirements paragraph reconciliation:** All 85 non-empty blocks in the original 03_FUNCTIONAL_REQUIREMENTS.md member have explicit dispositions in BATCH_COMPLETION_REPORTS/BATCH_63_BATCH01_FUNCTIONAL_REQUIREMENTS_PARAGRAPH_RECONCILIATION.md. The canonical FR specification was expanded into explicit, testable requirement contracts while preserving later approved requirement families. Batch 01 progress is now 233/598 blocks; 365 remain.

**Batch 64 Non-Functional Requirements paragraph reconciliation:** All 63 non-empty blocks in the original 04_NON_FUNCTIONAL_REQUIREMENTS.md member have explicit dispositions in BATCH_COMPLETION_REPORTS/BATCH_64_BATCH01_NON_FUNCTIONAL_REQUIREMENTS_PARAGRAPH_RECONCILIATION.md. The canonical NFR specification now expresses all 46 historical NFR identifiers as quality contracts and preserves benchmark-dependent targets without inventing measurements. Batch 01 progress is now 296/598 blocks; 302 remain.

**Batch 65 System Context paragraph reconciliation:** All 35 non-empty blocks in the original 02_MASTER_ARCHITECTURE/01_SYSTEM_CONTEXT.md member have explicit dispositions in BATCH_COMPLETION_REPORTS/BATCH_65_BATCH01_SYSTEM_CONTEXT_PARAGRAPH_RECONCILIATION.md. The canonical context was expanded with actor responsibilities, domain ownership, external trust postures, data flow, trust rules, deployment boundaries, failure scenarios and technology non-selection. Batch 01 progress is now 331/598 blocks; 267 remain.

**Batch 66 Master Architecture paragraph reconciliation:** All 74 non-empty blocks in the original 02_MASTER_ARCHITECTURE/02_MASTER_ARCHITECTURE.md member have explicit dispositions in BATCH_COMPLETION_REPORTS/BATCH_66_BATCH01_MASTER_ARCHITECTURE_PARAGRAPH_RECONCILIATION.md. The canonical Master Architecture now includes the logical component/authority catalog, modular-monolith recommendation boundary, IPC, mission sequence, data ownership, event envelope, Model Gateway, resource priority, City and offline contracts. Batch 01 progress is now 405/598 blocks; 193 remain.

**Batch 67 Architecture Principles paragraph reconciliation:** All 53 non-empty blocks in the original 03_ARCHITECTURE_PRINCIPLES.md member have explicit dispositions in BATCH_COMPLETION_REPORTS/BATCH_67_BATCH01_ARCHITECTURE_PRINCIPLES_PARAGRAPH_RECONCILIATION.md. The canonical principles now preserve all 25 historical principles and later approved voice-first/accessibility/human-sovereignty/evolution invariants. ADR-0010 remains Proposed. Batch 01 progress is now 458/598 blocks; 140 remain.

**Batch 68 ADR paragraph reconciliation:** All 76 non-empty blocks in the original ARCHITECTURE_DECISION_RECORDS.md member have explicit dispositions. All 21 historical decisions and all 12 original open decisions are individually mapped; original ACCEPTED/PROPOSED/BENCHMARK_REQUIRED/BASELINE distinctions are preserved. The local-only repository decision is partially superseded only for the private documentation repository. Batch 01 progress is now 534/598 blocks; 64 remain.

**Batch 69 Requirements Traceability paragraph reconciliation:** All 16 non-empty blocks in the original REQUIREMENTS_TRACEABILITY.md member have explicit dispositions. All 43 historical JARVIS-REQ IDs are present in the canonical crosswalk with intended verification methods; no mapping is misrepresented as implementation evidence. Batch 01 progress is now 550/598 blocks; 48 remain.

**Batch 70 README paragraph reconciliation:** All 39 non-empty blocks in the original 00_START_HERE/README.md member have explicit dispositions. The current Start Here README is a concise navigation/authority entry point; detailed OpenCode, governance, local-workspace, host-safety and evidence rules remain in their canonical documents. The historical local-only Git rule is partially superseded only for the private documentation repository.

**Batch 71 Documentation Index and manifest reconciliation:** All nine non-empty blocks in the original DOCUMENTATION_INDEX.md member have explicit dispositions. The original BATCH_01_MANIFEST.json was parsed and verified field-by-field: document_count 11, 11/11 paths present, and 11/11 byte sizes, whitespace word counts and SHA-256 hashes matched the actual ZIP members. The archive contains 12 entries total (11 Markdown + the JSON manifest). Batch 01 is now closed at 598/598 Markdown blocks, with zero unaccounted blocks and zero unresolved dispositions.

## Batch 02 — Civilization City foundation
**Historical source:** `JARVIS_Documentation_Batch_02.zip` (15 entries).  
**Canonical destinations:**
- `03_CIVILIZATION_BLUEPRINT/CIVILIZATION_CITY_MASTER_BLUEPRINT.md`
- `03_CIVILIZATION_BLUEPRINT/CITY_LAYERS_AND_SPATIAL_COORDINATES.md`
- `03_CIVILIZATION_BLUEPRINT/DISTRICT_AND_NEIGHBORHOOD_DIRECTORY.md`
- `03_CIVILIZATION_BLUEPRINT/BUILDING_BLUEPRINT_AND_LIFECYCLE_STANDARD.md`
- `03_CIVILIZATION_BLUEPRINT/BUILDING_BLUEPRINTS/`
- `03_CIVILIZATION_BLUEPRINT/DISTRICTS/`
- `03_CIVILIZATION_BLUEPRINT/CIVILIZATION_OS_ECONOMY_TRANSIT_AND_HISTORY.md`
- `03_CIVILIZATION_BLUEPRINT/CITY_TRANSIT_AND_EXPLORATION_EXPERIENCE.md`
- `03_CIVILIZATION_BLUEPRINT/CITY_ACTIVITY_WEATHER_AND_EVENT_MODEL.md`
- `03_CIVILIZATION_BLUEPRINT/SPECIAL_CITY_SYSTEMS_NEXUS_UNKNOWN_VAULT_AND_REGENERATION.md`
**Status:** Reconstructed and expanded. The canonical registry contains JVC-00 through JVC-12 plus JVC-∞. The approved product direction is 12 principal districts plus Expansion Frontier; the source/current registry count semantics are unresolved under OD-031. Preserve all IDs pending owner clarification. Fourteen building blueprint files and 87 building registry entries are present. The JVC-04/JVC-11 neighborhood directory mismatch was reconciled with detailed district/building specifications. Paragraph-level source reconciliation remains open.

## Batch 03 — Voice and human experience
**Historical source:** `JARVIS_Documentation_Batch_03_Cumulative.zip` (37 entries, cumulative Batches 01–03).  
**Historical voice group:** 10 documents under `04_VOICE_AND_HUMAN_EXPERIENCE/`.  
**Canonical destinations:**
- `04_VOICE_AND_EXPERIENCE/VOICE_FIRST_CONVERSATIONAL_EXPERIENCE.md`
- `04_VOICE_AND_EXPERIENCE/EGYPTIAN_ARABIC_CONVERSATIONAL_SPECIFICATION.md`
- `04_VOICE_AND_EXPERIENCE/WAKE_WORD_AUDIO_AND_PRIVACY_PIPELINE.md`
- `04_VOICE_AND_EXPERIENCE/EGYPTIAN_ARABIC_STT_TTS_EVALUATION.md`
- `04_VOICE_AND_EXPERIENCE/VOICE_RUNTIME_AND_DIALOGUE_STATE_MACHINE.md`
- `04_VOICE_AND_EXPERIENCE/ENERGY_CORE_AND_VISUAL_INTERACTION_SPEC.md`
- `04_VOICE_AND_EXPERIENCE/DESKTOP_WORKSPACES_AND_NAVIGATION.md`
- `04_VOICE_AND_EXPERIENCE/VISUAL_PRESENCE_AND_IDEA_WORKSPACE.md`
- `04_VOICE_AND_EXPERIENCE/ACCESSIBILITY_NOTIFICATIONS_AND_PRESENCE.md`
- `04_VOICE_AND_EXPERIENCE/OPTIONAL_VOICE_IDENTITY_AND_SPEAKER_RECOGNITION.md`
**Status:** Source-derived and expanded. Locked visibility modes, Egyptian Arabic, local wake, STT/TTS benchmark gates, dialogue context, workspaces, visual presence and accessibility are represented. Optional speaker recognition remains pending user decision and disabled by default.

## Batch 04 — Technical/data architecture
**Historical source:** `JARVIS_Documentation_Batch_04_Cumulative.zip` (15 entries).  
**Canonical source folder:** `03_TECHNICAL_DATA_ARCHITECTURE/`.  
**Status:** Original technical/data architecture folder retained. Current master architecture, contracts and capability dossiers provide cross-links and integration. Verify any future changes against the original source archive before superseding a source file.

## Batch 05 — Security, governance and reliability
**Historical source:** `JARVIS_Documentation_Batch_05_Cumulative.zip` (28 entries; cumulative technical/data + security).  
**Canonical source folder:** `04_SECURITY_GOVERNANCE_RELIABILITY/`.  
**Status:** Security/governance source folder retained and expanded. Security testing/release gates and decision/traceability files were updated; original source wording remains available in the Library archive. The canonical folder is not a byte-for-byte mirror of the archive.

## Batch 06 — Infrastructure, deployment and resources
**Historical source:** `JARVIS_Documentation_Batch_06_Cumulative.zip` (45 entries; cumulative Batches 04–06).  
**Canonical source folder:** `05_INFRASTRUCTURE_DEPLOYMENT_RESOURCE_ARCHITECTURE/`.  
**Status:** Infrastructure specifications 00–14 were expanded in place; original archive text remains in the Library ZIP. The current folder is a detailed superseding integration, not a verbatim copy. Infrastructure decision/traceability file remains part of the canonical source folder.

## Batch 07 — Implementation blueprint and adoption
**Historical source:** `JARVIS_Documentation_Batch_07_Cumulative(2).zip` (7 entries; 13,766 bytes).  
**Canonical destinations:**
- `07_IMPLEMENTATION_BLUEPRINT_AND_DEPENDENCY_SEQUENCING/`
- `PHASE_07/`
- `12_IMPLEMENTATION_ROADMAP/`
**Status:** Five Batch 07 Markdown documents have current GitHub counterparts. All five Git blob hashes differ from their original ZIP members, but manual full-text comparison confirmed substantive content preservation; observed differences are Markdown formatting/serialization only. Content reconciliation is complete for these five documents; byte identity is not claimed. Phase 07 candidate/reuse documents are supplemented by `PHASE_07/12_REPOSITORY_REUSE_AND_ADOPTION_GOVERNANCE.md`.

## Batch 07 cumulative archive variant
**Historical source:** `JARVIS_Documentation_Batch_07_Cumulative.zip` and `(1).zip` (58 entries, 135,856 bytes, identical SHA-256).  
**Contents:** The 45 Batch 06 entries plus 13 Phase 07 entries.  
**Status:** Duplicate cumulative archive variant; no separate canonical content is implied.

## Batch 08 — Runtime intelligence and agent workforce
**Historical source:** `JARVIS_Documentation_Batch_08_Cumulative.zip` (13 entries).  
**Canonical destination:** `08_RUNTIME_INTELLIGENCE_AND_AGENT_WORKFORCE/`.  
**Status:** Five Batch 08 Markdown documents have current GitHub counterparts. All five Git blob hashes differ from their original ZIP members, but manual full-text comparison confirmed substantive content preservation; observed differences are Markdown formatting/serialization only. Content reconciliation is complete for these five documents; byte identity is not claimed. The OpenCode master handoff and master architecture add further cross-system integration.

## Provenance and reconciliation status
- Original archive SHA-256 values and inventory are in `SOURCE_ARCHIVE_REGISTER.md`.
- Historical source archives remain in the user's Library; ZIP binaries are not embedded in GitHub.
- Batch 01–03 content is represented through reconstructed/expanded canonical documents; do not label those files as verbatim originals.
- Batch 04–08 current canonical folders may contain expanded/superseding files; where modified in place, original wording remains available in the Library archive.
- Paragraph-level mapping, contradiction resolution, and supersession evidence are still pending. Do not claim full source reconciliation until the final validation report contains a completed mapping.

## Batch 56 provenance clarification — Batch 07–08

A Git-blob comparison of the five Batch 07 implementation/quality/work-package Markdown files and five Batch 08 runtime/intelligence/workforce Markdown files found **10/10 current GitHub blobs are byte-different from the corresponding original ZIP members**. The current files remain canonical expanded integrations, not byte-for-byte copies. The original ZIP members remain historical evidence. Paragraph-level diff, decision preservation, omissions and supersession analysis are still open; a hash mismatch alone does not prove semantic drift.


**Batch 72 Master Map reconciliation:** All 58 non-empty blocks in the original Batch 02 Civilization Master Map source member have explicit dispositions. Fifty-six are resolved; blocks 28–29 are explicitly unresolved pending OD-031 because the source text says 12 principal districts plus Frontier but enumerates JVC-00..JVC-12 plus Frontier. No ID is deleted, renumbered or reclassified. Batch 02 progress: 58/592 blocks reviewed; 56 resolved, two unresolved.


**Batch 73 Spatial Hierarchy and Registry reconciliation:** All 34 non-empty blocks in the original Batch 02 Spatial Hierarchy and Registry source member have explicit dispositions. Thirty-two are resolved; two identifier-pattern blocks remain open under OD-032 because the historical nested building ID format differs from the current canonical district-scoped building ID format. The registry contract was expanded without renaming existing IDs. Batch 02 progress: 92/592 blocks reviewed; 88 resolved, four unresolved under OD-031/OD-032.


**Batch 74 District Directory reconciliation:** All 78 non-empty blocks in the original Batch 02 District Directory have explicit dispositions; 72 resolved, six count-semantics blocks remain open under OD-031. JVC-04 and JVC-11 historical purposes were mapped to later canonical district blueprints and their catalog rows were aligned; no capability was silently discarded. Batch 02 progress: 170/592 blocks reviewed; 160 resolved, 10 unresolved under OD-031/OD-032.


**Batch 75 Neighborhood Directory reconciliation:** All 36 non-empty blocks in the original Batch 02 Neighborhood Directory have explicit dispositions. Historical JVC-04/JVC-11 neighborhood allocations were mapped to the later canonical detailed blueprints and their capabilities redistributed to JVC-02, JVC-04, JVC-11 and specialist services. No capability was silently discarded. Batch 02 progress: 206/592 blocks reviewed; 196 resolved, 10 owner-decision items remain under OD-031/OD-032.


**Batch 76 Building Blueprint Standard reconciliation:** All 35 non-empty blocks in the original Batch 02 Building Blueprint Standard have explicit dispositions. The canonical standard now includes all mandatory blueprint sections, workforce/service/resource/governance contracts, lifecycle semantics, construction/operational gates, anti-patterns and acceptance criteria. One nested-ID example remains subject to OD-032; no existing IDs were changed. Batch 02 progress: 241/592 reviewed; 230 resolved, 11 unresolved owner-decision items remain.


**Batch 77 Central Citadel reconciliation:** All 51 non-empty blocks in the original Batch 02 Central Citadel Blueprint have explicit dispositions and are resolved against the current JVC-00 detailed blueprint. All seven neighborhoods and seven primary buildings are preserved; Executive Intelligence and Mission Control remain Command Tower facilities, and memory/policy/mission ownership boundaries are explicit. The Citadel's symbolic/navigation role may support treating JVC-00 as a hub outside the 12-district count, but OD-031 remains open for owner confirmation. Batch 02 progress: 292/592 reviewed; 281 resolved, 11 owner-decision items remain.


**Batch 78 Intelligence District reconciliation:** All 75 non-empty blocks in the original Batch 02 Intelligence District Blueprint have explicit dispositions and are resolved. The canonical JVC-01 blueprint was expanded with Core Research Case fields, evidence item provenance/freshness/verification, specialist role profiles, external research safety and visual/performance acceptance. Research output remains advisory and does not authorize execution. Batch 02 progress: 367/592 reviewed; 356 resolved, 11 owner-decision items remain.


**Batch 80 Digital Population and Agent Society reconciliation:** All 37 non-empty blocks in the original Batch 02 Digital Population and Agent Society source member were dispositioned. The new canonical spatial/social projection specification separates resident identity, role, execution instance, runtime health and visual representation; preserves demand-driven scheduling; defines evidence-based presence states, handoff lineage, disagreement handling, resource accounting, privacy/security boundaries, failure behavior and renderer-independent acceptance. Agent Workforce remains authoritative for agent descriptors/delegation; Civilization OS owns spatial registry/projection; Mission, Policy, Runtime and Resource services retain their respective authorities. Batch 02 progress: 440/592 blocks reviewed; 429 resolved; 11 owner-decision items remain under OD-031/OD-032.


**Batch 81 City Economy and Resource Exchange reconciliation:** All 38 non-empty blocks in the original Batch 02 City Economy and Resource Exchange source member have explicit dispositions. Added a detailed City-facing accounting/exchange contract covering resource taxonomy, authority ownership, measured/estimated/reserved/forecast semantics, hierarchical mission budgets, idempotent reservations, model/provider routing, scheduler priority alignment, cross-district transfer provenance, cost visibility, storage/cleanup safety and failure/acceptance. Resource Manager/Scheduler and Policy remain authoritative; City cannot mint capacity or authorize spending. Batch 02 progress: 478/592 blocks reviewed; 467 resolved; 11 owner-decision items remain under OD-031/OD-032.


**Batch 82 Transit and Network Systems reconciliation:** All 36 non-empty blocks in the original Batch 02 Transit and Network Systems source member have explicit dispositions. Added the canonical transit/network projection contract covering Physical, Neural, Knowledge, Trust and Mission Transit plus separately governed World Gates; route metadata/provenance/freshness; delivery and authorization semantics; overlay accessibility; failure/revocation and acceptance. Underlying transport, identity, policy, knowledge and mission services retain their authority. Batch 02 progress: 514/592 blocks reviewed; 503 resolved; 11 owner-decision items remain under OD-031/OD-032.


**Batch 83 Living World Events and History reconciliation:** All 39 non-empty blocks in the original Batch 02 Living World Events and History source member have explicit dispositions. Added the canonical time-aware event/history contract covering clock domains, environmental source labels, operational vitality/activity, event envelopes/lifecycle/deduplication, privacy-safe presentation, historical provenance/corrections, Hall of Evolution, approved continuous-evolution cycle, replay and acceptance. City remains a projection; authoritative services retain event/state ownership. Batch 02 progress: 553/592 blocks reviewed; 542 resolved; 11 owner-decision items remain under OD-031/OD-032.


**Batch 84 Expansion and World Gate Governance reconciliation:** All 28 non-empty blocks in the original Batch 02 Expansion and World Gate Governance source member have explicit dispositions. Added the canonical expansion/world-gate governance contract covering proposal identity and evidence, alternatives/duplication review, security/privacy/resource approval, isolated Frontier experiments, world registry, scoped gate contract, default-deny trust, cross-world data/action exchange, separate lifecycle states, compatibility, revocation and retirement. Meta-Architecture may propose but cannot approve/connect. Batch 02 progress: 581/592 blocks reviewed; 570 resolved; 11 owner-decision items remain under OD-031/OD-032.


**Batch 85 Documentation Index and manifest reconciliation:** All 11 non-empty blocks in the original Batch 02 Documentation Index have explicit dispositions. The original BATCH_02_MANIFEST.json was verified 13/13 for source member paths and whitespace-delimited word counts; archive identity is 47,929 bytes, 15 entries and the registered SHA-256. The manifest's 24 cumulative Markdown count is consistent with 11 Batch 01 Markdown files plus 13 new Batch 02 documents. Batch 02 source accounting is closed: 592/592 blocks dispositioned, 581 resolved and 11 explicitly unresolved owner-decision items under OD-031/OD-032; zero unaccounted blocks.


**Batch 86 Batch 03 Voice and Human Experience reconciliation:** All 298 non-empty blocks across the ten new Batch 03 source documents have explicit canonical dispositions. The original BATCH_03_MANIFEST.json was verified 10/10 for member paths, byte sizes, whitespace word counts and SHA-256; total words 6,860. Canonical destinations cover identity/persona, Egyptian Arabic, local wake/audio privacy, STT/TTS benchmark gates, dialogue/context/approval, Energy Core, desktop workspaces, Universal Visual Presentation, accessibility/notifications and human acceptance. STT/TTS selection remains benchmark-gated; locked visibility modes and identity/approval boundaries remain unchanged. Batch 03 source accounting is closed with zero unaccounted blocks.


**Batch 87 Batch 04 Technical and Data Architecture source mapping:** The original Batch 04 archive (38,975 bytes, 15 entries, SHA-256 recorded in Batch 87) and BATCH_MANIFEST.json were verified. All 14 listed source files map to same-path canonical technical/data documents; 9,354 manifest-compatible word tokens and 405 non-empty source blocks were inventoried. This is file/section-outline mapping only; paragraph-level semantic dispositions for all 405 blocks remain pending and must not be claimed complete.


**Batch 87 Batch 04 Technical and Data Architecture reconciliation:** All 405 non-empty blocks across the 14 new Batch 04 source documents have explicit canonical dispositions in the same-name `03_TECHNICAL_DATA_ARCHITECTURE/` specifications and linked cross-cutting contracts. The Batch 04 cumulative archive identity is 38,975 bytes, 15 entries, SHA-256 `22d3a5fdb941f1795348bfecdf46128204fe2b01d9526e2c844dc349ad6f06f8`. The embedded manifest's 9,354 word count is reproduced using regex-style word tokens; the historical inventory's 10,466 count uses whitespace-delimited tokens. This is a counting-method distinction, not an integrity mismatch. Batch 04 source accounting is closed with zero unaccounted blocks; technology choices and final validation remain open.


**Batch 87 Batch 04 Technical and Data Architecture reconciliation closure:** All 405 non-empty blocks across the 14 Batch 04 source members have explicit canonical dispositions in BATCH_87_BATCH04_TECHNICAL_DATA_ARCHITECTURE_RECONCILIATION.md. The archive is 38,975 bytes/15 entries with verified SHA-256; all 14 manifest paths exist. The manifest's 9,354 regex-style token count and the independent 10,466 whitespace-token inventory count are both reproduced under their respective methods. Canonical files are expanded integrations; byte identity is not claimed. Technology decisions, benchmark fixtures, schema meta-validation, API/event consumer tests and final release validation remain open.


**Batch 88 Batch 05 Security, Governance and Reliability reconciliation:** All 281 non-empty blocks across the 12 new Batch 05 source documents have explicit canonical dispositions in the same-name `04_SECURITY_GOVERNANCE_RELIABILITY/` specifications and linked capability/governance contracts. The cumulative archive identity is 64,850 bytes, 28 entries, SHA-256 `5bd8254c0f8eeba604ef313750b6aff31204abbcb4dcb7e94617fb0fce3d7512`; the embedded manifest's 12 file paths and 5,787 regex-style word count are verified. Suggest autonomy, scoped human approval, least privilege, untrusted tool output, local-first privacy, secret protection, audit, recovery and evidence-backed release gates remain normative. Batch 05 source accounting is closed with zero unaccounted blocks.


**Batch 89 Batch 06 Infrastructure, Deployment and Resource Architecture reconciliation:** All 220 non-empty blocks across the 16 new Batch 06 source documents have explicit canonical dispositions in the same-name `05_INFRASTRUCTURE_DEPLOYMENT_RESOURCE_ARCHITECTURE/` specifications and linked runtime/resource/security contracts. The cumulative archive identity is 105,405 bytes, 45 entries, SHA-256 `2c828d6306ced599389b65076d8abc88bed139b16b9a9d6b2c04d62d405d1b9f`; all 16 new source paths are present. The manifest-compatible regex count of 10,140 and historical inventory whitespace count of 10,898 are both reproduced under their distinct methods. Local-first preference, after-logon background runtime/UI separation, Suggest autonomy, resource/cost controls and open technology choices remain intact. Batch 06 source accounting is closed with zero unaccounted blocks.


**Batch 01–08 source reconciliation status:** Batch 01: 598/598 blocks closed; Batch 02: 592/592 blocks dispositioned (592/592 resolved; the eleven owner-decision items were resolved by the CLOSED OD-031/OD-032 decisions); Batch 03: 311/311 distinct blocks closed (298 new subsystem-specification blocks plus 13 blocks in the updated Documentation Index version, Batch 90); Batch 04: 405/405 blocks closed; Batch 05: 281/281 blocks closed; Batch 06: 220/220 blocks closed; Batch 07–08: ten source Markdown documents manually compared in full with canonical counterparts, substantive content preserved and only formatting/serialization differences observed (byte identity not claimed). Source-to-canonical reconciliation is complete for the registered historical source set. Independent validation and human release approval remain open.


**Batch 90 Batch 03 Documentation Index version reconciliation:** The distinct updated Batch 03 `DOCUMENTATION_INDEX.md` source member contains 13 non-empty blocks; all 13 have explicit dispositions in the Batch 90 report. Together with the ten new Batch 03 subsystem specifications reconciled in Batch 86 (298 blocks), Batch 03 source accounting is 311/311. Across Batch 01–06, all 2,407 distinct source blocks are now accounted for. The eleven Batch 02 owner-decision items were resolved by the CLOSED OD-031/OD-032 decisions; Batch 02 is 592/592 resolved. Independent validation and human release approval remain open.


**Batch 90 supplemental Batch 03 index version:** The distinct Documentation Index member in the Batch 03 cumulative archive contains 13 blocks and is not the same source version as the Batch 01 or Batch 02 indexes. All 13 blocks have explicit dispositions in BATCH_90_BATCH03_DOCUMENTATION_INDEX_VERSION_RECONCILIATION.md. Batch 03 therefore totals 311/311 distinct source blocks (298 new specifications + 13 index blocks); Batch 01–06 totals 2,407/2,407, matching the deduplicated inventory baseline.

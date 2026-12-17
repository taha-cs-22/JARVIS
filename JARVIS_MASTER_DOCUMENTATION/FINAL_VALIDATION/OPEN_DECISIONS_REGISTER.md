# Open Decisions Register

| ID | Topic | State | Required action |
|---|---|---|---|
| OD-001 | Raw Batch 01–08 ZIP import to GitHub | Not required for source use; not performed | Preserve archive hashes and source access; import only if a repository-local archive copy is explicitly desired |
| OD-002 | Source-to-decision reconciliation | CLOSED for registered Batch 01–08 source set | Batch 01–06 source blocks have explicit canonical dispositions; Batch 07–08 ten Markdown source documents were manually content-reconciled with substantive content preserved and formatting/serialization differences only (byte identity not claimed). Batch 01 JSON manifest verified 11/11; Batch 02 manifest 13/13; Batch 03: 311/311 distinct blocks (298 new specs + 13-block index version), new-document manifest 10/10; Batch 04/05/06 manifests verified. OD-031 is closed by owner approval (2026-12-04); eight source blocks are thereby resolved. OD-032 was open for three source blocks at the time of the original source reconciliation; owner approval on 2026-12-05 dispositioned all three. Batch 02 is now 592/592 resolved. |
| OD-003 | Realtime voice framework | Candidate only | Benchmark Pipecat vs LiveKit |
| OD-004 | Egyptian Arabic STT/TTS selection | Candidate only | Benchmark engines on consented dialect set |
| OD-005 | Model/provider roster | Dynamic | Review quality, privacy, terms, cost, data classes |
| OD-006 | Real Hindsight backend | Adapter/mock first | Separate data-egress/hosting approval |
| OD-007 | Vector database | Conditional | Prove need and resource fit |
| OD-008 | Device trust protocol | Design baseline | Threat model and enrollment UX validation |
| OD-009 | City rendering stack | Not selected | Prototype/performance/license review |
| OD-010 | Host security validation and P3 gate | Blocked pending separate read-only validation review | Review the separate host validation report; keep incident evidence outside this repository; require explicit approval before P3/Sandbox resumption |
| OD-011 | P3 final acceptance | Incomplete | Exact acceptance report after safety gate |
| OD-012 | Implementation sequence | Design only | Separate implementation approval |
| OD-013 | Machine-readable schemas | 47 schemas published; 47/47 JSON parse and declare Draft 2020-12; 47/47 passed independent Draft 2020-12 meta-schema validation | Positive/negative instance fixtures, `$ref` resolution, cross-field invariants, compatibility, migration and runtime-enforcement tests |
| OD-014 | Per-building capability decomposition | **OPEN — structured design normalization in progress** | 87/87 catalog IDs/source sections map to normalized records. Added 87-row candidate service ownership, data/access, qualitative resource, failure/recovery and stewardship/workforce baselines. Facility inventory: 19 source-explicit Facilities lists; 68 additional conceptual facility decompositions proposed. Still requires owner/architecture confirmation, authoritative service IDs/contracts, facility IDs/interfaces, field-level data maps/permissions, measured budgets, typed dependencies, health/recovery sources, accessibility and acceptance evidence. All bindings remain CONCEPTUAL_ONLY; no operational readiness claimed. See `BUILDING_DECOMPOSITION_AUDIT.md` and the 87-building baseline and facility-decomposition documents. |
| OD-015 | Specialist references and benchmark fixtures | Pending | Curate licensed/consented references and held-out datasets |
| OD-016 | Final cross-document validation | Pending | Relative Markdown link/anchor and explicit internal path checks are automated in the 2026-12-17 validation workflow; ID, dependency cycle and semantic consistency checks remain pending |
| OD-017 | Complete API/event contracts | **OPEN — logical contract/consumer mapping expanded** | Added a 24-service catalog-to-building consumer matrix (337 candidate service/building links; all 24 coded SVC IDs have at least one candidate building consumer). Still requires owner confirmation, concrete transport/endpoint/event schemas, producer-consumer map, auth scopes, idempotency/retry/cancel/health/freshness semantics, compatibility and migration tests. See `SERVICE_CONTRACT_CONSUMER_TRACEABILITY_MATRIX.md`. |
| OD-018 | Device enrollment and trust root | Design baseline | Select key storage and revocation mechanism after threat review |
| OD-019 | Final release snapshot | Pending | Generate checksums, validate all links and schemas, human release review |
| OD-020 | Target-hardware performance baseline | Planning baseline only | Re-measure CPU/RAM/disk/GPU and thermal behavior before selecting local models or rendering technology |
| OD-021 | Product Factory operating profile | Approved design; implementation pending | Preserve Idea Workspace approval boundary and require a scoped work package before building factory automation |
| OD-022 | Optional speaker recognition / voice identity | Explored; not approved or locked | Ask for explicit product decision before enrollment, biometric processing or implementation; keep disabled meanwhile |
| OD-023 | Desktop framework and DODAIOS shell reuse | Existing shell is preferred reuse candidate; exact fit pending audit | Baseline current code and dependencies; preserve window lifecycle, Windows integration, settings, events, notifications, hotkeys and backend connectivity where proven |
| OD-024 | Database/storage stack | Open | Inspect current repository data needs, migration and resource fit before selecting production backend |
| OD-025 | Event transport | Open | Compare in-process/outbox/local IPC and broker only against measured delivery/recovery needs |
| OD-026 | Windows IPC technology | Open | Prototype authenticated local IPC and lifecycle behavior on target OS |
| OD-027 | Installer/update mechanism | Open | Audit existing DODAIOS packaging and Windows deployment before selecting a new installer |
| OD-028 | Quantitative performance budgets | Open | Benchmark actual hardware and workloads before fixing thresholds |
| OD-029 | Local model runtime | Open/deferred | Evaluate model quality, hardware fit, offline value, license and privacy before adoption |

| OD-030 | Cloud provider topology | Open/deferred; no topology selected | Preserve local-first operation; evaluate privacy, data residency, egress, reliability, latency, cost and operational burden only if a demonstrated need exists. Any cloud deployment requires separate explicit user authorization. This carries forward historical JARVIS-OPEN-010. |

| OD-031 | Batch 02 City district-count semantics | **CLOSED — owner approved 2026-12-04** | JVC-00 Central Citadel is the central hub/citadel and is explicitly outside the count of the 12 principal districts. JVC-01 through JVC-12 are the 12 principal districts. JVC-∞ / Expansion Frontier remains a separate expansion domain, not a thirteenth principal district. Preserve all existing IDs and source history; no renumbering, deletion or migration. |

| OD-032 | Spatial entity/building identifier format | **CLOSED — owner approved 2026-12-05 (Option A)** | Existing district-scoped IDs (e.g. `JVC-00-B01`) are the sole immutable canonical building identities. Neighborhood/complex hierarchy is separate typed spatial data and navigation paths. Historical nested IDs are compatibility aliases only after provenance, collision-free one-to-one resolution is verified. Three Batch 02 source blocks are dispositioned; 592/592 resolved. No ID changes, alias bulk promotion or migration. See `OD-032_DECISION_RECORD.md`. |


## Batch 90 status note

OD-002 is closed for the registered historical Batch 01–08 source set. OD-031 is closed by owner approval on 2026-12-04; OD-032 is closed by owner approval on 2026-12-05. Technology-selection decisions, host security/P3 gates and independent final repository validation remain separate.


## Finalization audit addendum — 2026-12-04 (historical checkpoint)

### Verified on the working branch at this checkpoint
- Recursive Git tree at this 2026-12-04 checkpoint: 430 tracked files; not truncated. Historical inventory checkpoints (373, 429, 430, 438, 442) are as-of-time snapshots; later updates supersede them. The current 2026-12-17 remediation manifests record 446 tracked files / 445 self-excluded integrity entries (Phase 2/3 recorded 444/443).
- Structural counts: 27 capability dossiers, 87 building registry entries, 14 grouped building-blueprint files, 47 JSON Schemas, six domain playbooks and six tool catalogs.
- All 27 capability dossiers were inspected at heading/structure level; each contains a dedicated Acceptance section. This does not establish implementation or test completion.
- All 14 grouped building-blueprint files were inspected. Coverage is uneven: several districts provide per-building purpose/controls/acceptance prose, while a number of entries omit mandatory standard fields such as accountable owner, explicit facilities/interfaces, data classes/permissions, resource envelope, dependencies, lifecycle/health source and failure/recovery behavior. OD-014 remains OPEN.
- The canonical building catalog contains 87 IDs in district-scoped form. Do not treat catalog presence as operational existence or acceptance evidence.
- Traceability baseline contains 35 REQ rows with design mapping and verification descriptions; component IDs, exact test IDs, evidence artifact references and human acceptance are not complete.
- The top-level Master Status inconsistency about Batch 06 / historical reconciliation was corrected. Registered Batch 01–08 source reconciliation remains closed; this does not close independent validation.

### Not run / not proven by this 2026-12-04 audit
- Full-repository Markdown link and anchor validation.
- Global uniqueness and cross-reference checks for every requirement, capability, district, neighborhood, building, facility, service and event ID.
- Complete dependency-cycle, duplicate authoritative ownership, semantic contradiction and authority-boundary scan.
- Official JSON Schema Draft 2020-12 meta-schema validation (subsequently passed independently 47/47); positive/negative instances; cross-field, policy, compatibility and migration tests.
- API/event consumer compatibility and migration tests.
- Per-building completion against every mandatory standard field.
- Licensed reference-by-reference verification and held-out benchmark execution.
- Target-hardware measurements, host security clearance, P3/Sandbox approval or implementation readiness.

### Decision and release state
OD-031 is CLOSED by owner approval (2026-12-04): JVC-00 is the Central Hub outside the 12 principal districts JVC-01..JVC-12; JVC-∞ is the separate Expansion Frontier. Eight Batch 02 source blocks formerly held under OD-031 are now resolved. OD-032 is CLOSED by owner approval on 2026-12-05 (Option A); the three source blocks are dispositioned. Existing IDs are preserved; no renumbering or migration was performed. Historical aliases remain unaccepted until individually verified. PR #1 remains Draft and unmerged. Release remains NOT FINAL / NOT RELEASED.


## OD-032 owner decision brief — 2026-12-04

The owner-decision brief is retained as historical provenance only. Its Option A recommendation was explicitly approved on 2026-12-05 and OD-032 is CLOSED. The binding rule is in `OD-032_DECISION_RECORD.md`; no ID rename, bulk alias promotion or migration is authorized.


## Owner decision closure — OD-032 (2026-12-05)

The owner approved Option A: retain existing district-scoped building IDs as the sole immutable canonical identities; represent neighborhood/complex hierarchy through separate typed spatial relationships and navigable paths; accept historical nested identifiers only as verified one-to-one compatibility aliases. The three Batch 02 source blocks formerly held under OD-032 are dispositioned; Batch 02 is 592/592 resolved. No existing IDs changed, no aliases were bulk promoted, and no schema migration or implementation was performed. See `OD-032_DECISION_RECORD.md`. OD-014 and independent validation/release gates remain open.


**Facility proposal update:** the 68 source gaps now have conceptual facility groupings in `PROPOSED_FACILITY_DECOMPOSITION_68_BUILDINGS.md`; 19 source-explicit Facilities lists remain preserved. No facility IDs or bindings assigned. Owner/architecture review is still required.

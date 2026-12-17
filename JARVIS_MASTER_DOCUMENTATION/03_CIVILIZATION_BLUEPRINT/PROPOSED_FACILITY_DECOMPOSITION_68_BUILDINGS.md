# Proposed Facility Decomposition — 68 Buildings

**Status:** CONCEPTUAL_ONLY design proposal derived from existing building purpose, responsibilities, controls and acceptance text.  
**Scope:** The 68 buildings whose source descriptions did not contain a structured `Facilities:` list.  
**Not authorized:** No facility IDs are assigned; no services, processes, databases, agents or runtime bindings are created; no implementation or activation is authorized.

## 1. Decomposition rules

1. Facility names below are **proposed functional groupings**, not claims that the facility already exists.
2. Each grouping should become a facility record only after its purpose, scope, owner, interface, data class, permissions, resource envelope, dependencies, health/failure/recovery and acceptance evidence are reviewed.
3. A facility is not automatically a service, process, database, deployment unit or agent. Multiple facilities may be modules/read models of one service.
4. Reuse the approved logical service catalog where appropriate. Do not create one service per facility or one agent per named facility.
5. A visual room or landmark is not a technical facility unless it maps to an approved capability and truthful state.
6. All commands remain subject to the normal identity, policy, approval, Action Gate and audit path.

## 2. Proposed decompositions

### JVC-01 Intelligence

#### JVC-01-B01 — Reasoning Quarter

**Proposed facility groupings:** Intent normalization and ambiguity ledger; context/constraint assembly; problem decomposition and alternative analysis; uncertainty and provenance explainer.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-01-B02 — Research Library

**Proposed facility groupings:** Source discovery and allowlist manager; source metadata/license/date registry; claim extraction and citation map; research dossier builder.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-01-B03 — Knowledge Graph Conservatory

**Proposed facility groupings:** Entity and identifier registry; typed relationship and temporal-edge manager; provenance/confidence ledger; access-filtered graph retrieval.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-01-B04 — Model Gateway Exchange

**Proposed facility groupings:** Approved provider/profile registry; task and privacy-aware routing planner; quota/health/latency monitor; fallback and usage audit.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-01-B05 — Verification Observatory

**Proposed facility groupings:** Claim decomposition workbench; source quality/freshness evaluator; contradiction and counter-evidence analyzer; claim assessment and uncertainty report.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-01-B06 — Decision Studio

**Proposed facility groupings:** Decision framing and criteria builder; alternatives/trade-off matrix; reversibility/risk analysis; owner decision brief and outcome review.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-01-B07 — Professional Domain Academy

**Proposed facility groupings:** Competency and prerequisite map; curriculum/lesson planner; lab/project catalog; benchmark and mastery-evidence tracker.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

### JVC-04 Civilization

#### JVC-04-B01 — Capability Registry Hall

**Proposed facility groupings:** Canonical descriptor intake; identity/version and duplicate detector; owner/interface/dependency registry; unknown-descriptor quarantine.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-04-B02 — Lifecycle Quarter

**Proposed facility groupings:** Lifecycle state machine and transition guards; compatibility/dependency drift monitor; approval/evidence gate; retirement/archive planner.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-04-B03 — Agent Society Commons

**Proposed facility groupings:** Agent identity/role directory; skills and capability projection; approved assignment/status view; resource/performance evidence projection.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-04-B04 — Economy Exchange

**Proposed facility groupings:** Resource type and unit catalog; capacity/budget projection; reservation/consumption/forecast view; threshold and cost visibility.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-04-B05 — City History Museum

**Proposed facility groupings:** Event timeline and search; actor/time/provenance explorer; mission/lifecycle/incident history views; audit-ledger reference navigator.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-04-B06 — Archive and Regeneration Complex

**Proposed facility groupings:** Archive manifest and lineage catalog; integrity/retention verifier; restore/rebuild proposal workspace; dependency and compatibility review.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

### JVC-05 Governance

#### JVC-05-B01 — Trust Citadel

**Proposed facility groupings:** Principal and device enrollment console; authentication/trust status projection; credential rotation/revocation request workflow; trust evidence and audit view.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-05-B02 — Policy Court

**Proposed facility groupings:** Policy bundle/version browser; rule and scope review; impact/simulation workspace; policy change proposal and approval tracker.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-05-B03 — Approval Chamber

**Proposed facility groupings:** Approval request inbox; exact scope/target/destination/budget inspector; expiry/revocation and requester-separation guard; decision/audit history.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-05-B04 — Privacy Office

**Proposed facility groupings:** Data-flow inventory and purpose register; sensitivity/retention review; provider/connector transfer assessment; privacy exception and consent-withdrawal workflow.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-05-B05 — Compliance Observatory

**Proposed facility groupings:** Control/evidence catalog; access and retention review; dependency/license attestation tracker; gap, exception and provenance report.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-05-B06 — Rights and Sovereignty Center

**Proposed facility groupings:** Personal-data inventory and access request; export/correction/restriction workflow; deletion and derived-index propagation tracker; consent/grant revocation view.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

### JVC-06 Infrastructure

#### JVC-06-B01 — Runtime Station

**Proposed facility groupings:** Runtime process lifecycle view; singleton/session supervisor controls; startup/shutdown and restart policy; health and graceful-degradation monitor.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-06-B02 — Compute Campus

**Proposed facility groupings:** CPU/RAM/GPU capability inventory; resource reservation and admission queue; worker/model concurrency scheduler; pressure and adaptive-degradation controller.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-06-B03 — Storage District

**Proposed facility groupings:** Authoritative store catalog and ownership map; storage adapter and migration planner; retention/backup/restore policy view; disk pressure and integrity monitor.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-06-B04 — Network Exchange

**Proposed facility groupings:** Loopback IPC endpoint registry; outbound destination and egress policy; TLS/DNS/timeout/retry monitor; connection and transfer audit.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-06-B05 — Device Integration Hub

**Proposed facility groupings:** Device enrollment and capability registry; input/output endpoint manager; scoped context handoff builder; revocation and trust-state monitor.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-06-B06 — Reliability Control

**Proposed facility groupings:** Service health and dependency monitor; backup/restore orchestration proposal; incident/degraded-mode workspace; rollback and recovery-drill evidence.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

### JVC-07 Exploration

#### JVC-07-B01 — Discovery Frontier

**Proposed facility groupings:** Discovery question/opportunity queue; permitted-signal and source-scope registry; uncertainty/value triage; user review and scheduling.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-07-B02 — Opportunity Observatory

**Proposed facility groupings:** Goal/trend/capability signal correlator; opportunity hypothesis workbench; evidence/counter-evidence and feasibility analysis; resource/risk ranking.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-07-B03 — Research Expeditions

**Proposed facility groupings:** Research charter and scope planner; source allowlist and budget controller; retrieval/citation capture; reproducibility and dossier exporter.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-07-B04 — External Intelligence Port

**Proposed facility groupings:** External provider/connector intake; schema and signature validator; provenance/sensitivity classifier; quarantine and safe-promotion review.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-07-B05 — Unknown Vault

**Proposed facility groupings:** Unknown/anomaly register; conflicting-claim ledger; confidence and classification queue; investigation and resolution history.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-07-B06 — Possibility Observatory

**Proposed facility groupings:** Capability/world hypothesis generator; alternative-future and scenario comparison; feasibility/resource/dependency assessment; proposal package for human review.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

### JVC-08 Resilience

#### JVC-08-B01 — Threat Intelligence Bastion

**Proposed facility groupings:** Advisory and indicator source registry; indicator normalization/expiry; product/asset exposure correlation; confidence and false-positive review.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-08-B02 — Defensive Operations Center

**Proposed facility groupings:** Incident triage and evidence index; exact-target action proposal builder; impact/rollback/approval review; containment status and audit timeline.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-08-B03 — Backup Sanctuary

**Proposed facility groupings:** Backup schedule and scope catalog; encryption/retention policy; checksum and integrity verification; restore-test result registry.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-08-B04 — Recovery Foundry

**Proposed facility groupings:** Recovery plan and dependency map; verified snapshot/artifact selector; restore/rollback work-package planner; post-recovery validation and evidence.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-08-B05 — Continuity Watch

**Proposed facility groupings:** Health and freshness signal collector; dependency and resource threshold monitor; alert deduplication/priority; degraded-state and recovery tracking.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-08-B06 — Regeneration Complex

**Proposed facility groupings:** Reactivation/reconstitution proposal intake; signed-artifact and provenance verifier; compatibility/dependency migration review; human approval and rollback dossier.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

### JVC-09 Assets

#### JVC-09-B01 — Project Estates

**Proposed facility groupings:** Project and goal registry; milestone/dependency tracker; repository and owner metadata; sensitivity and status provenance view.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-09-B02 — Artifact Gallery

**Proposed facility groupings:** Artifact catalog and search; hash/version/provenance viewer; license/sensitivity/retention filters; scoped delivery/export request.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-09-B03 — Capability Registry Annex

**Proposed facility groupings:** Capability catalog projection; version and compatibility explorer; lifecycle and owner view; dependency graph and stale-state indicator.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-09-B04 — Resource Treasury

**Proposed facility groupings:** Budget and reservation projection; measured/estimated usage ledger view; forecast and cost breakdown; threshold and reconciliation report.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-09-B05 — Digital Legacy Archive

**Proposed facility groupings:** User-selected legacy collection; portable export and integrity manifest; retention/redaction/deletion controls; restoration and retrieval index.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-09-B06 — Ownership and Provenance Registry

**Proposed facility groupings:** Asset owner/controller record; source and derivation lineage; license/permission evidence; downstream-use and publication clearance review.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

### JVC-10 External Relations

#### JVC-10-B01 — Provider Embassy

**Proposed facility groupings:** Provider identity and capability profiles; terms/region/retention catalog; price/quota/availability monitor; approved-provider review and change history.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-10-B02 — Connector Port

**Proposed facility groupings:** Connector descriptor and scope registry; consent/grant lifecycle; sync cursor and webhook validation; token revocation and access audit.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-10-B03 — Partner Exchange

**Proposed facility groupings:** Partner organization identity and verification; collaboration agreement and purpose register; shared-project scope manager; external communication approval queue.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-10-B04 — API Customs

**Proposed facility groupings:** Inbound/outbound schema validator; signature/replay and size/quota checks; data-class and destination policy gate; reject/accept audit trail.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-10-B05 — Trust Federation Gate

**Proposed facility groupings:** Federated principal mapping; audience/scope/expiry validator; signature and revocation checker; trust assertion audit and denial report.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-10-B06 — External Data Review Office

**Proposed facility groupings:** Transfer proposal inbox; exact payload/destination/purpose preview; redaction and provider-term review; approval/denial and audit receipt.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

### JVC-11 Living Systems

#### JVC-11-B01 — Personal OS Quarter

**Proposed facility groupings:** Goal and commitment registry; project/routine planner; schedule and conflict resolver; user review and change-confirmation workflow.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-11-B02 — Learning Academy

**Proposed facility groupings:** Learning goal and curriculum planner; prerequisite and lesson catalog; exercise/lab workspace; progress and evidence journal.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-11-B03 — Mastery Garden

**Proposed facility groupings:** Competency profile and rubric registry; assessment/evidence collector; confidence and known-gap view; expiry/refresh and reassessment planner.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-11-B04 — Attention Sanctuary

**Proposed facility groupings:** Notification class and urgency policy; quiet-hour/focus-mode manager; batching and interruption-cost planner; delivery preference and override view.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-11-B05 — Accessibility Commons

**Proposed facility groupings:** Accessibility preference and mode manager; keyboard/focus/screen-reader audit; captions/voice alternative support; contrast/scale/reduced-motion test workspace.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-11-B06 — Routine and Reflection Studio

**Proposed facility groupings:** User-defined routine registry; reflection and retrospective journal; opt-in reminder/review planner; pause/export/delete controls.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-11-B07 — Human Control Center

**Proposed facility groupings:** Preference and override catalog; privacy/memory/device/autonomy settings projection; high-impact change confirmation; versioned audit and restore view.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

### JVC-12 World Network

#### JVC-12-B01 — Specialist World Gateways

**Proposed facility groupings:** World descriptor and identity registry; capability/interface/version validator; trust/data/permission review; entry and revocation gate.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-12-B02 — Domain Network

**Proposed facility groupings:** Domain and competency registry; cross-domain knowledge relationship map; workflow dependency catalog; provenance and version compatibility view.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-12-B03 — Cross-World Transit

**Proposed facility groupings:** Handoff request and approval planner; minimum-context package builder; recipient/principal/purpose validation; receipt and audit tracker.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-12-B04 — Shared Research Nexus

**Proposed facility groupings:** Shared source/reference catalog; benchmark and artifact metadata; license/sensitivity validation; stale-source and provenance monitor.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-12-B05 — Federation Trust Exchange

**Proposed facility groupings:** World identity assertion registry; signature/audience/scope/expiry validator; revocation and replay defense; trust decision audit.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-12-B06 — World Lifecycle Observatory

**Proposed facility groupings:** World lifecycle state registry; dependency and compatibility drift monitor; activation/security/resource review queue; suspend/deprecate/archive planner.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

### JVC-XF Expansion Frontier

#### JVC-XF-B01 — Unmapped Territories

**Proposed facility groupings:** Unclassified problem-space catalog; source/date/sensitivity/confidence metadata; known-unknown register; bounded investigation proposal.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-XF-B02 — Possibility Observatory

**Proposed facility groupings:** Capability hypothesis workspace; alternative design and scenario comparison; value/feasibility/resource/risk assessment; falsification-test proposal.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-XF-B03 — New World Incubator

**Proposed facility groupings:** Specialist-world charter and scope; capability/owner/dependency map; data/interface/trust-zone design; isolated proposal artifact workspace.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-XF-B04 — Frontier Quarantine Zone

**Proposed facility groupings:** Untrusted artifact intake; bounded parser/scanner adapters; provenance and sensitivity classifier; isolated review and promotion gate.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-XF-B05 — Frontier Review Council

**Proposed facility groupings:** Proposal intake and evidence dossier; overlap/value/privacy/security/license review; resource/maintenance/reversibility assessment; human decision and dissent record.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

#### JVC-XF-B06 — Expansion Registry

**Proposed facility groupings:** Proposal decision and lineage registry; canonical ID/version/ADR record; dependency and approval evidence; Proposed-lifecycle handoff.

**State:** CONCEPTUAL_ONLY; facility IDs, service ownership and contracts TBD.

## 3. Review and validation

- Buildings decomposed: **68/68** of the source entries that lacked a structured Facilities list.
- Existing source-explicit facility lists preserved separately: **19/87**.
- Total building scope represented: **87/87** (19 source-explicit + 68 proposed).
- Facility IDs invented or assigned: **0**.
- Authoritative service bindings asserted: **0**.
- Implementation/commissioning claims: **0**.
- OD-014: **OPEN** until every proposed facility is reviewed, accepted/rejected, mapped to owner/service/contracts and completed with data, permissions, resources, dependencies, health/failure/recovery, accessibility and acceptance evidence.

**Important:** This proposal is an authoring accelerator. It is not an owner decision, technical contract or implementation instruction. Any facility may be merged, split, renamed or rejected during design review; canonical building IDs remain unchanged under OD-032.

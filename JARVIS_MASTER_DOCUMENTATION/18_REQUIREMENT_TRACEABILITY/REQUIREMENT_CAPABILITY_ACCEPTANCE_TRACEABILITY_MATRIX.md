# Requirement → Capability → Acceptance Traceability Matrix

**Status:** Expanded design-level traceability; no implementation or test execution is implied.  
**Source of truth:** `TRACEABILITY_BASELINE.md`, `PRODUCT_AND_FUNCTIONAL_ID_TRACEABILITY.md`, `CAPABILITY_ACCEPTANCE_MATRIX.md` and `MASTER_ACCEPTANCE_TEST_CATALOG.md`.

## 1. Mapping

| Requirement | Requirement focus | Capability mapping | Acceptance group | Minimum acceptance themes | Evidence status |
|---|---|---|---|---|---|
| REQ-001 | Voice-first conversation | CAP-001 Conversational Intelligence | Conversation, intent, context, ambiguity, interruption | Clarification before assumptions; interruption and context continuity | DESIGN_ONLY / NOT_EXECUTED |
| REQ-002 | Local wake and after-logon startup | CAP-002 Voice and Presence; CAP-003 Civilization OS/City | Runtime, wake/audio, startup, singleton | Locality, false wake, singleton, startup delay, no UI auto-open | DESIGN_ONLY / NOT_EXECUTED |
| REQ-003 | Suggest autonomy and explicit approval | CAP-001; CAP-004; CAP-027 | Governance/security, mission, approval | Exact scope, expiry/revocation, deny on ambiguity, no self-approval | DESIGN_ONLY / NOT_EXECUTED |
| REQ-004 | Egyptian Arabic first-class | CAP-002 Voice and Presence | Voice/model/domain benchmark | Egyptian dialect, code-switching, STT/TTS quality, interruption | DESIGN_ONLY / NOT_EXECUTED |
| REQ-005 | Locked visibility modes | CAP-002; CAP-026 | Product/visual/accessibility | Immersive/Compact/Hidden semantics, Hidden no-auto-open, accessible alternatives | DESIGN_ONLY / NOT_EXECUTED |
| REQ-006 | Adaptive presentation invariance | CAP-003; CAP-026; CAP-027 | City/visual, governance/security | Identity/persona/voice/memory/permission/approval invariance across presentation modes | DESIGN_ONLY / NOT_EXECUTED |
| REQ-007 | Idea Workspace collaborative design | CAP-001; CAP-009; CAP-010 | Product, workflow, approval | Versioned collaboration; execution work package only after explicit approval | DESIGN_ONLY / NOT_EXECUTED |
| REQ-008 | City is runtime projection | CAP-003 Civilization OS/City | City/visual, registry, event replay | Canonical ID mapping, provenance/freshness, read-only projection, no authority bypass | DESIGN_ONLY / NOT_EXECUTED |
| REQ-009 | Bounded agent workforce | CAP-004 Agent Workforce | Agents/operations, scheduler, governance | Permission ceiling, budget/concurrency, cancellation, independent review | DESIGN_ONLY / NOT_EXECUTED |
| REQ-010 | Personal Data Sovereignty | CAP-018 Personal Data Sovereignty | Data/knowledge, privacy/security | Inventory, access, export, correction, deletion, connector revocation | DESIGN_ONLY / NOT_EXECUTED |
| REQ-011 | Evidence and truth provenance | CAP-019 Evidence Provenance; CAP-014 Knowledge Verification | Data/knowledge, audit | Source identity, hash/lineage, citation validity, contradiction, tamper evidence | DESIGN_ONLY / NOT_EXECUTED |
| REQ-012 | Temporal Intelligence | CAP-020 Temporal Intelligence | Data/knowledge, time | Time zones, valid-time, correction history, stale-fact behavior | DESIGN_ONLY / NOT_EXECUTED |
| REQ-013 | Reality Versioning | CAP-021 Reality Versioning | Simulation/evolution | Branch isolation, semantic diff, conflict detection, rollback, no production mutation | DESIGN_ONLY / NOT_EXECUTED |
| REQ-014 | Systemic Risk | CAP-022 Systemic Risk | Simulation/evolution, dependency graph | Reproducible cascade scenarios, evidence/assumption separation, mitigation proposal only | DESIGN_ONLY / NOT_EXECUTED |
| REQ-015 | Personal Growth and Mastery | CAP-023 Personal Growth | Learning/evaluation | User-selected goals, evidence-backed assessment, uncertainty and override | DESIGN_ONLY / NOT_EXECUTED |
| REQ-016 | Universal Context Continuity | CAP-024 Context Continuity; CAP-013 Device Ecosystem | Device/handoff, identity, privacy | Device trust, expiry, minimum context, no credential/approval transfer | DESIGN_ONLY / NOT_EXECUTED |
| REQ-017 | Capability Lifecycle | CAP-025 Capability Lifecycle | Registry/version/compatibility | Compatibility, migration, deprecation, rollback, guarded activation | DESIGN_ONLY / NOT_EXECUTED |
| REQ-018 | Universal Accessibility | CAP-026 Accessibility | Accessibility/visual | Keyboard, screen reader, captions, contrast, scaling, reduced motion, nonvisual paths | DESIGN_ONLY / NOT_EXECUTED |
| REQ-019 | JARVIS Meta-Architecture | CAP-027 Meta-Architecture | Governance/evolution | Drift detection and proposals; no self-approval or policy mutation | DESIGN_ONLY / NOT_EXECUTED |
| REQ-020 | Digital Twin and What-if | CAP-006 Digital Twin/Simulation; CAP-016 What-if Engine | Simulation/evolution | Snapshot lineage, reproducibility, uncertainty, production isolation | DESIGN_ONLY / NOT_EXECUTED |
| REQ-021 | Universal Knowledge Graph | CAP-005 Knowledge Graph | Data/knowledge | Access filtering, typed edges, temporal validity, provenance | DESIGN_ONLY / NOT_EXECUTED |
| REQ-022 | Threat Intelligence | CAP-007 Threat Intelligence | Security/defensive operations | Defensive scope, source quality, false positives, safe response and evidence | DESIGN_ONLY / NOT_EXECUTED |
| REQ-023 | Personal Operating System | CAP-008 Personal OS | Personal data, goals, project | User control, commitments, conflicts, connector scope, export/delete | DESIGN_ONLY / NOT_EXECUTED |
| REQ-024 | Venture Studio | CAP-009 Venture Studio | Product/business intelligence | Evidence, assumptions, unit economics, no unapproved spend/outreach | DESIGN_ONLY / NOT_EXECUTED |
| REQ-025 | Engineering Laboratory | CAP-010 Engineering Lab | Sandbox/engineering | Isolation, reproducibility, cleanup, resource caps, no unapproved target | DESIGN_ONLY / NOT_EXECUTED |
| REQ-026 | Opportunity Discovery | CAP-011 Opportunity Discovery | Research/foresight | Source quality, counter-evidence, uncertainty, attention cost, no auto-action | DESIGN_ONLY / NOT_EXECUTED |
| REQ-027 | Digital Legacy | CAP-012 Digital Legacy | Archive/export/recovery | User-selected export, checksum, retention, restore, recipient scope | DESIGN_ONLY / NOT_EXECUTED |
| REQ-028 | Universal Device Ecosystem | CAP-013 Device Ecosystem; CAP-024 Context Continuity | Device/identity/handoff | Enrollment, trust, revocation, minimal handoff, no authority transfer | DESIGN_ONLY / NOT_EXECUTED |
| REQ-029 | Knowledge Verification | CAP-014 Knowledge Verification | Verification/knowledge | Claim decomposition, source assessment, independent corroboration, freshness | DESIGN_ONLY / NOT_EXECUTED |
| REQ-030 | Decision Intelligence | CAP-015 Decision Intelligence | Reasoning/decision | Transparent options, criteria, sensitivity, uncertainty, human decision | DESIGN_ONLY / NOT_EXECUTED |
| REQ-031 | Human Attention Management | CAP-017 Human Attention | Notification/attention | Quiet hours, urgency, deduplication, no covert surveillance | DESIGN_ONLY / NOT_EXECUTED |
| REQ-032 | Product Factory | CAP-009 Venture Studio; CAP-010 Engineering Lab | Product lifecycle, quality, release | Stage traceability, requirements, budgets, quality gates, human release approval | DESIGN_ONLY / NOT_EXECUTED |
| REQ-033 | Runtime service boundaries | CAP-003; CAP-004; CAP-013 | Service/API/event contracts | Contract ownership, IPC auth, idempotency, version compatibility, failure injection | DESIGN_ONLY / NOT_EXECUTED |
| REQ-034 | Resource/cost governance | CAP-004; CAP-006; CAP-009; CAP-010 | Resource/operations | Budget enforcement, pressure handling, provider quota/cost, concurrency and hard caps | DESIGN_ONLY / NOT_EXECUTED |
| REQ-035 | Recoverability | CAP-003; CAP-007; CAP-012; CAP-021 | Infrastructure/recovery | Backup integrity, restore drills, rollback, audit continuity, no auto-reactivation | DESIGN_ONLY / NOT_EXECUTED |

## 2. Traceability rules

- Every requirement must map to at least one capability, architecture owner, component/service contract and exact acceptance test ID before implementation acceptance.
- A capability may satisfy multiple requirements; shared mapping does not erase separate acceptance criteria.
- Test families in the master catalog are themes, not executable test IDs. Exact test IDs, fixtures, build/commit, environment, command, result, evidence artifact, reviewer and date must be recorded after execution.
- A passing test for one requirement does not satisfy another requirement unless the test explicitly covers both and reports each assertion independently.
- Requirements involving identity, policy, approval, audit, secrets, external egress, isolation or destructive actions require negative/failure-path tests in addition to happy paths.
- Design mapping is not implementation evidence. All 35 rows remain `DESIGN_ONLY / NOT_EXECUTED` until attributable runs exist.

## 3. Coverage validation

- Requirement rows mapped: **35/35**.
- Distinct requirement IDs: **35/35**.
- Capability IDs referenced: **27 canonical capabilities** (CAP-001 through CAP-027).
- Exact executable test IDs asserted: **0**.
- Test passes claimed: **0**.
- Implementation/acceptance status: **NOT EVALUATED**.
- Release implication: none; human acceptance and all quality gates remain required.

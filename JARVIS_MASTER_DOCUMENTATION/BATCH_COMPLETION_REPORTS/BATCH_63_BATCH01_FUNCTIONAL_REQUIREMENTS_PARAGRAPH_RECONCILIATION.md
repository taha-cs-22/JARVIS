# Batch 63 — Batch 01 Functional Requirements Paragraph-Level Reconciliation

**Status:** Historical Functional Requirements source member reconciled at paragraph/block level; remaining Batch 01 source members remain open.
**Date:** 2026-12-03
**Scope:** Documentation-only; no implementation authorization.

## 1. Verified source identity
- Archive: JARVIS_Documentation_Batch_01.zip; 45,668 bytes; 12 entries.
- Archive SHA-256: ef872b889c7cdb015c05fd44fc7a209b34accbfe52ff1a5eb8ce2122cdacbe90
- Source member: JARVIS_MASTER_DOCUMENTATION/01_PRODUCT_FOUNDATION/03_FUNCTIONAL_REQUIREMENTS.md
- Source member size: 13,852 bytes.
- Source member SHA-256: 2ec4ea33d9aa404a79681a524be84190a23e98262a4495684f627a3bc091e0fb
- Source member structure: 85 non-empty Markdown blocks.
- Canonical destination: 01_PRODUCT_FOUNDATION/FUNCTIONAL_REQUIREMENTS_DETAILED.md

## 2. Paragraph/block disposition register

All source blocks 1–85 are accounted for. Requirement IDs are preserved; later approved additions remain separately identified.

| Source blocks | Requirement/source content | Disposition | Canonical destination / evidence |
|---|---|---|---|
| 1–3 | Title, document metadata and separator | Provenance retained; source metadata is not implementation evidence | This report §1 |
| 4–11 | Assistant identity, persona separation, dialogue context, contextual references, intent classes, preparation/execution ambiguity and interruption | Preserved and expanded; exact intent and approval distinctions remain normative | FR-ASSIST-001..006; Product Vision §§1–3; Voice Runtime and Dialogue State Machine |
| 12–17 | Local wake states, VAD, STT metadata/uncertainty, TTS events and capability-aware fallback | Preserved and expanded; fallback cannot pretend unavailable offline capabilities exist | FR-VOICE-001..005; Wake Word/Audio Privacy Pipeline; STT/TTS Evaluation |
| 18–23 | Three locked visibility modes, Core state semantics and non-transcript-first conversation | Preserved; adaptive presentation forms are separate and cannot replace visibility modes | FR-UI-001..005; Energy Core; Visual Presence; ADR-0012 |
| 24–31 | Runtime/UI separation, startup, close/shutdown semantics, workspace navigation/context, entity deep links and multi-view composition | Preserved and expanded; approved per-user after-logon startup, no auto-open UI | FR-RUNTIME-001..003; FR-DESKTOP-001..004; Runtime Lifecycle and Recovery |
| 32–40 | Mission definition/readiness/lifecycle/pause/cancel/completion verification and workflow version/dependency/retry behavior | Preserved and expanded; agent self-report alone cannot establish completion; running workflow versions are immutable except through explicit migration | FR-MISSION-001..005; FR-WORKFLOW-001..003; Mission Lifecycle |
| 41–48 | Agent registry/scope/audit/disagreement, skill contracts, tool contracts and side-effect gates | Preserved and expanded; every invocation is task-scoped and external/destructive side effects pass policy/approval | FR-AGENT-001..004; FR-SKILL-001; FR-TOOL-001..002; Agent Workforce |
| 49–53 | Memory category separation, advisory Hindsight, knowledge provenance and freshness | Preserved and expanded; memory cannot authorize, approve or replace audit | FR-MEM-001..002; FR-KNOW-001..002; Evidence Provenance |
| 54–60 | Stable City IDs, spatial-to-operational mapping, lifecycle, event provenance, approved expansion and logical persistence | Preserved and expanded; City mapping never transfers operational ownership; real and decorative activity remain distinguishable | FR-CIV-001..006; Civilization City Master Blueprint; ADR-0013/0018 |
| 61–65 | Universal presentation resolution/composition, data identity/freshness and resource-aware rendering | Preserved and expanded | FR-VIS-001..004; Universal Interface; Resource-Aware Rendering |
| 66–71 | Policy evaluation attributes, exact scoped approval, material-change revalidation, audit fields and core-authority protection | Preserved and expanded; no model/agent/memory/workflow/visual/integration can self-grant authority | FR-GOV-001..005; Security/Governance; ADR-0017 |
| 72–78 | Resource attribution/priority, checkpoints, idempotency, graceful degradation and recovery verification | Preserved and expanded; resource pressure must not starve safety or authorized work | FR-RES-001..002; FR-REL-001..004; Runtime Lifecycle |
| 79–83 | Gateway-mediated integrations, least privilege, credential protection and disconnect/revocation impact | Preserved and expanded | FR-EXT-001..004; Security, Data Sovereignty and Interface contracts |
| 84–85 | Functional acceptance rule and evidence requirements | Preserved and expanded; completion requires implementation reference, reproducible verification, expected-behavior evidence, relevant permission evidence and documented limitations | Functional Requirements acceptance rule; Testing & Acceptance |

## 3. Conflict and supersession review

No historical functional requirement ID or behavior was intentionally rejected.

1. The source defines observable behavior, not implementation technology. Technology selection remains governed by ADRs and benchmark gates.
2. The three visibility modes are locked; adaptive Energy Core/Avatar/Hybrid forms do not change identity, runtime, memory, permissions or approval policy.
3. Runtime startup follows the later approved per-user after-logon background-startup contract, not a pre-logon Windows service. UI does not auto-open.
4. Mission completion requires independent verification or an explicitly authorized human exception; agent self-report is insufficient.
5. A City/spatial mapping never transfers operational-state ownership from its domain service.
6. Hindsight and all memory are advisory; policy, authorization and audit remain authoritative.
7. Approval is exact-scope/version-bound; material target/action/environment/resource/side-effect changes invalidate or require revalidation.
8. Later approved requirement families remain separate from historical identifiers. FR-A11Y-001 is a later approved addition, not a historical Batch 01 ID.
9. This is a design specification. No implementation or test result is implied by the presence of a requirement.

## 4. Canonical specification refinement

The canonical Functional Requirements document was expanded from compressed category summaries into explicit, testable requirement statements. It now preserves the full behavior of all 85 source blocks, including dialogue intent/ambiguity/barge-in; voice readiness, uncertainty and honest fallback; UI/runtime lifecycle; mission readiness and independent completion verification; workflow immutability/migration; agent scope and disagreement; memory/provenance/freshness; City identity/mapping/lifecycle/events/expansion; visual resolution/source/freshness/resource behavior; policy inputs/approval/revalidation/audit; resource/recovery/idempotency; external integration/revocation; and the normative acceptance rule.

Later approved families remain present: data sovereignty, evidence provenance, temporal intelligence, reality branching, systemic risk, personal growth, context continuity, capability lifecycle, accessibility and meta-architecture.

## 5. Coverage accounting
- Functional Requirements source blocks: 85
- Blocks with explicit disposition: 85
- Unaccounted blocks: 0
- Batch 01 blocks reconciled in Batches 61–63: 79 + 69 + 85 = 233
- Batch 01 total source blocks: 598
- Batch 01 blocks still requiring reconciliation: 365

## 6. Next sequence
1. Reconcile the original Non-Functional Requirements source member against canonical NFRs, measurable targets and verification methods.
2. Reconcile system context, master architecture, architecture principles and all 21 historical ADR decisions.
3. Close Batch 01 only after all source members have explicit dispositions and conflicts/supersessions are recorded.
4. Begin Batch 02 City source reconciliation, including district-count/taxonomy verification.

## 7. Scope and release status
Documentation-only. No source code, runtime, host configuration, Firewall, Defender, P3, Windows Sandbox, external service, purchase, deployment or permission was changed. No implementation authorization is created.

PR #1 remains Draft and unmerged. Final release remains blocked by remaining historical source reconciliation and independent validation gates.

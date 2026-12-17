# Batch 68 — Batch 01 Architecture Decision Records Paragraph-Level Reconciliation

**Status:** Historical ADR register reconciled at paragraph/block level; all 21 historical decisions and 12 original open decisions have explicit current dispositions.
**Date:** 2026-12-03
**Scope:** Documentation-only; no implementation authorization.

## 1. Verified source identity
- Archive: JARVIS_Documentation_Batch_01.zip; 45,668 bytes; 12 entries.
- Archive SHA-256: ef872b889c7cdb015c05fd44fc7a209b34accbfe52ff1a5eb8ce2122cdacbe90
- Source member: JARVIS_MASTER_DOCUMENTATION/15_ARCHITECTURE_DECISIONS/ARCHITECTURE_DECISION_RECORDS.md
- Source member size: 10,066 bytes.
- Source member SHA-256: e99193163b4dd9c53d0c6c38ecdeba2a5540f6a98d39f01076d80ed099660cde
- Source member structure: 76 non-empty Markdown blocks.
- Canonical destinations: 15_ARCHITECTURE_DECISIONS/ADR-0001..ADR-0018; 18_REQUIREMENT_TRACEABILITY/HISTORICAL_BATCH_01_ADR_CROSSWALK.md; FINAL_VALIDATION/OPEN_DECISIONS_REGISTER.md.

## 2. Paragraph/block disposition register

All source blocks 1–76 are accounted for.

| Source blocks | Historical decision/register content | Disposition | Current canonical mapping |
|---|---|---|---|
| 1–5 | Register title, metadata, status model and separator | Preserved; ACCEPTED, PROPOSED, BENCHMARK_REQUIRED, OPEN and SUPERSEDED remain distinct states | ADR rules; Historical ADR Crosswalk; Open Decisions Register |
| 6–10 | JARVIS-ADR-001 voice-first primary interaction, rationale, consequences and engine non-selection | Preserved; voice-first/Egyptian Arabic is accepted; STT/TTS selection remains benchmark-gated | ADR-0001; Voice Experience; ADR-0011 |
| 11–13 | JARVIS-ADR-002 local wake-word | Preserved as accepted local requirement; other audio processing stages disclose local/remote behavior separately | ADR-0001; Wake Word/Audio Privacy; FR-VOICE-001 |
| 14–16 | JARVIS-ADR-003 Suggest autonomy and human approval | Preserved as accepted and locked; discovery/proposals permitted within scope; execution/delegation/consequential actions require scoped approval | ADR-0001; ADR-0008; Governance/Approval contracts |
| 17–19 | JARVIS-ADR-004 background runtime independent of UI | Preserved and refined by per-user after-logon Scheduled Task, accepted 20-second delay, no pre-logon runtime and no auto-open UI | ADR-0002; Runtime Architecture; FR-RUNTIME |
| 20–22 | JARVIS-ADR-005 three locked Energy Core visibility modes | Preserved as locked; Immersive/Compact/Hidden are not replaced by other presentation concepts | ADR-0003; FR-UI-001..005 |
| 23–25 | JARVIS-ADR-006 purple holographic Energy Core identity | Preserved; purple/violet/magenta identity and visual constraints retained | ADR-0003; Energy Core specification |
| 26–28 | JARVIS-ADR-007 one primary persona with future extensibility | Preserved; identity/persona/voice/visual/memory/permissions remain separate | ADR-0005; Identity/Persona Governance; FR-ASSIST-002 |
| 29–31 | JARVIS-ADR-008 Civilization as first-class Desktop workspace | Preserved; City is integrated into Desktop with navigation, deep links, persistent context and shared operational data | ADR-0004; Desktop Workspaces; City contracts |
| 32–34 | JARVIS-ADR-009 infinite extensibility with hybrid urban planning | Preserved and expanded by City v2.0; logical infinity does not require all scene assets resident | ADR-0018; City Master Blueprint; ADR-0014 |
| 35–37 | JARVIS-ADR-010 hybrid civilization character | Preserved; living-world atmosphere and professional operational state remain distinguishable | ADR-0016; City/Visual Presence specifications |
| 38–40 | JARVIS-ADR-011 City is projection, not execution authority | Preserved as hard invariant; no City-side executor or policy bypass | ADR-0004; ADR-0013; Master Architecture |
| 41–43 | JARVIS-ADR-012 Hindsight advisory memory | Preserved; memory cannot grant permission, approve actions or replace audit | ADR-0009; Memory Architecture; FR-MEM-002 |
| 44–46 | JARVIS-ADR-013 continuous evolution cycle | Preserved; Observe/Discover/Challenge/Simulate/Propose/Approval/Operate/Evaluate/Learn remains approval-bounded | ADR-0017; CAP-027; ADR-0008 |
| 47–49 | JARVIS-ADR-014 local-first hybrid architecture | Preserved; local where practical, configured/permitted hosted providers, graceful offline degradation | ADR-0007; Model Gateway; NFR-PRIV/REL |
| 50–53 | JARVIS-ADR-015 modular monolith first | Historical status PROPOSED preserved; current ADR-0010 remains Proposed and requires repository/workload evidence before lock-in | ADR-0010; Master Architecture §17.1 |
| 54–56 | JARVIS-ADR-016 technology selection through benchmark | Historical status BENCHMARK_REQUIRED preserved; no technology selection authorized | ADR-0011; Phase 07 Adoption Governance |
| 57–59 | JARVIS-ADR-017 Universal Visual Presentation Engine | Historical status BASELINE preserved; current ADR-0012 remains Baseline design, not an accepted implementation lock | ADR-0012; Universal Interface/Presentation contracts |
| 60–62 | JARVIS-ADR-018 one operational reality, multiple views | Preserved as accepted invariant; shared authoritative entities and reconcilable read models | ADR-0013; Master Architecture data ownership |
| 63–65 | JARVIS-ADR-019 resource-aware 3D streaming and LOD | Historical status BASELINE preserved; current ADR-0014 remains Baseline design with renderer/budgets unselected | ADR-0014; NFR-PERF/RES |
| 66–68 | JARVIS-ADR-020 local-only repository workflow | Historical ACCEPTED decision partially superseded only for the private documentation repository explicitly authorized by the user; source-code publishing, CI/CD and deployment remain unauthorized | ADR-0015; PR #1; repository boundary rules |
| 69–71 | JARVIS-ADR-021 separate design, implementation and operational authorization | Preserved; approval classes are distinct and non-transitive | ADR-0008; OpenCode Implementation Contract; Architecture Principles P23 |
| 72–73 | Separator and open decision register heading | Provenance retained; open items remain separate from accepted ADRs | Open Decisions Register |
| 74 | Twelve original JARVIS-OPEN-001..012 decisions | Preserved and mapped individually below; cloud provider topology made explicit as OD-030 | Open Decisions Register; ADR-0011 |
| 75–76 | ADR change rules | Preserved; accepted decisions change only through a new ADR with supersession reference, evidence, impact, migration, security/resource implications and owner authorization | ADR Governance Rules; Architecture Principles |

## 3. Original open-decision mapping

| Historical open ID | Original topic | Current disposition |
|---|---|---|
| JARVIS-OPEN-001 | Desktop framework | OD-023; existing shell reuse audit and UX/packaging comparison |
| JARVIS-OPEN-002 | 3D engine | OD-009; prototype/performance/license review |
| JARVIS-OPEN-003 | STT engine | OD-004; consented Egyptian Arabic benchmark |
| JARVIS-OPEN-004 | TTS engine | OD-004; voice quality/latency benchmark |
| JARVIS-OPEN-005 | Database stack | OD-024; inspect data needs, migration and resource fit |
| JARVIS-OPEN-006 | Vector/graph technology | OD-007; prove retrieval/relationship need and resource fit |
| JARVIS-OPEN-007 | Event transport | OD-025; compare in-process/outbox/local IPC/broker only against measured needs |
| JARVIS-OPEN-008 | IPC technology | OD-026; authenticated local IPC and Windows lifecycle prototype |
| JARVIS-OPEN-009 | Local model runtime | OD-029; evaluate quality, hardware, offline value, license and privacy |
| JARVIS-OPEN-010 | Cloud provider topology | OD-030 added; no cloud topology selected or deployment authorized |
| JARVIS-OPEN-011 | Installer/update mechanism | OD-027; audit existing DODAIOS packaging and Windows deployment |
| JARVIS-OPEN-012 | Quantitative performance budgets | OD-028; benchmark actual hardware/workloads before fixing thresholds |

## 4. Status and supersession conclusions

- All 14 historical ACCEPTED decisions remain accepted in current mappings, subject to documented later refinements.
- JARVIS-ADR-015 remains PROPOSED; current ADR-0010 remains Proposed.
- JARVIS-ADR-016 remains BENCHMARK_REQUIRED; current ADR-0011 remains Benchmark Required.
- JARVIS-ADR-017 remains BASELINE; current ADR-0012 remains Baseline design.
- JARVIS-ADR-019 remains BASELINE; current ADR-0014 remains Baseline design.
- JARVIS-ADR-020 is the only historical decision partially superseded: private documentation hosting is authorized; source-code publishing, CI/CD and deployment are not.
- The 12 original open decisions remain open or benchmark-dependent; none is silently treated as selected.
- The current ADR register has 18 detailed ADRs because multiple historical decisions were consolidated and later product decisions added. This is not a loss of historical decisions: all 21 IDs are individually mapped.
- No implementation, technology selection, spending or deployment is authorized by this reconciliation.

## 5. Coverage accounting
- ADR source blocks: 76
- Blocks with explicit disposition: 76
- Unaccounted blocks: 0
- Historical decisions mapped: 21/21
- Original open decisions mapped: 12/12
- Batch 01 blocks reconciled in Batches 61–68: 79 + 69 + 85 + 63 + 35 + 74 + 53 + 76 = 534
- Batch 01 total source blocks: 598
- Batch 01 blocks still requiring reconciliation: 64

## 6. Next sequence
1. Reconcile Batch 01 Requirements Traceability source member.
2. Reconcile README and Documentation Index source members.
3. Reconcile the Batch 01 JSON manifest structurally and field-by-field.
4. Close Batch 01 only after all 598 Markdown blocks and its JSON manifest have explicit dispositions and the source/canonical status records agree.

## 7. Scope and release status
Documentation-only. No source code, runtime, host configuration, Firewall, Defender, P3, Windows Sandbox, external service, purchase, deployment or permission was changed. No implementation authorization is created.

PR #1 remains Draft and unmerged. Final release remains blocked by remaining historical source reconciliation and independent validation gates.

# Historical Batch 01 Architecture Decision Crosswalk

**Status:** Reconciled at decision-ID level; paragraph-level source review remains open.  
**Source:** Original `ARCHITECTURE_DECISION_RECORDS.md` in Batch 01 archive.

| Historical decision | Original status | Current mapping | Current treatment |
|---|---|---|---|
| JARVIS-ADR-001 Voice-first interaction | ACCEPTED | ADR-0001; Voice Experience | Preserved |
| JARVIS-ADR-002 Local wake-word | ACCEPTED | ADR-0001; Wake/Audio Pipeline | Preserved |
| JARVIS-ADR-003 Suggest autonomy | ACCEPTED | ADR-0001, ADR-0008; Governance | Preserved |
| JARVIS-ADR-004 Background runtime independent of UI | ACCEPTED | ADR-0002; Runtime Architecture | Refined with after-logon Scheduled Task and accepted 20-second delay |
| JARVIS-ADR-005 Three Energy Core modes | ACCEPTED | ADR-0003 | Locked |
| JARVIS-ADR-006 Purple holographic Energy Core identity | ACCEPTED | ADR-0003; Energy Core specification | Preserved |
| JARVIS-ADR-007 One primary persona/future extensibility | ACCEPTED | ADR-0005; Identity/Persona Governance | Preserved |
| JARVIS-ADR-008 Civilization as first-class desktop workspace | ACCEPTED | ADR-0004; Desktop Workspaces | Preserved |
| JARVIS-ADR-009 Infinite extensibility/hybrid planning | ACCEPTED | ADR-0018; City Master Blueprint | Preserved |
| JARVIS-ADR-010 Hybrid civilization character | ACCEPTED | ADR-0016; City Master Blueprint | Preserved |
| JARVIS-ADR-011 City projection, not execution authority | ACCEPTED | ADR-0004 | Preserved |
| JARVIS-ADR-012 Hindsight advisory memory | ACCEPTED | ADR-0009; Memory Architecture | Preserved |
| JARVIS-ADR-013 Continuous evolution cycle | ACCEPTED | ADR-0017; CAP-027 | Preserved |
| JARVIS-ADR-014 Local-first hybrid architecture | ACCEPTED | ADR-0007; Infrastructure | Preserved |
| JARVIS-ADR-015 Modular monolith first | PROPOSED | ADR-0010 | Remains proposed pending repository/hardware evidence |
| JARVIS-ADR-016 Technology selection by benchmark | BENCHMARK_REQUIRED | ADR-0011; Phase 07 | Open pending benchmark |
| JARVIS-ADR-017 Universal Visual Presentation Engine | BASELINE | ADR-0012; Desktop/City view contracts | Baseline |
| JARVIS-ADR-018 One operational reality, multiple views | ACCEPTED | ADR-0013; City projection | Preserved |
| JARVIS-ADR-019 Resource-aware 3D streaming/LOD | BASELINE | ADR-0014; Rendering spec | Baseline |
| JARVIS-ADR-020 Local-only repository workflow | ACCEPTED | ADR-0015 | Partially superseded: private documentation repo explicitly authorized; source-code push/CI/deployment remain unauthorized |
| JARVIS-ADR-021 Separate design/implementation/operations authorization | ACCEPTED | ADR-0008; OpenCode Master Handoff | Preserved |

## Important status distinctions
- Historical `PROPOSED` and `BENCHMARK_REQUIRED` decisions remain non-accepted.
- The later private documentation repository authorization supersedes only the documentation-hosting restriction; it does not authorize source-code publishing, CI, deployment or public release.
- Later user decisions (e.g. exact post-logon startup mode, adaptive avatar presentation and Idea Workspace) refine earlier baselines and are documented in current ADRs.
- No historical accepted decision is considered implemented merely because its design mapping exists.


## Batch 68 paragraph-level reconciliation

All 76 non-empty blocks in the original Batch 01 ARCHITECTURE_DECISION_RECORDS.md source member were dispositioned in BATCH_COMPLETION_REPORTS/BATCH_68_BATCH01_ARCHITECTURE_DECISIONS_PARAGRAPH_RECONCILIATION.md. All 21 historical JARVIS-ADR-001..021 decisions have explicit current mappings and original status preservation.

Status checkpoint:
- Historical ACCEPTED decisions remain accepted, subject to documented refinements.
- Historical JARVIS-ADR-015 remains PROPOSED; current ADR-0010 remains Proposed.
- Historical JARVIS-ADR-016 remains BENCHMARK_REQUIRED; current ADR-0011 remains Benchmark Required.
- Historical JARVIS-ADR-017 and JARVIS-ADR-019 remain BASELINE; current ADR-0012 and ADR-0014 remain Baseline design.
- Historical JARVIS-ADR-020 is partially superseded only for the private documentation repository explicitly authorized by the user. Source-code publishing, CI/CD and deployment remain unauthorized.
- The 12 original JARVIS-OPEN-001..012 items are individually mapped in the Batch 68 report. JARVIS-OPEN-010 cloud provider topology is now explicitly retained as OD-030.

The current register contains 18 detailed ADRs because historical decisions were consolidated and later product decisions added. All 21 historical IDs remain traceable; this does not imply implementation or acceptance of Proposed/Baseline/Benchmark Required items.

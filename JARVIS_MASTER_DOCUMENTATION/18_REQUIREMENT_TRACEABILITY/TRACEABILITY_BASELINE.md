# Requirement Traceability Baseline

**Status:** Expanded design traceability. **Implementation authorization:** None.

| ID | Requirement | Design documents | Verification |
|---|---|---|---|
| REQ-001 | Voice-first conversation | Product Requirements; Voice Runtime | Natural dialogue and interruption tests |
| REQ-002 | Local wake and after-logon startup | Wake Pipeline; ADR-0002 | Locality, startup, singleton tests |
| REQ-003 | Suggest autonomy and explicit approval | ADR-0008; Approval Contracts | Denial, expiry, scope tests |
| REQ-004 | Egyptian Arabic first-class | STT/TTS Evaluation; Domain voice docs | Dialect/code-switch benchmark |
| REQ-005 | Locked visibility modes | ADR-0003; Energy Core Spec | Immersive/Compact/Hidden tests |
| REQ-006 | Adaptive presentation invariance | ADR-0005; Visual Engine | Identity/policy invariance tests |
| REQ-007 | Idea Workspace collaborative design | ADR-0006; Visual Presence | No work execution before approval |
| REQ-008 | City is runtime projection | ADR-0004; City docs | Registry provenance/no-fabrication |
| REQ-009 | Bounded agent workforce | Agent/Work Package Contracts | Permission, budget, delegation tests |
| REQ-010 | Personal Data Sovereignty | Data Sovereignty and Memory | Inspect/export/correct/delete tests |
| REQ-011 | Evidence and truth provenance | Evidence/Knowledge Contracts | Hash, citation, contradiction tests |
| REQ-012 | Temporal Intelligence | Temporal Time Model | Timezone, valid-time, stale tests |
| REQ-013 | Reality Versioning | Reality Branch Spec | Isolation, diff, merge, rollback |
| REQ-014 | Systemic Risk | Cascade Analysis | Reproducible dependency scenarios |
| REQ-015 | Personal Growth and Mastery | Mastery System, Domain Playbooks | Evidence-backed assessment |
| REQ-016 | Universal Context Continuity | Device/Handoff Contracts | Trust, expiry, no authority transfer |
| REQ-017 | Capability Lifecycle | Lifecycle Governance | Compatibility and rollback |
| REQ-018 | Universal Accessibility | Accessibility Architecture | Keyboard, screen reader, contrast, motion |
| REQ-019 | JARVIS Meta-Architecture | Meta-Architecture | No self-approval/policy mutation |
| REQ-020 | Digital Twin and What-if | Digital Twin and Simulation | Production isolation |
| REQ-021 | Universal Knowledge Graph | Knowledge Graph Architecture | Access filtering and provenance |
| REQ-022 | Threat Intelligence | Threat Protection | Defensive seeded incident drills |
| REQ-023 | Personal Operating System | Personal OS | User control and connector scopes |
| REQ-024 | Venture Studio | Business Intelligence | Evidence and assumption audit |
| REQ-025 | Engineering Laboratory | Experimental Lab | Reproducibility and isolation |
| REQ-026 | Opportunity Discovery | Strategic Foresight | Counter-evidence and noise tests |
| REQ-027 | Digital Legacy | Knowledge Preservation | Export checksum and restore |
| REQ-028 | Universal Device Ecosystem | Device Ecosystem | Enrollment/revocation/handoff |
| REQ-029 | Knowledge Verification | Verification Engine | Claim/source assessment |
| REQ-030 | Decision Intelligence | Decision Architecture | Transparent options/uncertainty |
| REQ-031 | Human Attention Management | Attention Governance | Interruption/noise tests |
| REQ-032 | Product Factory | Product Factory Spec | Stage traceability/release approval |
| REQ-033 | Runtime service boundaries | Service Ownership; API/IPC | Contract and failure-injection tests |
| REQ-034 | Resource/cost governance | Resource Contracts | Budget enforcement |
| REQ-035 | Recoverability | Recovery and Infrastructure | Backup/restore drills |

Each requirement must eventually link to implemented component IDs, exact test IDs, evidence artifacts, and a human acceptance decision. Blank implementation/evidence fields are not passes.


## Requirement → capability → acceptance traceability

Read `REQUIREMENT_CAPABILITY_ACCEPTANCE_TRACEABILITY_MATRIX.md` for a 35/35 requirement mapping to canonical capability IDs and acceptance groups. This is design-level mapping only; exact executable test IDs, fixtures, build/environment references, execution results and human acceptance remain pending. All 35 rows are DESIGN_ONLY / NOT_EXECUTED.

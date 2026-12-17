# Building Stewardship and Workforce Role Baseline — 87 Buildings

**Status:** Proposed role architecture for owner review; no human owner assigned, no agent instantiated and no staffing/capacity claim.  
**Purpose:** Define accountable stewardship roles and skill categories without inventing people or permanent agent populations.

## 1. Role semantics

- Each row names a **proposed accountable stewardship role**, not a person and not an approved service owner.
- The role is responsible for blueprint integrity, owner mapping, interface/version review, data/resource/dependency records, lifecycle evidence and escalation.
- A steward coordinates and reports; it cannot grant permissions, approve its own consequential work, bypass policy, activate services or change user settings.
- Workforce is workload-driven. Use ephemeral specialist agent roles only when a mission is approved and budgeted. No permanent agent per building is implied.
- Human approval remains required for consequential execution, policy/permission changes, external data transfer, purchases, capability/world activation, destructive operations and release decisions.

## 2. Per-building stewardship candidates

| Canonical ID | Building | Proposed accountable role | Required skill categories |
|---|---|---|---|
| `JVC-00-B01` | Core Chamber | Runtime Projection Steward | Runtime/read-model observability |
| `JVC-00-B02` | Orchestration Plaza | Mission Visualization Steward | Mission/work-package lifecycle |
| `JVC-00-B03` | Identity Atrium | Identity Projection Steward | Identity/device trust |
| `JVC-00-B04` | Policy Hall | Policy Transparency Steward | Policy explainability |
| `JVC-00-B05` | Approval Forum | Approval Workflow Steward | Approval scope/expiry |
| `JVC-00-B06` | Audit Archive | Audit Projection Steward | Audit integrity and redaction |
| `JVC-00-B07` | Nexus Concourse | Navigation Steward | Navigation and accessibility |
| `JVC-01-B01` | Reasoning Quarter | Reasoning Domain Steward | Intent/context/planning |
| `JVC-01-B02` | Research Library | Research Knowledge Steward | Source research and licensing |
| `JVC-01-B03` | Knowledge Graph Conservatory | Knowledge Graph Steward | Graph provenance and retrieval |
| `JVC-01-B04` | Model Gateway Exchange | Model Gateway Steward | Provider routing and privacy |
| `JVC-01-B05` | Verification Observatory | Evidence Verification Steward | Evidence quality and uncertainty |
| `JVC-01-B06` | Decision Studio | Decision Analysis Steward | Decision analysis and reversibility |
| `JVC-01-B07` | Professional Domain Academy | Professional Learning Steward | Curriculum and evaluation |
| `JVC-02-B01` | Software Foundry | Software Engineering Steward | Repository engineering and secure change |
| `JVC-02-B02` | Product Factory | Product Lifecycle Steward | Product discovery and release gates |
| `JVC-02-B03` | Design Atelier | UX and Accessibility Steward | Interaction design and accessibility |
| `JVC-02-B04` | Engineering Workshop | Experimentation Steward | Isolation and reproducibility |
| `JVC-02-B05` | Quality Works | Quality Assurance Steward | Independent verification |
| `JVC-02-B06` | Artifact Vault | Artifact Steward | Artifact lineage and retention |
| `JVC-03-B01` | Digital Twin Harbor | Digital Twin Steward | Twin calibration and provenance |
| `JVC-03-B02` | What-if Laboratory | Simulation Steward | Simulation methods and resource bounds |
| `JVC-03-B03` | Scenario Theater | Scenario Visualization Steward | Scenario communication and uncertainty |
| `JVC-03-B04` | Experiment Range | Experiment Execution Steward | Sandboxing and cleanup |
| `JVC-03-B05` | Reality Branch Registry | Reality Branch Steward | Versioning and branch integrity |
| `JVC-03-B06` | Risk Observatory | Risk Analysis Steward | Risk analysis and causal uncertainty |
| `JVC-04-B01` | Capability Registry Hall | Capability Registry Steward | Canonical identity and schema |
| `JVC-04-B02` | Lifecycle Quarter | Lifecycle Governance Steward | Lifecycle guards and compatibility |
| `JVC-04-B03` | Agent Society Commons | Workforce Registry Steward | Agent identity and assignment |
| `JVC-04-B04` | Economy Exchange | Resource Accounting Steward | Resource metering and accounting |
| `JVC-04-B05` | City History Museum | Event History Steward | Event provenance and history |
| `JVC-04-B06` | Archive and Regeneration Complex | Archive and Restoration Steward | Preservation and verified restoration |
| `JVC-05-B01` | Trust Citadel | Identity Trust Steward | Principal/device trust |
| `JVC-05-B02` | Policy Court | Policy Governance Steward | Policy lifecycle and constraints |
| `JVC-05-B03` | Approval Chamber | Approval Governance Steward | Human approval integrity |
| `JVC-05-B04` | Privacy Office | Privacy Steward | Data flow and privacy review |
| `JVC-05-B05` | Compliance Observatory | Compliance Evidence Steward | Control evidence and audit |
| `JVC-05-B06` | Rights and Sovereignty Center | Data Rights Steward | Export/correction/deletion rights |
| `JVC-06-B01` | Runtime Station | Runtime Operations Steward | Process lifecycle and singleton |
| `JVC-06-B02` | Compute Campus | Resource Scheduling Steward | CPU/RAM/GPU quotas and scheduling |
| `JVC-06-B03` | Storage District | Persistence Steward | Storage ownership/retention/backup |
| `JVC-06-B04` | Network Exchange | Network and IPC Steward | IPC, TLS, egress and network security |
| `JVC-06-B05` | Device Integration Hub | Device Integration Steward | Device enrollment and handoff |
| `JVC-06-B06` | Reliability Control | Reliability and Recovery Steward | Health, restore and continuity |
| `JVC-07-B01` | Discovery Frontier | Discovery Steward | Discovery scope and evidence |
| `JVC-07-B02` | Opportunity Observatory | Strategic Foresight Steward | Hypothesis evaluation and constraints |
| `JVC-07-B03` | Research Expeditions | Research Operations Steward | Research methods and source quality |
| `JVC-07-B04` | External Intelligence Port | External Intake Steward | Untrusted input and quarantine |
| `JVC-07-B05` | Unknown Vault | Unknowns Steward | Uncertainty/provenance |
| `JVC-07-B06` | Possibility Observatory | Opportunity Proposal Steward | Feasibility and proposal governance |
| `JVC-08-B01` | Threat Intelligence Bastion | Threat Intelligence Steward | Threat feeds and indicator quality |
| `JVC-08-B02` | Defensive Operations Center | Defensive Operations Steward | Defensive triage and exact-target controls |
| `JVC-08-B03` | Backup Sanctuary | Backup Steward | Backup integrity and restore testing |
| `JVC-08-B04` | Recovery Foundry | Recovery Steward | Recovery planning and rollback |
| `JVC-08-B05` | Continuity Watch | Continuity Steward | Health/degradation observability |
| `JVC-08-B06` | Regeneration Complex | Reconstitution Steward | Verified reactivation and migration |
| `JVC-09-B01` | Project Estates | Project Registry Steward | Project metadata and isolation |
| `JVC-09-B02` | Artifact Gallery | Artifact Portfolio Steward | Artifact discovery and lineage |
| `JVC-09-B03` | Capability Registry Annex | Capability Catalog Steward | Capability version/status projection |
| `JVC-09-B04` | Resource Treasury | Resource Reporting Steward | Budget and usage reporting |
| `JVC-09-B05` | Digital Legacy Archive | Digital Legacy Steward | User-selected preservation/export |
| `JVC-09-B06` | Ownership and Provenance Registry | Provenance and Licensing Steward | Ownership, license and provenance |
| `JVC-10-B01` | Provider Embassy | Provider Steward | Provider terms/regions/retention |
| `JVC-10-B02` | Connector Port | Connector Steward | Connector scopes and revocation |
| `JVC-10-B03` | Partner Exchange | Partner Collaboration Steward | Partner identity and agreements |
| `JVC-10-B04` | API Customs | API Governance Steward | Payload/schema/signature validation |
| `JVC-10-B05` | Trust Federation Gate | Federation Trust Steward | Federated identity and revocation |
| `JVC-10-B06` | External Data Review Office | Egress Review Steward | Exact data/destination/purpose review |
| `JVC-11-B01` | Personal OS Quarter | Personal OS Steward | User-owned goals and commitments |
| `JVC-11-B02` | Learning Academy | Learning Steward | Learning plans and progress |
| `JVC-11-B03` | Mastery Garden | Mastery Evidence Steward | Competency evidence and confidence |
| `JVC-11-B04` | Attention Sanctuary | Attention and Notification Steward | Interruption policy and quiet hours |
| `JVC-11-B05` | Accessibility Commons | Accessibility Steward | Assistive interaction and alternatives |
| `JVC-11-B06` | Routine and Reflection Studio | Routine and Reflection Steward | User-defined routines and reflection |
| `JVC-11-B07` | Human Control Center | User Control Steward | Protected preferences and override governance |
| `JVC-12-B01` | Specialist World Gateways | World Registry Steward | World descriptors and compatibility |
| `JVC-12-B02` | Domain Network | Domain Knowledge Steward | Cross-domain knowledge edges |
| `JVC-12-B03` | Cross-World Transit | World Handoff Steward | Scoped context handoff |
| `JVC-12-B04` | Shared Research Nexus | Shared Research Steward | Shared sources and licenses |
| `JVC-12-B05` | Federation Trust Exchange | Federation Trust Steward | Identity assertions and revocation |
| `JVC-12-B06` | World Lifecycle Observatory | World Lifecycle Steward | World lifecycle and compatibility |
| `JVC-XF-B01` | Unmapped Territories | Unknown Domain Steward | Unknown-space research |
| `JVC-XF-B02` | Possibility Observatory | Capability Hypothesis Steward | Evidence-backed hypotheses |
| `JVC-XF-B03` | New World Incubator | World Design Steward | Specialist-world design |
| `JVC-XF-B04` | Frontier Quarantine Zone | Quarantine Steward | Untrusted content isolation |
| `JVC-XF-B05` | Frontier Review Council | Human Proposal Review Steward | Human-led proposal review |
| `JVC-XF-B06` | Expansion Registry | Expansion Registry Steward | Decision lineage and lifecycle entry |

## 3. Common workforce role categories

These are task-scoped categories, not a standing population:
- **Domain analyst:** clarify scope, assumptions, dependencies and acceptance.
- **Service/component specialist:** verify authoritative owner, APIs, events, schemas and health contracts.
- **Data steward:** classify fields, lineage, retention, redaction, export and deletion.
- **Security/policy reviewer:** review trust boundaries, permissions, egress, isolation and threat/failure conditions.
- **Resource planner:** estimate and measure CPU/RAM/storage/network/model/tool/human-attention budgets.
- **Verification specialist:** define fixtures, execute authorized tests, record exact evidence and distinguish pass/fail/skip.
- **Accessibility reviewer:** verify keyboard, voice, screen reader, captions, contrast, scaling and reduced-motion paths.
- **Human decision owner:** approve consequential scope, policy, external transfer, spending, activation, recovery and release where required.

## 4. Capacity and escalation

No headcount, agent concurrency or on-call schedule is assigned at this design stage. Capacity must be derived from measured task volume, latency, quality, resource consumption and human review load. A child task cannot exceed the parent mission budget. Under pressure, reduce visual detail and pause background discovery before reducing voice/runtime/safety capacity. A steward escalates unresolved ownership, policy, security, resource or acceptance conflicts to the designated human owner; it cannot resolve authority conflicts by itself.

## 5. Validation

- Building role rows: **87/87**.
- Named human owners invented: **0**.
- Permanent agent populations asserted: **0**.
- Staffing/concurrency figures invented: **0**.
- Permissions granted by stewardship role: **0**.
- OD-014: **OPEN** pending owner confirmation, actual service owner assignment, workload/capacity evidence and remaining per-building technical/acceptance details.

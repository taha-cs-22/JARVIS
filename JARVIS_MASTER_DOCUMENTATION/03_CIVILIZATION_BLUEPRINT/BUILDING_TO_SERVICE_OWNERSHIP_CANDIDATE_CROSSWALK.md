# Building-to-Service Ownership Candidate Crosswalk

**Status:** Architecture reconciliation proposal only — not an approved runtime binding, implementation, service activation or commissioning record.  
**Scope:** All 87 canonical City buildings against the existing coded service catalog.

## 1. Interpretation rules

- A building is not automatically a process, microservice, database or agent. Several buildings may be read models over one service.
- The primary candidate is a proposed stewardship/coordination point derived from source-backed building responsibility. It is **not** a verified owner assignment.
- Supporting SVC IDs are candidate authoritative dependencies, not permission for direct database access.
- City projections are read-only unless a separately governed command interface is specified. Visual presence, spatial placement and agent population confer no authority.
- The coded catalog in `03_TECHNICAL_DATA_ARCHITECTURE/02_SERVICE_BOUNDARIES_AND_COMPONENT_CATALOG.md` is the reference for SVC IDs. Runtime Supervisor and Device Gateway are named in `SERVICE_OWNERSHIP_AND_SYSTEM_BOUNDARIES.md` but have no SVC ID there; this discrepancy is recorded below.
- Candidate-only mappings and catalog gaps must not be treated as bindings. No live service, health signal, test, budget or workforce is asserted.
- OD-032 remains binding: existing district-scoped building IDs are immutable canonical identities; spatial paths are separate.

## 2. Candidate crosswalk

### JVC-00

| Canonical ID | Building | Primary candidate | Supporting service candidates | Boundary / gap |
|---|---|---|---|---|
| `JVC-00-B01` | Core Chamber | SVC-CIV projection | Runtime Supervisor; SVC-OBS; SVC-MDL | Read-only; runtime health remains authoritative elsewhere |
| `JVC-00-B02` | Orchestration Plaza | SVC-CIV projection | SVC-MIS; SVC-PLN; SVC-WFL; SVC-AGT; SVC-APR; SVC-EVL | No dispatch or approval authority |
| `JVC-00-B03` | Identity Atrium | SVC-CIV projection | SVC-IDN; SVC-APR; SVC-AUD | Identity authority remains SVC-IDN |
| `JVC-00-B04` | Policy Hall | SVC-CIV projection | SVC-POL; SVC-AUD | Read-only; no policy authoring |
| `JVC-00-B05` | Approval Forum | SVC-CIV projection | SVC-APR; SVC-POL; SVC-AUD | Exact-scope approval only through SVC-APR |
| `JVC-00-B06` | Audit Archive | SVC-CIV projection | SVC-AUD; SVC-DEL | Append-only authority remains SVC-AUD |
| `JVC-00-B07` | Nexus Concourse | SVC-VIS; SVC-CIV navigation | SVC-KNW; SVC-MIS; SVC-IDN | Navigation is not authorization |

### JVC-01

| Canonical ID | Building | Primary candidate | Supporting service candidates | Boundary / gap |
|---|---|---|---|---|
| `JVC-01-B01` | Reasoning Quarter | SVC-REA | SVC-INT; SVC-CTX; SVC-PLN | Untrusted outputs; no privileged authority |
| `JVC-01-B02` | Research Library | SVC-KNW | SVC-TOL; SVC-EVL | External sources untrusted; license/provenance required |
| `JVC-01-B03` | Knowledge Graph Conservatory | SVC-KNW | SVC-CTX; SVC-EVT | Projection only; domain stores authoritative |
| `JVC-01-B04` | Model Gateway Exchange | SVC-MDL | SVC-RSC; SVC-POL; SVC-AUD | Cannot authorize or widen data access |
| `JVC-01-B05` | Verification Observatory | SVC-EVL | SVC-KNW; SVC-AUD | Evidence assessment only |
| `JVC-01-B06` | Decision Studio | SVC-REA | SVC-PLN; SVC-KNW; SVC-RSC | Recommendation only; user decides |
| `JVC-01-B07` | Professional Domain Academy | SVC-PRJ | SVC-KNW; SVC-EVL; SVC-TOL; SVC-SKL | Competence requires evidence |

### JVC-02

| Canonical ID | Building | Primary candidate | Supporting service candidates | Boundary / gap |
|---|---|---|---|---|
| `JVC-02-B01` | Software Foundry | SVC-PRJ | SVC-MIS; SVC-WFL; SVC-TOL; SVC-AGT; SVC-SKL; SVC-EVL; SVC-RSC | Writes only in approved isolated work package |
| `JVC-02-B02` | Product Factory | SVC-PRJ | SVC-PLN; SVC-WFL; SVC-WFL; SVC-MIS; SVC-EVL; SVC-APR | Human release decision |
| `JVC-02-B03` | Design Atelier | SVC-VIS | SVC-PRJ; SVC-EVL | Prototype is not implementation |
| `JVC-02-B04` | Engineering Workshop | SVC-TOL candidate | SVC-RSC; SVC-PRJ; SVC-EVL | Dedicated sandbox execution service missing |
| `JVC-02-B05` | Quality Works | SVC-EVL | SVC-TOL; SVC-PRJ | Test pass grants no release authority |
| `JVC-02-B06` | Artifact Vault | SVC-DEL | SVC-PRJ; SVC-KNW | Storage/retention owner needs explicit mapping |

### JVC-03

| Canonical ID | Building | Primary candidate | Supporting service candidates | Boundary / gap |
|---|---|---|---|---|
| `JVC-03-B01` | Digital Twin Harbor | SVC-CIV projection candidate | SVC-KNW; SVC-OBS; SVC-RSC | No dedicated twin registry/service ID |
| `JVC-03-B02` | What-if Laboratory | SVC-EVL candidate | SVC-RSC; SVC-PRJ | No dedicated simulation execution service |
| `JVC-03-B03` | Scenario Theater | SVC-VIS | SVC-EVL; SVC-KNW | Read-only; hypothetical state labeled |
| `JVC-03-B04` | Experiment Range | SVC-TOL candidate | SVC-EVL; SVC-RSC | No dedicated sandbox/experiment service |
| `JVC-03-B05` | Reality Branch Registry | SVC-CIV candidate | SVC-PRJ; SVC-AUD; SVC-APR | No dedicated reality-branch/version service |
| `JVC-03-B06` | Risk Observatory | SVC-EVL | SVC-KNW; SVC-RSC; SVC-AUD | No autonomous remediation |

### JVC-04

| Canonical ID | Building | Primary candidate | Supporting service candidates | Boundary / gap |
|---|---|---|---|---|
| `JVC-04-B01` | Capability Registry Hall | SVC-CIV | SVC-KNW; SVC-AUD | Duplicate resolution requires human review |
| `JVC-04-B02` | Lifecycle Quarter | SVC-CIV | SVC-APR; SVC-EVL; SVC-AUD | No self-activation |
| `JVC-04-B03` | Agent Society Commons | SVC-AGT | SVC-MIS; SVC-SKL; SVC-RSC; SVC-EVL | Counts from authoritative registry/scheduler only |
| `JVC-04-B04` | Economy Exchange | SVC-RSC | SVC-OBS; SVC-MDL | No budget creation or spending authority |
| `JVC-04-B05` | City History Museum | SVC-EVT | SVC-AUD; SVC-CIV | Projection is not audit source of truth |
| `JVC-04-B06` | Archive and Regeneration Complex | SVC-DEL | SVC-PRJ; SVC-CIV; SVC-EVL | No automatic reactivation |

### JVC-05

| Canonical ID | Building | Primary candidate | Supporting service candidates | Boundary / gap |
|---|---|---|---|---|
| `JVC-05-B01` | Trust Citadel | SVC-IDN | SVC-POL; SVC-AUD | Private keys remain protected |
| `JVC-05-B02` | Policy Court | SVC-POL | SVC-AUD; SVC-APR | Policy changes through protected governance |
| `JVC-05-B03` | Approval Chamber | SVC-APR | SVC-POL; SVC-AUD | Exact action/scope/target/expiry |
| `JVC-05-B04` | Privacy Office | SVC-POL candidate | SVC-KNW; SVC-MEM; SVC-TOL; SVC-AUD | No dedicated privacy/rights service ID |
| `JVC-05-B05` | Compliance Observatory | SVC-EVL | SVC-AUD; SVC-KNW; SVC-TOL | Not a legal certification engine |
| `JVC-05-B06` | Rights and Sovereignty Center | SVC-MEM candidate | SVC-IDN; SVC-KNW; SVC-DEL; SVC-POL | No dedicated data-rights orchestration service |

### JVC-06

| Canonical ID | Building | Primary candidate | Supporting service candidates | Boundary / gap |
|---|---|---|---|---|
| `JVC-06-B01` | Runtime Station | Runtime Supervisor (no SVC ID) | SVC-WFL; SVC-OBS; SVC-EVT | Named in ownership overview, absent from coded service catalog |
| `JVC-06-B02` | Compute Campus | SVC-RSC | SVC-AGT; SVC-MDL; SVC-OBS | Target hardware capacity unmeasured |
| `JVC-06-B03` | Storage District | SVC-DEL candidate | SVC-MEM; SVC-KNW; SVC-AUD | No dedicated storage/persistence service ID |
| `JVC-06-B04` | Network Exchange | SVC-TOL candidate | SVC-IDN; SVC-POL; SVC-OBS | No dedicated network/IPC service ID |
| `JVC-06-B05` | Device Integration Hub | Device Gateway (no SVC ID) | SVC-IDN; SVC-POL; SVC-AUD | Named in ownership overview, absent from coded service catalog |
| `JVC-06-B06` | Reliability Control | SVC-OBS | SVC-DEL; SVC-AUD; SVC-POL | No dedicated backup/recovery orchestrator |

### JVC-07

| Canonical ID | Building | Primary candidate | Supporting service candidates | Boundary / gap |
|---|---|---|---|---|
| `JVC-07-B01` | Discovery Frontier | SVC-KNW | SVC-INT; SVC-EVL; SVC-RSC | Discovery queue is not execution queue |
| `JVC-07-B02` | Opportunity Observatory | SVC-REA | SVC-KNW; SVC-PLN; SVC-RSC | Hypotheses only |
| `JVC-07-B03` | Research Expeditions | SVC-KNW | SVC-TOL; SVC-RSC; SVC-EVL | Bounded research and source allowlists |
| `JVC-07-B04` | External Intelligence Port | SVC-KNW candidate | SVC-TOL; SVC-EVL; SVC-POL | No dedicated quarantine/intake service |
| `JVC-07-B05` | Unknown Vault | SVC-KNW | SVC-EVL; SVC-AUD | Unknowns never auto-promoted |
| `JVC-07-B06` | Possibility Observatory | SVC-REA | SVC-PLN; SVC-KNW; SVC-RSC | No automatic registry creation |

### JVC-08

| Canonical ID | Building | Primary candidate | Supporting service candidates | Boundary / gap |
|---|---|---|---|---|
| `JVC-08-B01` | Threat Intelligence Bastion | SVC-KNW candidate | SVC-TOL; SVC-EVL; SVC-OBS | No dedicated threat-intelligence service |
| `JVC-08-B02` | Defensive Operations Center | SVC-MIS candidate | SVC-WFL; SVC-TOL; SVC-POL; SVC-APR; SVC-AUD | No dedicated defensive-operations service; exact-target approval |
| `JVC-08-B03` | Backup Sanctuary | SVC-DEL candidate | SVC-RSC; SVC-AUD; SVC-IDN | No dedicated backup/immutable storage service |
| `JVC-08-B04` | Recovery Foundry | SVC-DEL candidate | SVC-MIS; SVC-EVL; SVC-APR | No dedicated recovery orchestrator |
| `JVC-08-B05` | Continuity Watch | SVC-OBS | SVC-EVT; SVC-RSC | Observed vs inferred incident distinct |
| `JVC-08-B06` | Regeneration Complex | SVC-CIV candidate | SVC-DEL; SVC-EVL; SVC-POL; SVC-APR | No dedicated reconstitution service |

### JVC-09

| Canonical ID | Building | Primary candidate | Supporting service candidates | Boundary / gap |
|---|---|---|---|---|
| `JVC-09-B01` | Project Estates | SVC-PRJ | SVC-MIS; SVC-IDN; SVC-POL | Metadata only; does not execute projects |
| `JVC-09-B02` | Artifact Gallery | SVC-DEL | SVC-PRJ; SVC-KNW | Hash is not proof of truth/safety/license |
| `JVC-09-B03` | Capability Registry Annex | SVC-CIV | SVC-KNW; SVC-EVL | Read-only lifecycle projection |
| `JVC-09-B04` | Resource Treasury | SVC-RSC | SVC-OBS; SVC-AUD | No transfers, purchases or budget increases |
| `JVC-09-B05` | Digital Legacy Archive | SVC-DEL candidate | SVC-MEM; SVC-PRJ; SVC-AUD | No dedicated legacy service; user-selected retention |
| `JVC-09-B06` | Ownership and Provenance Registry | SVC-KNW candidate | SVC-PRJ; SVC-TOL; SVC-AUD | No dedicated asset/license ownership service |

### JVC-10

| Canonical ID | Building | Primary candidate | Supporting service candidates | Boundary / gap |
|---|---|---|---|---|
| `JVC-10-B01` | Provider Embassy | SVC-MDL | SVC-RSC; SVC-POL; SVC-AUD | Terms/region/retention checked before routing |
| `JVC-10-B02` | Connector Port | SVC-TOL | SVC-IDN; SVC-POL; SVC-AUD | Least-privilege grants and revocation |
| `JVC-10-B03` | Partner Exchange | SVC-PRJ candidate | SVC-IDN; SVC-POL; SVC-APR | No dedicated partner collaboration service |
| `JVC-10-B04` | API Customs | SVC-TOL | SVC-POL; SVC-EVL; SVC-AUD | Validation does not replace authorization |
| `JVC-10-B05` | Trust Federation Gate | SVC-IDN | SVC-POL; SVC-AUD | No trust transitivity or privilege escalation |
| `JVC-10-B06` | External Data Review Office | SVC-APR candidate | SVC-POL; SVC-KNW; SVC-AUD | No dedicated egress-review service |

### JVC-11

| Canonical ID | Building | Primary candidate | Supporting service candidates | Boundary / gap |
|---|---|---|---|---|
| `JVC-11-B01` | Personal OS Quarter | SVC-PRJ candidate | SVC-MIS; SVC-MEM; SVC-APR | No dedicated Personal OS service; field-level PERSONAL classification |
| `JVC-11-B02` | Learning Academy | SVC-PRJ candidate | SVC-KNW; SVC-EVL; SVC-MEM | No dedicated learning service; user controls history |
| `JVC-11-B03` | Mastery Garden | SVC-EVL | SVC-KNW; SVC-MEM | Estimates not credentials |
| `JVC-11-B04` | Attention Sanctuary | No direct SVC ID | SVC-POL; SVC-EVT; SVC-VIS | Notification/attention governance gap |
| `JVC-11-B05` | Accessibility Commons | SVC-VIS | SVC-EVL; SVC-PRJ | Cross-cutting accessibility acceptance |
| `JVC-11-B06` | Routine and Reflection Studio | SVC-MEM candidate | SVC-PRJ; SVC-APR | No dedicated routines service; opt-in/user controlled |
| `JVC-11-B07` | Human Control Center | SVC-VIS interface only | SVC-IDN; SVC-POL; SVC-APR; SVC-MEM; SVC-AUD | UI not authoritative for protected preferences |

### JVC-12

| Canonical ID | Building | Primary candidate | Supporting service candidates | Boundary / gap |
|---|---|---|---|---|
| `JVC-12-B01` | Specialist World Gateways | SVC-CIV | SVC-SKL; SVC-IDN; SVC-POL; SVC-EVL | Unknown/revoked world denied |
| `JVC-12-B02` | Domain Network | SVC-KNW | SVC-PRJ; SVC-EVT | Edges never confer authority |
| `JVC-12-B03` | Cross-World Transit | SVC-MIS candidate | SVC-WFL; SVC-CTX; SVC-IDN; SVC-POL; SVC-APR | No dedicated handoff service; receiver revalidates |
| `JVC-12-B04` | Shared Research Nexus | SVC-KNW | SVC-PRJ; SVC-EVL | License/sensitivity/provenance preserved |
| `JVC-12-B05` | Federation Trust Exchange | SVC-IDN | SVC-POL; SVC-AUD | No privilege escalation |
| `JVC-12-B06` | World Lifecycle Observatory | SVC-CIV | SVC-EVL; SVC-RSC; SVC-APR | Activation needs approval and compatibility review |

### JVC-XF

| Canonical ID | Building | Primary candidate | Supporting service candidates | Boundary / gap |
|---|---|---|---|---|
| `JVC-XF-B01` | Unmapped Territories | SVC-KNW | SVC-EVL; SVC-INT | Unknowns quarantined from execution |
| `JVC-XF-B02` | Possibility Observatory | SVC-REA | SVC-PLN; SVC-KNW; SVC-RSC | Hypotheses only |
| `JVC-XF-B03` | New World Incubator | SVC-PRJ candidate | SVC-WFL; SVC-CIV; SVC-PLN; SVC-EVL | No dedicated world-design service |
| `JVC-XF-B04` | Frontier Quarantine Zone | SVC-TOL candidate | SVC-KNW; SVC-EVL; SVC-POL | No dedicated quarantine/sandbox service |
| `JVC-XF-B05` | Frontier Review Council | SVC-APR | SVC-POL; SVC-EVL; SVC-AUD | Human-led approval |
| `JVC-XF-B06` | Expansion Registry | SVC-CIV | SVC-APR; SVC-AUD; SVC-EVL | Accepted proposals enter Proposed, not Active |

## 3. Service-catalog gaps

The current catalog has no dedicated SVC identity for the following domains:

- Runtime Supervisor and Device Gateway (named in the ownership overview but absent from the coded catalog).
- Persistence/storage and retention; SVC-MEM, SVC-KNW, SVC-DEL and SVC-AUD have distinct data domains and must not be collapsed.
- Network/IPC and egress enforcement.
- Simulation/twin execution and reality-branch lifecycle.
- Sandbox/isolated experiment execution.
- Privacy and user data-rights orchestration.
- Backup/recovery orchestration; Observability does not own restoration.
- Threat intelligence and defensive operations.
- Asset ownership/license provenance.
- Partner collaboration, egress review, Personal OS, learning, attention/notification, routines, world handoff and quarantine.

A gap does not automatically justify a new service. Decide whether an existing service legitimately owns the capability, a module in a shared service is sufficient, or a new boundary is justified by distinct authority, lifecycle, failure domain or resource profile. Do not create one process per building.

## 4. Required owner decisions before binding

For every row, the architecture owner must confirm the proposed owner, reject it with rationale and name the correct owner, accept a projection-only/not-applicable disposition, or open a versioned ADR for a genuinely missing service boundary. An authoritative binding additionally requires exact command/query/event contracts, schema versions, data ownership, data classification, permissions, resource budget, health source, failure/recovery semantics and acceptance fixtures.

## 5. Validation and limits

- Building rows: **87/87**.
- New service IDs created: **0**.
- Live bindings asserted: **0**.
- Runtime services activated: **0**.
- ID changes or migration: **0**.
- OD-014: **OPEN** pending owner confirmation, service contracts, field-level data/resource/failure/accessibility details and acceptance evidence.

This crosswalk creates a concrete review surface for all 87 buildings and exposes architecture gaps. It does not satisfy OD-014 or certify operational readiness.

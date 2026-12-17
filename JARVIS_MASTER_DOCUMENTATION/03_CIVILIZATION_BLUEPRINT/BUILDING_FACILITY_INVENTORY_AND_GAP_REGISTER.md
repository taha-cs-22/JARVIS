# Building Facility Inventory and Gap Register — 87 Buildings

**Status:** Source-derived inventory and gap register; not an approved facility architecture or runtime inventory.  
**Method:** Extracted only explicitly labeled `Facilities:` lists from the normalized source-backed building descriptions. No facility names or IDs are inferred for entries without such a list.

## 1. Inventory result

- Canonical building records checked: **87/87**.
- Buildings with an explicit source `Facilities:` list: **19/87**.
- Buildings without an explicit source facility list: **68/87**.
- Facility IDs invented: **0**.
- Runtime facility bindings asserted: **0**.

An absent list means the source blueprint does not explicitly enumerate facilities in a structured field. It does not prove the building has no facilities; it is a documentation gap that must be resolved by design review.

## 2. Per-building inventory

| Canonical ID | Building | Source-described facilities | Provenance |
|---|---|---|---|
| `JVC-00-B01` | Core Chamber | Runtime status projection, active session summary, health signals, provider state, resource overview, connection state. | `BUILDING_BLUEPRINTS/JVC-00_CENTRAL_CITADEL_BUILDINGS.md` |
| `JVC-00-B02` | Orchestration Plaza | Mission graph, work-package queue, dependency map, blocker panel, approval-wait state, verification status. | `BUILDING_BLUEPRINTS/JVC-00_CENTRAL_CITADEL_BUILDINGS.md` |
| `JVC-00-B03` | Identity Atrium | Session identity, device list, trust state, authentication events, access-review shortcuts. | `BUILDING_BLUEPRINTS/JVC-00_CENTRAL_CITADEL_BUILDINGS.md` |
| `JVC-00-B04` | Policy Hall | Policy version, applicable rules, denial reason catalog, scope summary, policy change proposals. | `BUILDING_BLUEPRINTS/JVC-00_CENTRAL_CITADEL_BUILDINGS.md` |
| `JVC-00-B05` | Approval Forum | Approval inbox, full scope/target/destination/budget details, expiry, diff, risk and rollback summary. | `BUILDING_BLUEPRINTS/JVC-00_CENTRAL_CITADEL_BUILDINGS.md` |
| `JVC-00-B06` | Audit Archive | Correlation timeline, event filters, integrity status, export request, incident links. | `BUILDING_BLUEPRINTS/JVC-00_CENTRAL_CITADEL_BUILDINGS.md` |
| `JVC-00-B07` | Nexus Concourse | Cross-district navigation, search, breadcrumbs, world gateways, mission routes. | `BUILDING_BLUEPRINTS/JVC-00_CENTRAL_CITADEL_BUILDINGS.md` |
| `JVC-01-B01` | Reasoning Quarter | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-01_INTELLIGENCE_BUILDINGS.md` |
| `JVC-01-B02` | Research Library | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-01_INTELLIGENCE_BUILDINGS.md` |
| `JVC-01-B03` | Knowledge Graph Conservatory | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-01_INTELLIGENCE_BUILDINGS.md` |
| `JVC-01-B04` | Model Gateway Exchange | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-01_INTELLIGENCE_BUILDINGS.md` |
| `JVC-01-B05` | Verification Observatory | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-01_INTELLIGENCE_BUILDINGS.md` |
| `JVC-01-B06` | Decision Studio | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-01_INTELLIGENCE_BUILDINGS.md` |
| `JVC-01-B07` | Professional Domain Academy | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-01_INTELLIGENCE_BUILDINGS.md` |
| `JVC-02-B01` | Software Foundry | Repository intake, architecture mapper, requirement tracer, code workspace, dependency inspector, test runner, static-analysis adapters, diff viewer, review queue, rollback workspace. | `BUILDING_BLUEPRINTS/JVC-02_CREATION_BUILDINGS.md` |
| `JVC-02-B02` | Product Factory | Opportunity intake, discovery, requirements studio, user-journey design, architecture desk, roadmap planner, work-package scheduler, quality gate, release dossier. | `BUILDING_BLUEPRINTS/JVC-02_CREATION_BUILDINGS.md` |
| `JVC-02-B03` | Design Atelier | Journey maps, interaction prototypes, component library, visual tokens, voice interaction scripts, accessibility review, responsive layout test bench. | `BUILDING_BLUEPRINTS/JVC-02_CREATION_BUILDINGS.md` |
| `JVC-02-B04` | Engineering Workshop | Disposable workspaces, test fixtures, benchmark runner, simulation harness, artifact capture, cleanup verifier. | `BUILDING_BLUEPRINTS/JVC-02_CREATION_BUILDINGS.md` |
| `JVC-02-B05` | Quality Works | Test plan registry, unit/integration/contract suites, security checks, performance and accessibility labs, regression dashboard, defect triage. | `BUILDING_BLUEPRINTS/JVC-02_CREATION_BUILDINGS.md` |
| `JVC-02-B06` | Artifact Vault | Artifact registry, content-addressed storage adapter, metadata index, retention controller, export builder, integrity verifier. | `BUILDING_BLUEPRINTS/JVC-02_CREATION_BUILDINGS.md` |
| `JVC-03-B01` | Digital Twin Harbor | Entity/state registry, dependency mapper, telemetry adapters, calibration records, snapshot store, model registry. | `BUILDING_BLUEPRINTS/JVC-03_SIMULATION_BUILDINGS.md` |
| `JVC-03-B02` | What-if Laboratory | Scenario builder, parameter registry, execution sandbox, sensitivity analyzer, result comparer. | `BUILDING_BLUEPRINTS/JVC-03_SIMULATION_BUILDINGS.md` |
| `JVC-03-B03` | Scenario Theater | Scenario comparison view, timeline, causal graph, uncertainty bands, decision brief renderer. | `BUILDING_BLUEPRINTS/JVC-03_SIMULATION_BUILDINGS.md` |
| `JVC-03-B04` | Experiment Range | Disposable execution environments, fixture catalog, deterministic runner, resource monitor, artifact capture, cleanup verifier. | `BUILDING_BLUEPRINTS/JVC-03_SIMULATION_BUILDINGS.md` |
| `JVC-03-B05` | Reality Branch Registry | Snapshot registry, parent-child lineage, semantic diff, conflict detector, merge proposal workflow. | `BUILDING_BLUEPRINTS/JVC-03_SIMULATION_BUILDINGS.md` |
| `JVC-03-B06` | Risk Observatory | Dependency graph, fault-tree builder, scenario library, impact propagation, mitigation comparison. | `BUILDING_BLUEPRINTS/JVC-03_SIMULATION_BUILDINGS.md` |
| `JVC-04-B01` | Capability Registry Hall | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-04_CIVILIZATION_BUILDINGS.md` |
| `JVC-04-B02` | Lifecycle Quarter | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-04_CIVILIZATION_BUILDINGS.md` |
| `JVC-04-B03` | Agent Society Commons | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-04_CIVILIZATION_BUILDINGS.md` |
| `JVC-04-B04` | Economy Exchange | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-04_CIVILIZATION_BUILDINGS.md` |
| `JVC-04-B05` | City History Museum | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-04_CIVILIZATION_BUILDINGS.md` |
| `JVC-04-B06` | Archive and Regeneration Complex | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-04_CIVILIZATION_BUILDINGS.md` |
| `JVC-05-B01` | Trust Citadel | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-05_GOVERNANCE_BUILDINGS.md` |
| `JVC-05-B02` | Policy Court | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-05_GOVERNANCE_BUILDINGS.md` |
| `JVC-05-B03` | Approval Chamber | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-05_GOVERNANCE_BUILDINGS.md` |
| `JVC-05-B04` | Privacy Office | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-05_GOVERNANCE_BUILDINGS.md` |
| `JVC-05-B05` | Compliance Observatory | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-05_GOVERNANCE_BUILDINGS.md` |
| `JVC-05-B06` | Rights and Sovereignty Center | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-05_GOVERNANCE_BUILDINGS.md` |
| `JVC-06-B01` | Runtime Station | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-06_INFRASTRUCTURE_BUILDINGS.md` |
| `JVC-06-B02` | Compute Campus | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-06_INFRASTRUCTURE_BUILDINGS.md` |
| `JVC-06-B03` | Storage District | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-06_INFRASTRUCTURE_BUILDINGS.md` |
| `JVC-06-B04` | Network Exchange | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-06_INFRASTRUCTURE_BUILDINGS.md` |
| `JVC-06-B05` | Device Integration Hub | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-06_INFRASTRUCTURE_BUILDINGS.md` |
| `JVC-06-B06` | Reliability Control | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-06_INFRASTRUCTURE_BUILDINGS.md` |
| `JVC-07-B01` | Discovery Frontier | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-07_EXPLORATION_BUILDINGS.md` |
| `JVC-07-B02` | Opportunity Observatory | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-07_EXPLORATION_BUILDINGS.md` |
| `JVC-07-B03` | Research Expeditions | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-07_EXPLORATION_BUILDINGS.md` |
| `JVC-07-B04` | External Intelligence Port | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-07_EXPLORATION_BUILDINGS.md` |
| `JVC-07-B05` | Unknown Vault | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-07_EXPLORATION_BUILDINGS.md` |
| `JVC-07-B06` | Possibility Observatory | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-07_EXPLORATION_BUILDINGS.md` |
| `JVC-08-B01` | Threat Intelligence Bastion | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-08_RESILIENCE_BUILDINGS.md` |
| `JVC-08-B02` | Defensive Operations Center | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-08_RESILIENCE_BUILDINGS.md` |
| `JVC-08-B03` | Backup Sanctuary | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-08_RESILIENCE_BUILDINGS.md` |
| `JVC-08-B04` | Recovery Foundry | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-08_RESILIENCE_BUILDINGS.md` |
| `JVC-08-B05` | Continuity Watch | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-08_RESILIENCE_BUILDINGS.md` |
| `JVC-08-B06` | Regeneration Complex | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-08_RESILIENCE_BUILDINGS.md` |
| `JVC-09-B01` | Project Estates | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-09_ASSETS_BUILDINGS.md` |
| `JVC-09-B02` | Artifact Gallery | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-09_ASSETS_BUILDINGS.md` |
| `JVC-09-B03` | Capability Registry Annex | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-09_ASSETS_BUILDINGS.md` |
| `JVC-09-B04` | Resource Treasury | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-09_ASSETS_BUILDINGS.md` |
| `JVC-09-B05` | Digital Legacy Archive | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-09_ASSETS_BUILDINGS.md` |
| `JVC-09-B06` | Ownership and Provenance Registry | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-09_ASSETS_BUILDINGS.md` |
| `JVC-10-B01` | Provider Embassy | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-10_EXTERNAL_RELATIONS_BUILDINGS.md` |
| `JVC-10-B02` | Connector Port | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-10_EXTERNAL_RELATIONS_BUILDINGS.md` |
| `JVC-10-B03` | Partner Exchange | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-10_EXTERNAL_RELATIONS_BUILDINGS.md` |
| `JVC-10-B04` | API Customs | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-10_EXTERNAL_RELATIONS_BUILDINGS.md` |
| `JVC-10-B05` | Trust Federation Gate | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-10_EXTERNAL_RELATIONS_BUILDINGS.md` |
| `JVC-10-B06` | External Data Review Office | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-10_EXTERNAL_RELATIONS_BUILDINGS.md` |
| `JVC-11-B01` | Personal OS Quarter | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-11_LIVING_SYSTEMS_BUILDINGS.md` |
| `JVC-11-B02` | Learning Academy | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-11_LIVING_SYSTEMS_BUILDINGS.md` |
| `JVC-11-B03` | Mastery Garden | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-11_LIVING_SYSTEMS_BUILDINGS.md` |
| `JVC-11-B04` | Attention Sanctuary | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-11_LIVING_SYSTEMS_BUILDINGS.md` |
| `JVC-11-B05` | Accessibility Commons | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-11_LIVING_SYSTEMS_BUILDINGS.md` |
| `JVC-11-B06` | Routine and Reflection Studio | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-11_LIVING_SYSTEMS_BUILDINGS.md` |
| `JVC-11-B07` | Human Control Center | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-11_LIVING_SYSTEMS_BUILDINGS.md` |
| `JVC-12-B01` | Specialist World Gateways | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-12_WORLD_NETWORK_BUILDINGS.md` |
| `JVC-12-B02` | Domain Network | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-12_WORLD_NETWORK_BUILDINGS.md` |
| `JVC-12-B03` | Cross-World Transit | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-12_WORLD_NETWORK_BUILDINGS.md` |
| `JVC-12-B04` | Shared Research Nexus | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-12_WORLD_NETWORK_BUILDINGS.md` |
| `JVC-12-B05` | Federation Trust Exchange | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-12_WORLD_NETWORK_BUILDINGS.md` |
| `JVC-12-B06` | World Lifecycle Observatory | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-12_WORLD_NETWORK_BUILDINGS.md` |
| `JVC-XF-B01` | Unmapped Territories | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-INFINITY_FRONTIER_BUILDINGS.md` |
| `JVC-XF-B02` | Possibility Observatory | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-INFINITY_FRONTIER_BUILDINGS.md` |
| `JVC-XF-B03` | New World Incubator | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-INFINITY_FRONTIER_BUILDINGS.md` |
| `JVC-XF-B04` | Frontier Quarantine Zone | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-INFINITY_FRONTIER_BUILDINGS.md` |
| `JVC-XF-B05` | Frontier Review Council | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-INFINITY_FRONTIER_BUILDINGS.md` |
| `JVC-XF-B06` | Expansion Registry | **NOT_ENUMERATED_IN_SOURCE** — requires facility decomposition; do not infer | `BUILDING_BLUEPRINTS/JVC-INFINITY_FRONTIER_BUILDINGS.md` |

## 3. Facility record required for every enumerated facility

Before any facility can be considered a valid building component, define:
- stable facility ID allocated through the approved ID convention (no ad hoc ID creation);
- facility purpose, scope, inclusion/exclusion and users;
- owning service/component ID and accountable stewardship role;
- inputs, outputs, commands, queries, events and schema versions;
- data classes, retention, permissions, external destinations and audit events;
- resource envelope, concurrency, quotas, saturation and priority;
- dependencies and typed relationships;
- health source, freshness, failure modes, degraded behavior and recovery;
- lifecycle, version compatibility and deprecation behavior;
- acceptance criteria, fixtures, test IDs and attributable evidence.

A facility is a logical capability grouping, not necessarily a process, microservice, deployment unit, database or agent.

## 4. Gap disposition

For the **68** buildings without explicit source facility lists, the next design pass must either:
1. author a facility decomposition from an approved building purpose and boundary;
2. explicitly state that the building is a read-only projection with no independently managed facility (with rationale); or
3. mark the relevant facility category not applicable (with rationale).

Do not silently treat a broad paragraph as a verified facility list. Do not create one service/process per facility. Reuse existing authoritative services where justified, and keep City projections read-only.

## 5. Relationship to OD-014

This inventory closes only the source-facility enumeration audit. It does not close facility-level interface contracts, service ownership, data classification, resource budgets, health/failure/recovery, accessibility or acceptance evidence. **OD-014 remains OPEN.**


## Proposed facility decomposition added — 2026-12-05

The 68 source descriptions without structured Facilities lists now have a separate proposed functional decomposition in `PROPOSED_FACILITY_DECOMPOSITION_68_BUILDINGS.md`. These are CONCEPTUAL_ONLY groupings derived from each building's documented purpose and controls. They do not assign facility IDs, owners, service bindings or runtime processes. They require review and may be merged, split or rejected. The 19 source-explicit lists remain separately preserved. The source-enumeration gap is therefore supplemented by a proposal for all 68 missing entries, not treated as an approved final inventory.

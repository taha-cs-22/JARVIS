# Building Blueprint and Lifecycle Standard

**Status:** Approved design baseline; implementation authorization: none.
**Purpose:** Every meaningful City building is an operationally honest spatial entry point to a coherent capability, service, team, data domain or operational view. A building is not merely a 3D model or decorative landmark.

## 1. Identity and purpose

Every building blueprint shall define:
- Stable building ID; canonical and display names.
- District, neighborhood and spatial parent.
- Building type and blueprint/schema version.
- Lifecycle and design state.
- Mission statement, purpose, primary users and expected value.
- Included responsibilities and explicit exclusions.
- Expected outputs, measurable success criteria and acceptance evidence.

Display labels may change; stable IDs do not. The nested historical ID pattern remains subject to OD-032; do not rename existing records.

## 2. Leadership and stewardship

Each building has an accountable service owner or stewardship role. A deputy/backup and human escalation role are defined where justified. Stewardship duties and decision limits must be explicit.

A Director is a coordination and reporting role, not an unrestricted authority. It cannot grant permissions beyond its scope, override policy or bypass the mission/execution path.

## 3. Workforce and population

Blueprints define:
- Agent role categories, required skills and capabilities.
- Human review and escalation requirements.
- Capacity model, scheduling and concurrency limits.
- On-call behavior where relevant.
- Agent lifecycle and quality/performance criteria.

Do not instantiate a permanent agent for every named role unless measured workload, resource use and operational need justify it. Agent definitions and individual permissions remain separate from the building's visual population.

## 4. Facilities and services

For each facility, record facility ID, purpose, inputs/outputs, owning component/service, access policy, resource needs, health/readiness signals, dependencies and failure behavior.

For each operational service, record:
- Runtime/service binding and authoritative owner.
- Commands supported and policy/approval requirements.
- Queries/read models exposed and freshness semantics.
- Events emitted/consumed and schema versions.
- Availability, degradation and recovery behavior.
- Observability, audit and acceptance evidence.

A building does not become operational merely because its model, interior or agent animation exists.

## 5. Resources, economy and connections

Resource sections account for CPU, RAM, storage, network, GPU/accelerator where available, model/API usage, tool quotas, concurrency, human attention/review capacity, cost visibility, allocation policy and saturation behavior.

Connections distinguish:
- Physical/spatial transit.
- Neural/service dependencies.
- Knowledge inputs/outputs.
- Trust/governance relationships.
- Mission/workflow dependencies.
- External-world gates.

A visual link does not create a service dependency, trust relationship or permission.

## 6. Governance and security

Each building declares data classifications, identity/access requirements, allowed operations, approval gates, risk class, isolation boundary, audit requirements, credential handling, data egress and emergency-stop behavior where applicable.

Commands route through the owning service and governed mission/action gate. Credentials must never be embedded in building metadata or visual assets.

## 7. Performance, memory and history

Define service health, throughput/latency, quality, verification rate, failure/retry rate, resource efficiency and user-experience measures. Targets must be measured on named workloads and hardware.

Memory/history records important decisions, lessons, blueprint versions, mission history, incidents/recoveries, knowledge provenance and retention. Memory is advisory and cannot grant authority.

## 8. Visual and spatial specification

Every blueprint defines exterior identity, interior layout, landmarks, navigation affordances, level-of-detail behavior, activity visualization, accessibility and low-performance fallback. Visual state must be linked to authoritative lifecycle/read-model evidence. Simulation, estimated, conceptual, unavailable and operational states remain distinguishable.

Permanent loading of every building/interior is prohibited; use progressive loading, streaming, culling and resource-aware LOD.

## 9. Lifecycle and change

A building may move through:
Proposed → Designed → UnderReview → Approved → UnderConstruction → Commissioning → Operational → Degraded / Maintenance / Suspended → Retired → Archived.

Lifecycle semantics:
- **Proposed:** idea only.
- **Designed:** blueprint exists.
- **UnderReview:** awaiting governance/design decision.
- **Approved:** design authorized; not implemented.
- **UnderConstruction:** implementation/build work in progress.
- **Commissioning:** integration and acceptance checks.
- **Operational:** real service is implemented, healthy and accepted.
- **Degraded:** service exists but has reduced/partial capability.
- **Maintenance:** controlled maintenance window/state.
- **Suspended:** intentionally unavailable pending a decision or condition.
- **Retired:** no longer active; successor/migration recorded where applicable.
- **Archived:** historical record retained.

Legacy labels Reviewed/Constructing/Active/Paused/Archived map semantically to UnderReview/UnderConstruction/Operational/Suspended/Archived. This mapping is specification-level; persisted enum changes require versioned schema migration and approval.

## 10. Construction and operational gates

A building cannot enter Approved until:
- Purpose, scope and exclusions are defined.
- Owner/stewardship and decision limits are assigned.
- Dependencies and typed relationships are identified.
- Data/security classification and risk are reviewed.
- Resource impact and budget are estimated.
- Operational bindings are defined or explicitly marked conceptual/simulation-only.
- Acceptance criteria and verification approach exist.
- Duplication with existing buildings/services is reviewed.

A building cannot enter Operational until:
- Required services are implemented and healthy.
- Access controls and approval gates are tested.
- Data lineage and event mapping are valid.
- Monitoring and audit are active where required.
- Failure, retry and recovery behavior are tested.
- User navigation, accessibility and status semantics are verified.
- Acceptance evidence is recorded and attributable.

## 11. Blueprint template

The machine-readable template shall include identity, version, district/neighborhood, purpose, included/excluded scope, accountable owner and limits, workforce roles/concurrency, facilities, operational bindings with binding types, resources/budgets, dependencies/relationships, data classification, risk/approval, lifecycle, observability, accessibility, visual assets/LOD, acceptance tests, history and provenance.

The historical example's nested ID pattern is illustrative only pending OD-032; use the existing canonical ID unchanged in current records. Do not generate new IDs by guessing.

## 12. Anti-patterns

Do not:
- Create duplicate buildings/services without a clear ownership boundary.
- Assign a Director role that silently becomes a superuser.
- Represent an unimplemented service as Operational.
- Use decorative agent movement as evidence of real agent execution.
- Keep every building permanently loaded.
- Embed credentials in building metadata, prompts or assets.
- Let a building execute commands outside the mission/governance path.
- Create buildings/neighborhoods for cosmetic variety without a coherent capability or navigation need.
- Hide degraded, unavailable or simulated states.
- Delete/retire records without successor, migration and history handling.

## 13. Acceptance criteria

A building blueprint is ready for implementation planning only when all mandatory sections are complete or explicitly marked not applicable with rationale; identity and ownership are clear; typed operational bindings are defined; lifecycle and approval gates are clear; resource impact is considered; visual states are truthful and accessible; and acceptance tests are traceable.

A blueprint ready for implementation planning is not authorization to implement or mark the building Operational.

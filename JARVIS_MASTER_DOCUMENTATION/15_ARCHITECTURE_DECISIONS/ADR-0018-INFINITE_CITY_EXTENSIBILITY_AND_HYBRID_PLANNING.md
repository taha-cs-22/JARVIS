# ADR-0018 — Infinite City Extensibility and Hybrid Planning

**Status:** Accepted design.  
**Decision owner:** User.  
**Historical source:** JARVIS-ADR-009 (Batch 01); aligned with the approved Civilization Master City Map v2.0 and District/Neighborhood/Building blueprints.  
**Implementation authorization:** None.  
**Scope:** Logical City scale, spatial hierarchy, urban planning, expansion lifecycle, streaming and resource governance.

## 1. Context

The approved JARVIS City is not a finite game map or a fixed dashboard canvas. It is an extensible representation of a growing personal digital civilization containing districts, neighborhoods, complexes, buildings, specialist worlds, factories, laboratories, archives and future capabilities. Its logical scope must not impose a fixed ceiling on future ideas.

At the same time, the target desktop is resource-constrained. Infinite geometry, continuously loaded regions, unlimited agents or unbounded simulation would be technically impossible and operationally unsafe. Extensibility must therefore be logical and governed, while physical rendering and runtime resource use remain bounded.

## 2. Decision

Adopt **logically infinite/extensible City scale** with **hybrid urban planning**:

1. A stable radial/central core anchors identity, governance and shared services.
2. Organic districts and neighborhoods support natural growth and evolving relationships.
3. Independent specialized zones and connected specialist worlds support domains that need distinct spatial or operational models.
4. The Expansion Frontier is the controlled proposal and integration boundary for new regions.
5. Spatial identity is stable; physical layout and visual representation may evolve through versioned migrations.
6. Logical capacity is unbounded in principle; active geometry, loaded assets, simulation population, concurrent work and resource consumption are always bounded by explicit budgets.

This decision does not mean unlimited hardware, unlimited storage, automatic expansion or permission to create new capabilities.

## 3. Canonical spatial hierarchy

The default City hierarchy is:

`Civilization → Layer → District/World → Neighborhood → Complex → Building → Room/Facility → Operational Entity`

Not every specialist world must be embedded as a conventional district. A world may be connected through the World Network while preserving its own internal hierarchy. Cross-world links are typed relationships, not ownership transfer.

The owner-approved canonical taxonomy (OD-031, 2026-12-04) is:
- **12 principal districts:** JVC-01 Intelligence District, JVC-02 Creation District, JVC-03 Simulation Worlds, JVC-04 Civilization District, JVC-05 Governance District, JVC-06 Infrastructure District, JVC-07 Exploration District, JVC-08 Resilience District, JVC-09 Assets District, JVC-10 External Relations District, JVC-11 Living Systems District and JVC-12 World Network District.
- **JVC-00 Central Citadel:** the Central Hub, outside the count of 12 principal districts; not a thirteenth principal district.
- **JVC-∞ Expansion Frontier:** separate from the 12 principal districts.

Approved spatial layers are Surface City, Subterranean Network, and Sky & Orbital Layer. Transit may be Physical, Neural, Knowledge, Trust or Mission-oriented. These labels are navigation/organization concepts and do not define separate security principals.

## 4. Spatial identity and coordinate contract

Every canonical spatial entity must have:
- Immutable canonical ID; display name may change.
- Entity type and parent ID.
- Spatial namespace/layer and coordinate reference version.
- Stable logical location independent of current rendered coordinates.
- Lifecycle state and schema/version.
- Owning domain/service and authority boundary.
- Typed inbound/outbound relationships.
- Access policy and data classification where content is exposed.
- Resource/rendering profile, including expected and maximum active cost.
- Provenance, creation/approval record and history.

Rendered coordinates are not identity. Layout algorithms may reposition a district or building while preserving canonical IDs and recording a spatial-layout version. External links must reference stable IDs, not screen coordinates or transient mesh/object identifiers.

Spatial migrations must be versioned, reversible where practical, collision-checked and tested against links, bookmarks, workflows and saved user views. No migration may silently orphan a building or change its authority.

## 5. Hybrid planning model

### 5.1 Radial core

The Central Citadel and its connected core services provide orientation, identity, governance, shared infrastructure and cross-district coordination. Radial organization improves discoverability of foundational services but does not require every future district to be physically adjacent.

### 5.2 Organic districts

District boundaries, neighborhood groupings and paths may evolve as capabilities and workflows change. Changes must be represented as proposals with rationale, affected IDs, relationship impact, user-visible navigation impact, migration plan and rollback path.

### 5.3 Specialized zones and worlds

A specialist world may use a distinct internal topology, simulation model or visual language where this improves the domain experience. It remains connected through typed contracts and common identity, provenance, policy, resource and audit services. It does not receive independent permission to execute actions.

### 5.4 Expansion Frontier

The Frontier receives proposals for:
- New district, neighborhood, complex or building.
- New specialist world or factory.
- New spatial layer, transit route or cross-world connection.
- Major reorganization, merge, split or retirement.

The Frontier may analyze, simulate and stage proposals. It cannot approve its own proposal, allocate unbounded resources, create credentials, change policy or publish a live region without the applicable human approval.

## 6. Expansion lifecycle

A new region follows this lifecycle:

1. **Idea intake:** capture intent, use case, owner, expected users and why existing structures are insufficient.
2. **Classification:** determine whether this is a new capability, a new spatial grouping, a presentation-only change or an existing building extension.
3. **Impact analysis:** map affected IDs, services, data, relationships, permissions, resources, navigation and dependencies.
4. **Alternative analysis:** reuse, extend, connect, isolate, defer or reject; avoid creating a new district for a mere UI grouping.
5. **Simulation:** evaluate layout, workflow, capacity, failure, privacy, accessibility and migration scenarios in a non-live branch.
6. **Proposal:** produce evidence, uncertainty, cost, risk, benefit, dependencies, rollback and no-change option.
7. **Explicit approval:** bind approval to exact scope, version, target, resource ceiling and permitted actions.
8. **Staged integration:** create registry entries and relationships in a non-production/staging state; run compatibility and integrity checks.
9. **Verification:** validate IDs, graph links, access policies, resource budgets, navigation, rendering and rollback.
10. **Activation:** only after the relevant release/activation approval; record audit and version.
11. **Observation:** monitor resource cost, usage, failures and user value.
12. **Retirement or redesign:** preserve historical identity and references; never silently erase history.

A user-approved design proposal does not automatically authorize activation or code changes.

## 7. Infinite logic, finite execution

The following limits are mandatory and independently budgeted:
- Active regions and loaded geometry.
- Texture, mesh, animation and shader memory.
- Ambient and operational entity populations.
- Simulation steps, concurrent scenarios and retained snapshots.
- Agent concurrency and background discovery.
- Storage, cache, event backlog and archive growth.
- CPU, RAM, GPU, disk, network, energy and external API cost.
- Human attention and notification volume.

Use region streaming, LOD, culling, virtualization, progressive loading, cache eviction and on-demand detail. The renderer may load a small viewport while the registry and knowledge graph represent a much larger logical world. Background agents must not pre-load or simulate the whole City.

When budgets are approached, JARVIS must defer, throttle, reduce fidelity or ask the user to prioritize. It must not silently exceed a hard resource or cost ceiling.

## 8. Relationship and graph integrity

Spatial parent-child relationships and cross-region connections are typed and validated. Examples include contains, hosts, depends-on, serves, connects-to, visualizes, archives and simulates. A visual route must not be mistaken for a dependency or trust relationship.

Expansion checks must detect:
- Duplicate or reused canonical IDs.
- Dangling references and orphaned entities.
- Parent cycles and invalid hierarchy depth.
- Contradictory ownership.
- Unauthorized cross-domain links.
- Incompatible schema or capability versions.
- Unbounded dependency/resource cycles.
- Conflicting spatial assignments and broken saved views.

Historical references remain resolvable after rename, relocation, split, merge or retirement through redirects/version mappings.

## 9. Failure behavior

| Failure | Required response |
|---|---|
| Region asset unavailable | Show a neutral placeholder and retain canonical navigation |
| Streaming timeout | Keep current region usable; retry without duplicate entities |
| Layout migration fails | Roll back to prior layout version; preserve IDs |
| Expansion proposal conflicts | Block activation and report exact conflicting IDs/contracts |
| Resource budget exceeded | Throttle/defer/reduce fidelity; preserve core runtime |
| World connector unavailable | Mark cross-world route unavailable; do not fabricate connectivity |
| Registry/read-model divergence | Stop affected activation and reconcile from authoritative registry |
| Partial activation | Use explicit staged state and compensating rollback; never label complete |

## 10. Consequences

**Benefits:** future growth without a hard spatial ceiling; stable references; support for factories and specialist worlds; resource-aware operation; controlled evolution.

**Costs:** registry and graph governance, spatial migration tooling, streaming/LOD engineering, lifecycle states and compatibility validation.

**Rejected alternatives:**
- Fixed finite map: incompatible with the approved infinite scope.
- Fully procedural uncontrolled expansion: rejected because it creates identity drift, navigation instability and resource risk.
- Separate disconnected mini-app worlds: rejected as the default because they fragment context, governance and operational continuity.
- Unlimited always-loaded world: technically and operationally invalid.

## 11. Acceptance criteria

1. New logical regions can be represented without loading all their geometry.
2. Existing canonical IDs and references survive layout changes and supported migrations.
3. Every expansion proposal has owner, rationale, impact, resource budget, risk, dependencies and rollback.
4. The Frontier cannot self-approve or activate proposals.
5. Spatial graph validation detects duplicate IDs, dangling links, invalid cycles and incompatible versions.
6. Resource ceilings are enforced independently of logical City size.
7. Specialist worlds remain connected through typed contracts without inheriting credentials or permissions.
8. Region load failure does not block the runtime or other regions.
9. Retired entities remain historically traceable.

## 12. Revisit conditions

Revisit if the user changes the infinite-scale or hybrid-planning decision, if measured hardware evidence requires a different rendering topology, or if a future spatial engine cannot preserve stable identity. Any change must retain bounded resource use and explicit governance.

## 13. Related canonical documents

- `03_CIVILIZATION_BLUEPRINT/CIVILIZATION_CITY_MASTER_BLUEPRINT.md`
- `03_CIVILIZATION_BLUEPRINT/DISTRICT_AND_NEIGHBORHOOD_DIRECTORY.md`
- `03_CIVILIZATION_BLUEPRINT/BUILDING_BLUEPRINT_AND_LIFECYCLE_STANDARD.md`
- `03_CIVILIZATION_BLUEPRINT/CITY_LAYERS_AND_SPATIAL_COORDINATES.md`
- `03_CIVILIZATION_BLUEPRINT/MASTER_BUILDING_CATALOG.md`
- `03_CIVILIZATION_BLUEPRINT/DISTRICTS/JVC-INFINITY_FRONTIER_DETAILED_BLUEPRINT.md`
- `09_INFRASTRUCTURE_AND_RESOURCES/` and `11_VISUAL_AND_SPATIAL_ENGINE/`
- ADR-0014 and ADR-0016.

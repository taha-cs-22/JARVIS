# ADR-0016 — Hybrid Civilization Character

**Status:** Accepted design.  
**Decision owner:** User.  
**Historical source:** JARVIS-ADR-010 (Batch 01); reconciled with the approved Civilization Master City Map v2.0 and subsequent City/visual-presence decisions.  
**Implementation authorization:** None. This ADR defines design constraints only.  
**Scope:** City atmosphere, environmental simulation, agent-population presentation, operational visualization and user navigation.

## 1. Context

JARVIS City is intended to be both a living, explorable virtual civilization and a professional representation of the system's real work. A purely decorative world would be immersive but misleading and operationally weak. A conventional dashboard would be efficient but would discard the approved spatial metaphor, sense of scale, discovery and continuity.

The City therefore needs two complementary qualities:

- **Living-world character:** day/night, weather, ambient motion, district identity, transit, events, visible construction, history and a sense of inhabited space.
- **Professional operational character:** accurate missions, services, agents, resources, approvals, risks, artifacts and system health, with direct paths to inspect authoritative details.

The hybrid City is a presentation and navigation model. It is not a second runtime, a separate source of truth, an autonomous government or a permission-granting environment.

## 2. Decision

Adopt a **Hybrid Civilization Character**: environmental life and immersive atmosphere coexist with professional operational views. The world may feel alive, but all statements about actual system activity must be grounded in authoritative operational state.

The following distinction is mandatory:

| Presentation class | Examples | Source of truth | User interpretation |
|---|---|---|---|
| Ambient simulation | Weather, lighting, day/night, ambient crowds, decorative traffic, background skyline activity | Local presentation/environment model or clearly labelled simulation | Atmosphere only; never evidence of work |
| Operational projection | Mission status, agent availability, service health, queue depth, resource usage, approvals, risks | Owning domain service and its versioned read model | Evidence-backed state with freshness |
| Historical projection | Completed missions, past incidents, archived builds, prior city states | Immutable/versioned event and archive records | Historical state, not current activity |
| Scenario projection | What-if city, proposed factory, simulated expansion, forecast | Explicit simulation branch and scenario metadata | Hypothetical; not live state |
| User-controlled action surface | Approve, pause, cancel, inspect, configure, export | Authorized command/API at the owning service | Action with explicit confirmation and audit |

No animation, avatar, building light, vehicle, crowd, badge or visual effect may imply that an agent is executing a task unless a corresponding authoritative mission/work record exists and the visual clearly communicates its state.

## 3. Experience and interaction rules

### 3.1 Environmental layer

- Day/night and weather are environmental presentation states. They may follow local time or an explicitly configured fictional/simulation clock, but the chosen clock must be visible in context.
- Ambient population and movement may be generated for atmosphere. Such entities must be marked as ambient/non-operational in the presentation model and must not appear in workforce counts.
- City events may be decorative, historical, scheduled or operational. Their type must be distinguishable; a real incident or mission event must link to its source record.
- Construction visuals may represent proposed, approved, in-progress, simulated or completed work. Each state must be distinguishable and linked to a lifecycle record.
- A district's personality may influence palette, geometry, soundscape and environmental motifs, but cannot change the district's authority, permissions, service ownership or security policy.

### 3.2 Operational layer

- Operational status must display source identity, last-updated time, freshness state and relevant confidence/verification metadata.
- Mission, agent, service, resource and artifact details open their canonical operational views; the City does not create shadow copies of these entities.
- Stale, unavailable, partial or conflicting telemetry must be labelled. The interface must never silently replace unknown status with a healthy/idle visual.
- A visual summary may simplify a complex state, but the user must be able to inspect the underlying evidence and definitions.
- Actions must be routed to the owning domain service and pass the normal policy and approval gates. Clicking a building is not approval.

### 3.3 Navigation and multi-scale behavior

The City supports overview, district, neighborhood, complex, building and operational-detail scales. The same entity identity and state must persist across scales. Detail reduction is allowed for performance, but not semantic distortion: a cluster summary must preserve counts, critical warnings and uncertainty.

The approved City layers (Surface City, Subterranean Network, and Sky & Orbital Layer), transit forms (Physical, Neural, Knowledge, Trust and Mission), and special systems (including Nexus, Unknown Vault, Possibility Observatory and Regeneration Complex) are navigational and organizational constructs. Their presence does not grant them independent authority.

### 3.4 Relationship to visual presence modes

City character is independent from the user's locked visibility modes (Immersive, Compact and Hidden) and from adaptive presentation forms (Energy Core, Holographic Avatar and Hybrid). These systems may coordinate presentation, but must not collapse into one setting:

- Visibility mode controls whether/how much UI is shown.
- Presentation form controls the visual representation of JARVIS when visible.
- City character controls the world metaphor and its ambient/operational composition.

Hidden Mode remains hidden; ambient City activity cannot force the UI open.

## 4. Authority, ownership and data boundaries

- Civilization OS owns City registry, spatial hierarchy, district/building lifecycle, city events, relationships and City-specific read models.
- Domain services own operational facts: mission service owns mission state; agent/workforce service owns agent state; resource scheduler owns resource accounting; policy/approval service owns decisions and grants; artifact services own artifact versions.
- The visual/spatial engine owns rendering, camera, LOD, environmental effects and presentation caches only.
- The knowledge/evidence layer supplies provenance, verification, timestamps and confidence; it does not grant action authority.
- The audit service records consequential commands and decisions.
- City projections consume authorized read models. They cannot write directly to another domain's database or mutate canonical operational state.

Every projected operational entity should expose a stable entity ID, owning service, source version/event cursor, observed timestamp, freshness classification and access-filtering result. Cached state is disposable and reconstructible.

## 5. Failure and degraded behavior

| Condition | Required behavior |
|---|---|
| Telemetry delayed | Show last known state and age; mark stale; do not animate as live |
| Owning service unavailable | Preserve navigation, show unavailable state and retry affordance; do not invent status |
| Conflicting versions | Surface conflict and source versions; defer to domain reconciliation |
| Environmental simulation failure | Fall back to neutral ambience; operational views remain available |
| Rendering/resource pressure | Reduce effects, resolution, LOD or loaded regions; preserve critical status and action controls |
| Permission denied | Explain access boundary; do not reveal protected details through visual summaries |
| Event stream gap | Mark projection incomplete until reconciliation completes |

The City must not become a single point of failure for runtime, voice, missions or approvals. If the renderer exits, the runtime and authorized operations continue under their own lifecycle rules.

## 6. Resource and privacy constraints

Ambient activity is subordinate to operational workload and the target machine's resource budget. The renderer must support adaptive quality, region streaming, LOD, bounded agent/ambient populations and reduced-motion/accessibility settings. Decorative effects must be the first features reduced under pressure.

Private names, sensitive artifacts, mission details, device data and personal context must not be exposed in public-looking City surfaces by default. Visibility follows domain authorization and data classification, including in screenshots, notifications and shared displays.

## 7. Consequences

**Benefits:** a distinctive living-world experience without sacrificing operational truth; coherent navigation from world-scale to real work; clear separation of simulation and execution; graceful degradation.

**Costs:** more demanding projection contracts, state freshness handling, accessibility work, performance management and visual-state testing.

**Rejected alternatives:**
- Dashboard-only interface: rejected as the primary City experience because it loses the approved civilization metaphor.
- Fully simulated/decorative City: rejected because it cannot safely represent real work.
- One-to-one visual animation for every runtime event: rejected as expensive, noisy and potentially misleading.

## 8. Acceptance criteria

1. Ambient entities are excluded from operational workforce and mission counts.
2. Every operational visual can be traced to an owning service and source version.
3. Stale, missing, partial, simulated and historical states are visually distinguishable.
4. No visual effect can create or imply authorization.
5. City navigation reaches canonical entity details without creating duplicate authoritative state.
6. Renderer failure does not stop the runtime or invalidate mission/approval state.
7. Resource pressure degrades ambience before critical operational information.
8. Privacy and accessibility rules apply at every zoom level and presentation mode.

## 9. Revisit conditions

Revisit only if user-approved product direction changes the City metaphor, if measured accessibility/performance evidence makes a specific behavior untenable, or if a new architecture changes ownership boundaries. A proposed visual redesign alone does not supersede this decision.

## 10. Related canonical documents

- `03_CIVILIZATION_BLUEPRINT/CIVILIZATION_CITY_MASTER_BLUEPRINT.md`
- `03_CIVILIZATION_BLUEPRINT/CITY_ACTIVITY_WEATHER_AND_EVENT_MODEL.md`
- `03_CIVILIZATION_BLUEPRINT/CITY_PROJECTION_READ_MODELS_AND_OPERATIONAL_DASHBOARDS.md`
- `03_CIVILIZATION_BLUEPRINT/CITY_BUILDING_INTERACTION_AND_OPERATIONAL_DASHBOARDS.md`
- `11_VISUAL_AND_SPATIAL_ENGINE/` (rendering, LOD and presentation contracts)
- `04_VOICE_AND_EXPERIENCE/` (visibility modes and adaptive visual presence)
- ADR-0013, ADR-0014 and ADR-0018.

# ADR-0014 — Resource-Aware 3D Streaming and Level of Detail

**Status:** Baseline design; renderer and numeric budgets are not selected.  
**Decision owner:** User.  
**Historical source:** JARVIS-ADR-019 (Batch 01).  
**Implementation authorization:** None.  
**Scope:** Logical world representation, active-scene streaming, asset lifecycle, adaptive quality and resource protection.

## 1. Context

JARVIS City is logically infinite and may contain districts, neighborhoods, complexes, buildings, agents, transit, events and specialist worlds. The physical desktop is finite and initially resource constrained. Attempting to load the entire world or all high-detail assets would make the City compete with voice, runtime, approved work and security functions.

The City is also a projection of operational and ambient state. Streaming and visual simplification must not change entity identity, operational truth or authority.

## 2. Decision

Maintain the complete City as a **logical, versioned world model** while loading only the active region, visible assets and required neighboring context. Use on-demand region/asset streaming, hierarchical level of detail (LOD), frustum/occlusion culling, instancing, bounded caches and adaptive rendering quality.

The decision establishes a strategy, not a renderer, asset format, fixed frame-rate target or numeric memory budget.

## 3. World and region identity

- Every district, region, building and asset has a stable canonical ID independent of its loaded scene object.
- Scene objects are disposable projections; unloading them never deletes the logical entity or its history.
- Region manifests declare spatial bounds, dependencies, asset references, LOD variants, memory estimates, access class and compatibility version.
- Cross-region links resolve by canonical IDs and can be represented as lightweight placeholders until the destination is loaded.
- The active scene is a cache/projection, never the system of record.

## 4. Loading lifecycle

A region follows explicit states: **Unrequested → Queued → Fetching → Validating → Ready → Active → Cooling → Evictable → Unloaded**, with **Failed/Quarantined** branches.

Loading must validate manifest/version, provenance, integrity, compatibility, resource estimate and access policy before activation. Untrusted or malformed assets remain quarantined and are not executed. Duplicate requests coalesce; cancellation and supersession are supported.

Priority is based on user focus, current conversation/workspace, active mission relevance, navigation intent and safety. Prefetch is advisory and budgeted; it cannot consume resources reserved for voice/runtime or approved foreground work.

## 5. LOD and adaptive quality

LOD tiers may include:
- **L0 — Full detail:** active focus and user-inspected entities.
- **L1 — Standard detail:** nearby visible regions and important interactive objects.
- **L2 — Simplified representation:** distant buildings, background traffic and low-priority agents.
- **L3 — Symbolic/aggregate:** far-away districts, population summaries and inactive zones.
- **L4 — Logical placeholder:** unloaded or unavailable region represented by identity, label and known metadata only.

Transitions preserve stable identity, selection, focus and navigation context. A lower LOD may omit decorative geometry, not critical status, warnings, access cues or interaction affordances.

## 6. Resource governance

The Resource Manager owns budgets for CPU, RAM, GPU/shared graphics memory, disk cache, I/O, network and background worker time. Budgets are dynamic and measured; no fixed numeric threshold is inferred from a hardware model alone.

Degradation order:
1. Stop speculative prefetch and background ambience.
2. Reduce distant-region LOD and animation density.
3. Reduce effects, shadows, reflections and post-processing.
4. Evict cold non-pinned assets and reduce cache size.
5. Lower active-scene detail while preserving current focus and accessibility.
6. Offer a 2D/compact/non-spatial alternative if necessary.

Safety/governance, voice capture/playback, runtime supervision, mission cancellation and approved foreground work outrank City fidelity. The renderer cannot reserve resources by starving these functions.

## 7. Cache and eviction contract

Cache entries declare size, last use, reload cost, provenance, version, pin reason and sensitivity. Eviction is deterministic under a declared policy. User-pinned or currently referenced assets are not silently removed; sensitive assets are cleared according to retention and device-trust policy.

Cache corruption or version mismatch invalidates the projection and triggers verified reload. A failed asset does not block the logical City or unrelated regions. Offline mode may use verified cached assets and clear unavailable-state indicators.

## 8. Security and privacy

Asset manifests and packages are untrusted inputs until validated. The renderer must not execute scripts or arbitrary native content from an asset bundle. External asset retrieval is subject to approved egress, license, integrity and provenance controls.

Private building names, agent identities, sensitive mission details and personal data must not be exposed through ambient City scenes, thumbnails, shared-device views or telemetry without authorization. A simplified representation must not leak hidden metadata.

## 9. Failure behavior

- Missing asset: render a labeled placeholder; preserve canonical identity.
- Integrity/version failure: quarantine the asset and record evidence; do not activate it.
- Network unavailable: use verified cache or show unavailable state.
- Memory pressure: degrade/evict according to priority; do not terminate critical runtime work.
- Streaming race: use request generations/cancellation so stale completions cannot overwrite a newer view.
- Region unload: preserve selection and navigation anchor by canonical ID.
- Renderer crash: restart the presentation layer without duplicating runtime or losing mission state.
- Stale operational projection: label freshness; never imply that an old scene is live.

## 10. Consequences and alternatives

**Benefits:** infinite logical scale with bounded physical rendering; stable identity across streaming; predictable resource degradation.

**Costs:** region manifests, asset pipelines, LOD authoring, cache management, profiling and fallback design.

**Rejected alternatives:** load the whole world at full detail; use scene objects as authoritative records; allow visual quality to outrank voice/runtime; set numeric budgets before target-hardware measurements.

## 11. Acceptance criteria

- Logical City identity/history survives load, unload, cache eviction and renderer restart.
- Active memory and asset loading remain bounded by measured budgets.
- LOD transitions preserve identity, focus and essential status/accessibility information.
- Resource pressure degrades visuals before voice/runtime/governance.
- Asset integrity and compatibility are checked before activation.
- Offline and failure states are truthful and usable.
- No renderer or numeric budget is declared selected without reproducible target-hardware benchmarks.
- The 2D/non-spatial alternative remains available for accessibility and low-resource operation.

## 12. Revisit conditions

Revisit after a target-hardware rendering prototype, representative City scene benchmark, memory/thermal measurements, accessibility review or renderer/license/security assessment. No renderer adoption is authorized by this ADR.

## 13. Related documents

- ADR-0011 Technology Selection by Benchmark.
- ADR-0013 One Operational Reality, Multiple Views.
- `03_CIVILIZATION_BLUEPRINT/CITY_LAYERS_AND_SPATIAL_COORDINATES.md`
- `03_CIVILIZATION_BLUEPRINT/CIVILIZATION_CITY_MASTER_BLUEPRINT.md`
- `11_VISUAL_AND_SPATIAL_ENGINE/`
- `09_INFRASTRUCTURE_AND_RESOURCES/`

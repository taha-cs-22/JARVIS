# Civilization OS, Economy, Transit and History

**Status:** APPROVED DESIGN. **Implementation authorization:** None.

## 1. Civilization OS responsibility
Civilization OS owns the virtual world's registry and lifecycle metadata: districts, neighborhoods, buildings, facilities, capability relationships, city events, construction proposals, missions as projections, history, archive references and city read models. It consumes authoritative runtime state; it is not a second orchestrator, policy engine, agent runtime or data authority.

## 2. Registry and lifecycle
Every district, neighborhood, building, facility and world has a stable ID, parent, owner, purpose, capability links, version, lifecycle, trust zone, data classes, resource budget, interfaces, health source and provenance. Proposed entities remain non-operational. Activation requires review, real service binding, tests and explicit approval.

## 3. Digital population
Agents are workforce entities with identity, role, skill, task, model profile, health, resource budget, permissions, memory scope and audit trail. Population visualization derives from Agent Registry and scheduler events. Decorative characters cannot be counted as actual workers. Retired agents remain in history but are not shown as active.

## 4. Economy and resource ledger
Resource dimensions:
- CPU time and worker slots
- RAM and optional GPU/VRAM
- Storage and I/O
- Network and bandwidth
- API requests and provider quota
- Input/output tokens and model cost
- Agent execution time
- Energy where measurable
- External monetary cost
- Human attention and interruption budget

For each resource track budget, reserved, consumed, forecast, remaining and measurement confidence separately. Measured, estimated, reserved and forecast are different semantic types. A forecast is not an actual balance. Currency and billing period must be explicit.

## 5. Resource events
ReservationCreated, ReservationReleased, UsageMeasured, UsageEstimated, BudgetThresholdReached, BudgetExceeded, ProviderChargeReported and ResourceReconciled. Events link to mission/work package, provider/device, timestamp, unit, source and correlation. The authoritative Resource Manager enforces limits; the city renders read-only projections.

## 6. Transit model
Physical routes navigate spatial map. Neural routes represent conversation/context transitions. Knowledge routes connect entities and evidence. Trust routes represent authorization boundaries. Mission routes represent task dependencies and progress. Transit does not confer access, approval or capability.

## 7. History and events
Record construction proposals, capability activation/deprecation, mission milestones, policy decisions, resource events, incidents, backup/recovery, user-approved decisions and world expansion. Each record has event ID, actor, event/record time, provenance, version, sensitivity and authoritative source pointer. Audit ledger remains authoritative.

## 8. Archive and time
City history supports timeline, as-of views and version comparisons. Historical projections preserve the schema/version and source hash. Retention and deletion follow data sovereignty policy. A historical city view cannot be mistaken for current runtime state.

## 9. Acceptance
Registry consistency; no ghost agents; resource values reconcile with source manager; estimated/forecast labels; event provenance; time-aware history; access filtering; lifecycle transitions and archive retention.


## 10. Civilization OS logical module boundaries

| Logical module | Responsibility | Authority |
|---|---|---|
| Spatial Registry | Stable IDs, entity types, hierarchy, canonical names and parent validation | Owns spatial identity |
| Relationship Graph | Adjacency, service, dependency, transit and world links | Owns spatial/semantic relationship records; does not grant trust |
| Blueprint Registry | Versioned district/building/facility blueprints | Owns blueprint versions |
| Lifecycle Manager | Construction, commissioning, maintenance, suspension, retirement and archive metadata | Owns spatial lifecycle records |
| Operational Projection | Maps authorized runtime events/read models into City state | Owns projection metadata only |
| City Query Service | Provides filtered City/district/neighborhood/building read models | Read-only projection; no operational authority |

## 11. Operational projection pipeline

Authoritative runtime events/read models → entity/event mapper → access and classification check → projection validation → spatial operational state → City/district/building read models → visual renderer.

The mapper rejects unknown event schemas, unresolved entity bindings and unauthorized data. Failed projections are recorded for bounded retry or operator review. Sensitive payloads are not copied into visual state; only minimum metadata and authorized deep links are exposed.

A projection may contain operational state, health, activity level, resource pressure, mission counts by state, event summary, last activity time, freshness, source references and projection version.

## 12. Typed City command model

City commands may propose a district/building, approve a blueprint, begin construction/commissioning, mark maintenance, suspend/retire an entity, move a spatial entity, update an asset manifest, create a typed relationship or reconcile an operational binding.

Every command request records actor, target, action, reason, expected entity version, correlation ID and approval reference where required. Commands affecting policy, permissions, external connectivity, retention or resource commitments route through the corresponding governance owner. The City renderer never executes arbitrary scripts because a building is selected.

## 13. Concurrency and consistency

Registry edits use optimistic version checks. Stale updates are rejected rather than overwriting newer state. Event projection is idempotent; offsets/checkpoints are recorded. Read models can be rebuilt/reconciled from authoritative records where possible. Blueprint versions remain immutable snapshots; structural changes require explicit migration plans.

## 14. Failure behavior

- Runtime event unavailable: show last known projection with a visible stale indicator.
- Unknown event schema: quarantine; do not guess a mapping.
- Missing spatial binding: record unresolved mapping and avoid fabricated status.
- Visual asset missing: render a fallback marker while preserving the entity record.
- COS unavailable: independent runtime/mission operations continue; City reports unavailable/degraded.
- Duplicate event: idempotent projection with duplicate detection.
- Access/classification check unavailable: do not disclose restricted payloads; show a safe unavailable state.

## 15. Performance and security

Keep registry and operational metadata lightweight; store geometry separately from identity; load read models by region/query; cache stable metadata with explicit version invalidation; stream geometry/interiors on demand; avoid per-building polling where event projection exists; aggregate high-volume activity at district level.

Every query enforces user access. Sensitive mission/memory content must not leak through district counts or labels. Validate asset paths/references, restrict structural commands by role/approval, audit lifecycle changes, treat external-world metadata as untrusted and prohibit arbitrary code execution through scene metadata.

## 16. Renderer-independent acceptance

Registry integrity, versioning, operational projection, idempotency, access control, stale-state handling, lifecycle commands and read-model correctness must be testable independently of the 3D renderer.


## 17. City Economy contract

The City-facing economy model is specified in CITY_ECONOMY_AND_RESOURCE_EXCHANGE.md. Civilization OS renders typed capacity and cost projections but does not enforce resource admission, mint capacity, approve spending or move data. Resource Manager/Scheduler own reservation, allocation, metering and hard caps; Policy owns provider, spending and egress approvals. Projections distinguish measured, provider-reported, estimated, reserved, forecast and unknown values and preserve source freshness and provenance.


## 18. Living World events and history

The detailed event/history contract is defined in LIVING_WORLD_EVENTS_AND_CIVILIZATION_HISTORY.md. Civilization OS owns spatial registry and projection metadata; authoritative runtime, mission, resource, governance and audit services own their events and source state. City history is a provenance-linked, access-filtered read model. It preserves event time/record time, version and supersession; it cannot rewrite source history, infer operational state from ambience or authorize the evolution cycle.

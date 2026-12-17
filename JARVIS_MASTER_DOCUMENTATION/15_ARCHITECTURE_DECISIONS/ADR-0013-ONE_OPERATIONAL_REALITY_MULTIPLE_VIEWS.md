# ADR-0013 — One Operational Reality, Multiple Views

**Status:** Accepted design invariant.  
**Decision owner:** User.  
**Historical source:** JARVIS-ADR-018 (Batch 01); reconciled with the detailed master architecture, City projection model, Idea Workspace and runtime/UI separation decisions.  
**Implementation authorization:** None.  
**Scope:** Canonical entity ownership, domain state, read models, projections, cross-surface consistency and commands.

## 1. Context

JARVIS presents the same underlying work through multiple surfaces: voice conversation, Immersive/Compact/Hidden visibility modes, Energy Core/Avatar/Hybrid presentation forms, Idea Workspace, City, dashboards, reports, agent profiles, notifications and future device interfaces.

If each surface maintains its own copy of mission, project, agent, approval or artifact state, the system will diverge. A mission could appear complete in the City but active in a dashboard; an Idea Workspace could show a proposal that no longer exists; a device could act on stale approval. The user needs one coherent operational reality, not a collection of loosely synchronized applications.

## 2. Decision

Adopt **one operational reality with multiple projections**. Canonical domain services own authoritative state. All UI surfaces, devices and visualizations consume authorized projections/read models derived from those owners. A projection may cache data but cannot become an independent authority.

The governing rule is:

**One canonical identity and state owner per domain entity; many versioned, access-filtered views; commands return to the owning service.**

The City is a visual projection of runtime and domain state, not an independent control plane. Dashboards and Idea Workspace are also projections/workspaces, not shadow mission or project databases.

## 3. Ownership model

| Entity/state | Authoritative owner | Projection consumers |
|---|---|---|
| Mission/work package lifecycle | Mission/workflow domain | Voice, City, dashboards, reports, device clients |
| Agent identity, role and availability | Agent/workforce domain | City population view, mission view, agent profile |
| Approval and policy decision | Policy/approval domain | Voice confirmation, action surface, audit views |
| Project and goal state | Project/Personal OS domain | Idea Workspace, dashboards, City |
| Artifact content/version | Artifact/asset domain | Factories, workspaces, City building views |
| Capability registry/lifecycle | Capability/Civilization OS domain | Architecture views, City, operations |
| Resource usage/budget | Resource scheduler/accounting domain | City economy, dashboards, mission planner |
| Evidence/claim provenance | Knowledge/evidence domain | Research, proposals, decisions, reports |
| Runtime process/session state | Runtime supervisor/session service | Desktop UI, voice, diagnostics, City projection |

The detailed service-ownership document is normative for any entity not listed here. If ownership is ambiguous, do not create a second source of truth; mark the ownership decision pending and resolve it before implementation.

## 4. Canonical entity and projection contract

A projection of an operational entity should carry, as applicable:
- Canonical entity ID and entity type.
- Owning domain/service.
- Canonical version or event sequence/cursor.
- Projection schema/version.
- Observed/generated timestamp and source timestamp.
- Freshness state (fresh, stale, delayed, incomplete, unavailable).
- Provenance/evidence references and verification status.
- Data classification and access-filtering context.
- Projection purpose and consumer identity.
- Correlation/causation IDs for linked operations.
- Explicit simulation/historical/live designation.

A projection may omit fields for access or usability reasons, but it must not invent values or silently transform unknown into zero, idle, healthy, approved or complete.

### 4.1 Read-model lifecycle

1. Domain owner emits a versioned event or exposes a versioned query.
2. Projection builder validates schema and authorization.
3. Consumer receives a projection with source/version/freshness metadata.
4. Consumer may cache within a declared TTL and invalidation policy.
5. Reconciliation detects gaps, duplicates, reordering and incompatible versions.
6. Projection is rebuilt from authoritative state or replayable events when required.
7. Consumer marks itself stale/unavailable if it cannot establish a trustworthy state.

Events are notifications of domain changes; they are not automatically the canonical database. The owning service defines ordering, idempotency and replay semantics.

## 5. Commands and mutations

Views are read-only by default. A surface that exposes an action sends a typed command to the owning service through the approved command boundary.

A command must include:
- Target canonical ID and expected version (optimistic concurrency).
- Actor/principal and active session context.
- Requested operation and typed parameters.
- Correlation/idempotency key.
- Approval reference when required.
- Policy context and declared side effects.
- Deadline/cancellation semantics where applicable.

The owning service revalidates authorization, policy, approval freshness, entity version and preconditions at execution time. A UI's local state or previously displayed approval is not sufficient. If the version changed, return a conflict and require refresh/review rather than overwrite.

The surface displays the authoritative result and resulting version. It must not optimistically show a consequential operation as complete before the owning service confirms it.

## 6. Consistency model

The system may use asynchronous projections where justified, but it must define consistency expectations per entity and operation.

- **Strong consistency at authority boundaries:** approval, permission, identity, policy and destructive/financial actions are revalidated by the owner at command time.
- **Eventual consistency for read projections:** City, reports and dashboards may lag within documented freshness bounds.
- **Monotonic versioning:** consumers must not replace a newer projection with an older event.
- **Idempotent processing:** duplicate events and command retries must not create duplicate missions, artifacts or side effects.
- **Explicit conflict handling:** divergent versions are surfaced and reconciled; last-write-wins is not a universal policy.
- **Snapshot consistency:** multi-entity views declare whether their data is from one snapshot or a mixed-time projection.

The product must define service-specific freshness objectives and expose them in the relevant interface. A global arbitrary TTL is not acceptable for every domain.

## 7. Runtime and device continuity

The runtime is independent from Desktop UI lifecycle. UI close, crash, reconnect or device handoff must not create a second authoritative runtime or duplicate a mission. Clients attach to an existing runtime/session and reconcile their local projection using a stable session/runtime identity.

Multiple devices may show the same operational reality, but commands remain principal-bound, device-authorized and policy-checked. A device handoff transfers only the minimum context needed; it does not transfer credentials or approvals beyond their declared scope.

## 8. Idea Workspace and City boundaries

- Idea Workspace may maintain an editable proposal branch, drafts and comparisons. Until explicit approval, these are design artifacts, not live project/mission state.
- Once approved, a typed handoff creates or updates canonical project/work-package records through their owning services.
- City buildings visualize capabilities and services; they do not own the underlying mission, project, approval or artifact records.
- A building interaction may open a dashboard or issue a command, but the command is routed to the owning service.
- Historical City views and simulation branches must remain distinguishable from live operational state.

## 9. Failure and reconciliation

| Condition | Required behavior |
|---|---|
| Projection stale | Label stale with source timestamp; disable unsafe actions or revalidate at owner |
| Source unavailable | Show unavailable/last-known state; do not infer health |
| Event gap detected | Mark incomplete and reconcile from owner/snapshot |
| Duplicate/reordered event | Deduplicate and enforce monotonic version |
| Schema incompatible | Quarantine projection update; retain last known state as stale |
| Concurrent mutation | Return version conflict; refresh and ask for renewed intent if consequential |
| Permission changed | Re-evaluate access and remove newly unauthorized fields/actions |
| Runtime reconnect | Reattach to existing runtime and reconcile; never spawn duplicate by default |
| Cross-view conflict | Show source versions and owning service; resolve at owner, not in UI |

If a projection cannot be trusted, the system prefers a clear unavailable state over a plausible but false display.

## 10. Security and privacy

Authorization is evaluated for each consumer and operation. A user may be able to see a project summary but not its sensitive artifacts. Aggregated City visuals must not leak protected counts or existence when policy forbids it.

Caches must be partitioned by principal/tenant/context where necessary, encrypted according to the data class, bounded by retention, and invalidated on revocation. Logs and analytics should avoid copying sensitive payloads unnecessarily.

## 11. Consequences

**Benefits:** consistent state across City, voice, workspace and devices; clearer ownership; safer commands; recoverable projections.

**Costs:** domain ownership discipline, versioned contracts, event reconciliation, schema evolution and freshness UX.

**Rejected alternatives:**
- One database per UI surface: rejected because it creates divergent truth.
- City as master controller/database: rejected because it turns a visualization into an authority.
- Global last-write-wins: rejected because it can overwrite approvals, mission state or user edits incorrectly.
- UI-local approval cache: rejected because approvals must be checked by the owning policy service.

## 12. Acceptance criteria

1. Every canonical entity type has one documented owner.
2. Every operational projection identifies source, version and freshness.
3. No surface creates an authoritative duplicate of a domain entity.
4. Commands return to the owning service and revalidate policy/approval/version.
5. Duplicate, delayed and reordered events do not corrupt projections.
6. Stale/unavailable/conflicting states are explicit.
7. UI reconnect and device handoff do not duplicate runtime or work.
8. Idea Workspace drafts remain separate from approved live work until typed handoff.
9. Access revocation invalidates unauthorized projections and caches.
10. Renderer/dashboard failure does not compromise domain state.

## 13. Revisit conditions

Revisit if service boundaries materially change, if evidence shows a domain cannot own its state as specified, or if a new consistency requirement cannot be met. Any change must preserve one authoritative owner per entity and must not grant UI surfaces independent authority.

## 14. Related canonical documents

- `02_MASTER_ARCHITECTURE/MASTER_ARCHITECTURE_DETAILED.md`
- `02_MASTER_ARCHITECTURE/SERVICE_OWNERSHIP_AND_SYSTEM_BOUNDARIES.md`
- `03_CIVILIZATION_BLUEPRINT/CITY_PROJECTION_READ_MODELS_AND_OPERATIONAL_DASHBOARDS.md`
- `03_CIVILIZATION_BLUEPRINT/CITY_BUILDING_INTERACTION_AND_OPERATIONAL_DASHBOARDS.md`
- `04_VOICE_AND_EXPERIENCE/` (Idea Workspace and Desktop lifecycle)
- `14_OPERATIONS_AND_RECOVERY/RUNTIME_LIFECYCLE_AND_RECOVERY.md`
- ADR-0016 and ADR-0017.

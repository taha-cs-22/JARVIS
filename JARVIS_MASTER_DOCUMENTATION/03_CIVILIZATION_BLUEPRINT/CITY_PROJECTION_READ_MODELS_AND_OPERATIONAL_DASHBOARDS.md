# City Projection Read Models and Operational Dashboards

**Status:** APPROVED DESIGN baseline. **Implementation authorization:** None.

## 1. Projection boundary
JARVIS City renders read models derived from authoritative runtime, registry, scheduler, audit, and resource data. It is not a second source of truth and cannot dispatch work directly. Any interactive city action creates a typed intent routed through the same policy/approval/action gate as voice and desktop.

## 2. Projection types
City overview; district view; neighborhood view; building view; mission route; agent/workforce view; resource/economy view; history/archive; simulation world; frontier exploration. Each projection identifies its source timestamp and freshness.

## 3. Operational dashboards
A building dashboard may expose purpose, owner/director, actual capabilities, current status, mission links, workforce assignments, resource budget versus measured consumption, recent events, evidence, risks, and permitted controls. Unavailable telemetry is displayed as unavailable, never fabricated or interpolated as fact.

## 4. City state cues
Distinguish actual, estimated, simulated, stale, degraded, and unknown states using labels and accessible cues—not color alone. Ambient weather/day-night/activity are decorative simulation and never represent real system health unless explicitly linked to measured data.

## 5. Navigation
Spatial navigation, search, breadcrumbs, minimap, district index, mission route, and accessible non-spatial list/tree view. User can request “show work” to open City. Hidden mode remains hidden; no navigation request should unexpectedly break the locked visibility behavior.

## 6. Acceptance
Compare projection against source records; inject stale telemetry; test missing source, permission denial, reconnect, reduced motion, low-resource mode, and a city action with expired approval. The renderer must not mutate authoritative state.


## Projection pipeline and command contract

Projection flow: authoritative runtime events/read models → entity/event mapper → access/classification check → projection validation → spatial operational state → City/district/building read models → renderer.

Unknown event schemas, unresolved entity bindings or unauthorized data are rejected/quarantined; failures are recorded for retry or operator review. A City projection contains only minimum necessary metadata, source references and freshness/version fields; sensitive payloads remain in authoritative services.

A City command is a typed request, not a direct operation. It includes actor, target, action, reason, expected version, correlation ID and approval reference where required. Commands changing policy, permissions, external connectivity, retention or resource commitments route to the owning governance service. The action gate revalidates authority before side effects.

## Consistency and failure semantics

Use optimistic version checks for registry edits; reject stale writes; make projections idempotent; record event offsets/checkpoints; rebuild projections from authoritative records where possible; preserve immutable blueprint versions and explicit structural migrations.

If runtime events are unavailable, show last known state as stale. Unknown schemas are quarantined. Missing spatial bindings remain unresolved. Missing visual assets use fallback markers without deleting entities. COS outage does not stop independent runtime operations; City reports unavailable. Duplicate events are detected and projected idempotently. If access/classification checks are unavailable, restricted data is not disclosed.

## Query, asset and lifecycle security

Every query enforces user access. Do not leak sensitive mission/memory data through aggregate counts or labels. Validate asset paths and references, restrict structural commands by role and approval, audit lifecycle changes, treat external-world metadata as untrusted and prevent arbitrary code execution through scene metadata.


## Digital Population read-model contract

The workforce/population projection must conform to DIGITAL_POPULATION_AND_AGENT_SOCIETY.md. Distinguish registered, available, assigned, executing, waiting, reviewing, degraded, suspended, simulated and decorative entities. WORKING requires a fresh runtime heartbeat and an active execution linked to an approved work package. A visual avatar, assignment, animation or message is not execution evidence. Resident detail and drill-down are filtered and reauthorized; City interactions remain typed intents routed through the existing policy/approval/action gate.

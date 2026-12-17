# Transit and Network Systems

**Status:** APPROVED DESIGN. **Implementation authorization:** None.  
**Scope:** City wayfinding, logical network visualization and governed world-gate representation.  
**Authority:** Spatial Registry, Runtime/IPC, Knowledge/Evidence, Policy/Identity, Mission Orchestrator and Network/Integration services.

## 1. Purpose and core distinction

JARVIS Civilization uses several transit/network models to represent different kinds of movement, relationship and connection. They may share a spatial visualization, but their meanings, authorities, data classes and failure semantics are distinct.

The five semantic route classes are Physical, Neural, Knowledge, Trust and Mission Transit. World Gates are separately governed connection boundaries to local simulations, isolated environments, hosted services, external sources and future device/world environments. A gate may carry multiple permitted network protocols, but it does not collapse the five semantic route types into one.

A route is a projection of a registered relationship or measured navigation path. It does not create the relationship, establish trust, grant access, approve an action or prove successful delivery. Visual proximity, brightness, animation, color or route direction must never be interpreted as authority.

## 2. Shared route contract

Every operational route has:
- stable route ID and schema version;
- route class and relationship type;
- registered origin/destination entity references;
- owner and authoritative source service;
- status and lifecycle;
- directionality and allowed operation/data scope;
- prerequisite and access-policy references;
- source event/record ID and provenance;
- observed/recorded timestamp, freshness and version;
- correlation/trace reference where applicable;
- accessibility label and non-spatial alternative;
- optional traversal/latency/effort metric only when measured or deliberately defined for the virtual experience;
- failure, revocation and retry semantics.

Route records use opaque references to sensitive entities. The renderer receives only the minimum authorized metadata. Access is checked before rendering restricted route details, again at destination drill-down and at action time. A route may be visible at an aggregate level while sensitive endpoints or payloads remain hidden.

## 3. Physical Transit

Physical Transit supports navigation through the virtual City and its spatial hierarchy.

Approved concept elements include:
- maglev lines and district interchange stations;
- skyways and elevated walkways;
- underground transit;
- walking paths, plazas and accessible routes;
- teleportation gates as an in-world navigation metaphor;
- free exploration and return-to-origin navigation.

Teleportation is a virtual navigation interaction only. It is not a claim about physical teleportation, real-world location transfer or unrestricted network access.

A physical route records route ID, origin/destination spatial nodes, route type, accessibility, travel mode, virtual traversal time only when measured or intentionally authored, availability, prerequisites, permitted user/device scope and visual representation. The navigation resolver maps natural-language requests to registered entities; ambiguity asks for clarification. Navigating to a building does not activate it or start work.

Provide step-free/accessible alternatives, readable route instructions, keyboard/voice control, breadcrumbs and non-spatial list/tree navigation. Do not fabricate travel time, distance, route availability or physical-world directions from virtual geometry.

## 4. Neural Transit

Neural Transit represents communication and coordination paths among JARVIS runtime components, services, agents and desktop processes.

Examples:
- agent-to-orchestrator handoff;
- service command/query;
- event delivery;
- Model Gateway request/response;
- runtime-to-desktop authenticated IPC;
- scheduler-to-worker lease/heartbeat.

A neural route may display source/destination component, message/contract type, schema version, transport class, health/availability, security boundary, latency/queue metrics when measured, last observed time and delivery status.

Neural Transit is a visualization of communication metadata, not a transport implementation. The underlying network service owns authentication, message validation, deadlines, size limits, bounded retries, idempotency, cancellation, egress policy and credential scope. A glowing route does not prove message delivery or trust. Show Sent, Accepted, Delivered, Rejected, TimedOut, Retrying, BlockedByPolicy, Degraded and Unknown only when supported by authoritative transport events.

Never expose raw payloads, secrets, unrestricted message bodies or private prompts in route labels/logs. Transport failure must not be presented as successful handoff.

## 5. Knowledge Transit

Knowledge Transit represents lineage and authorized movement/transformation of information and evidence.

Examples:
- research source → evidence record;
- evidence → claim/knowledge object;
- knowledge → mission context;
- mission result → project artifact/memory;
- outcome → advisory Hindsight memory.

Required metadata includes source/destination references, provenance, classification, access policy, transformation type/version, confidence/verification status, timestamp, schema version and audit/evidence pointer.

Knowledge routes show lineage, not universal visibility. The graph may reveal that a relationship exists while withholding restricted node details or payloads. Every boundary enforces access and purpose. A denied transfer remains a denial; it must not create a destination record or expose content through counts, labels, previews or route geometry. Transformations preserve source references and cannot silently promote unverified claims to verified knowledge.

## 6. Trust Transit

Trust Transit represents identity, authentication, authorization, approval and delegated-authority relationships.

Examples:
- user identity → authenticated session;
- agent identity → scoped task grant;
- tool invocation → permission grant;
- approval record → exact action and scope;
- external provider → configured credential scope;
- device identity → enrolled device capability.

Trust routes are policy relationships derived from authoritative identity, policy and approval records. They are not decorative social connections and do not themselves grant trust. Each route identifies the principal, resource/capability, action scope, policy decision reference, grant/approval expiry, issuer/owner, revocation status and audit pointer as allowed by access policy.

Distinguish authenticated, authorized, approved, denied, expired, revoked, quarantined and unknown. Authentication is not authorization; authorization is not human approval; an approval is bound to the exact action/scope and cannot be inferred from a connected line. Do not reveal secret values, credential identifiers, sensitive resource existence or hidden policy internals. Revocation blocks future actions and triggers the authoritative active-work stop/containment procedure.

## 7. Mission Transit

Mission Transit represents workflow progression and dependency/handoff paths.

Examples:
- intake → clarification/planning;
- planning → approval;
- approval → execution;
- task A → dependent task B;
- agent handoff;
- production → independent verification;
- verification → delivery;
- delivery → evaluation/learning.

A mission route includes mission/WP IDs, dependency type, predecessor/successor references, current authoritative state, blocker, correlation ID, event history, retry/compensation behavior and acceptance reference. Route status is updated only from Mission Orchestrator/Scheduler events. Planned paths are visually distinguished from actual execution history. Awaiting approval, blocked, queued, running, verifying, completed, partial, failed and cancelled remain distinct. No estimated duration is shown unless measured/calibrated.

Mission Transit is a read model. Clicking a node may open an authorized detail view or create a typed intent, but cannot approve, dispatch, retry or alter dependencies outside the normal policy/action gate.

## 8. World Gate Network

World Gates connect JARVIS to separately registered worlds and trust zones, including:
- local simulation worlds;
- Windows Sandbox or other isolated development environments;
- hosted providers and external services;
- external data sources;
- provider/model environments;
- future device/robotics or physical-world environments.

Every gate requires a registered world identity and gate identity, accountable owner, purpose, directionality, allowed protocols, allowed data/action scopes, identity mechanism, policy decision, rate/volume limits, budget/cost ceiling, audit profile, health state, expiry/revocation behavior and in-flight operation semantics.

Gate states distinguish Proposed, Configured, Disabled, Connecting, Connected, Degraded, BlockedByPolicy, Quarantined, Revoking, Revoked and Offline. A connected gate does not imply all routes or data classes are allowed. Each transfer checks the specific gate, destination, data class, purpose, action, rate limit and approval at execution time.

A gate disconnect or revocation stops new transfers and handles in-flight operations through explicit cancel/complete/reconcile rules. No queued request may silently resume after revocation. Re-enablement requires the gate owner's current policy and trust state; cached connectivity is not sufficient.

## 9. Network overlays and visualization

Users may toggle Physical, Neural, Knowledge, Trust and Mission overlays independently. World Gate boundaries remain visible as trust-zone boundaries even when individual overlays are hidden.

When overlays overlap:
- use distinct line patterns, icons, labels and semantic legends; never rely on color alone;
- allow filtering by district, mission, agent, service, entity, data class and time;
- aggregate high-volume edges with count, source and freshness;
- provide an accessible data panel and non-spatial graph/list alternative;
- show planned, actual, stale, denied, simulated and unknown relationships distinctly;
- prevent visual proximity or line convergence from implying shared trust or permission;
- reveal source and last-observed time for operational routes.

Decorative energy lines, ambient particles or city traffic are not operational routes unless explicitly bound to registered source records and labelled accordingly.

## 10. Failure and revocation behavior

| Condition | Required behavior |
|---|---|
| Physical route unavailable | Show unavailable path; offer only registered/valid alternatives |
| Neural transport failure | Show degraded/offline/unknown; do not invent delivery |
| Schema mismatch or malformed message | Reject/quarantine; preserve error provenance |
| Knowledge transfer denied | Preserve denial; expose no protected content or destination payload |
| Trust grant expired/revoked | Block future action and invoke authoritative active-work policy |
| Mission dependency failed | Mark downstream work blocked; do not imply progress |
| World gate disconnected | Stop new transfers; reconcile/cancel in-flight work safely |
| Route source stale | Show stale/last-known state; do not present as live |
| Unknown route/entity | Keep unresolved; do not fabricate endpoints or relationship |
| Access check unavailable | Fail closed for restricted route details and actions |
| Renderer failure | Preserve authoritative records; provide safe non-spatial fallback |

## 11. Security and privacy

All route sources are untrusted until validated against their owning service. Validate route IDs, entity references, schema versions, destination allowlists, asset references and event provenance. Prevent route metadata or scene assets from executing code. Do not expose secrets, private payloads, sensitive entity existence or user memory through overlays, counts or tooltips.

Network egress is policy-mediated and attributable. Local IPC authenticates callers and validates schemas. Remote messages cannot invoke privileged local operations directly. Provider and external-world data are untrusted inputs. Route visibility never bypasses identity, policy, approval, data sovereignty or audit controls.

## 12. Observability and metrics

Where available, record route state transitions, source freshness, latency, queue age, bytes, retry count, policy decision, delivery outcome, denied transfer count, gate availability, revocation propagation and unresolved references. Metrics include measurement window and source. Do not invent latency or delivery percentages when telemetry is missing.

## 13. Acceptance and verification

Tests must prove:
1. Five semantic route classes remain distinct and are filterable independently.
2. Every operational route resolves to a registered entity and authoritative source.
3. Physical travel metrics are grounded or explicitly authored as virtual-experience values.
4. Neural delivery state comes from transport evidence, not animation.
5. Knowledge lineage preserves provenance/classification and enforces access at every boundary.
6. Trust Transit is derived from identity/policy/approval records and cannot grant authority.
7. Mission route state comes from actual orchestrator/scheduler events.
8. World Gates enforce identity, directionality, data/action scopes, limits, audit and revocation.
9. Revocation blocks new actions and safely reconciles in-flight work.
10. Stale, missing, malformed, duplicate and unknown routes fail safely.
11. Overlay combinations remain distinguishable and accessible without color-only cues.
12. Navigation never triggers execution, approval or external access.
13. City renderer failure does not affect authoritative runtime, missions or policy.

This is a design contract only. It does not authorize network activation, provider access, Sandbox changes, device control, physical actuation or implementation.


## World Gate governance reference

The route/overlay semantics in this document are complemented by EXPANSION_AND_WORLD_GATE_GOVERNANCE.md, which owns proposal, world registration, gate design/review/approval, connection scope, data exchange, revocation and retirement governance. A visual gate or connected route never implies blanket authorization.

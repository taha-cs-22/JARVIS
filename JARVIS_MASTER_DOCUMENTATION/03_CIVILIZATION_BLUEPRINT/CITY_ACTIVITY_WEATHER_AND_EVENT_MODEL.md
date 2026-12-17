# City Activity, Ambient World and Event Model

**Status:** APPROVED DESIGN. **Implementation authorization:** None.

## 1. Purpose
Make the city feel alive through day/night, weather-like ambience, infrastructure activity, transit, construction and events without confusing atmosphere with operational truth.

## 2. Separate ambient and operational state
**Ambient state** is decorative simulation: time-of-day lighting, abstract weather/mood, district ambience, seasonal themes and nonfunctional background movement. **Operational state** is derived from authoritative runtime, scheduler, registry, resource and audit events. Ambient state never changes task priority, permissions, runtime scheduling or real-world conditions.

## 3. Ambient dimensions
- Day/night: a visual cycle or user-selected theme; not a clock authority.
- Weather: stylized city ambience; never claims actual local weather.
- District activity: visual density derived from registered activity or labeled decoration.
- Transit animation: only reflects a real route/read-model state if linked to an event; otherwise decorative.
- Construction: reflects approved capability lifecycle stages; no visual building construction without registry proposal.
- Seasonal/milestone themes: optional and user-controlled.
- Sound/ambience: off by default unless explicitly enabled; obey accessibility and quiet preferences.

## 4. Operational event taxonomy
MissionCreated, MissionApproved, WorkPackageQueued, AgentAssigned, WorkStarted, WorkBlocked, ApprovalRequested, ApprovalExpired, WorkCompleted, VerificationFailed, CapabilityProposed, CapabilityActivated, CapabilityDegraded, ResourcePressure, ProviderUnavailable, IncidentOpened, BackupVerified, RecoveryStarted, RecoveryCompleted, and UserDecisionRecorded.

Every event references an authoritative event ID, producer, timestamp, actor, scope, correlation ID, schema version, sensitivity, provenance and payload hash.

## 5. Projection and freshness
Event stream → validated envelope → authorized projection reducer → district/building read model → renderer. Consumers are idempotent and checkpointed. On delayed feeds, show source timestamp and stale/degraded status. Never infer active work from idle animation.

## 6. User control
Allow reduced motion, quiet ambience, visual density, event filtering, pause of decorative cycles, and ambient audio disable. Accessibility preferences override animation. Immersive mode avoids dashboard clutter.

## 7. Failure and recovery
Malformed event → quarantine; duplicate event → deduplicate; out-of-order event → sequence-aware reconcile; missing feed → stale projection; unknown event version → preserve and report unsupported. Rebuild projections from authoritative event history when possible.

## 8. Acceptance
Replayable projections; no fabricated activity; event provenance; stale-state visibility; reduced-motion support; deterministic ambient behavior in tests; operational and ambient state remain independent.


## Normative Living World and History contract

LIVING_WORLD_EVENTS_AND_CIVILIZATION_HISTORY.md is the canonical contract for clock domains, ambient/simulated/imported versus operational sources, event envelopes/lifecycle, district activity aggregation, history provenance, Hall of Evolution, replay and acceptance. This document remains the user-facing ambient/operational presentation model. Decorative ambience never asserts runtime health or real-world weather, and operational history is read-only and source-backed.

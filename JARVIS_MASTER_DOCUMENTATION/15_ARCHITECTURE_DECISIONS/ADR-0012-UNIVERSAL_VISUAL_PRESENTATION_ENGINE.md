# ADR-0012 — Universal Visual Presentation Engine

**Status:** Baseline design.  
**Decision owner:** User.  
**Historical source:** JARVIS-ADR-017 (Batch 01).  
**Implementation authorization:** None.  
**Scope:** Intent-to-view resolution, reusable presentation composition and truthful rendering of authorized operational data.

## 1. Context

The user may ask JARVIS to “show the work”, inspect a building, mission, agent, report, workflow, project, system, evidence set or simulation without knowing which screen or dashboard exists. The product therefore needs a universal way to resolve a request into an appropriate view while preserving one authoritative operational reality.

A presentation engine must not become a second business-logic layer, a shadow database or a privileged command executor. A visually convincing display is not evidence that the represented work exists or is current.

## 2. Decision

Use a reusable **Universal Visual Presentation Engine (UVPE)** that resolves the user's view intent and authorized entity, selects or composes a suitable view from versioned presentation primitives, binds it to approved read models and renders the result through the active interface.

The engine is a presentation planner and renderer coordinator only. It does not own authoritative domain state, grant access, invent missing facts or execute consequential actions.

## 3. Resolution pipeline

1. Receive a view request from voice, conversation, navigation or an approved workspace.
2. Resolve the requested entity/type and distinguish an inspection request from a command request.
3. Resolve the requesting principal, active session, device and applicable data policy.
4. Discover registered view definitions compatible with the entity and requested purpose.
5. Filter candidate views by authorization, accessibility preferences, device capability and resource budget.
6. Select or compose a view plan with explicit data bindings and interaction declarations.
7. Load authorized read models and preserve provenance, version and freshness metadata.
8. Render loading, partial, empty, stale, error or complete states truthfully.
9. Route any user command to the owning domain service and central Action Gate; never execute it inside the presentation engine.
10. Record view definition/version and data snapshot references for reproducibility where the view is consequential.

If entity resolution or authorization is ambiguous, ask for clarification or deny the view. Do not broaden access to make a view render.

## 4. View definition contract

Every registered view declares:

- Stable view ID, semantic version and lifecycle state.
- Supported entity types and allowed composition slots.
- Intended purpose, audience and interaction class.
- Authoritative data sources/read models and required fields.
- Principal/device/data-class authorization requirements.
- Source timestamp, projection version, freshness policy and stale behavior.
- Loading, empty, partial, unavailable and error states.
- Commands/intents that may be offered and their owning service.
- Accessibility semantics, keyboard/focus order and non-spatial alternative.
- Responsive layout/resource profile and reduced-motion behavior.
- Export/snapshot policy, retention and sensitive-field redaction.
- Compatibility constraints and deprecation/migration behavior.

A view definition cannot declare itself trusted, elevate a user's permissions or override policy.

## 5. Truth and provenance rules

- Displayed facts retain source identity, timestamp, version and verification state.
- Missing data is labeled missing; estimated data is labeled estimated.
- Simulation, proposal, test fixture and ambient City content are visibly distinct from live operational state.
- Stale projections disclose their age and last successful refresh.
- Aggregations disclose relevant scope and filtering.
- Conflicting sources remain conflicts until the owning domain's reconciliation policy resolves them.
- A rendered animation, agent avatar or City activity indicator is never proof of execution.
- The presentation engine may not silently substitute sample/demo data for unavailable production data.

## 6. Authority and command boundaries

The engine may present controls only when the relevant action is available to the current principal and device. A control is an intent surface, not an authorization token.

On activation, the request is sent to the owning service with entity ID, expected version, correlation ID and declared intent. The Action Gate revalidates identity, authorization, exact-scope approval, policy, resource budget, target freshness and expiry. A stale or materially changed target requires renewed confirmation. View composition itself never approves an action.

## 7. Composition and interface behavior

Views may be composed across Immersive, Compact, Hidden-adjacent nonvisual, Desktop workspace and JARVIS City surfaces. Composition must preserve entity identity, context, source links and navigation history. It must not create independent state copies.

The locked visibility modes remain Immersive, Compact and Hidden. Adaptive Energy Core, Holographic Avatar and Hybrid forms affect presentation only. The engine cannot use a presentation choice to change persona, voice, memory, permissions or autonomy.

Idea Workspace is a collaborative design projection. A material edit creates a new version; approval of an earlier version does not transfer to the changed version.

## 8. Privacy and accessibility

The engine applies the same data classification and field-level access rules as the source domain. Sensitive values are redacted or omitted when the current surface/device is not an approved destination. Screen capture, export and notifications are separate data-egress surfaces and must apply their own policy.

Every essential interaction has an accessible non-spatial path, keyboard/focus semantics, screen-reader labels, captions or text alternatives as applicable. Color, motion, spatial position or avatar expression cannot be the sole carrier of status or meaning.

## 9. Failure behavior

- Entity unresolved: ask a concise clarification; do not guess a consequential target.
- Authorization denied: render a safe denial without leaking hidden entity metadata.
- Source unavailable: show unavailable/stale state; do not fabricate a fallback.
- Partial source response: identify missing fields and affected panels.
- Incompatible view version: use an explicitly compatible prior view or safe generic summary; do not silently reinterpret commands.
- Resource pressure: reduce animation, detail and optional panels before voice/runtime or safety functions.
- Command timeout: show pending/unknown until reconciled; do not imply success or automatically replay.
- Audit unavailable for a consequential interaction: do not dispatch the action.

## 10. Consequences and alternatives

**Benefits:** consistent inspection across domains, reusable UI primitives, reduced dashboard duplication, traceable data bindings and a natural “show me” experience.

**Costs:** view registry/versioning, read-model contracts, authorization-aware composition and accessibility testing.

**Rejected alternatives:** one hand-authored dashboard per feature (fragmented); UI-owned business state (shadow truth); arbitrary model-generated controls (unbounded authority); demo-data substitution (misleading).

## 11. Acceptance criteria

- Any supported entity can resolve to an authorized suitable view or a truthful unavailable state.
- Views use typed read models and preserve source/version/freshness.
- No view owns authoritative domain state or bypasses the Action Gate.
- Commands revalidate expected entity version and exact-scope approval.
- Simulation and ambient City visuals are distinguishable from operational truth.
- Accessibility and non-spatial alternatives cover essential interactions.
- Resource degradation preserves voice/runtime and governance priority.
- View definitions are versioned and have compatibility/deprecation behavior.

## 12. Revisit conditions

Revisit after the view registry, entity-resolution prototype, City/Idea Workspace integration, accessibility evaluation or evidence of projection inconsistency. No implementation or renderer choice is authorized by this ADR.

## 13. Related documents

- ADR-0013 One Operational Reality, Multiple Views.
- `03_CIVILIZATION_BLUEPRINT/CITY_PROJECTION_READ_MODELS_AND_OPERATIONAL_DASHBOARDS.md`
- `03_CIVILIZATION_BLUEPRINT/CITY_BUILDING_INTERACTION_AND_OPERATIONAL_DASHBOARDS.md`
- `04_VOICE_AND_EXPERIENCE/VISUAL_PRESENCE_AND_IDEA_WORKSPACE.md`
- `19_CAPABILITY_DOSSIERS/CAP-026_UNIVERSAL_ACCESSIBILITY.md`

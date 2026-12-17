# City Transit and Exploration Experience

**Status:** APPROVED DESIGN. **Implementation authorization:** None.

## 1. Transit classes
- **Physical Transit:** spatial navigation between districts, neighborhoods, buildings and facilities.
- **Neural Transit:** transitions between conversational topics, goals and task context.
- **Knowledge Transit:** graph traversal across entities, claims, evidence, sources and artifacts.
- **Trust Transit:** visible boundaries showing which principals/capabilities may access a resource.
- **Mission Transit:** dependency and handoff paths across work packages, agents and verification stages.

## 2. Route contract
A route contains route_id, origin/destination entity IDs, route class, prerequisites, user/device scope, status, source timestamp, related mission/context, accessibility alternative and optional grounded effort estimate. Visual routes never confer permission. Access is rechecked at the destination and at action time.

## 3. Navigation experience
Users can say “show work on X”, “take me to the model gateway”, or “where is this mission blocked?”. The resolver maps the phrase to registered entities and read models. Ambiguity produces a clarification. Navigation must not trigger mission execution, approval, or external access.

## 4. Exploration
Users may inspect content available to their principal. Restricted details are hidden or summarized according to policy. Discovery views expose unknowns, related capabilities, dependencies, provenance, confidence, version and lifecycle state.

## 5. Wayfinding
Search by natural language, voice, entity, task, district, building, capability, artifact or event. Maintain breadcrumbs and conversational references. Support route history, favorites if user-selected, and return to previous scale. Provide list/tree alternatives for non-spatial navigation.

## 6. Mission routes
Mission transit displays dependency edges and status: queued, running, blocked, awaiting approval, verifying, completed, partial, failed or cancelled. Only actual scheduler events update operational route state. No estimated duration unless measured/calibrated.

## 7. Trust routes
Trust paths show principal → device → capability → resource boundary and relevant policy decision. They explain access denial but do not reveal secrets or sensitive resource existence.

## 8. Acceptance
Routes preserve access control; navigation is reversible; cross-layer relationships are explained; no invented travel metrics; keyboard/voice/non-spatial wayfinding supported; no navigation command starts execution.


## Normative transit/network system contract

The detailed contract in TRANSIT_AND_NETWORK_SYSTEMS.md is normative for the five semantic route classes and World Gate boundaries. This experience document governs user-facing wayfinding and navigation. It does not define or implement the underlying transport, identity, policy, mission or knowledge services. Physical, Neural, Knowledge, Trust and Mission routes remain semantically distinct; navigation never starts execution or grants access.

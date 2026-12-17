# Product Requirements Specification — Detailed

**Document ID:** JARVIS-DOC-PROD-002. **State:** Reconstructed and expanded from historical Batch 01 and later approved decisions. **Implementation authorization:** None.

## Requirement language
Shall = mandatory; Should = strong recommendation; May = optional; Must not = prohibited; Approved = explicitly accepted; Baseline = necessary elaboration; Benchmark Required = empirical comparison; Open = unresolved.

## PRD-01 Assistant identity and conversation
One primary JARVIS identity and consistent default personality/voice. Future personas cannot split identity, memory authority, permissions, or governance. Preserve scoped context, references, corrections, active workspace, and unresolved intent. Distinguish ask, research, analyze, propose, prepare, execute, inspect, cancel. Understand user intent, references, corrections and follow-up requests; support natural interruption and turn-taking. Distinguish information requests, proposals, preparation, execution and approval. Clarify material ambiguity before consequential action and do not present uncertain interpretation as fact.

## PRD-02 Egyptian Arabic voice
Egyptian Arabic is first-class with natural English technical terms and code-switching. Support local wake, audio capture, voice activity detection, STT, dialogue/context processing, TTS, barge-in, microphone and audio-device state, online/offline capability awareness, and measured voice quality and latency. Providers remain unselected until benchmarked on representative dialect data and target hardware.

## PRD-03 Energy Core
Locked modes: Immersive (large central purple holographic Core), Compact (small floating circular Core), Hidden (no visible UI while enabled/authorized background runtime and local wake continue). Core communicates state; it is not the detailed project-management surface.

## PRD-04 Desktop operations environment
Distinct Assistant, Civilization, Projects, Dashboards, and System/Governance workspaces. Preserve context between workspaces, open entities directly, provide contextual dashboards, separate UI process from background runtime, and expose system health, audit, approvals and settings through appropriate operations surfaces. Conversation is not a conventional transcript-first chat or a persistent dashboard wall.

## PRD-05 Virtual civilization
Infinite extensibility; hybrid radial/organic/independent-zone planning; 12 principal districts plus Expansion Frontier; Surface/Subterranean/Sky-Orbital layers; multi-scale district/neighborhood/building/floor/facility/operational/system/data views; command, history, economy, construction, exploration, transit, events, world networks; persistent logical state across user absence; governed construction and expansion lifecycle; resource-aware rendering.
Districts: JVC-00 Central Citadel; JVC-01 Intelligence; JVC-02 Creation; JVC-03 Simulation Worlds; JVC-04 Civilization; JVC-05 Governance; JVC-06 Infrastructure; JVC-07 Exploration; JVC-08 Resilience; JVC-09 Assets; JVC-10 External Relations; JVC-11 Living Systems; JVC-12 World Network; JVC-∞ Expansion Frontier.

## PRD-06 Universal visual presentation
Resolve requested mission/project/building/agent/report/workflow/system from explicit ID/context; clarify materially ambiguous targets; compose suitable views; preserve entity/source identity; show freshness/unavailable states; support multiple related views side by side and deep links to the underlying entity.

## PRD-07 Projects and workspaces
Manage project identity, goals, scope, artifacts, milestones, missions, decisions, risks, delivery. Use authoritative project/mission data, not conflicting duplicate task states.

## PRD-08 Missions and workflows
Complex goals become missions with scope, constraints, dependencies, capabilities, agents, budgets, approvals, execution/verification plans, artifacts, delivery, evaluation. Workflows are reusable, versioned, inspectable, governed.

## PRD-09 Agent civilization
Registered specialist agents have roles, skills, model profiles, memory/tool scopes, permissions, budgets, isolation, evaluation, audit. Support safe parallel work, conflict detection, independent verification, transparent disagreement.

## PRD-10 Skills and tools
Reusable skill contracts define purpose/version/inputs/outputs/dependencies/permissions/tests/quality. Tools define schemas/scopes/risk/audit.

## PRD-11 Memory and knowledge
Working, episodic, semantic, procedural, project, and civilization history are distinct. Hindsight is advisory; policy/authorization/audit remain authoritative. Knowledge retains provenance, freshness, confidence, verification, sensitivity, and access metadata.

## PRD-12 Continuous discovery and improvement
Observe only permitted signals; discover gaps; challenge assumptions; simulate alternatives; propose evidence-backed improvements. Execute only after explicit approval; evaluate outcomes without self-changing authority.

## PRD-13 Governance and user control
Identity, authentication, authorization, policy evaluation, approval, isolation, audit, privacy and an emergency-stop capability. Approval is scoped and revalidated after material changes.

## PRD-14 Local-first hybrid infrastructure
Prioritize local execution; online providers only when configured/permitted; graceful network degradation.

## PRD-15 Resource-aware operation
Measure/budget CPU, RAM, storage, network, model/API cost, agent time, rendering. Core runtime/safety/authorized operations outrank visuals/background discovery.

## PRD-16 Resilience and recovery
Appropriate checkpoints, safe bounded retries, idempotency, cancellation, recovery and auditable state transitions; verify restored state before reporting healthy.

## PRD-17 External worlds and integrations
Controlled gateways with explicit identity, scopes, credentials, policy, quotas, monitoring, disconnect/revocation.

## PRD-18 to PRD-27 — Approved additional capabilities
18 Personal Data Sovereignty; 19 Evidence & Truth Provenance; 20 Temporal Intelligence; 21 Reality Versioning & Branch Management; 22 Systemic Risk & Cascade Analysis; 23 Personal Growth & Mastery; 24 Universal Context Continuity; 25 Capability Lifecycle & Compatibility; 26 Universal Accessibility; 27 JARVIS Meta-Architecture. Each has a dedicated specification, owner, interfaces, constraints, and acceptance requirements in the relevant domain folders.

## Cross-cutting constraints
No self-authorization; no memory-as-authority; no visual state as execution authority; no unbounded agents/background work; no hidden data transfer; no false progress/completion; no dependency on a high-end GPU for essential assistant capabilities; no forced microservices architecture at the outset; no destructive repository cleanup without evidence, backup and approval.

## Release acceptance
Deliver incrementally: establish a coherent, correct, secure and useful operational core before the full 3D Civilization; City development must not delay runtime correctness, security or core usefulness. Every included capability requires explicit acceptance criteria and evidence covering user-visible behavior, correctness/data integrity, permission enforcement, failure behavior, resource behavior, observability/audit, documentation and supportability. Planned features must be labeled planned, never implied to exist.

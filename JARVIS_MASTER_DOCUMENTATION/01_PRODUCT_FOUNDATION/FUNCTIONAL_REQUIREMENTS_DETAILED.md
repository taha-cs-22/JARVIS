# Functional Requirements Specification — Detailed

**Document ID:** JARVIS-DOC-REQ-001
**State:** Reconstructed and expanded from historical Batch 01 and later explicitly approved decisions.
**Normative rule:** A functional requirement is not complete until implementation, reproducible verification, expected-behavior evidence, relevant permission evidence and known limitations are recorded.
**Implementation authorization:** None.

## Requirement language
- **Shall:** mandatory behavior.
- **Should:** strong recommendation; deviations require rationale.
- **May:** optional behavior.
- **Must not:** prohibited behavior.
- A design requirement is not evidence of implementation or test completion.

## 1. Assistant identity and dialogue

### FR-ASSIST-001 — Primary assistant identity
The system shall resolve interactions to the configured primary JARVIS identity unless the user explicitly selects another supported persona. The initial product shall establish one consistent default identity/personality/voice.

### FR-ASSIST-002 — Persona and authority separation
The system shall represent identity, persona, voice profile, visual persona, memory access and permissions as distinct configuration concepts. Changing persona, voice or visual presentation shall not change authentication, authorization, memory scope, policy or approval authority.

### FR-ASSIST-003 — Dialogue context
The dialogue manager shall track the active session, relevant conversation context, referenced entities, active workspace and unresolved user intent. Context shall be scoped and revalidated when stale or materially ambiguous.

### FR-ASSIST-004 — Contextual reference resolution
When the user refers to “this task”, “that report” or an equivalent contextual entity, the system shall attempt resolution against active context and entities the user is authorized to access. If multiple materially different candidates remain, it shall ask a concise clarification rather than guess.

### FR-ASSIST-005 — Intent classification
The system shall distinguish at minimum: ask/explain; research/investigate; analyze/compare; propose/recommend; prepare/draft; execute/operate; inspect/visualize; cancel/pause/resume; and approve/reject.

An utterance ambiguous between preparation and execution shall not be treated as execution authorization. Intent classification alone never grants permission.

### FR-ASSIST-006 — Interruption and turn-taking
The audio/dialogue pipeline shall support interruption of assistant speech, stop or attenuate playback according to interaction policy, capture the new utterance, and update dialogue state without corrupting active mission state. Interrupted output and any resulting partial action shall be represented truthfully.

## 2. Voice runtime

### FR-VOICE-001 — Local wake-word detection
Wake-word detection shall run locally. The component shall expose readiness, listening state, detection event, device error and shutdown state. Wake-word detection is not authentication or approval.

### FR-VOICE-002 — Voice activity detection
The audio pipeline shall identify speech segments and silence boundaries sufficiently to support turn-taking, endpoint detection and interruption.

### FR-VOICE-003 — Speech recognition
STT shall return recognized text and available confidence, language/locale, timing and provider metadata. It shall preserve uncertainty and shall not silently convert low-confidence recognition into a confirmed instruction.

### FR-VOICE-004 — Speech synthesis
TTS shall produce speech from assistant output using the active voice profile and expose completion, interruption and failure events. Voice profile changes shall not alter identity or authority.

### FR-VOICE-005 — Capability-aware fallback
When a provider is unavailable, the voice system shall select only a configured and permitted fallback. It shall communicate unavailable capabilities rather than pretend offline speech recognition or synthesis is functioning.

## 3. Assistant visual modes

### FR-UI-001 — Immersive Mode
The UI shall render the approved large central purple holographic Energy Core during active immersive conversation.

### FR-UI-002 — Compact Mode
The UI shall render a small floating circular Energy Core in a screen corner, subject to window-management, accessibility and user-override constraints.

### FR-UI-003 — Hidden Mode
The UI shall hide the visual assistant surface while the independent runtime continues only those background functions that are enabled and authorized. Hidden Mode shall not silently open the UI.

### FR-UI-004 — Conversational state visualization
The Energy Core shall represent idle, listening, thinking, speaking, interrupted, unavailable and error states through consistent motion/illumination semantics. Visual state is informational, not an authority or execution signal.

### FR-UI-005 — Non-transcript-first conversation
The voice conversation surface shall not use conventional chat bubbles or a persistent transcript as its primary experience. Detailed operational records may be available in separate operations views where appropriate.

## 4. Runtime and desktop

### FR-RUNTIME-001 — Runtime/UI lifecycle separation
The assistant runtime shall have a lifecycle independent from the desktop UI process. UI close/reopen/reconnect shall attach to the existing permitted runtime rather than create duplicate runtime ownership or state.

### FR-RUNTIME-002 — Startup behavior
When configured and enabled, the runtime shall start automatically after interactive user logon through the approved per-user background-startup mechanism, without automatically opening the main desktop window. Pre-logon execution is not implied.

### FR-RUNTIME-003 — UI close and shutdown behavior
Closing or hiding the UI shall not implicitly terminate permitted runtime work. Explicit shutdown controls shall communicate exactly which processes and operations will stop and report any work that cannot be safely cancelled.

### FR-DESKTOP-001 — Workspace navigation
The desktop shall expose connected Assistant, Civilization, Projects, Dashboards and System/Governance workspaces.

### FR-DESKTOP-002 — Preserve visual context
Navigation between workspaces shall preserve relevant session/task context and allow return to the previous view without creating duplicate authoritative state.

### FR-DESKTOP-003 — Deep-link entity views
The desktop shall open a requested entity directly when the entity is uniquely resolved and the user has access. Ambiguous or unauthorized targets shall not be guessed or exposed.

### FR-DESKTOP-004 — Dynamic multi-view
The desktop shall compose multiple related panels where useful while retaining each panel's source entity, authorization context and data-freshness state.

## 5. Missions, tasks and workflows

### FR-MISSION-001 — Mission definition
A mission shall capture a measurable goal, scope, exclusions, constraints, acceptance criteria, risk classification, required capabilities, dependencies, resource budgets, approval requirements, execution plan, verification plan, artifacts and delivery expectations.

### FR-MISSION-002 — Mission readiness
Before execution, the system shall validate required inputs, dependencies, resource budget, policy, permissions, isolation and applicable approvals. A failed or uncertain readiness check shall block execution or require explicit resolution.

### FR-MISSION-003 — Mission lifecycle
The mission engine shall maintain explicit state transitions and record the actor, reason, timestamp and correlated event for material transitions. Invalid transitions shall be rejected and auditable.

### FR-MISSION-004 — Pause, cancellation and blocked state
The mission engine shall support safe pause, cancellation, blocked state and resumption where the underlying operation allows it. It shall not claim cancellation of an irreversible action that has already occurred; uncertain side effects shall be reconciled or marked for review.

### FR-MISSION-005 — Verified completion
A mission shall not enter Completed solely because an agent reports success. The verification plan must pass, or an authorized human must explicitly accept a documented exception with scope and evidence.

### FR-WORKFLOW-001 — Versioned workflows
Reusable workflows shall be versioned and inspectable. A workflow version used by a running mission shall remain immutable for that mission except through an explicit, auditable migration strategy.

### FR-WORKFLOW-002 — Explicit dependencies
Workflows shall represent dependencies, execution conditions and safe parallel branches explicitly. Parallelism shall respect resource, isolation and authorization boundaries.

### FR-WORKFLOW-003 — Safe retry
Retry behavior shall be bounded and aware of idempotency, partial completion and external side effects. Non-idempotent actions shall not be blindly replayed.

## 6. Agents, skills and tools

### FR-AGENT-001 — Agent registration
Each agent shall have a stable identity, role, capabilities, skills, model profile, memory scope, tool scope, permissions, resource budget, isolation profile, lifecycle state and audit history.

### FR-AGENT-002 — Agent scope enforcement
Every agent invocation shall be checked against its task assignment, tool permissions, memory access, resource budget, data scope and applicable policy. Agent hierarchy or consensus shall never create authority.

### FR-AGENT-003 — Agent execution record
Agent start, completion, failure, handoff, tool invocation and material decision events shall be correlated to the mission/task and retained according to audit policy.

### FR-AGENT-004 — Disagreement handling
When agent outputs conflict materially, the orchestrator shall retain the disagreement, compare evidence and either resolve it through a defined arbitration process or escalate it. Disagreement shall not be silently discarded.

### FR-SKILL-001 — Skill contracts
A skill shall declare purpose, version, inputs, outputs, dependencies, permissions, risks, tests and performance/quality metadata. A skill cannot bypass the execution control plane.

### FR-TOOL-001 — Tool contracts
A tool shall declare identity, owner, input/output schema, scope, side effects, risk class, timeout, retry policy, credential reference and audit requirements.

### FR-TOOL-002 — Side-effect gates
A tool invocation with external, destructive, privileged or otherwise consequential side effects shall pass applicable policy, authorization and approval checks before execution.

## 7. Memory and knowledge

### FR-MEM-001 — Memory category separation
The system shall distinguish working context, episodic memory, semantic knowledge, procedural knowledge, project memory and operational/audit records. Each category shall have explicit ownership, access and retention behavior.

### FR-MEM-002 — Advisory Hindsight
Hindsight retrieval may inform suggestions and reasoning but shall not grant permission, approve actions, change policy or replace authoritative audit records. Current verified state takes precedence over stale memory.

### FR-KNOW-001 — Knowledge provenance
Knowledge items shall preserve source, capture time, provenance, confidence, verification state, sensitivity, access policy, version and relevant entity relationships.

### FR-KNOW-002 — Knowledge freshness
Views shall expose stale, unknown, unavailable or unverified data states where they materially affect interpretation. Retrieval relevance shall not bypass caller authorization.

## 8. Civilization operating system

### FR-CIV-001 — Spatial entity registry
The civilization service shall register worlds, districts, neighborhoods, buildings, floors, facilities and spatial relationships using stable identifiers and explicit parent relationships.

### FR-CIV-002 — Operational mappings
A spatial entity may map to one or more authoritative runtime entities or services. The mapping shall not transfer ownership of operational state to the visual world or create a shadow system of record.

### FR-CIV-003 — Spatial lifecycle
Districts and buildings shall use explicit lifecycle states such as Proposed, Designed, Reviewed, Approved, Under Construction, Commissioning, Operational, Degraded, Maintenance, Suspended and Retired. State transitions shall be governed and auditable.

### FR-CIV-004 — Event representation
The City shall visualize relevant real events with source and timestamp linkage. Decorative animation shall be distinguishable from operational activity and telemetry.

### FR-CIV-005 — Governed expansion
New spatial regions shall be registered through an approved expansion process with unique IDs, parent relationships, purpose, dependency/resource impact and governance review. Logical infinity does not imply unlimited resources.

### FR-CIV-006 — Persistent logical world state
The civilization shall persist its logical state and history across sessions and user absence. Visual assets may be loaded on demand and need not remain resident.

## 9. Universal visual presentation

### FR-VIS-001 — Visual request resolution
The presentation engine shall map a user request to an authorized entity and view type using context, explicit identifiers and available data. Ambiguous or unauthorized targets shall not be exposed.

### FR-VIS-002 — View composition
The engine shall select a suitable reusable view or compose multiple related views based on the request, available data, screen space, accessibility preferences and user context.

### FR-VIS-003 — Data identity and freshness
Every displayed operational value shall retain a reference to its authoritative entity/read model and freshness metadata. Cached, estimated, delayed, unavailable and unknown values shall be distinguishable.

### FR-VIS-004 — Resource-aware rendering
The visual engine shall load relevant regions/details on demand, use level of detail and culling, and adapt quality under resource pressure. Rendering shall not starve voice, governance, recovery or authorized mission execution.

## 10. Governance and audit

### FR-GOV-001 — Protected-action evaluation
Protected actions shall be evaluated by the policy engine using actor, target, operation, environment, context, risk and resource scope. Missing or ambiguous policy inputs shall fail closed.

### FR-GOV-002 — Scoped approval
Approvals shall bind to the exact operation or a precisely defined action class, target, environment, limits and validity period. Approval evidence shall be attributable to the human authority.

### FR-GOV-003 — Material-change revalidation
A material change to target, action, environment, resource limit or side effect shall invalidate or require revalidation of prior approval.

### FR-GOV-004 — Material-event audit
The system shall record actor, action, target, decision, policy result, approval reference, timestamp, correlation ID and outcome as applicable. Audit gaps shall be visible.

### FR-GOV-005 — Core-authority protection
No agent, model, memory record, workflow, visual component or external integration may unilaterally change core policy or grant itself permissions. Policy and trust-root changes require explicit human authority.

## 11. Resource and reliability

### FR-RES-001 — Resource accounting
The system shall measure resource use by process/component and, where practical, by mission, agent, model and visual workspace. Estimated values shall be labeled as estimates.

### FR-RES-002 — Priority order
Under resource pressure, core runtime, safety, recovery and authorized operations shall take priority over nonessential visual effects and background discovery.

### FR-REL-001 — Long-running-work checkpoints
Long-running missions shall checkpoint recoverable state at appropriate boundaries and preserve enough provenance to resume or reconcile safely.

### FR-REL-002 — Idempotent side effects
The execution broker shall use idempotency keys or equivalent controls for retryable operations with side effects. Uncertain side effects shall not be blindly repeated.

### FR-REL-003 — Graceful degradation
When optional online, provider, connector, agent or visual components fail, unaffected local core capabilities should continue where safe. The system shall accurately disclose unavailable capabilities.

### FR-REL-004 — Recovery verification
Recovery shall verify restored data, authorization state and mission state before declaring service healthy. Revoked credentials and expired approvals shall not be resurrected.

## 12. External integration

### FR-EXT-001 — Gateway-mediated access
External systems shall be accessed through registered integrations and controlled gateways with explicit ownership, identity and audit.

### FR-EXT-002 — Least privilege
Each integration shall receive only the minimum scopes required for its declared function. Scope expansion requires approval.

### FR-EXT-003 — Credential protection
Secrets shall not be placed in prompts, source code, plain logs or documentation examples. Use secret references and approved secure storage; disclose data egress and provider boundaries.

### FR-EXT-004 — Disconnect and revocation
The system shall support disabling or revoking an integration and shall record resulting capability impact, outstanding operations and degraded/unavailable states.

## 13. Additional approved capability requirements

These are later approved additions, not historical Batch 01 identifiers:

- **FR-DATA-001 — Personal data sovereignty:** provide authorized inspection, access, correction, export, retention and deletion workflows with provenance and confirmation.
- **FR-EVID-001 — Evidence lineage:** preserve claim-to-source-to-transformation-to-decision lineage and distinguish evidence from inference.
- **FR-TIME-001 — Temporal validity:** represent event time, observation time, valid time and supersession so stale facts are not treated as current.
- **FR-BRANCH-001 — Reality branches:** support isolated, versioned what-if branches with explicit parent/version lineage and controlled promotion/merge.
- **FR-RISK-001 — Cascade analysis:** identify dependency and systemic-risk propagation; recommendations remain advisory unless separately approved.
- **FR-GROWTH-001 — Personal growth and mastery:** support user-directed goals and evidence-backed progress without covert productivity scoring.
- **FR-CONTEXT-001 — Context continuity:** provide minimal, provenance-preserving context handoff across sessions/workspaces without transferring authority.
- **FR-CAP-001 — Capability lifecycle:** version, assess compatibility, migrate, roll back and retire capabilities through governed lifecycle states.
- **FR-A11Y-001 — Universal accessibility:** provide equivalent access to essential tasks through accessible voice, keyboard, text, assistive input and structured non-spatial alternatives, with accessible approval and safety controls.
- **FR-META-001 — JARVIS Meta-Architecture:** analyze architecture and propose evidence-backed changes without self-approval or policy mutation.

## 14. Functional acceptance rule

A functional requirement is not complete until all applicable items are recorded:
1. Canonical implementation reference and version.
2. Reproducible automated test or documented manual verification.
3. Evidence of expected behavior and relevant edge/failure cases.
4. Evidence of permission/approval enforcement where relevant.
5. Resource and observability behavior where applicable.
6. Documented limitations, known issues and unresolved dependencies.

A requirement being specified, mapped or assigned an ID is not evidence that it has been implemented or accepted.

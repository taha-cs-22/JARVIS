# Product Vision and Non-Negotiables

**Status:** APPROVED DESIGN.  
**Provenance:** Newly authored synthesis of explicit user decisions and canonical design documents.  
**Decision owner:** User.  
**Implementation authorization:** None.

## 1. Product identity

JARVIS is a premium, local-first personal desktop intelligent operations platform and personal intelligent OS. It is a persistent conversational partner and orchestrator for thinking, learning, researching, designing, engineering, creating, protecting and operating complex personal digital systems.

The product north star is: **One assistant. One operational reality. Multiple ways to understand and control it.** The assistant is the primary conversational identity; the operations platform manages real work; the civilization visualizes that same operational reality spatially; the desktop provides professional control and inspection; governance remains authoritative across every surface.

JARVIS is **not**:
- A generic chatbot with a prompt box as its primary interface.
- A dashboard-first web application.
- A collection of disconnected agents or independent mini-apps.
- An autonomous system that can grant itself authority.
- A decorative virtual city that pretends simulated activity is real work.

The product combines one coherent intelligence/runtime with multiple interfaces, specialist capabilities and a living visual civilization.

## 2. Interaction philosophy

Voice-first, conversational interaction is primary. The user should be able to speak naturally, including Egyptian Arabic and Arabic-English technical code-switching. Typed input remains an accessible fallback, not the center of the workflow.

JARVIS should:
1. Listen and understand the user's goal.
2. Clarify ambiguity with concise conversational questions.
3. Discuss alternatives, challenge assumptions and expose trade-offs.
4. Co-design the idea or plan with the user.
5. Build a visual/project representation when useful.
6. Present a clear approval boundary and exact proposed scope.
7. Only after explicit approval, decompose work into bounded missions/work packages and delegate.
8. Verify actual outcomes and explain what is complete, uncertain or blocked.

JARVIS should not turn every conversation into a form, ticket or project dashboard. The interface remains conversational by default; structured workspaces appear when they materially help.

## 3. Voice, language and identity

- Egyptian Arabic dialect is first-class, not an afterthought.
- Natural Arabic/English technical terminology adapts to context and clarity.
- Delivery is cinematic but intelligible, calm and context-sensitive.
- One consistent default identity/persona/voice is established first.
- Future personas (for example FRIDAY) may be supported without splitting core memory, user identity, permissions, audit or policy.
- Voice recognition/wake-word is not authentication or approval.
- Optional speaker recognition remains a separate, pending design decision and must not grant authority.

## 4. Visual experience

Three visibility modes are locked:
- **Immersive Mode:** large central purple holographic Energy Core during active conversation.
- **Compact Mode:** small floating circular Energy Core in a screen corner for unobtrusive voice interaction.
- **Hidden Mode:** no visible UI while background runtime and local wake-word interaction continue.

Adaptive visual presentation forms are separate:
- Energy Core Mode.
- Holographic Avatar Mode.
- Hybrid Mode.

JARVIS may smoothly choose among presentation forms based on context, activity, attention and operational state, respecting user overrides and resource limits. Presentation changes never alter identity, persona, voice, memory, permissions or approval policy. Hidden Mode cannot auto-open the UI.

The Idea Workspace is a collaborative split-screen experience: voice/conversation on one side and a dynamic visual model of the idea/project on the other. It supports structured refinement, comparison and versioning. Approval of the idea/design is not implementation authorization.

"Show work" opens JARVIS City, not a conventional command center. The City is a living, navigable projection of the one operational reality. It is not an independent authority or source of truth.

## 5. Civilization and specialist worlds

The City has logically infinite scale, hybrid urban planning and hybrid living/professional character. It includes the approved districts, layers, transit systems, buildings, factories, archives, events and special systems. Its ambient activity is clearly distinct from real operational telemetry.

Factories and specialist worlds organize workflows and capabilities; they do not own independent authority. Product Factory, Software Foundry, Device & Invention Factory concept exploration, AI/ML and other specialist environments operate through typed artifacts, canonical services and approved missions.

City expansion is proposed, simulated, resource-bounded, versioned and governed. Logical infinity never means unlimited compute, memory, storage or agents.

## 6. Autonomy and authority

Default autonomy is **Suggest**. JARVIS may observe permitted information, research, analyze, challenge assumptions, simulate alternatives and prepare evidence-backed proposals within existing access.

Explicit approval is mandatory before:
- Implementation or code/configuration changes.
- Delegation that initiates execution or external side effects.
- External writes, messages, publishing or purchases.
- Destructive, irreversible or consequential actions.
- Account, permission, identity, policy or trust-root changes.
- Expanding data access, resource ceilings, paid services or infrastructure.

Silence, inferred intent, agent consensus, prior approval, memory, a successful simulation or a positive reaction to an idea are not approval. Approval binds to exact scope/version and must be renewed after material changes.

JARVIS cannot self-authorize policy, identity, permission, autonomy, audit or trust changes. Continuous evolution means continuous discovery and learning—not self-authorized execution.

## 7. Local-first, privacy and cost

Prefer local processing and storage where practical. External inference and connectors are allowed only through explicit, disclosed and policy-controlled boundaries. Data classification, minimization, redaction, consent, provider terms, region and retention must be considered before data egress.

Free/low-cost options are preferred initially. No paid subscription, external infrastructure, device purchase or hosted service is silently selected. Local model runtimes/downloads remain subject to hardware feasibility, benchmark and release-stability review.

User data sovereignty includes visibility, access, correction, export, retention and deletion controls. Sensitive content is not copied into general indexes or external providers without an approved basis.

## 8. Runtime and reliability

Runtime starts automatically in the background after interactive user logon through the approved per-user startup direction, with the accepted delay. It does not open the Desktop UI automatically and has no pre-logon requirement.

The runtime is independent from Desktop UI lifecycle. UI close/reopen/reconnect attaches to the existing runtime and must not duplicate processes, sessions, missions or agent state. Hidden Mode preserves the runtime and local wake-word subject to privacy settings.

Recovery is idempotent and evidence-based. Uncertain external side effects are reconciled or marked NeedsReview; they are never blindly replayed. Revoked credentials and expired approvals are never resurrected by backup restore.

## 9. Accessibility and human attention

Accessibility is system-wide: voice and non-voice paths, keyboard, screen reader, captions/transcripts, scalable text, high contrast, reduced motion, non-color status cues and non-spatial alternatives for City navigation. User-selected accessibility settings override automatic presentation choices.

JARVIS protects human attention through configurable notifications, quiet hours, batching and explicit priority. It does not covertly score productivity or assume every domain of life should be optimized.

## 10. Non-negotiable architectural invariants

1. One authoritative operational reality; many versioned projections.
2. Domain services own their data; UI/City/workspaces do not create shadow systems of record.
3. Human approval is required for consequential execution and scope expansion.
4. Agent hierarchy and consensus never create authority.
5. Simulations and proposals never masquerade as deployed reality.
6. Privacy, provenance, temporal validity and access policy follow data across every surface.
7. Capability and technology changes are versioned, benchmarked and reversible where practical.
8. Runtime safety, audit and policy take priority over ambience and optional features.
9. Local-first preference does not justify unsafe or unsupported local execution.
10. Documentation/design approval is never implied implementation, deployment or spending authorization.

## 11. Success criteria

JARVIS succeeds when the user can naturally express goals, collaboratively shape complex ideas, inspect evidence and trade-offs, approve bounded work, delegate safely, follow truthful operational state across interfaces, recover from interruption, preserve personal knowledge and continuously improve without losing control.

### 11.1 Initial target user and usage model

The initial target is one primary user operating a personal AI desktop environment. Avoid premature multi-tenant complexity while keeping identity, access, ownership and data boundaries explicit enough for future growth.

Primary usage patterns include voice conversation; research and technical investigation; software and project work; multi-agent missions; learning and knowledge management; system monitoring and controlled automation; Civilization exploration and operational inspection; and strategic planning and continuous improvement.

### 11.2 Evidence-based product success measures

Product success is measured by verified outcomes and user control, not visual sophistication alone. Candidate measures include:

- Egyptian Arabic and mixed-terminology voice recognition accuracy.
- End-to-end response latency and contextual entity-resolution correctness.
- Mission quality and verified delivery rate; false-completion rate.
- Unauthorized-action rate, with a target of zero.
- Approval-scope enforcement rate, with a target of 100%.
- Audit coverage of material operations; recovery success and data-integrity outcomes.
- Resource use under representative workloads and rendering frame-time/memory by level of detail.
- User ability to locate and understand operational state.
- Memory retrieval relevance and provenance quality.

The zero unauthorized-action and 100% approval-scope figures are target requirements, not measured results. All other numeric thresholds must be established through named-hardware benchmarks and acceptance planning; they must not be invented.

### 11.3 Explicit initial-product non-goals

The initial product is not intended to become an unrestricted autonomous agent; grant agents unrestricted OS or network access; replace human approval for sensitive operations; make the 3D City authoritative for execution; require a high-end gaming GPU for core operation; depend on permanent internet access for every feature; begin as a distributed microservice estate without demonstrated need; create separate memory/permission silos for each persona; automatically change its own policies, identity or permissions; or hide failures behind attractive progress animations.

### 11.4 Product responsibility boundary

JARVIS is one coordinated personal AI operating environment. The assistant provides conversational identity; the intelligence layer reasons and plans; the operations layer performs governed work; the civilization represents operational reality; the desktop exposes control and context; and governance protects the user. These are parts of one product, but none may bypass another's responsibilities.

## 12. Related canonical documents

- `02_MASTER_ARCHITECTURE/MASTER_ARCHITECTURE_DETAILED.md`
- `04_VOICE_AND_EXPERIENCE/` (conversation, voice, visual presence and Idea Workspace)
- `03_CIVILIZATION_BLUEPRINT/CIVILIZATION_CITY_MASTER_BLUEPRINT.md`
- `10_SIMULATION_AND_EVOLUTION/CONTINUOUS_EVOLUTION_AND_AUTHORIZATION_LADDER.md`
- `08_SECURITY_AND_GOVERNANCE/`
- `14_OPERATIONS_AND_RECOVERY/RUNTIME_LIFECYCLE_AND_RECOVERY.md`
- ADR-0011, ADR-0013, ADR-0016, ADR-0017 and ADR-0018.

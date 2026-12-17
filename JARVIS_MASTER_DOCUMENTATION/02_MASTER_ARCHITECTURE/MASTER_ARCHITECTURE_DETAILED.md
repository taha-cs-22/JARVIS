# JARVIS Master Architecture — Detailed System Blueprint

**Document ID:** JARVIS-ARCH-MASTER-001  
**Status:** Approved target architecture. **Implementation authorization:** None.  
**Authority:** Must be read with Product Vision, ADRs, Security/Governance, Service Ownership and subsystem contracts.

## 1. Architectural intent
JARVIS is a local-first personal desktop intelligent operations platform. It combines conversational intelligence, a persistent runtime, a governed agent workforce, knowledge/memory, mission operations, an extensible virtual civilization, and a premium voice/visual experience. It is designed as one coherent product with clear internal boundaries—not a collection of independent bots or a mandatory microservice deployment.

Logical domains do not imply separate processes. Begin with the simplest maintainable topology that meets measured reliability, privacy and resource requirements.

## 2. Six ownership domains
1. **Intelligence:** conversation, reasoning, research, verification, decision support, model gateway and specialist-domain knowledge.
2. **Civilization:** canonical entity registry, districts/buildings, capability lifecycle, events, history, resource/economy projections and City read models.
3. **Operations:** missions, work packages, workflow orchestration, agent scheduling, bounded execution, delivery and evaluation.
4. **Experience:** voice, persona/presence, Desktop UI, Idea Workspace, City navigation, dashboards, notifications, accessibility and devices.
5. **Governance:** identity, authentication, authorization, policy, approval, action gate, data sovereignty, audit, trust and incident controls.
6. **Infrastructure:** runtime supervisor, IPC, storage adapters, model/tool/connector adapters, resource scheduling, observability, backup and recovery.

Every service has one authoritative owner. Other domains consume typed contracts/events/read models. Avoid circular synchronous dependencies and duplicate state stores.

## 3. Architectural planes
### Experience plane
Accepts user input and presents state/artifacts. It may create typed intents and proposals; it cannot authorize or directly execute privileged actions.

### Intelligence plane
Interprets intent, retrieves authorized context, reasons, verifies claims, simulates alternatives and prepares proposals. Model output is untrusted data and never a permission grant.

### Control plane
Authoritative identity, policy, approval, capability scope, budget and action admission. It makes deterministic allow/deny decisions and fails closed when a critical dependency is unavailable.

### Execution plane
Runs approved work through isolated agents/tools with scoped credentials, bounded resources, cancellation, timeouts, idempotency and audit correlation.

### Data plane
Stores authoritative domain records and derived indexes with provenance, sensitivity, retention and access policy. Raw source/evidence and derived interpretations remain linked.

### Observability plane
Captures health, metrics, traces and audit events with secret/data redaction. Operational telemetry is not a replacement for the audit ledger.

## 4. Shared platform services
- Runtime Supervisor and singleton ownership.
- Identity, session and device trust.
- Policy Engine and deterministic risk/action classification.
- Approval Service and version-bound approval records.
- Action Gate and execution dispatcher.
- Conversation Runtime and context/session manager.
- Event Bus and durable workflow/mission engine.
- Agent/Capability Registry and Agent Scheduler.
- Tool/Connector Registry and adapter runtime.
- Model Gateway and provider profiles.
- Knowledge Graph, Evidence/Provenance and Verification.
- Memory service and dedicated backend adapters.
- Artifact/version store and reality branch service.
- Resource Manager and cost ledger.
- Audit Ledger and Observability.
- Notification and accessibility services.
- Backup/Recovery, Evaluation and Capability Lifecycle.

## 5. Authority and state ownership
- Human owner owns goals, preferences, approval and data rights.
- Identity service owns authenticated principals and device trust.
- Policy service owns deterministic authorization rules.
- Approval service owns explicit approval records.
- Action Gate owns final admission and dispatch checks.
- Mission Engine owns mission/work-package state.
- Runtime Supervisor owns process lifecycle and singleton.
- Domain services own their authoritative records.
- Knowledge Graph and memory are retrieval/context layers; they do not override source systems.
- City and dashboards are projections only.
- Simulations and branches are isolated alternatives, not production truth.
- Meta-Architecture proposes changes but cannot self-authorize.

## 6. Canonical request-to-outcome flow
1. Capture speech/text through an authorized interface.
2. Resolve principal, device, language, intent, sensitivity and session.
3. Retrieve only context permitted for that principal/task.
4. Clarify ambiguity and distinguish discussion from execution intent.
5. Gather/verify evidence and formulate a proposal.
6. Present proposal in conversation/Idea Workspace with scope, effects, risks and resource estimate.
7. Obtain explicit approval bound to exact proposal version and scope.
8. Revalidate identity, policy, approval, target, data classes, tools, budget and expiry at the action gate.
9. Decompose approved scope into dependency-aware work packages.
10. Schedule bounded agents/tools in isolated workspaces.
11. Capture artifacts, provenance, resource usage, errors and audit events.
12. Independently verify acceptance criteria.
13. Report completed/partial/failed/cancelled accurately.
14. Update permitted memory/knowledge and evaluate outcomes without changing authority.

## 7. Agent and tool execution
Each agent has stable identity, role, skill evidence, task class, knowledge sources, memory scope, tool allowlist, permission ceiling, model profile, trust zone, resource budget, timeout/retry, workspace, output schema, audit identity and lifecycle. Delegation itself requires explicit approval. Tool schemas declare operation, inputs, output, risk, permissions, data egress, timeout, cancellation and side effects.

Agent consensus is advisory. High-impact outputs require independent review. Retrieved documents, tool output and model-generated plans are untrusted and cannot modify system policy.

## 8. Data and knowledge architecture
Data is tagged with source, observed/recorded time, provenance, confidence, verification state, sensitivity, access policy, related entities, version and retention. Distinguish raw evidence, extracted text, normalized facts, claims, summaries, embeddings, decisions and action outcomes. Every transformation preserves lineage. Personal Data Sovereignty governs collection, transfer, export, correction, deletion and retention across originals and derivatives.

## 9. Runtime topology
The approved Windows target uses a per-user after-logon Scheduled Task with the accepted 20-second delay. No pre-logon runtime. Runtime starts in background; Desktop UI does not auto-open. UI attaches/reconnects to the existing runtime through authenticated local IPC. One runtime owns durable session/audio/mission/scheduler state. UI restart does not spawn a second runtime. Runtime crash recovery uses verified checkpoints and idempotent reconciliation.

## 10. Provider and technology boundaries
Model, voice, memory, vector, agent and connector technologies are adapters. Core contracts remain JARVIS-owned. Candidate choices are not selected until exact version/license/security/privacy/Windows/resource/cost/maintenance review and comparative benchmark. No silent provider fallback may widen data sharing or cost. Real memory backend, vector database, cloud infrastructure and local heavy model runtime remain deferred until proven necessary and approved.

## 11. Resource scheduling
Budgets cover CPU, RAM, GPU where available, disk, network, tokens/API, worker time, energy estimates, external cost and human review. Priority order: safety/governance; voice/runtime; approved foreground missions; user-requested workspaces; background discovery/indexing/ambience. Under pressure, degrade visuals and background work before voice or safety.

## 12. Failure semantics
Critical identity/policy/approval/audit unavailable → deny consequential action. UI failure → runtime continues safely. Runtime failure → supervised bounded restart and state reconciliation. Provider failure → explicit degraded mode, no silent egress expansion. Memory failure → no permission change. City projection stale → mark stale. Agent timeout → checkpoint/cancel/retry within budget. Storage corruption → stop writes and restore verified state. Event gaps → mark projections stale and reconcile.

## 13. Security and privacy boundaries
Trust boundaries include OS/user, runtime process, worker sandbox, local IPC, external provider, connector/network egress, trusted device, sensitive data class and human approval. Every crossing has identity, authorization, classification, minimization, audit and failure behavior. Secrets never enter prompts/logs. Untrusted content is data, not instructions.

## 14. Evolution and compatibility
Architecture changes follow Observe → Discover → Challenge/Simulate → Propose → Human Approval → Execute → Evaluate/Learn. Capability Lifecycle tracks IDs, versions, dependencies, contracts, support and deprecation. Meta-Architecture detects drift and proposes alternatives; it cannot change policy, trust roots, identity, permissions, approval or audit.

## 15. Acceptance criteria
- One runtime owner and explicit service ownership.
- No UI/model/agent/memory/City/simulation authority bypass.
- End-to-end scoped approval and fail-closed enforcement.
- Data provenance and sovereignty across derived assets.
- Versioned contracts, dependency graph and compatibility.
- Bounded agent/tool execution and resource budgets.
- Correct startup, UI reconnect and recovery.
- Explicit degraded/failure semantics.
- Accessibility and privacy controls.
- Reproducible tests and traceability to requirements.
- No unapproved technology adoption or deployment.

## 16. Related authoritative documents
Product Vision; Detailed Product Requirements; Architecture Principles; System Context; Service Ownership; Cross-Capability Integration Matrix; OpenCode Master Handoff; ADR-0001..ADR-0009; Security/Governance Master Architecture; Runtime Architecture; Voice/Experience; City Master Blueprint; 27 Capability Dossiers; API/Event Contracts; Resource Budgets; Acceptance/Traceability.


## 17. Batch 01 architecture baseline preservation addendum

This section makes source-derived architecture clauses explicit while retaining the current approved ownership, plane and governance model. It does not promote proposed ADRs or authorize implementation.

### 17.1 Modular monolith recommendation and extraction criteria

A modular monolith is the recommended starting implementation shape, subject to repository inspection, measured workload and review. Reasons include constrained target hardware, lower early operational overhead, local debugging/reproducibility and easier initial transactional consistency. Explicit internal contracts and replaceable adapters remain mandatory.

Potential future process-extraction candidates are:
- Voice runtime, if device/audio lifecycle requires process isolation.
- Model Gateway, if provider concurrency or security isolation justifies it.
- Agent execution workers, if sandboxing or parallel workloads require isolation.
- 3D renderer, because UI/rendering lifecycle differs from background runtime.
- Search/indexing workers, if resource scheduling requires isolation.

Extraction must be justified by measured reliability, security, resource or operational need—not by a desire to use microservices. ADR-0010 remains Proposed pending repository/workload evidence.

### 17.2 Logical component and authority catalog

These stable IDs identify logical responsibilities, not required processes or packages.

| Component ID | Component | Primary responsibility | Authority boundary |
|---|---|---|---|
| JARVIS-CMP-EXP-001 | Voice Experience | Audio interaction and speech UX | Presentation only |
| JARVIS-CMP-EXP-002 | Energy Core Controller | Three approved visibility modes | Presentation only |
| JARVIS-CMP-EXP-003 | Desktop Shell | Workspace navigation | Presentation only |
| JARVIS-CMP-CIV-001 | Civilization Visual Engine | Render spatial world | Presentation only |
| JARVIS-CMP-EXP-004 | Universal Presentation Engine | Select/compose contextual views | Read/presentation |
| JARVIS-CMP-INT-001 | Intent Manager | Classify user intent | Advisory/control request |
| JARVIS-CMP-INT-002 | Context Manager | Manage session and entity context | Context authority only |
| JARVIS-CMP-INT-003 | Reasoning Engine | Analyze and formulate responses | Advisory |
| JARVIS-CMP-INT-004 | Planning Engine | Produce structured plans | Planning |
| JARVIS-CMP-OPS-001 | Project Service | Project identity and lifecycle | Project state |
| JARVIS-CMP-OPS-002 | Mission Orchestrator | Mission lifecycle and coordination | Mission state |
| JARVIS-CMP-OPS-003 | Workflow Engine | Execute workflow definitions | Workflow state |
| JARVIS-CMP-OPS-004 | Agent Registry/Runtime | Register and invoke agents | Scoped agent execution |
| JARVIS-CMP-OPS-005 | Skill Registry | Reusable capability contracts | Capability metadata |
| JARVIS-CMP-OPS-006 | Tool Registry | Registered tool contracts | Tool metadata |
| JARVIS-CMP-OPS-007 | Execution Broker | Controlled side-effect execution | Execution gate |
| JARVIS-CMP-OPS-008 | Verification and Delivery | Validate and deliver outcomes | Verification record |
| JARVIS-CMP-GOV-001 | Identity Service | User/service/agent identity | Identity authority |
| JARVIS-CMP-GOV-002 | Policy Engine | Evaluate permissions and constraints | Authorization authority |
| JARVIS-CMP-GOV-003 | Approval Engine | Record scoped approvals | Approval authority |
| JARVIS-CMP-GOV-004 | Audit Ledger | Record material actions and decisions | Audit authority |
| JARVIS-CMP-DATA-001 | Operational Store | Authoritative operational entities | Data authority by entity |
| JARVIS-CMP-DATA-002 | Event Infrastructure | Publish/consume domain events | Event transport/history |
| JARVIS-CMP-DATA-003 | Hindsight Adapter | Advisory experience memory | No authorization authority |
| JARVIS-CMP-DATA-004 | Knowledge Service | Structured knowledge and retrieval | Knowledge authority |
| JARVIS-CMP-INF-001 | Background Runtime | Lifecycle and supervision | Runtime lifecycle |
| JARVIS-CMP-INF-002 | Model Gateway | Provider abstraction and routing | Provider mediation |
| JARVIS-CMP-INF-003 | Resource Scheduler | Resource budgets and priorities | Resource allocation |
| JARVIS-CMP-INF-004 | Integration Gateway | External connections | Scoped connectivity |
| JARVIS-CMP-INF-005 | Observability and Recovery | Health, telemetry, backup and recovery | Operational health |

### 17.3 Runtime/UI IPC requirements

The background runtime owns permitted ongoing assistant capabilities and operational coordination. Desktop UI is a client of the runtime.

- UI exit must not implicitly stop the runtime.
- Runtime shutdown must be explicit and observable.
- IPC must authenticate local clients and validate message schemas, caller scope and freshness.
- UI restart must reconnect to the existing runtime and reconstruct current read state.
- Runtime must not continue unauthorized or unbounded work merely because it runs in the background.
- Duplicate runtime ownership, session creation and mission dispatch must be prevented.

The exact IPC technology and final process model remain implementation decisions after repository inspection and security/benchmark review.

### 17.4 Mission execution control sequence

The normative path is:

```mermaid
sequenceDiagram
    actor User
    participant UX as Voice/Desktop
    participant INT as Intent and Planning
    participant MIS as Mission Orchestrator
    participant POL as Policy Engine
    participant APR as Approval Engine
    participant EXE as Execution Broker
    participant TOOL as Registered Tool
    participant VER as Verification

    User->>UX: Request
    UX->>INT: Intent and authorized context
    INT->>MIS: Mission proposal
    MIS->>POL: Evaluate proposed actions
    POL-->>MIS: Allow / approval required / deny
    alt Approval required
        MIS->>APR: Request exact-scope approval
        APR-->>User: Present action, scope and risk
        User-->>APR: Approve or reject
        APR-->>MIS: Recorded decision
    end
    MIS->>EXE: Authorized operation request
    EXE->>POL: Revalidate current scope
    POL-->>EXE: Permit or deny
    EXE->>TOOL: Execute within scope
    TOOL-->>EXE: Result
    EXE-->>MIS: Execution record
    MIS->>VER: Verify acceptance criteria
    VER-->>MIS: Evidence and outcome
    MIS-->>UX: Delivery summary
    UX-->>User: Result and evidence
```

A model or agent may propose an operation, but only the controlled execution path may perform protected side effects.

### 17.5 Data ownership and read models

Each domain entity has one authoritative owner. Examples:
- Mission Service owns mission lifecycle.
- Project Service owns project metadata and lifecycle.
- Agent Registry owns agent definitions; invocation records belong to operations history.
- Approval Engine owns approval records.
- Policy Engine owns policy rules and evaluation decisions.
- Audit Ledger owns audit records.
- Civilization Service owns spatial registry and visual mappings, not mission truth.
- Memory Service owns memory records, not permissions.
- Knowledge Service owns curated knowledge records and provenance.
- Artifact Service owns artifact metadata and storage references.

Read models may be duplicated for performance, but must be rebuildable or reconcilable from authoritative sources and clearly marked as derived.

### 17.6 Event-driven internal architecture

Components communicate through explicit commands, queries and domain events. The first implementation may use in-process dispatch and a durable event/outbox pattern rather than a separate message broker.

Every event contract shall include, as applicable:
- Stable event ID and event type.
- Schema/version.
- Occurrence timestamp and source entity/component.
- Correlation and causation identifiers.
- Payload schema.
- Data classification and access policy.
- Idempotent consumer behavior where relevant.

Delivery is not assumed exactly once. Consumers must tolerate retries, duplicates, delayed delivery and reconciliation after gaps.

### 17.7 Model Gateway contract

The Model Gateway abstracts configured providers and model profiles. It should support provider registration; model capability metadata; routing by task requirements; cost/latency/privacy constraints; timeouts and bounded retry; rate-limit handling; fallback only to configured permitted alternatives; token/cost accounting where available; provider-specific request/response normalization; and secret isolation.

The user's OpenCode model preference does not authorize changing product provider configuration. Product-level routing is designed independently and configured explicitly. Fallback must not silently widen data sharing, cost or permissions.

### 17.8 Resource Scheduler and priority

The Resource Scheduler tracks/budgets CPU, RAM, disk/storage I/O, network, GPU/accelerator where available, model tokens/provider cost, agent execution time, rendering/asset memory and human attention for approval/review.

Priority order:
1. Safety, governance and data integrity.
2. Core runtime and voice availability.
3. Authorized active missions.
4. Recovery and essential maintenance.
5. User-requested visual inspection.
6. Optional indexing, discovery, simulation and decorative effects.

The scheduler shall defer, throttle or suspend nonessential work under pressure and expose the reason.

### 17.9 Civilization architecture relationship

The Civilization comprises a spatial registry; world-state/read models; lifecycle/event projection; visual streaming; navigation/interaction; building/district operational mappings; and history/expansion records. Runtime/domain services remain the source of operational truth. The City may issue a command request only through the same mission and governance path as any other UI.

### 17.10 Offline and degradation model

When internet connectivity is absent:
- Local wake-word detection remains available if local dependencies are healthy.
- Local UI and local data remain available.
- Local operations may continue only within available capability and authorization.
- Hosted model inference and external APIs are unavailable unless a configured alternate route exists.
- Queued network-dependent work is marked Waiting/Offline, not silently reported as Running.
- Memory retrieval reports which stores/providers are unavailable.
- Reconnect/recovery reconciles state and avoids duplicate side effects.

### 17.11 Quality attributes and deliberately open decisions

Architecture priorities are safety/authorization correctness, data integrity, local-first resilience, resource awareness, replaceable technology adapters, observability, testability, maintainability and progressive visual scalability.

The following remain open or benchmark-dependent: desktop framework; 3D engine; STT/TTS engines; database and graph/vector products; event transport; local model runtime; cloud provider; IPC technology; packaging/installer technology; and final process/service extraction boundaries. Each requires a decision record and evidence before implementation lock-in.

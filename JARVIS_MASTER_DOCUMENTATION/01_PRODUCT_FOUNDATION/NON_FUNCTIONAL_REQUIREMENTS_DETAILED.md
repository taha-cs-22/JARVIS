# Non-Functional Requirements Specification — Detailed

**Document ID:** JARVIS-DOC-REQ-002
**State:** Reconstructed and expanded from historical Batch 01 and later approved constraints.
**Purpose:** Define quality attributes, operating constraints and measurable evaluation obligations.
**Implementation authorization:** None.

## 1. Performance and responsiveness

### NFR-PERF-001 — Interactive responsiveness
Voice interaction, desktop navigation, mission inspection and common local interactions should feel responsive. Numeric latency targets shall be established through baseline measurement on named target hardware and representative workloads; no arbitrary threshold is implied.

### NFR-PERF-002 — Separate rendering and runtime budgets
The 3D renderer shall not monopolize CPU, memory, GPU or storage resources required by voice, governance, mission execution, recovery or other essential operations. Resource scheduling shall preserve priority for the operational core.

### NFR-PERF-003 — Progressive detail
The Civilization shall load detail progressively. District-level presence must not require loading every building interior, texture, model or asset. Use on-demand interiors and asset streaming.

### NFR-PERF-004 — Bounded background work
Background discovery, indexing, simulation and maintenance shall use explicit schedules, concurrency limits, cancellation and resource budgets. Background work shall yield to interactive, safety-critical and authorized operations.

## 2. Resource efficiency

### NFR-RES-001 — Target-hardware awareness
The initial design shall account for a modest Windows laptop profile comparable to Ryzen 5 PRO 3500U-class CPU, approximately 14 GB RAM, integrated AMD Vega graphics and constrained storage. Actual CPU, RAM, graphics, thermal and disk capacity must be re-measured before implementation or benchmark claims.

### NFR-RES-002 — CPU and memory budgets
Each major subsystem shall declare expected idle, typical and peak CPU/RAM use after prototype measurement. Budgets must identify hardware, workload, measurement method and uncertainty. Do not invent final budgets before profiling.

### NFR-RES-003 — Storage discipline
The system shall support configurable data/cache locations and avoid unnecessary duplication. Models, indexes, logs, temporary files, downloaded assets and visual resources shall have explicit retention, quota and cleanup policies. Cleanup must not remove user-owned or recovery evidence without authorization.

### NFR-RES-004 — Graceful visual degradation
Under resource pressure, reduce render resolution, level of detail, animation frequency, particle density and loaded region count before impairing essential runtime operations. Visual degradation shall be observable and reversible.

### NFR-RES-005 — Resource guard
A resource guard shall prevent, throttle or suspend nonessential work when configured CPU, RAM, disk or thermal limits are reached. Thresholds shall be configurable and validated against actual hardware. The guard shall expose its decision and reason.

## 3. Reliability and availability

### NFR-REL-001 — Runtime/UI independence
A UI crash or closure shall not automatically terminate healthy, permitted background runtime work. Reconnection shall not create duplicate runtime owners, sessions or mission state.

### NFR-REL-002 — Controlled startup and shutdown
Startup, shutdown, restart and upgrade behavior shall be deterministic and observable. The runtime shall follow the approved per-user after-logon background-startup direction; the UI shall not auto-open. Shutdown shall report affected work and unresolved side effects.

### NFR-REL-003 — Failure isolation
Failure of an optional model provider, external integration, visualization module or individual agent should not crash unrelated core components. Failure boundaries shall be tested and degraded capability shall be disclosed.

### NFR-REL-004 — Safe recovery
Recovery shall preserve data integrity, avoid duplicate side effects and report uncertain or unrecoverable state. Revoked credentials and expired approvals shall not be resurrected by restoration.

### NFR-REL-005 — No silent loss
Material failures, dropped events, incomplete deliveries, partial writes and partial recovery shall be visible and auditable. The system must not represent partial success as full completion.

## 4. Security

### NFR-SEC-001 — Least privilege
Every process, agent, tool, integration and user-facing capability shall operate with the minimum authority required for its declared function. Grants shall be scoped, attributable and revocable.

### NFR-SEC-002 — Deny by default
Unknown, ambiguous or unconfigured actions shall be denied or held for explicit policy resolution, not implicitly allowed. Missing policy inputs or unavailable authorization evidence shall fail closed.

### NFR-SEC-003 — Isolation
Projects, agent executions, tool invocations and external integrations shall have defined isolation boundaries appropriate to risk. Context or artifact sharing shall be explicit and access-checked.

### NFR-SEC-004 — Secret handling
Credentials shall be stored in an appropriate secret mechanism, excluded from logs and prompts, and exposed only to the component that requires them. Secret references shall be used in configuration and documentation examples.

### NFR-SEC-005 — Supply-chain awareness
Dependencies and tools shall be inventoried, versioned and reviewed according to risk. Installation or upgrade must be separately authorized and reproducible. Unreviewed dependencies shall not be silently adopted.

### NFR-SEC-006 — Audit integrity
Material security and authorization events shall be attributable and protected against casual alteration. Tamper-evidence mechanisms shall be selected according to threat model and implementation evidence. Do not claim absolute immutability without a suitable external trust anchor.

## 5. Privacy and data governance

### NFR-PRIV-001 — Data classification
Data shall be classified according to sensitivity, ownership, consent and handling requirements before transfer to external providers or integrations.

### NFR-PRIV-002 — Explicit external transfer
External model/API use shall follow configured provider policy, approved data scope and user-approved settings. The system shall disclose the relevant provider boundary and data-egress behavior.

### NFR-PRIV-003 — Local wake-word processing
Wake-word detection shall be local as an approved requirement. Audio handling beyond wake-word detection must be explicitly described by the active voice pipeline, provider configuration and retention behavior.

### NFR-PRIV-004 — Retention
Logs, audio, transcripts, artifacts, memory and caches shall have explicit retention and deletion behavior. Operational audit retention must be distinguished from user-facing memory retention and deletion.

### NFR-PRIV-005 — Access-aware retrieval
Memory and knowledge retrieval shall enforce the caller's access policy. Semantic similarity, cached results or cross-context retrieval must never bypass authorization or data boundaries.

## 6. Usability and accessibility

### NFR-UX-001 — Voice-first consistency
Voice shall remain the primary conversational interaction without making desktop operations inaccessible. Essential tasks shall retain usable non-voice alternatives.

### NFR-UX-002 — Context continuity
Workspace changes shall preserve relevant task and dialogue context without silently changing authority, scope or the user's selected view.

### NFR-UX-003 — Clear state semantics
System, mission, agent and building states shall be represented consistently using more than color alone. Provide text/shape/icon or assistive equivalents.

### NFR-UX-004 — Error clarity
Errors shall communicate what failed, what remains safe, what data or operation may be affected, and the next available action. Uncertainty and partial completion must be explicit.

### NFR-UX-005 — User control
The user shall be able to inspect active work, pause or cancel supported operations, review approvals, understand what is running and access relevant audit/evidence. Irreversible actions shall be described honestly.

## 7. Maintainability and evolvability

### NFR-MAINT-001 — Contract-first boundaries
Modules shall expose explicit interfaces and versioned data contracts. Ownership and authority boundaries shall be documented and testable.

### NFR-MAINT-002 — Replaceable technologies
Technology-specific implementations shall sit behind interfaces where practical, allowing replacement without rewriting domain logic. Replacement shall preserve data, permission and lifecycle semantics.

### NFR-MAINT-003 — Modular implementation
The initial implementation should avoid unnecessary distributed complexity. A modular monolith is a starting recommendation subject to repository, workload, reliability and benchmark review; it is not an irreversible technology selection.

### NFR-MAINT-004 — Documentation synchronization
Changes to interfaces, requirements, data models, permissions, identity or lifecycle behavior shall update affected documentation, schemas and tests. Historical source changes must retain provenance and disposition.

### NFR-MAINT-005 — Reproducibility
Build, test, migration, backup and recovery steps shall be documented sufficiently to reproduce results on supported environments. Tool versions and relevant environment assumptions shall be recorded.

## 8. Interoperability

### NFR-INT-001 — Provider abstraction
Model providers and external integrations shall be accessed through defined adapters/gateways. Domain logic shall not depend directly on one provider's proprietary behavior.

### NFR-INT-002 — Versioned schemas
Persisted data and event contracts shall be versioned with compatibility, migration and deprecation rules. Breaking changes shall be detectable and testable.

### NFR-INT-003 — Import/export
Important user-owned data and project artifacts should have documented export and backup paths in non-proprietary formats where practical. Export shall preserve provenance and relevant metadata without exposing unauthorized data.

## 9. Observability

### NFR-OBS-001 — Correlation
A user request, mission, task, agent execution, tool call, artifact and event should be traceable through correlation identifiers without exposing secrets.

### NFR-OBS-002 — Health and readiness
Each critical component shall expose health and readiness information that distinguishes healthy, degraded, unavailable and unknown states.

### NFR-OBS-003 — Resource telemetry
Resource telemetry shall be attributable to components and, where feasible, missions, agents and providers. Estimated or sampled measurements shall be labeled.

### NFR-OBS-004 — Honest dashboards
Dashboards shall distinguish live, delayed, cached, unavailable, estimated and unknown values. Decorative City activity shall not be presented as operational telemetry.

## 10. Testability

### NFR-TEST-001 — Deterministic test seams
Core logic shall be testable without live external providers wherever practical. Tests shall be reproducible and isolated from user data and production credentials.

### NFR-TEST-002 — Mock adapters
External services, models, storage and event transport shall have deterministic mock/test adapters. Mock success shall not be represented as proof of live-provider compatibility.

### NFR-TEST-003 — Failure injection
Critical workflows shall be tested for timeouts, process crashes, partial writes, network loss, duplicate events and interrupted execution. Recovery outcomes and uncertain side effects shall be asserted.

### NFR-TEST-004 — Security regression
Authorization, approval scope, isolation, secret handling and data-egress controls shall be part of regression suites. Negative tests must verify denial for missing, expired or mismatched authority.

## 11. Quantitative targets and benchmark obligations

No arbitrary numeric performance or reliability targets are declared in this baseline. The following must be established from measured prototypes and acceptance needs:

- Wake-word false-accept and false-reject rates.
- Egyptian Arabic STT accuracy and latency, including mixed technical terminology.
- TTS generation latency and perceived quality.
- Voice interruption latency.
- Common assistant response latency and contextual resolution accuracy.
- Mission orchestration overhead and verified delivery rate.
- Typical and peak RAM/CPU per subsystem.
- 3D frame time and memory by level of detail and loaded region.
- Startup, recovery and graceful-degradation behavior.
- Storage growth, retention and backup verification.
- Resource-guard response under CPU, RAM, disk and thermal pressure.

Each benchmark report shall record hardware, software version, workload, sample size, method, results, limitations, uncertainty and decision. A benchmark result is not a universal guarantee outside its measured profile.

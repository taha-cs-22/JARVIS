# ADR-0010 — Modular Monolith First

**Status:** Proposed; not accepted as an implementation lock.  
**Decision owner:** User.  
**Historical source:** JARVIS-ADR-015 (Batch 01).  
**Implementation authorization:** None.  
**Scope:** Initial process topology, module boundaries, dependency direction and extraction criteria.

## 1. Context

JARVIS is a local-first Windows desktop platform expected to operate on constrained hardware. A distributed-services-first topology would add process memory, startup time, IPC, deployment, observability and recovery overhead before those costs have been justified. Conversely, an unstructured monolith would blur domain ownership, make permissions difficult to reason about and create hidden coupling.

The product already requires a strict lifecycle separation between the background runtime and the Desktop UI. Logical domains and City buildings do not automatically imply separate operating-system processes.

## 2. Proposed decision

Start from a **modular monolith or a small number of bounded local processes**, with explicit module contracts, ownership, dependency direction and adapter boundaries. Extract a module into another process only when measured security, fault-isolation, reliability, performance, resource or independent-release requirements justify the additional operational cost.

This remains a proposal. It does not select a concrete framework, database, IPC technology, packaging system or implementation topology.

## 3. Required logical boundaries

At minimum, preserve independently testable ownership boundaries for:

- Experience and Desktop presentation.
- Conversation, session and context management.
- Identity, policy, approval and the Action Gate.
- Missions, work packages and workflow lifecycle.
- Agent scheduling and bounded execution.
- Domain services and their authoritative records.
- Knowledge, evidence, provenance and memory adapters.
- Model, tool and connector gateways.
- Runtime supervision, audit, observability and recovery.

These are logical boundaries. Several may share a process initially, provided that process sharing does not collapse ownership or authorization boundaries.

## 4. Non-negotiable topology constraints

1. **Runtime/UI separation:** the background runtime owns durable operational state; the Desktop UI attaches and reconnects without creating a second runtime authority.
2. **Single ownership:** each authoritative record and state transition has one owning service/module.
3. **Dependency direction:** domain modules depend on stable contracts, not on presentation code or one another's private storage.
4. **No authority by location:** a module, process, agent, City building or plugin gains no permission merely by being hosted inside a trusted process.
5. **Central action admission:** consequential actions pass through the same policy, approval and Action Gate checks regardless of process topology.
6. **Adapter isolation:** provider-specific SDKs and external data models remain behind replaceable adapters.
7. **No hidden synchronous cycles:** cross-domain interactions use explicit contracts/events or an orchestrated workflow; critical circular synchronous dependencies are prohibited.
8. **Resource awareness:** process count, idle memory, startup time, disk footprint and recovery complexity are measured on supported hardware.

## 5. Process extraction criteria

A module may be considered for process isolation when at least one material need is demonstrated:

- A distinct trust zone or stronger sandbox boundary is required.
- A crash must not take down the runtime or unrelated critical domains.
- Workloads need independent CPU/memory/concurrency ceilings.
- A native dependency or provider has incompatible lifecycle/resource behavior.
- Independent restart, upgrade or release is necessary.
- Measured contention or latency requires isolation.
- A security review identifies a concrete reduction in attack surface.

The proposal must quantify the benefit and account for IPC authentication, serialization, failure handling, version compatibility, packaging, monitoring, memory overhead and operator burden. “Future scalability” alone is insufficient.

## 6. Alternatives considered

- **Microservices first:** not recommended without measured need; increases operational and resource overhead.
- **One unstructured monolith:** rejected; obscures ownership, testing and authority boundaries.
- **A separate process for every logical domain/building:** deferred; logical decomposition does not justify process multiplication.
- **UI-owned backend state:** rejected; UI lifecycle must not control durable runtime state.
- **Agent-per-process by default:** deferred; agent isolation is selected by task risk and workload, not by organizational metaphor.

## 7. Lifecycle and failure behavior

Modules expose explicit startup, readiness, degraded, shutdown and recovery behavior. Process boundaries add authenticated health and command protocols, bounded queues, timeouts, cancellation, backpressure and version negotiation.

A failure in a noncritical presentation or discovery module must not disable policy enforcement, audit or the voice/runtime safety path. If identity, policy, approval or audit is unavailable, consequential actions fail closed. A failed module must not cause duplicate mission execution or blind replay of uncertain external side effects.

## 8. Migration and rollback

Any future extraction plan must include:

1. A baseline of current process topology and dependencies.
2. Before/after startup, idle and peak resource measurements.
3. State ownership and data migration plan.
4. Contract/version compatibility and dual-read/write policy, if needed.
5. Failure-injection and recovery tests.
6. Rollback to the prior topology without losing authoritative state.
7. A bounded rollout and explicit user approval for the exact scope.

## 9. Consequences

**Benefits:** lower initial operational overhead, clear domain contracts, easier local deployment and a measurable path to isolation.

**Costs:** disciplined module design is required even when modules share a process; future extraction requires stable contracts and migration work.

**Risks:** accidental shared mutable state, hidden dependency cycles and process-level privilege leakage. These are addressed through ownership rules, architecture tests and central authorization.

## 10. Acceptance criteria

- Every authoritative domain record has one declared owner.
- Runtime and Desktop UI lifecycles remain separate.
- Module dependencies are documented and critical cycles are absent.
- Provider and infrastructure choices remain behind adapters.
- Process extraction proposals include measured need, resource cost, security rationale and rollback.
- Topology never bypasses identity, approval, audit or Action Gate controls.
- No technology or topology is treated as selected until this ADR is explicitly accepted and the relevant benchmark/architecture review is approved.

## 11. Revisit conditions

Revisit after the DODAIOS/JARVIS codebase and dependency audit, target-hardware measurements, threat-model review, IPC prototype or evidence of reliability/resource isolation needs. Revisit does not itself authorize implementation.

## 12. Related documents

- `02_MASTER_ARCHITECTURE/MASTER_ARCHITECTURE_DETAILED.md`
- `02_MASTER_ARCHITECTURE/SERVICE_OWNERSHIP_AND_SYSTEM_BOUNDARIES.md`
- `14_OPERATIONS_AND_RECOVERY/RUNTIME_LIFECYCLE_AND_RECOVERY.md`
- `03_TECHNICAL_DATA_ARCHITECTURE/09_API_IPC_AND_INTEGRATION_CONTRACTS.md`
- ADR-0002, ADR-0007, ADR-0011 and ADR-0015.

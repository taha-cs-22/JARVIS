# Compute & Resource Scheduling
**Document ID:** JAR-INF-COMPUTE-004

## 1. Purpose
Specify a fair, bounded, policy-aware scheduler for CPU, RAM, GPU, storage I/O, network, model tokens, API spend, and human attention. The scheduler is a shared Civilization OS service, not an optional convenience.

## 2. Resource dimensions
Each task declares:
- CPU share and maximum parallelism;
- RAM estimate, hard limit, and memory class;
- GPU/VRAM requirement, if any;
- storage read/write budget and temporary-space estimate;
- network bandwidth and egress class;
- token/request budget and monetary ceiling;
- wall-clock deadline and maximum execution duration;
- user-attention requirement;
- priority, preemption behavior, and checkpoint support.

Estimates are advisory for admission; runtime enforcement uses observed consumption and hard limits.

## 3. Priority classes
1. **P0 Safety/control:** policy, approval, cancellation, emergency stop, audit integrity.
2. **P1 Interactive:** wake-word response, active voice turn, user-facing response.
3. **P2 Active mission:** explicitly approved work in progress.
4. **P3 Support:** indexing, evaluation, memory consolidation, renderer preparation.
5. **P4 Background discovery:** proactive suggestions and nonurgent research.
6. **P5 Opportunistic:** prefetching, optional simulation, asset downloads.

Priority never grants additional authority. P0/P1 work must still obey security and privacy policy.

## 4. Scheduler architecture
`Task Intake → Contract Validation → Policy Admission → Resource Admission → Queue → Worker Lease → Runtime Metering → Completion/Checkpoint → Accounting`

Scheduler components:
- **SCH-COMP-01 Admission Controller**
- **SCH-COMP-02 Priority Queue Manager**
- **SCH-COMP-03 Resource Meter**
- **SCH-COMP-04 Lease & Heartbeat Manager**
- **SCH-COMP-05 Preemption Coordinator**
- **SCH-COMP-06 Budget Ledger**
- **SCH-COMP-07 Fairness Controller**

All queues MUST be bounded by item count, total estimated resource demand, and maximum age. Queue overflow must reject, coalesce, expire, or pause work according to task class; silent unbounded growth is prohibited.

## 5. Normative requirements
- **SCH-REQ-001 MUST:** no task runs without a validated task contract and policy decision.
- **SCH-REQ-002 MUST:** admission checks aggregate headroom, not only per-task limits.
- **SCH-REQ-003 MUST:** every worker lease has expiry, heartbeat, and revocation.
- **SCH-REQ-004 MUST:** cancellation reaches workers and is acknowledged or escalated.
- **SCH-REQ-005 MUST:** non-checkpointable work is not reported as safely paused.
- **SCH-REQ-006 MUST:** budget overruns stop or pause work according to a declared policy.
- **SCH-REQ-007 MUST:** P3–P5 work yields to P0–P2 load.
- **SCH-REQ-008 SHOULD:** scheduling SHOULD support per-agent, per-mission, and per-provider fairness.
- **SCH-REQ-009 MAY:** cloud offload MAY be considered only after policy eligibility and cost checks.

## 6. Admission and throttling
The admission controller evaluates current usage, safety reserve, predicted peak, thermal/power state where available, disk headroom, and interactive activity. Use hysteresis to avoid rapid start/stop oscillation. When pressure rises, degrade in a fixed order:
1. reduce city renderer LOD and animation rate;
2. pause optional asset prefetch and background indexing;
3. reduce background agent concurrency;
4. pause optional simulations and nonurgent discovery;
5. reject new heavy local inference or nonessential tasks;
6. checkpoint and stop eligible lower-priority workloads.

The scheduler MUST preserve enough reserved capacity for policy, cancellation, event journaling, and active voice handling.

## 7. Agent scheduling
Agents are logical roles, not necessarily permanent processes. A mission may lease a worker for a task, reuse a compatible warm worker, or invoke a hosted model through the gateway. Agent records include identity, role, skills, allowed tools, memory scope, model profile, budget, deadline, and audit lineage. Dynamic scheduling MUST not merge permissions merely because workers share a process.

## 8. Lifecycle and failures
Task states: `Proposed → AwaitingApproval → Admitted → Queued → Leased → Running → Checkpointing → Paused/Completed/Failed/Cancelled/Expired`. A lease loss changes a running task to `WorkerLost`; recovery checks idempotency and checkpoint validity before retry.

## 9. Observability
Measure queue depth/age, admission denials, wait time, preemption count, task runtime, resource estimates versus actuals, budget burn, worker heartbeat, and fairness. Every throttle decision records reason, threshold, affected task IDs, and recovery condition.

## 10. Acceptance criteria
- **SCH-ACC-001:** bounded queues remain bounded during stress tests.
- **SCH-ACC-002:** interactive response latency remains within an agreed target under background load.
- **SCH-ACC-003:** resource pressure triggers the specified degradation order.
- **SCH-ACC-004:** worker lease expiry prevents orphan execution.
- **SCH-ACC-005:** cancellation and budget ceilings are enforceable.
- **SCH-ACC-006:** estimates and actual usage are reportable per mission and agent.

## 11. Open decisions
Scheduling library, OS-level job controls, GPU scheduling, token accounting precision, thermal signals, and cloud placement policy require prototype measurements. Exact thresholds must be tuned on the target hardware and documented per deployment profile.


## City Economy integration

City Economy and Resource Exchange defines the City-facing resource taxonomy, reservation visibility, cost semantics and transfer provenance. This scheduler remains authoritative for admission, queueing, leases, metering, preemption and hard enforcement. See ../03_CIVILIZATION_BLUEPRINT/CITY_ECONOMY_AND_RESOURCE_EXCHANGE.md. City requests must use typed scheduler contracts and pass policy admission.

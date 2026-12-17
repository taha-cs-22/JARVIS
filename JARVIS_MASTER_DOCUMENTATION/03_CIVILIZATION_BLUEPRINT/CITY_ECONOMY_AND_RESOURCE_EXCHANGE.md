# City Economy and Resource Exchange

**Status:** DESIGN CANDIDATE — no specific owner approval record is cited for this document. **Implementation authorization:** None.

**Authority:** Resource Manager, Resource Scheduler, Model Gateway, Storage/Network services and Policy/Approval Control Plane.  
**City role:** Accounting projection, capacity visibility and governed resource-request interface; never a source of capacity or spending authority.

## 1. Purpose and non-goals

The City Economy makes resource availability, consumption, allocation, constraints and trade-offs understandable across districts, missions, agents, models, storage, connectivity, human review and visual workloads. It supports transparent planning and operational awareness.

It is an accounting, reservation and scheduling model—not a fictional currency, speculative marketplace, token economy or mechanism that can authorize real purchases. A City district cannot mint capacity, create money, exceed global limits, silently move data, select an unapproved provider or commit the user to a charge.

Resource accounting does not itself authorize the workload. Mission approval, policy admission, resource admission and external-spend approval are distinct gates. The Resource Manager/Scheduler enforces limits; City renders filtered read models and submits typed requests through the normal action gate.

## 2. Resource taxonomy

### 2.1 Compute and execution
- CPU time, utilization, concurrency and worker slots.
- RAM allocation, peak working set and memory pressure.
- GPU/accelerator time and VRAM where available.
- Process capacity, worker leases, queue slots and execution duration.
- Thermal/power constraints where reliable telemetry exists.

### 2.2 Storage and data
- Persistent user data and application state.
- Project/source artifacts and generated outputs.
- Memory, knowledge graph and index storage.
- Logs, audit records, backups and recovery snapshots.
- Cache, temporary workspace and scratch storage.
- Visual assets, model weights and downloaded dependencies.
- Read/write I/O, free capacity, growth forecast and retention class.

### 2.3 Connectivity and external capacity
- Network throughput, latency and connection slots.
- API request quotas, rate limits and provider availability.
- External egress volume and destination/data-class restrictions.
- Cloud compute/storage quota only where separately approved.
- Device and local-network capacity where relevant.

### 2.4 Model and inference
- Input/output tokens and context-window capacity.
- Inference requests, queue time and latency.
- Local CPU/RAM/GPU consumption.
- Provider quota, rate limit and usage-based cost.
- Model availability, reliability and structured/tool-call capability.

### 2.5 Human attention
- Approval and review demand.
- User interruption cost and context switching.
- Manual verification and decision time.
- Pending decision queue and expected wait.
- Available review capacity, without treating the user as an unlimited resource.

### 2.6 Visual and simulation
- Render time, frame budget and GPU/CPU pressure.
- Scene memory, geometry/texture residency and streaming bandwidth.
- Active interiors, draw/instance counts and level-of-detail cost.
- Simulation steps, scenario count and checkpoint/storage overhead.

Every resource type defines a canonical unit, measurement method, scope, owner, source, confidence, freshness and whether it is enforceable or observational only. Do not add unlike units into one synthetic “resource score” unless a documented normalization model and uncertainty are supplied.

## 3. Economy entities and ownership

| Entity | Purpose | Authoritative owner |
|---|---|---|
| Resource Type | Unit, dimension and measurement semantics | Resource Catalog |
| Resource Pool | Capacity boundary for host, provider, service or workload class | Resource Manager |
| Capacity Snapshot | Time-stamped total, available and reserved capacity | Resource Monitor / Provider |
| Budget | Upper bound and policy for a defined scope | Resource Manager / Policy |
| Allocation | Approved assignment of a resource envelope | Resource Scheduler |
| Reservation | Temporary hold against available capacity | Resource Scheduler |
| Consumption Record | Measured or provider-reported usage | Metering / Provider |
| Cost Estimate | Forecast with assumptions and confidence | Cost Estimator |
| Cost Actual | Reported or reconciled charge | Billing/Provider source |
| Quota | Provider or system-defined usage ceiling | Provider / Resource Manager |
| Threshold Alert | Warning or stop condition | Resource Monitor |
| Resource Policy | Admission, fairness, priority and hard-cap rules | Policy / Resource Manager |
| Transfer Record | Auditable reallocation between pools | Resource Manager |

Every record carries owner, scope, resource type, unit, amount, timestamp, source, confidence, accounting method, currency/billing period when applicable, correlation ID and provenance. City stores references and projections, not competing authoritative ledgers.

## 4. Measurement and accounting semantics

Every quantity must be typed as one of:

- **Measured:** observed by a named meter with timestamp and unit.
- **Provider-reported:** returned by an external billing/quota source; preserve provider and reporting period.
- **Estimated:** calculated from explicit assumptions and confidence.
- **Reserved:** capacity held but not necessarily consumed.
- **Forecast:** predicted future use over a named horizon.
- **Unknown / unavailable:** no defensible value is available.

Never present an estimate or forecast as an actual balance. A reservation is not consumption; a released reservation is not a refund; a quota remaining is not necessarily a cash balance. For shared infrastructure, allocate actual usage only where measurement supports attribution; otherwise label the shared pool and disclose allocation uncertainty rather than inventing per-agent precision.

Cost values require currency, billing period, provider/model, source and whether tax/fees are included when known. If a provider does not supply enough information for a reliable monetary calculation, show usage units and mark monetary cost unavailable.

## 5. Mission and work-package budget contract

Every nontrivial mission declares or explicitly marks not applicable:
- maximum duration, deadline or mandatory review checkpoint;
- CPU/RAM/GPU expectations and hard limits where enforceable;
- model/provider profile, token/request quota and monetary ceiling;
- tool/API quota, network and egress class;
- storage, artifact and temporary-space budget;
- concurrency, worker count and retry ceiling;
- human approval/review demand;
- priority and preemption/checkpoint behavior;
- cancellation, expiry and stop conditions.

Budgets form a hierarchy: host safety reserve → runtime/service budget → mission budget → work-package budget → agent/tool sub-budget. A child scope cannot exceed its parent. Shared reservations must be accounted once and linked to all consumers without double-counting.

If estimates are weak, mark them as estimates, use conservative bounds where justified, define a review threshold and request user clarification when the uncertainty changes the decision. Do not invent precise costs or silently widen a budget to make admission succeed.

## 6. Allocation and reservation lifecycle

Requested → Estimated → Policy Checked → Resource Admitted → Reserved → Consumed → Reconciled → Released / Expired.

- **Requested:** a typed request identifies owner, mission/WP, resource type, amount, purpose and duration.
- **Estimated:** expected use, assumptions, confidence and uncertainty are recorded.
- **Policy Checked:** data, provider, approval, privacy, spending and scope constraints are evaluated.
- **Resource Admitted:** aggregate headroom, safety reserve, concurrency, queue and provider limits are checked.
- **Reserved:** capacity is held with a unique reservation ID, expiry and idempotency key.
- **Consumed:** metering records actual use independently of the estimate.
- **Reconciled:** measured/provider-reported use is compared with reservation and budget.
- **Released / Expired:** unused capacity is returned; the release reason and final accounting remain auditable.

Reservations expire or are released when work is cancelled, completed, rejected or abandoned. Retries must be idempotent. A timeout must not create duplicate reservations or duplicate charges. A reservation does not authorize external spend unless the explicit spending gate has separately approved it.

## 7. Model routing and provider constraints

Model routing may consider task type, required capability, quality, context length, latency, provider availability, privacy/data classification, user-configured provider/model preferences, tool support, language performance, reliability, quota and cost.

Routing must:
- preserve the user's selected model/provider preference unless the user authorizes a change;
- avoid silent fallback to an unapproved provider or a provider with broader data egress;
- disclose when a fallback changes quality, privacy, region, quota or cost assumptions;
- stop or ask when no eligible provider satisfies the policy and budget;
- keep local inference consumption separate from external provider charges;
- record model/provider identity and routing rationale for each relevant request.

The user's selected OpenCode model is an external development-tool preference and is outside the City Economy's authority. This specification does not change it.

## 8. Priority and scarcity policy

The City may explain priority, but the Scheduler owns enforcement. Map City-facing resource priorities to the canonical scheduler classes without creating a competing priority system:

1. Safety, authorization, identity, audit integrity and emergency stop.
2. Core runtime, wake-word/audio and active conversational responsiveness.
3. Explicitly approved foreground missions.
4. User-requested operational inspection and visual workspace.
5. Essential indexing, recovery preparation and maintenance.
6. Optional discovery, nonurgent research and background evaluation.
7. Simulation workloads and speculative experiments.
8. Decorative visuals, ambient activity and optional prefetch.

Under pressure, reduce visual detail/animation and defer decorative or opportunistic work first; pause low-priority indexing/discovery; reduce background worker concurrency; checkpoint or pause eligible long-running tasks; cap context/batch sizes; and reject or stop nonessential work at hard limits.

Never weaken authorization, audit, data integrity, security, required tests or recovery safeguards to save resources. Preserve reserved capacity for cancellation, policy, event journaling and active voice interaction. Priority never grants additional authority.

## 9. Cross-district exchange and transfer contract

Districts may request, reserve, consume or release shared capacity through Resource Scheduler APIs. A district cannot declare its own capacity, mint quota, bypass the global scheduler or transfer resources directly by editing a City building.

A transfer record includes:
- source and destination pool IDs;
- resource type, amount and canonical unit;
- requesting district/service and accountable owner;
- reason, mission/WP and correlation ID;
- policy/approval reference where required;
- reservation/transfer idempotency key;
- timestamp and source capacity snapshot;
- before/after reserved and available values;
- expiry, reconciliation state and audit reference.

A resource-pool transfer is an accounting/allocation operation; it does not imply that files, credentials, model weights or user data physically move. Any actual data movement, provider change, external egress or purchase is a separate governed action requiring its own classification, destination, consent and approval.

## 10. Cost and capacity visibility

District, mission, building and user views may show:
- total, available, reserved and measured capacity;
- estimated versus actual consumption;
- provider/model and mission attribution where supported;
- quota used/remaining and reset period where known;
- budget burn, threshold and hard-stop state;
- forecast horizon, uncertainty and confidence;
- storage growth, retention and cleanup proposals;
- unavailable or stale telemetry.

Show the measurement timestamp and source. Do not show a monetary amount without defensible provider data. Do not imply that an unspent budget is money owned by the user or that a quota is transferable cash. City visual metaphors (credits, energy, production) must remain clearly labelled as non-monetary projections unless backed by an actual accounting source.

## 11. Local storage constraints and cleanup safety

The initial target environment has constrained local storage. The system should support configurable data/cache/model/artifact locations, avoid unnecessary duplicate model/index copies, use bounded caches, estimate temporary-space needs before large operations, preserve audit/retention obligations and expose disk-pressure forecasts.

Cleanup is proposal-only by default. Every cleanup proposal identifies exact paths, file classes, age/ownership evidence, expected space recovery, dependencies, retention policy, backup status and rollback limits. Never delete user data, models, project files, logs or audit records automatically in response to low disk space. A user-approved cleanup is a separate scoped operation.

## 12. Failure, reconciliation and recovery

| Failure | Required behavior |
|---|---|
| Capacity telemetry stale/unavailable | Mark unknown/stale; do not admit work based on fabricated headroom |
| Scheduler unavailable | Reject/defer new reservations; preserve last-known view as stale |
| Duplicate reservation request | Idempotent response using request key; no double allocation |
| Provider quota exhausted | Stop/defer or request approved alternative; no silent provider switch |
| Budget threshold reached | Warn at configured threshold; enforce hard cap at boundary |
| Actual use exceeds estimate | Record variance, stop/pause according to policy and require review before further spend |
| Cost source unavailable | Show usage with cost unavailable; do not infer a charge |
| Transfer partially fails | Keep source/destination states explicit; reconcile before retry |
| Cancellation during consumption | Stop new work, collect final meter data and release unused reservation |
| Ledger mismatch | Mark under reconciliation; preserve both source records and evidence |
| Disk pressure | Throttle lower priority work and propose cleanup; no automatic deletion |
| Resource service recovery | Rebuild projections from authoritative records and verify idempotency/checkpoints |

## 13. Security and governance

All requests are authenticated and scoped to the requesting service, mission and work package. The Resource Manager validates owner, policy, data class, provider eligibility, parent budget, concurrency, expiry and approval references. City read models enforce user access and expose only minimum metadata.

No district director, agent, model, visual building, simulated economy or Meta-Architecture process may:
- approve its own budget or external spend;
- raise global or parent hard caps;
- disable accounting, audit or metering;
- transfer credentials or restricted data through a resource exchange;
- silently select a paid provider or incur a charge;
- bypass the action gate through a visual interaction.

Material reservations, consumption, releases, threshold alerts, denials, transfers and reconciliation outcomes are auditable and provenance-linked.

## 14. Observability and acceptance

Measure reservation success/expiry, admission denial reasons, queue wait, budget burn, estimate-to-actual variance, provider quota accuracy, transfer reconciliation, resource attribution confidence, hard-cap enforcement, cancellation latency, disk-pressure behavior and human review demand.

Acceptance tests must prove:
1. All resource types have canonical units, owners and measurement semantics.
2. Measured, provider-reported, estimated, reserved, forecast and unknown values remain distinct.
3. Child budgets cannot exceed parent/global ceilings.
4. Reservations expire/release and retries are idempotent.
5. Shared resources are not double-counted.
6. Provider routing respects preference, privacy, eligibility and cost approval.
7. Hard caps stop work and lower-priority work yields under pressure.
8. Safety, audit, voice and cancellation capacity remain protected.
9. Cross-district transfers have complete before/after provenance and do not imply physical data movement.
10. City dashboards match authoritative source records and show freshness/uncertainty.
11. Cost is not fabricated when provider evidence is insufficient.
12. Cleanup proposals never delete data without a separate explicit scoped approval.
13. Scheduler/ledger outage, partial transfer and recovery scenarios reconcile without duplicate allocation or charge.

This is an approved design contract only. It does not authorize implementation, spending, provider changes, cloud use, data movement or automatic cleanup.

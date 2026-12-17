# Resource Budget and Adaptive Execution — Detailed Runtime Policy

**Status:** Approved design. **Implementation authorization:** None.

## 1. Resource dimensions
Track CPU utilization/time, RAM/peak working set, GPU/VRAM where available, disk capacity/I/O, network throughput/egress, model/API requests, tokens, worker/agent time, energy estimates, external monetary cost and human attention. Label every value measured, estimated, reserved, forecast or unknown.

## 2. Budget hierarchy
Global host safety headroom → runtime service budget → mission budget → work-package budget → agent/tool sub-budget. A child cannot exceed the parent. Budgets include maximum concurrency, duration, memory, storage, network, provider quota/cost and retry count.

## 3. Priority classes
1. OS safety, identity, policy, audit, emergency stop.
2. Wake/audio, conversational responsiveness and runtime health.
3. User-approved foreground mission.
4. User-requested workspace and City view.
5. Background indexing, discovery, optimization and ambient simulation.

## 4. Adaptive actions
Under pressure, first reduce City detail, animation and background simulation; then pause low-priority indexing/discovery; reduce worker concurrency; checkpoint/pause long tasks; cap context and batch requests; and finally stop noncritical work. Never reduce security, audit, authorization or required acceptance checks to save resources.

## 5. Target hardware profile
The current desktop target is a constrained Windows laptop with integrated AMD graphics and no NVIDIA GPU. Benchmark actual CPU/RAM/disk behavior. Do not assume CUDA or high VRAM. Heavy local models, large embeddings, always-on 3D scenes and large concurrent agent teams are deferred until measured feasibility and separate approval.

## 6. Cost controls
Separate free quotas, usage-based fees, subscriptions, cloud compute/storage and indirect costs. No paid service is selected by implication. Warn before configured thresholds; stop at hard caps. Silent provider fallback may not add cost or expand data sharing.

## 7. Observability
Every job records owner, mission/package, start/end, resource reservation, actual use, retries, provider, data class, stop reason and artifact references. Dashboards distinguish actual from estimated consumption.

## 8. Acceptance
Test CPU/RAM/disk pressure, provider quota exhaustion, worker runaway, render overload, cancellation latency, priority scheduling, hard-budget enforcement and graceful degradation while voice and safety remain responsive.


## City Economy integration

The City-facing accounting, cross-district transfer and cost-visibility contract is defined in ../03_CIVILIZATION_BLUEPRINT/CITY_ECONOMY_AND_RESOURCE_EXCHANGE.md. This runtime specification remains authoritative for budget hierarchy, hard limits and adaptive execution. City projections do not allocate or authorize resources.

# Building Resource Envelope Baseline — 87 Buildings

**Status:** Proposed qualitative resource/admission profiles; not measured capacity, approved numeric budgets or runtime configuration.  
**Target constraint:** Local-first desktop on a constrained Windows laptop with integrated AMD graphics; no CUDA/NVIDIA assumption. Actual target-hardware measurements remain outstanding.

## 1. Resource profiles

| Profile | Intended use | Expected resource dimensions | Admission and degradation |
|---|---|---|---|
| **P0 — Passive projection** | Passive projection | Low steady CPU/RAM; small metadata cache; event/query traffic only; no inference or continuous simulation | Priority P3/P4 depending on view; shed refresh frequency and animation first; retain truthful stale/unknown labels |
| **P1 — Knowledge and metadata** | Knowledge and metadata | Moderate burst CPU and storage for indexing/retrieval; bounded network; no always-on model process | Background priority; batch and checkpoint indexing; pause under host pressure; reserve only measured storage |
| **P2 — Model-mediated reasoning** | Model-mediated reasoning | Inference CPU/RAM or approved provider quota/tokens; context and concurrency bounded; GPU optional, never assumed | Foreground priority only when user engaged; cap context/concurrency/cost; no silent provider fallback; defer under resource pressure |
| **P3 — Isolated simulation and engineering** | Isolated simulation and engineering | Potentially high burst CPU/RAM/disk and artifact I/O; sandbox/seed/model overhead; network denied by default | Explicit mission budget and isolation proof; hard caps, timeout, cleanup and cancellation; pause/stop before affecting voice/OS safety |
| **P4 — Protected control and resilience** | Protected control and resilience | Low-to-moderate compute with high integrity/audit/storage priority; security telemetry may require protected storage | Safety-critical priority; preserve policy, identity, audit and recovery headroom; fail closed; never shed mandatory audit/security controls |
| **P5 — Visual and interaction rendering** | Visual and interaction rendering | GPU/CPU frame budget, scene memory, asset streaming and accessibility alternatives; AMD integrated graphics must be supported | Adaptive LOD, reduced motion, lower refresh and compact/hidden modes; visual load yields before voice/runtime/safety |

## 2. Per-building profile assignment

Assignments are initial qualitative design estimates derived from each building's documented responsibility. They do not claim measured consumption. A building may use multiple profiles at runtime; the listed profile is its dominant expected envelope.

| Canonical ID | Building | Dominant profile | Resource/admission note |
|---|---|---|---|
| `JVC-00-B01` | Core Chamber | P0 — Passive projection | Read-model refresh only; cache bounded and stale state explicit |
| `JVC-00-B02` | Orchestration Plaza | P0 — Passive projection | Read-model refresh only; cache bounded and stale state explicit |
| `JVC-00-B03` | Identity Atrium | P0 — Passive projection | Read-model refresh only; cache bounded and stale state explicit |
| `JVC-00-B04` | Policy Hall | P0 — Passive projection | Read-model refresh only; cache bounded and stale state explicit |
| `JVC-00-B05` | Approval Forum | P0 — Passive projection | Read-model refresh only; cache bounded and stale state explicit |
| `JVC-00-B06` | Audit Archive | P0 — Passive projection | Read-model refresh only; cache bounded and stale state explicit |
| `JVC-00-B07` | Nexus Concourse | P5 — Visual and interaction rendering | Adaptive LOD and nonvisual alternatives; yield to voice/runtime |
| `JVC-01-B01` | Reasoning Quarter | P2 — Model-mediated reasoning | Bound context, inference concurrency, provider quota and cost |
| `JVC-01-B02` | Research Library | P1 — Knowledge and metadata | Bound indexing/retrieval, storage growth and batch concurrency |
| `JVC-01-B03` | Knowledge Graph Conservatory | P1 — Knowledge and metadata | Bound indexing/retrieval, storage growth and batch concurrency |
| `JVC-01-B04` | Model Gateway Exchange | P2 — Model-mediated reasoning | Bound context, inference concurrency, provider quota and cost |
| `JVC-01-B05` | Verification Observatory | P1 — Knowledge and metadata | Bound indexing/retrieval, storage growth and batch concurrency |
| `JVC-01-B06` | Decision Studio | P2 — Model-mediated reasoning | Bound context, inference concurrency, provider quota and cost |
| `JVC-01-B07` | Professional Domain Academy | P2 — Model-mediated reasoning | Bound context, inference concurrency, provider quota and cost |
| `JVC-02-B01` | Software Foundry | P3 — Isolated simulation and engineering | Requires explicit isolation, hard budget, timeout and cleanup |
| `JVC-02-B02` | Product Factory | P2 — Model-mediated reasoning | Bound context, inference concurrency, provider quota and cost |
| `JVC-02-B03` | Design Atelier | P5 — Visual and interaction rendering | Adaptive LOD and nonvisual alternatives; yield to voice/runtime |
| `JVC-02-B04` | Engineering Workshop | P3 — Isolated simulation and engineering | Requires explicit isolation, hard budget, timeout and cleanup |
| `JVC-02-B05` | Quality Works | P3 — Isolated simulation and engineering | Requires explicit isolation, hard budget, timeout and cleanup |
| `JVC-02-B06` | Artifact Vault | P1 — Knowledge and metadata | Bound indexing/retrieval, storage growth and batch concurrency |
| `JVC-03-B01` | Digital Twin Harbor | P3 — Isolated simulation and engineering | Requires explicit isolation, hard budget, timeout and cleanup |
| `JVC-03-B02` | What-if Laboratory | P3 — Isolated simulation and engineering | Requires explicit isolation, hard budget, timeout and cleanup |
| `JVC-03-B03` | Scenario Theater | P5 — Visual and interaction rendering | Adaptive LOD and nonvisual alternatives; yield to voice/runtime |
| `JVC-03-B04` | Experiment Range | P3 — Isolated simulation and engineering | Requires explicit isolation, hard budget, timeout and cleanup |
| `JVC-03-B05` | Reality Branch Registry | P1 — Knowledge and metadata | Bound indexing/retrieval, storage growth and batch concurrency |
| `JVC-03-B06` | Risk Observatory | P3 — Isolated simulation and engineering | Requires explicit isolation, hard budget, timeout and cleanup |
| `JVC-04-B01` | Capability Registry Hall | P1 — Knowledge and metadata | Bound indexing/retrieval, storage growth and batch concurrency |
| `JVC-04-B02` | Lifecycle Quarter | P1 — Knowledge and metadata | Bound indexing/retrieval, storage growth and batch concurrency |
| `JVC-04-B03` | Agent Society Commons | P0 — Passive projection | Read-model refresh only; cache bounded and stale state explicit |
| `JVC-04-B04` | Economy Exchange | P0 — Passive projection | Read-model refresh only; cache bounded and stale state explicit |
| `JVC-04-B05` | City History Museum | P0 — Passive projection | Read-model refresh only; cache bounded and stale state explicit |
| `JVC-04-B06` | Archive and Regeneration Complex | P1 — Knowledge and metadata | Bound indexing/retrieval, storage growth and batch concurrency |
| `JVC-05-B01` | Trust Citadel | P4 — Protected control and resilience | Protect audit/security headroom; no unsafe degradation |
| `JVC-05-B02` | Policy Court | P4 — Protected control and resilience | Protect audit/security headroom; no unsafe degradation |
| `JVC-05-B03` | Approval Chamber | P4 — Protected control and resilience | Protect audit/security headroom; no unsafe degradation |
| `JVC-05-B04` | Privacy Office | P4 — Protected control and resilience | Protect audit/security headroom; no unsafe degradation |
| `JVC-05-B05` | Compliance Observatory | P4 — Protected control and resilience | Protect audit/security headroom; no unsafe degradation |
| `JVC-05-B06` | Rights and Sovereignty Center | P4 — Protected control and resilience | Protect audit/security headroom; no unsafe degradation |
| `JVC-06-B01` | Runtime Station | P4 — Protected control and resilience | Protect audit/security headroom; no unsafe degradation |
| `JVC-06-B02` | Compute Campus | P4 — Protected control and resilience | Protect audit/security headroom; no unsafe degradation |
| `JVC-06-B03` | Storage District | P4 — Protected control and resilience | Protect audit/security headroom; no unsafe degradation |
| `JVC-06-B04` | Network Exchange | P4 — Protected control and resilience | Protect audit/security headroom; no unsafe degradation |
| `JVC-06-B05` | Device Integration Hub | P4 — Protected control and resilience | Protect audit/security headroom; no unsafe degradation |
| `JVC-06-B06` | Reliability Control | P4 — Protected control and resilience | Protect audit/security headroom; no unsafe degradation |
| `JVC-07-B01` | Discovery Frontier | P1 — Knowledge and metadata | Bound indexing/retrieval, storage growth and batch concurrency |
| `JVC-07-B02` | Opportunity Observatory | P2 — Model-mediated reasoning | Bound context, inference concurrency, provider quota and cost |
| `JVC-07-B03` | Research Expeditions | P1 — Knowledge and metadata | Bound indexing/retrieval, storage growth and batch concurrency |
| `JVC-07-B04` | External Intelligence Port | P4 — Protected control and resilience | Protect audit/security headroom; no unsafe degradation |
| `JVC-07-B05` | Unknown Vault | P1 — Knowledge and metadata | Bound indexing/retrieval, storage growth and batch concurrency |
| `JVC-07-B06` | Possibility Observatory | P2 — Model-mediated reasoning | Bound context, inference concurrency, provider quota and cost |
| `JVC-08-B01` | Threat Intelligence Bastion | P4 — Protected control and resilience | Protect audit/security headroom; no unsafe degradation |
| `JVC-08-B02` | Defensive Operations Center | P4 — Protected control and resilience | Protect audit/security headroom; no unsafe degradation |
| `JVC-08-B03` | Backup Sanctuary | P4 — Protected control and resilience | Protect audit/security headroom; no unsafe degradation |
| `JVC-08-B04` | Recovery Foundry | P4 — Protected control and resilience | Protect audit/security headroom; no unsafe degradation |
| `JVC-08-B05` | Continuity Watch | P4 — Protected control and resilience | Protect audit/security headroom; no unsafe degradation |
| `JVC-08-B06` | Regeneration Complex | P4 — Protected control and resilience | Protect audit/security headroom; no unsafe degradation |
| `JVC-09-B01` | Project Estates | P1 — Knowledge and metadata | Bound indexing/retrieval, storage growth and batch concurrency |
| `JVC-09-B02` | Artifact Gallery | P1 — Knowledge and metadata | Bound indexing/retrieval, storage growth and batch concurrency |
| `JVC-09-B03` | Capability Registry Annex | P0 — Passive projection | Read-model refresh only; cache bounded and stale state explicit |
| `JVC-09-B04` | Resource Treasury | P0 — Passive projection | Read-model refresh only; cache bounded and stale state explicit |
| `JVC-09-B05` | Digital Legacy Archive | P1 — Knowledge and metadata | Bound indexing/retrieval, storage growth and batch concurrency |
| `JVC-09-B06` | Ownership and Provenance Registry | P1 — Knowledge and metadata | Bound indexing/retrieval, storage growth and batch concurrency |
| `JVC-10-B01` | Provider Embassy | P1 — Knowledge and metadata | Bound indexing/retrieval, storage growth and batch concurrency |
| `JVC-10-B02` | Connector Port | P4 — Protected control and resilience | Protect audit/security headroom; no unsafe degradation |
| `JVC-10-B03` | Partner Exchange | P4 — Protected control and resilience | Protect audit/security headroom; no unsafe degradation |
| `JVC-10-B04` | API Customs | P4 — Protected control and resilience | Protect audit/security headroom; no unsafe degradation |
| `JVC-10-B05` | Trust Federation Gate | P4 — Protected control and resilience | Protect audit/security headroom; no unsafe degradation |
| `JVC-10-B06` | External Data Review Office | P4 — Protected control and resilience | Protect audit/security headroom; no unsafe degradation |
| `JVC-11-B01` | Personal OS Quarter | P1 — Knowledge and metadata | Bound indexing/retrieval, storage growth and batch concurrency |
| `JVC-11-B02` | Learning Academy | P1 — Knowledge and metadata | Bound indexing/retrieval, storage growth and batch concurrency |
| `JVC-11-B03` | Mastery Garden | P1 — Knowledge and metadata | Bound indexing/retrieval, storage growth and batch concurrency |
| `JVC-11-B04` | Attention Sanctuary | P0 — Passive projection | Read-model refresh only; cache bounded and stale state explicit |
| `JVC-11-B05` | Accessibility Commons | P5 — Visual and interaction rendering | Adaptive LOD and nonvisual alternatives; yield to voice/runtime |
| `JVC-11-B06` | Routine and Reflection Studio | P1 — Knowledge and metadata | Bound indexing/retrieval, storage growth and batch concurrency |
| `JVC-11-B07` | Human Control Center | P4 — Protected control and resilience | Protect audit/security headroom; no unsafe degradation |
| `JVC-12-B01` | Specialist World Gateways | P1 — Knowledge and metadata | Bound indexing/retrieval, storage growth and batch concurrency |
| `JVC-12-B02` | Domain Network | P1 — Knowledge and metadata | Bound indexing/retrieval, storage growth and batch concurrency |
| `JVC-12-B03` | Cross-World Transit | P4 — Protected control and resilience | Protect audit/security headroom; no unsafe degradation |
| `JVC-12-B04` | Shared Research Nexus | P1 — Knowledge and metadata | Bound indexing/retrieval, storage growth and batch concurrency |
| `JVC-12-B05` | Federation Trust Exchange | P4 — Protected control and resilience | Protect audit/security headroom; no unsafe degradation |
| `JVC-12-B06` | World Lifecycle Observatory | P1 — Knowledge and metadata | Bound indexing/retrieval, storage growth and batch concurrency |
| `JVC-XF-B01` | Unmapped Territories | P1 — Knowledge and metadata | Bound indexing/retrieval, storage growth and batch concurrency |
| `JVC-XF-B02` | Possibility Observatory | P2 — Model-mediated reasoning | Bound context, inference concurrency, provider quota and cost |
| `JVC-XF-B03` | New World Incubator | P3 — Isolated simulation and engineering | Requires explicit isolation, hard budget, timeout and cleanup |
| `JVC-XF-B04` | Frontier Quarantine Zone | P4 — Protected control and resilience | Protect audit/security headroom; no unsafe degradation |
| `JVC-XF-B05` | Frontier Review Council | P4 — Protected control and resilience | Protect audit/security headroom; no unsafe degradation |
| `JVC-XF-B06` | Expansion Registry | P1 — Knowledge and metadata | Bound indexing/retrieval, storage growth and batch concurrency |

## 3. Global admission and degradation order

1. Preserve OS safety, identity, policy, approval, audit and emergency-stop capacity.
2. Preserve wake/audio, conversational responsiveness and runtime health.
3. Admit only user-approved foreground missions within explicit mission and work-package budgets.
4. Reduce City visual detail, animation, active interiors and background simulation first.
5. Pause low-priority indexing, discovery and speculative analysis; reduce worker concurrency.
6. Checkpoint and pause long jobs; stop at hard caps and retain evidence.
7. Never lower security, audit, authorization or acceptance requirements to meet a resource target.

## 4. Numeric budget requirements

Every eventual numeric budget must identify: hardware profile, OS/runtime version, workload fixture, warm/cold state, concurrency, duration, measurement tool, CPU/RAM/VRAM/disk/network usage, model/provider/token usage, cost, thermal/power conditions where available, confidence and date. Separate measured, estimated, reserved, forecast and unknown values. No numeric values are inferred from this qualitative matrix.

## 5. Validation

- Building rows assigned: **87/87**.
- Profiles defined: **6**.
- Numeric budgets fabricated: **0**.
- Target-hardware benchmark results claimed: **0**.
- Runtime scheduler settings changed: **0**.
- OD-014: **OPEN** pending measured budgets, service-owner approval, data/permission/dependency/health/failure/accessibility completion and acceptance evidence.

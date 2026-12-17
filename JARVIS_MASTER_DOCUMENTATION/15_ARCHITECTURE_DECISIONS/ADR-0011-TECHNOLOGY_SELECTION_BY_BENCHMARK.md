# ADR-0011 — Technology Selection by Benchmark

**Status:** Benchmark Required; no technology selection is authorized by this ADR.  
**Decision owner:** User.  
**Historical source:** JARVIS-ADR-016 (Batch 01); reconciled with the Phase 07 repository-reuse/adoption governance and current target-machine constraints.  
**Implementation authorization:** None.  
**Scope:** Technology evaluation and selection for voice, inference, rendering, storage, messaging, IPC, orchestration, installation and other performance/security-sensitive components.

## 1. Context

JARVIS spans real-time voice, conversational intelligence, agent orchestration, memory/knowledge, local desktop runtime, 3D City rendering, device integration, security and long-running operations. A technology that performs well in a demo may be unsuitable for the actual target environment, license, privacy model, resource budget, operational maturity or integration boundaries.

The target development/initial-use machine is resource constrained (Ryzen 5 PRO 3500U, approximately 14 GB RAM, AMD Vega integrated graphics and no NVIDIA GPU; D: is preferred and C: has historically had limited free space). These details are a current evaluation baseline, not a permanent guarantee about every future device.

Free/low-cost options and local-first behavior are preferred initially. Hosted/free APIs may be evaluated where useful, but data egress, provider terms, rate limits, reliability and cost must be explicit. No paid subscription, hosted infrastructure, device purchase or external service may be silently selected.

## 2. Decision

Do not select a technology based on brand recognition, popularity, repository stars, benchmark claims from vendors or a successful demo alone. Every material selection must be supported by a reproducible comparative evaluation on representative workloads and target hardware.

A candidate remains **Proposed** until it passes the required evidence and hard gates and the user approves the exact choice for a defined scope. This ADR itself selects no STT, TTS, model provider, renderer, database, vector store, graph engine, event transport, IPC mechanism, installer or orchestration framework.

## 3. Candidate evaluation record

Each candidate evaluation must record:

1. **Identity:** product/library name, exact version, commit or release artifact, source URL, publisher and acquisition method.
2. **License and rights:** SPDX identifier or exact license text, redistribution/embedding restrictions, commercial use, model/data licenses and attribution obligations.
3. **Maintenance:** release cadence, last meaningful update, issue responsiveness, security advisories, bus factor, roadmap and end-of-life policy.
4. **Security:** dependency tree, known vulnerabilities, supply-chain provenance, signing, sandboxing, permission model, network listeners, update mechanism and threat surface.
5. **Compatibility:** OS/build, CPU architecture/instruction sets, Python/Node/native runtime versions, ABI, drivers, filesystem requirements and integration compatibility.
6. **Workload:** representative input corpus, language/accent/noise profile, model/context sizes, concurrency, cold/warm behavior, peak duration and failure injection.
7. **Quality:** task success, accuracy, intelligibility, relevance, hallucination/error rate, retrieval quality or visual correctness as applicable.
8. **Latency:** median, p95 and p99; time-to-first-output; interruption/cancellation response; startup and recovery times.
9. **Resources:** CPU, RAM, GPU/VRAM, disk footprint, I/O, network, energy and thermal behavior.
10. **Privacy/data egress:** data sent, endpoint, region, retention, training use, logging, telemetry, encryption, deletion and user consent.
11. **Cost:** subscription, usage, tokens, bandwidth, storage, maintenance labor, upgrade burden and exit/migration cost.
12. **Reliability:** crash rate, timeout rate, reconnect, backpressure, offline behavior, degradation and recovery.
13. **Developer ergonomics:** documentation, APIs, observability, testability, extension points and adapter complexity.
14. **Exit path:** export formats, data portability, replacement strategy, rollback and lock-in.

Missing data must be marked unknown; it must not be scored as zero cost or zero risk.

## 4. Benchmark protocol

A valid benchmark is repeatable and records its environment. At minimum:

- Pin the candidate version and dependencies.
- Publish the hardware/OS/runtime profile and relevant configuration.
- Use representative, versioned fixtures and a held-out evaluation set where applicable.
- Compare candidates on the same workload, resource ceilings and network conditions.
- Include cold start, warm operation, steady state, peak load and degraded/offline scenarios.
- Measure quality and latency together; a faster but materially worse result is not automatically better.
- Capture resource samples and measurement methodology.
- Repeat runs sufficiently to expose variance; report distributions, not a single best run.
- Preserve raw result summaries, scripts/configuration and provenance without exposing secrets or private user data.
- Record limitations, confounders and benchmark owner.
- Re-run after major version, model, driver, runtime or workload changes.

Benchmarks must not be represented as universal performance claims. Results apply only to the recorded hardware, versions, configuration and fixtures.

## 5. Hard gates

A candidate is blocked regardless of aggregate score if any of the following applies:

- License or redistribution rights are unknown or incompatible with the intended use.
- Undisclosed or unacceptable data transfer, retention or training use exists.
- Required permissions, privileged services, listeners or update behavior are unsafe or cannot be bounded.
- A critical security issue is unresolved without an accepted mitigation.
- It cannot run on the supported target environment or violates a hard resource ceiling.
- Reliability/recovery is below the minimum defined for its role.
- Total cost or external dependency is unbounded or requires unapproved spending.
- Required data cannot be exported or a credible exit path is absent for a critical dependency.
- The candidate requires changing locked product or governance decisions.

Hard gates are pass/fail and cannot be offset by a high weighted score.

## 6. Scoring after hard gates

Only candidates that pass all applicable hard gates may be compared using a documented weighted score. The evaluation must define weights before reviewing results, avoid double-counting correlated criteria and include sensitivity analysis where a small weight change could reverse the ranking.

Typical dimensions include quality, latency, resource fit, privacy, reliability, maintainability, integration effort, portability and cost. Weights depend on the component: voice prioritizes interaction latency and intelligibility; memory prioritizes data integrity and retrieval quality; renderer prioritizes frame stability and resource use; security components prioritize correctness and trustworthy failure behavior.

A numeric score supports judgment; it does not make the decision automatically. The final recommendation must explain trade-offs and retain the no-change option.

## 7. Architecture and adoption rules

- Integrate candidates behind stable JARVIS-owned interfaces/adapters where practical.
- Keep provider-specific SDKs and data formats out of domain logic.
- Define timeouts, cancellation, retries, circuit breakers, rate limits and offline/degraded behavior.
- Do not introduce a new database, message broker, vector engine, orchestration service or always-on external dependency without an explicit need and resource/operations review.
- Prefer a modular monolith and process-local interfaces until measured requirements justify a separate service; this does not override the modular-monolith decision's own status.
- Local-first does not mean every workload must run locally; it means data location and external processing are explicit and governed.
- Model routing must apply data classification, redaction, provider allowlists and fallback rules. A fallback provider cannot receive data that the primary provider was not authorized to receive.
- Keep secrets out of benchmark fixtures, logs and repository history.
- Preserve an uninstall/rollback and data migration plan before adoption.

## 8. Required candidate-specific evaluations

The following remain open until individual evidence records and user decisions exist:

| Area | Candidate classes to compare | Required domain-specific evidence |
|---|---|---|
| STT | Local and hosted speech recognition | Egyptian Arabic/code-switch accuracy, noise, streaming latency, offline behavior |
| TTS | Local and hosted speech synthesis | Egyptian Arabic quality, prosody, interruption, startup and resource cost |
| Voice orchestration | Audio/session frameworks or custom pipeline | Barge-in, turn-taking, reconnect, cancellation, echo/noise behavior |
| Model gateway | Free/hosted APIs and eligible local runtimes | Quality, rate limits, egress, context, tool reliability, fallback and cost |
| Memory/storage | Relational, vector, graph and file/object approaches | Integrity, retrieval, migration, backup, privacy and resource fit |
| Event transport | In-process, IPC and broker options | Ordering, durability, backpressure, reconnect and operational burden |
| Desktop IPC | Local authenticated IPC options | Identity, origin validation, replay resistance, lifecycle and permissions |
| 3D renderer | Desktop-capable rendering engines | AMD Vega performance, LOD, streaming, memory, accessibility and packaging |
| Installer/updater | Windows packaging/update options | Signing, least privilege, rollback, offline repair and clean uninstall |
| Observability | Local logs/metrics/traces approaches | Redaction, retention, storage overhead and diagnostic usefulness |

This list is an evaluation backlog, not a shortlist endorsement.

## 9. Decision output and approval

Every final recommendation must include:
- Candidate(s) and exact pinned version(s).
- Benchmark report and reproducibility instructions.
- Hard-gate results and unresolved caveats.
- Comparative score with predeclared weights.
- Security/privacy/data-flow assessment.
- Hardware/resource/cost envelope.
- Adapter/interface and dependency impact.
- Migration, rollback, export and exit plan.
- Scope of use and explicitly excluded uses.
- User decision and date.

Approval of a candidate for one bounded component does not approve its use elsewhere, a paid tier, external data sharing, production deployment or future upgrades. Version upgrades require compatibility and regression review.

## 10. Consequences

**Benefits:** evidence-led selection; reduced vendor lock-in; better hardware fit; explicit privacy/cost; reproducible decisions.

**Costs:** benchmark fixture maintenance, test automation, version pinning and evaluation time.

**Rejected alternatives:**
- Choose the most popular framework: rejected because popularity does not prove target fit.
- Trust vendor benchmarks: rejected because workloads and hardware may differ.
- Select the fastest candidate only: rejected because quality, privacy and reliability are equally material.
- Adopt a technology before its license/security review: rejected as an unacceptable supply-chain risk.

## 11. Acceptance criteria

1. No candidate is marked selected without an exact version and evidence record.
2. Benchmark environment, fixtures, configuration and measurement method are reproducible.
3. Hard gates are evaluated separately from weighted scoring.
4. Unknown privacy, license, cost or security facts remain visible and block where material.
5. Target hardware resource use is measured under representative workloads.
6. Provider/model fallbacks preserve data classification and approval boundaries.
7. Critical components have a rollback, export and replacement path.
8. User approval identifies the exact component, version, scope and external-cost/data-sharing implications.
9. Open candidates remain clearly marked Proposed or Benchmark Required.

## 12. Revisit conditions

Revisit when hardware, OS, workloads, license terms, security posture, provider terms or material versions change; when measured quality/resource targets are not met; or when new evidence changes the ranking. Revisit does not silently authorize adoption.

## 13. Related canonical documents

- `PHASE_07/12_REPOSITORY_REUSE_AND_ADOPTION_GOVERNANCE.md`
- `PHASE_07/04_TARGET_ARCHITECTURE_AND_ADAPTER_BOUNDARIES.md`
- `PHASE_07/07_VERIFICATION_AND_ACCEPTANCE_MATRIX.md`
- `05_INTELLIGENCE_AND_AGENTS/MODEL_GATEWAY_AND_INFERENCE_STRATEGY.md`
- `09_INFRASTRUCTURE_AND_RESOURCES/`
- `11_VISUAL_AND_SPATIAL_ENGINE/`
- ADR-0010 (modular-monolith-first; status remains as separately recorded), ADR-0014 and ADR-0015.

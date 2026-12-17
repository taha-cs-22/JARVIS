# Model Gateway and Inference Strategy

**Status:** APPROVED DESIGN; provider choices conditional.  
**Decision owner:** User.  
**Implementation authorization:** None.  
**Scope:** Provider abstraction, model capability profiles, routing, streaming, tool calls, privacy, cost, fallback and evaluation.

## 1. Purpose

The Model Gateway isolates JARVIS agent/domain logic from specific inference providers. It offers a consistent contract for hosted APIs, deterministic test providers and any future local inference runtime. It must preserve privacy, resource, cost and authorization boundaries while enabling model selection by task quality and measured capability.

The gateway is an integration boundary, not an autonomous authority. It cannot grant agents tools, broaden data access, approve actions or change the user's Suggest autonomy mode.

## 2. Approved strategy and current constraints

Initial strategy:
- Hosted-API-first for useful capability where quality/reliability justify it.
- Prefer free/low-cost options initially; no paid tier or subscription is silently enabled.
- Use a deterministic MockProvider for unit/integration tests and offline contract validation.
- Paid providers remain optional and require explicit configuration and cost approval.
- Local model runtimes and large model downloads are deferred until release stability, privacy needs and target-hardware feasibility are measured.
- Provider and model choices remain conditional; ADR-0011 requires exact-version evaluation and benchmark evidence.

The current target hardware baseline has approximately 14 GB RAM, Ryzen 5 PRO 3500U and AMD Vega integrated graphics without NVIDIA CUDA. This is an evaluation constraint, not a permanent assumption for all devices.

## 3. Gateway responsibilities

The gateway provides:
- Provider/model capability discovery and registry.
- Versioned model profiles and capability declarations.
- Routing based on task requirements and policy.
- Streaming and structured-output normalization.
- Tool-call schema normalization without granting tool permissions.
- Timeout, cancellation, retry and circuit-breaker behavior.
- Rate-limit and quota awareness.
- Token/request/latency/resource/cost accounting.
- Redaction and data-egress policy hooks.
- Safe error categories and provider health.
- Fallback selection within the same approved disclosure boundary.
- Evaluation telemetry with sensitive content redacted.

Agent logic consumes JARVIS-owned interfaces, not provider SDKs directly. Provider-specific features must be represented as optional capabilities with explicit compatibility behavior.

## 4. Model profile contract

A model profile records:
- Provider identity and endpoint class.
- Exact model ID/version or immutable release reference where available.
- Context/input/output limits and modalities.
- Structured-output and tool-call support/limitations.
- Streaming, cancellation and parallel-call behavior.
- Languages and domain capabilities supported by evidence.
- Data retention, training use, processing region and telemetry terms.
- Rate limits, quotas and pricing/cost model.
- Availability/reliability history.
- Security review and allowed data classes.
- Benchmark fixtures, scores and known limitations.
- Approved use cases and prohibited use cases.
- Last verification date and profile expiry/review trigger.

Provider claims are not treated as measured capability. Unknown terms or unsupported features remain unknown and block sensitive routing where material.

## 5. Routing pipeline

1. Agent submits a typed inference request with task class, required capability, output schema, deadline, budget and data classification.
2. Policy layer determines allowed data handling, provider classes and whether external processing is permitted.
3. Preprocessor minimizes and redacts payloads according to the data class.
4. Router filters providers by capability, compatibility, health, quota, latency and cost.
5. Scoring selects among eligible providers using task-specific benchmarks and user policy.
6. Gateway executes with bounded timeout, cancellation and request accounting.
7. Response is normalized and validated against the expected schema.
8. Tool calls are returned as proposals to the orchestrator; the gateway does not execute tools.
9. Output provenance records provider/model/version, request purpose, timing and policy result without logging secrets or unnecessary sensitive payloads.
10. Evaluation feedback updates reliability/quality estimates under controlled review.

If no provider satisfies policy and quality constraints, return a safe unavailable result rather than route to an unauthorized provider.

## 6. Routing dimensions

Routing may consider:
- Task class: conversation, reasoning, coding, research synthesis, extraction, classification, structured planning or multimodal work.
- Required tool-calling/JSON reliability.
- Context window and output limits.
- Arabic/Egyptian Arabic and Arabic-English code-switch quality.
- Latency and streaming needs.
- Privacy/data class and permitted region.
- Cost/quota and user budget.
- Reliability, availability and rate limits.
- Model version, benchmark quality and known failure patterns.
- Hardware/resource fit for local candidates.

A single global "best model" ranking is insufficient. A cheap model may be suitable for low-risk classification but not for complex architecture reasoning. High-risk tasks require stronger verification regardless of model confidence.

## 7. Fallback and provider isolation

Fallback is allowed only when the alternate provider is independently authorized for the same data class and purpose. Fallback must not widen:
- Data sensitivity or content disclosure.
- Geographic processing scope.
- Retention/training exposure.
- Tool permissions or action authority.
- Cost ceilings or request quotas.
- Required quality/verification level.

Retries must be bounded and idempotent where possible. Do not send the same sensitive payload to multiple providers merely to improve answer quality. A provider outage must not trigger an unapproved local model download or paid upgrade.

## 8. Tool calls and autonomy boundary

A model may propose a tool call in normalized form. The orchestrator and policy service validate tool identity, schema, permissions, user approval, data access, budget and side effects. Model output is untrusted input, not an instruction to the runtime.

Tool-call validation includes schema validation, allowlist membership, argument constraints, injection defenses, authorization, idempotency and audit correlation. A model cannot approve its own tool call, create a new permission or elevate another agent.

## 9. Privacy, credentials and logging

Before external transmission:
- Classify the request and referenced context.
- Apply purpose limitation and minimization.
- Redact secrets and sensitive fields where feasible.
- Confirm provider allowlist, region and terms.
- Obtain user consent/approval where policy requires.
- Record the data-egress decision and destination.

Credentials are stored in an approved secret store and never appear in URLs, prompts, logs, errors, screenshots or repository history. Logs should contain request IDs, provider/model version, timing, token/cost estimates, policy outcome and safe error categories; raw conversation/audio and private artifacts are not logged by default.

## 10. Cost and resource governance

Track request count, input/output tokens, estimated and actual cost where available, rate-limit consumption, latency, retries, failure rate and local CPU/RAM/GPU/disk use. Apply per-task and global ceilings. Warn before approaching a user-approved limit; stop or ask before crossing it.

Free tier availability, rate limits and terms can change. The gateway must treat quotas as dynamic provider constraints, not a permanent guarantee.

## 11. Evaluation

Evaluation includes:
- Representative task suite and held-out examples.
- Egyptian Arabic and code-switch quality for conversational tasks.
- Reasoning/coding correctness against verifiable tests.
- Structured-output validity and tool-call argument accuracy.
- Hallucination/error rate and calibration.
- Refusal/denial behavior under policy constraints.
- Streaming first-token/first-audio latency and p50/p95/p99.
- Reliability, timeout, cancellation and retry behavior.
- Token/cost/resource use and provider rate-limit behavior.
- Privacy/data-egress and retention review.
- Regression comparison across exact model versions.

Benchmarks must record prompts/fixtures and versions without exposing private user data. Model output alone cannot serve as ground truth for evaluating itself.

## 12. Failure behavior

| Failure | Required behavior |
|---|---|
| Provider timeout/outage | Bounded retry or authorized fallback; otherwise unavailable |
| Rate limit | Backoff within deadline; do not rotate through unauthorized accounts |
| Invalid structured output | Reject/repair within bounded policy; never execute invalid tool call |
| Context overflow | Summarize/minimize with provenance or ask; do not silently drop critical constraints |
| Fallback policy mismatch | Block fallback and disclose unavailability |
| Credential missing/revoked | Fail closed; never request secrets in logs |
| Cost ceiling reached | Stop further requests and ask for approval |
| Model version changed | Revalidate profile and benchmark before sensitive routing |
| Provider returns unsafe instruction | Treat as untrusted content; apply policy and output validation |

## 13. Acceptance criteria

1. Agent/domain logic is provider-agnostic through a stable gateway contract.
2. Every routed request has a policy-checked data class and purpose.
3. Fallback never widens data disclosure, permissions or cost limits.
4. Tool calls are proposals validated by the orchestrator; models cannot execute or approve them.
5. Provider/model versions and evaluation evidence are recorded.
6. Credentials and sensitive payloads are excluded from logs and repository history.
7. Cost, rate, latency and retry budgets are enforced.
8. MockProvider supports deterministic offline testing.
9. No local runtime, paid tier or provider is silently adopted.

## 14. Related canonical documents

- `15_ARCHITECTURE_DECISIONS/ADR-0011-TECHNOLOGY_SELECTION_BY_BENCHMARK.md`
- `05_INTELLIGENCE_AND_AGENTS/AGENT_WORKFORCE_AND_ORGANIZATION.md`
- `08_SECURITY_AND_GOVERNANCE/` (data classification, policy, secrets and audit)
- `09_INFRASTRUCTURE_AND_RESOURCES/` (resource and cost budgets)
- `PHASE_07/12_REPOSITORY_REUSE_AND_ADOPTION_GOVERNANCE.md`
- `17_SCHEMAS_AND_CONTRACTS/` (model/provider and tool contracts)

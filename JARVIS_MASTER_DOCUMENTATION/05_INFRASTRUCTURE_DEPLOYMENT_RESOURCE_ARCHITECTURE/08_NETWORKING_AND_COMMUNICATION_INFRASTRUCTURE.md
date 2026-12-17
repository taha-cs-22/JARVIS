# Networking & Communication Infrastructure
**Document ID:** JAR-INF-NETWORK-009

## 1. Purpose
Define secure communication between local components, hosted providers, external tools, devices, and future distributed Civilization nodes.

## 2. Communication classes
- in-process calls for tightly coupled, low-risk functions;
- authenticated local IPC for process boundaries;
- local event/command transport for asynchronous workflows;
- outbound HTTPS APIs for approved providers;
- device protocols through dedicated brokers;
- future node-to-node links through authenticated federation gateways.

No component receives general network access merely because it is an agent or plugin.

## 3. Normative requirements
- **NET-REQ-001 MUST:** all network egress MUST be policy-mediated and attributable.
- **NET-REQ-002 MUST:** local IPC MUST authenticate callers and validate message schemas.
- **NET-REQ-003 MUST:** inbound data MUST be treated as untrusted and validated.
- **NET-REQ-004 MUST:** requests MUST have deadlines, size limits, and bounded retries.
- **NET-REQ-005 MUST:** credentials MUST be scoped and rotated without logging secret values.
- **NET-REQ-006 MUST:** remote commands MUST never bypass local approval and capability checks.
- **NET-REQ-007 SHOULD:** network clients SHOULD support cancellation and idempotency keys.
- **NET-REQ-008 MAY:** future distributed nodes MAY communicate through a federation gateway after trust enrollment.

## 4. Message envelope
Common envelope: `message_id`, `message_type`, `schema_version`, `source_identity`, `destination`, `trace_id`, `created_at`, `deadline`, `data_class`, `capability_context`, `correlation_id`, `payload_hash`, `payload`. Payload schemas are versioned. Sensitive payload content is not copied into generic transport logs.

## 5. Network states
`Offline → Connecting → Connected → Degraded → Offline`. Each integration also has `Disabled`, `BlockedByPolicy`, and `Quarantined` states. The user interface must distinguish connectivity failure from policy denial and provider refusal.

## 6. Future World Gate Network
External organizations, websites, APIs, services, and future digital worlds connect through isolated World Gates. A gate has an owner, purpose, trust level, allowed protocols, data exchange contract, rate limits, audit policy, and revocation path. The city’s World Network District is a visualization/registry view, not a bypass around gateways.

## 7. Failure and security
DNS failure, TLS validation failure, expired credentials, rate limits, replay, schema mismatch, and suspicious payloads produce explicit errors. Certificate validation failures must not be bypassed. Retries use exponential backoff with jitter and are bounded by task deadline and cost budget. Inbound prompt injection or instruction-like content is treated as data, not authority.

## 8. Observability
Record destination identity, provider adapter, status code class, latency, bytes, retry count, policy decision, and error category. Avoid recording raw request/response bodies unless a narrowly authorized diagnostic mode requires it.

## 9. Acceptance criteria
- **NET-ACC-001:** every egress route is inventoried and policy-controlled.
- **NET-ACC-002:** invalid certificates and malformed messages are rejected.
- **NET-ACC-003:** network loss produces a stable offline/degraded state.
- **NET-ACC-004:** retries cannot exceed declared request/cost budgets.
- **NET-ACC-005:** remote messages cannot directly invoke privileged local operations.
- **NET-ACC-006:** World Gates can be disabled and revoked independently.

## 10. Open decisions
IPC protocol, event transport, local firewall posture, provider connection pooling, proxy support, federation protocol, and service discovery require security and performance evaluation.


## City route projection boundary

The City-facing route semantics and World Gate visualization contract are defined in ../03_CIVILIZATION_BLUEPRINT/TRANSIT_AND_NETWORK_SYSTEMS.md. This networking specification remains authoritative for actual communication, IPC authentication, egress mediation, message validation, bounded retries, cancellation, credential scope and network failure. A rendered Neural or World Gate route is not proof of successful delivery or authorization.

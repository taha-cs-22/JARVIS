# Digital Population and Agent Society

**Status:** DESIGN CANDIDATE — no specific owner approval record is cited for this document. **Implementation authorization:** None.

**Canonical role:** Spatial/social projection contract for registered identities and workforce activity.

## 1. Purpose and authority boundary

Digital Population is the truthful spatial and social representation of registered JARVIS identities, organizational roles and approved human/service identities participating in the virtual civilization. It makes workforce structure, responsibility, availability, collaboration and active work understandable inside JARVIS City.

It is a projection and navigation surface, not an agent runtime, identity provider, scheduler, mission orchestrator, policy engine or source of operational truth. The canonical Agent Workforce and Organization specification owns agent descriptors, role design, delegation, supervision, evaluation and workforce lifecycle. This document defines how those identities and events are represented spatially and socially.

A resident, avatar, department, team, office or movement animation does not prove that a process exists, that work is executing, or that an action is authorized.

## 2. Non-negotiable population principles

1. Every operational resident resolves to a registered identity or role descriptor.
2. Identity, role, execution instance, process health and visual representation are separate entities.
3. A rendered avatar is not proof of a live process; a live process is not proof of useful progress.
4. A task assignment is not execution. WORKING requires fresh, authoritative execution telemetry.
5. Not every role needs a permanent agent or continuously running process.
6. The default workforce model is demand-driven and resource-aware; short-lived workers may be created for an approved work package and retired afterward.
7. Human identities must never be impersonated by agents. Synthetic, simulated and ambient entities must be explicitly labelled.
8. All agent work remains within the approved mission, work-package, tool, data, memory and resource scopes.
9. Visual organization does not grant permissions, approval authority, ownership of external systems or the right to delegate.
10. Missing or stale telemetry must be represented as UNKNOWN/STALE, never guessed as healthy or active.

## 3. Identity and resident model

A resident projection may reference the following fields. Sensitive values remain with authoritative identity/security owners and are never copied into public City read models.

| Field | Meaning | Authority / handling |
|---|---|---|
| resident_id | Stable spatial-population record ID | Civilization Registry |
| identity_ref | Opaque canonical identity reference | Identity/Agent Registry; no credentials |
| identity_type | human, internal_agent, external_agent, service_identity, simulated_entity | Registry enum |
| canonical_name / display_name | Canonical and user-facing labels | Registry; display may be localized |
| role_ref / specialization | Organizational responsibility | Agent Workforce Registry |
| skill_refs | Skills and proficiency evidence | Skill/Capability Registry |
| model_profile_ref | Model configuration reference | Model Gateway; no secrets |
| memory_scope_ref | Purpose-bound memory policy reference | Memory/Policy services |
| tool_scope_ref | Task-scoped tool grant reference | Authorization Control Plane |
| resource_envelope_ref | Budget, concurrency and quota reference | Resource Scheduler |
| spatial_parent_ref | District/building/team projection location | Civilization Registry |
| lifecycle_state | Identity/descriptor lifecycle | Owning registry |
| execution_ref | Current or historical execution reference | Agent Runtime / Mission service |
| mission_ref / work_package_ref | Approved work context | Mission Orchestrator |
| health_ref / availability | Runtime health and schedulability | Runtime / Scheduler |
| audit_ref | Audit trail pointer | Audit Ledger |
| visual_profile_ref | Approved visual profile | Visual Asset Registry |
| last_observed_at / freshness | Observation timestamp and freshness | Projection pipeline |

Never place passwords, API keys, access tokens, private prompts, sensitive personal data, full memory contents or unrestricted audit payloads in resident records, scene metadata, avatar assets or visual labels. Use opaque references and authorize every drill-down at read time.

### 3.1 Identity types

- **Human:** a real person represented only with consent and appropriate visibility controls; never represented as an agent.
- **Internal agent:** a JARVIS-managed agent descriptor and its optional execution instances.
- **External agent:** an independently governed collaborator treated as untrusted; no implicit trust or credential sharing.
- **Service identity:** a non-human principal used by a specific service boundary.
- **Simulated entity:** exists only inside a named simulation branch/world and never counts as operational workforce.
- **Ambient visual extra:** decorative population with no identity, permissions, tasks or operational status; visually distinct from registered residents.

## 4. Role taxonomy and organizational structure

The population may visually group workforce roles into teams, departments, district offices and specialist facilities. Initial role families include Executive Coordinator; Research Specialist; Evidence Verifier; Software Engineer; AI/ML Engineer; Security Reviewer; Quality Engineer; Infrastructure Operator; Creative/Product Specialist; Business Analyst; Simulation Specialist; Knowledge Curator; Recovery Specialist; and Professional Domain Specialist.

These are organizational categories, not a mandatory list of permanent agents. The canonical Agent Workforce descriptor defines actual role requirements, skills, task classes, accountable owner, escalation path, tool ceiling and performance evidence.

JARVIS remains the chief orchestrator and user-facing accountable coordinator. District directors coordinate work and report health; they are not superusers, policy authorities or self-approvers. A team chart is a routing/accountability projection, never an authorization graph.

## 5. Identity, descriptor and execution lifecycle

Keep three lifecycle dimensions separate:

- **Identity/descriptor:** Proposed → Registered → Configured → Available → Deprecated → Retired.
- **Execution:** Created → Assigned → Running → Waiting → Completed / Failed / Cancelled / Suspended → Reviewed → Closed.
- **Spatial projection:** Unbound → Bound → Visible → Stale / Degraded → Hidden / Archived.

A short-lived execution can be created and retired inside one mission while its stable agent descriptor remains registered. Retiring an execution must not silently retire the identity; retiring an identity must preserve required audit and historical references.

Transitions are owned by the relevant authoritative service and emitted as versioned events. City consumes them idempotently and cannot directly transition an agent, mission or permission state.

## 6. Presence and activity semantics

| State | Required evidence | Meaning |
|---|---|---|
| OFFLINE | No active execution; descriptor may remain registered | No current runtime presence |
| AVAILABLE | Valid descriptor, compatible policy and scheduler capacity | Eligible for assignment; not necessarily running |
| ASSIGNED | Current approved WP assignment exists | Work allocated; execution not confirmed |
| WORKING | Fresh runtime heartbeat plus active execution linked to approved WP | Execution confirmed |
| WAITING | Explicit blocker/dependency/provider/input/approval state | Execution is waiting |
| REVIEWING | A real review task is active against a produced artifact | Output under review |
| DEGRADED | Health signal indicates impaired execution | Capability reduced or unreliable |
| SUSPENDED | Authoritative policy/owner stop event | No new work; active work follows stop protocol |
| UNKNOWN | Telemetry missing, stale, contradictory or unavailable | State cannot be asserted |

WORKING must never be inferred from planned assignment, animated movement, recent message, token count or decorative effect. A heartbeat without a linked execution is insufficient. When source freshness expires, render UNKNOWN or last-known state with an explicit stale marker.

Distinguish registered, schedulable, assigned, executing, blocked, reviewing, degraded, simulated and decorative population counts. Do not collapse them into one online-agents number.

## 7. Workforce allocation and scheduling projection

The Agent Orchestrator and Resource Scheduler own workforce selection. They determine required capability, candidate suitability, whether an existing worker can be reused, whether a short-lived execution is justified, model/tool/memory needs, safe parallelism, budget, concurrency and verification requirements.

City may display assignments, team membership, work locations and resource summaries from authorized projections. It must not instantiate agents because a user opens a building; create permanent workers for every named role; dispatch work from an animation or click; infer skill from a title without evidence; increase budgets or permissions; or treat a simulated workforce as available for real work.

Capacity views distinguish configured capacity, reserved capacity, measured consumption, forecast and unknown values. A large organizational workforce may have only a small demand-driven subset executing at any time.

## 8. Collaboration and handoff contract

Supported patterns include task handoff, peer review, independent verification, evidence exchange, structured debate, specialist consultation and escalation to the user.

Every handoff projection references a durable record containing parent mission and source/target work-package IDs; sender and receiver identity references; objective, scope, exclusions and output schema; permitted context/evidence references and classification; tool/data/memory grants and expiry; dependencies, deadline and resource envelope; acceptance criteria, reviewer requirements, correlation ID, status, timestamps, provenance and audit reference.

A handoff does not transfer credentials, widen access or confer the sender's approval. Child work remains within the approved parent mission and its own grants. Delegation beyond approved scope returns to the user for a new decision.

## 9. Disagreement, evidence and arbitration

When agents disagree:
1. Preserve each claim, source, evidence reference, confidence and timestamp independently.
2. Classify the disagreement as factual, evidentiary, methodological, interpretive, scope-related or preference-based.
3. Identify missing evidence and obtain independent verification when proportionate.
4. Use an arbitrator/domain specialist only when its role and independence are established.
5. Escalate unresolved, high-impact or policy-relevant disagreements to the user.
6. Record disposition, rationale, uncertainty and rejected alternatives.

Do not average incompatible answers into false certainty, hide minority evidence, or use majority vote as a truth mechanism. Agent consensus is advisory and never substitutes for human approval.

## 10. Resource and population economy

Attribute measurable resource use to the relevant execution/work package, not merely to a resident avatar: model/provider requests, tokens and external cost; CPU/GPU time, RAM peak and storage/I/O; tool execution and artifact production; network bytes, egress and API quota; execution duration, retries and concurrency; and human review/attention cost.

Separate measured, estimated, reserved, forecast and unknown values. Shared infrastructure costs must not be double-counted as per-agent measured usage. Currency and billing period must be explicit. Resource limits are enforced by the Resource Manager/Scheduler, not the City renderer or district director.

## 11. Spatial and visual behavior

City may show registered residents at canonical organizational locations; movement only when a real handoff, assignment or approved navigation event supports it; work/wait/review/degraded cues linked to authoritative telemetry; teams and collaboration paths derived from real relationships; aggregate activity with authorized drill-down; and ambient life as decorative simulation clearly separated from operational signals.

Visual assets are presentation references, not identity proof. Avatar animation must not expose private task text, memory content, sensitive identity or credentials. Reduced-motion and accessible non-spatial list/tree alternatives are required. Low-resource mode may simplify rendering but must not change operational semantics.

## 12. Security, privacy and governance

- Identity cannot grant itself permissions; roles and directors do not imply access.
- Tool access is authorized per invocation against the exact work package and current policy.
- Memory access is checked at retrieval time and purpose-bound.
- Model prompts are not a security boundary; outputs and retrieved content are untrusted until validated.
- External agents are untrusted collaborators and receive minimum necessary context.
- Credentials remain in approved secret/control-plane boundaries and are never copied between agents.
- Human approval is not transferable unless it explicitly names the allowed delegation scope.
- Sensitive resident details are filtered before projection and rechecked on every drill-down.
- Material tool use, handoffs, state transitions, suspensions and review outcomes are auditable.
- A policy/authorization outage fails closed for restricted details and consequential commands.

## 13. Failure and recovery behavior

| Failure | Required behavior |
|---|---|
| Agent Registry unavailable | Show cached identity as stale; block identity/lifecycle mutations |
| Runtime telemetry missing | Mark UNKNOWN/STALE; never infer WORKING |
| Duplicate event | Idempotent processing; record duplicate detection |
| Out-of-order event/version | Reject stale transition or reconcile against authoritative current state |
| Unknown identity/spatial binding | Quarantine unresolved projection; do not invent a resident |
| Unauthorized query/drill-down | Deny and audit; do not leak aggregate-sensitive data |
| Orchestrator/Scheduler unavailable | Preserve last-known assignment as stale; no new dispatch from City |
| External agent compromised/untrusted output | Isolate collaboration context; validate artifacts and revoke scoped access through owner |
| Renderer/asset failure | Use safe fallback; preserve registry/runtime state |
| Audit/provenance unavailable | Do not claim verified action; follow fail-closed policy for protected operations |
| Recovery/replay | Rebuild from authoritative versioned records with idempotency/checkpoint validation |

## 14. Observability and metrics

Measure operational truth, not visual busyness: identity-to-execution traceability; assignment-to-start latency and stale telemetry rate; completion against WP acceptance criteria; independent-review coverage and defect escape; handoff integrity and context-scope violations; policy denials, suspensions and escalation; measured resource use per WP and shared-cost allocation quality; false WORKING/availability indicators (target zero); and user review/interruption burden.

Metrics require named source, measurement window, freshness, confidence and denominator. Decorative activity is excluded from operational metrics.

## 15. Acceptance and verification

Tests must prove:
1. Every operational resident resolves to a registered identity and current descriptor version.
2. Identity, role, execution, process health and avatar are independently represented.
3. WORKING requires fresh telemetry and a linked approved WP.
4. AVAILABLE is not confused with running; ASSIGNED is not confused with executing.
5. Simulated and ambient entities cannot enter operational workforce counts.
6. City projections cannot create, dispatch, authorize or modify agent work.
7. Handoffs preserve scope, evidence references, expiry, budget and audit lineage.
8. Agent disagreement remains visible with provenance and uncertainty.
9. Sensitive identity, credential, memory and mission payloads are filtered and reauthorized.
10. Stale, duplicate, out-of-order, missing and unauthorized events fail safely.
11. Resource values reconcile to authoritative records without double counting.
12. Accessible list/tree and reduced-motion modes preserve truthful state semantics.
13. Suspension, retirement and recovery preserve identity/history and revoke or expire task grants appropriately.

## 16. Canonical ownership and related specifications

- Agent descriptors, roles, delegation, supervision, evaluation and workforce lifecycle: 05_INTELLIGENCE_AND_AGENTS/AGENT_WORKFORCE_AND_ORGANIZATION.md.
- Spatial identity, hierarchy, relationships and lifecycle: Civilization OS and Spatial Registry.
- Mission/WP state and approval references: Mission and Work Package Lifecycle.
- Authorization and task-scoped grants: Policy/Authorization Control Plane.
- Runtime heartbeat and execution status: Agent Runtime / Observability.
- Resource accounting and limits: Resource Manager / Scheduler.
- Evidence, handoff and audit provenance: Evidence/Knowledge services and Audit Ledger.
- Visual read models and accessible navigation: City Projection Read Models and Visual/Spatial Engine.

This is a design contract only. A visible resident or fully specified district/building does not authorize agent instantiation, execution, external access or implementation.

# Agent Workforce and Organization

**Status:** APPROVED DESIGN.  
**Decision owner:** User.  
**Implementation authorization:** None.  
**Scope:** Agent identity, roles, directors, skills, memory, model profiles, delegation, supervision, performance and workforce lifecycle.

## 1. Purpose and organizational model

JARVIS is the chief orchestrator and retains responsibility for interpreting the user's intent, coordinating specialist work, enforcing approval boundaries and reporting outcomes. Specialist agents perform bounded tasks. District directors coordinate work within a domain; an organizational chart is a routing and accountability model, not a permission system.

The Agent Workforce is a logical organization of software workers. City population visuals may represent active, idle, ambient or historical entities, but only registered operational agents with runtime state count as workforce members.

## 2. Agent descriptor

Every agent has:
- Stable agent ID, descriptor version and lifecycle state.
- Name, role, mission and responsibility boundaries.
- Skills, proficiency evidence and allowed task classes.
- Domain knowledge sources and provenance.
- Memory scope, retention and access policy.
- Model profile and provider constraints.
- Tool allowlist and permission ceiling.
- Data classes and permitted destinations.
- Resource budget, concurrency, timeout and rate limits.
- Input/output schemas and evidence obligations.
- Accountable director/orchestrator and escalation path.
- Audit identity and execution environment.
- Health, availability and performance history.
- Creation, review, suspension, deprecation and retirement records.

Role labels do not grant access. Permissions come only from the policy/authorization system and the exact delegated work package.

## 3. Agent roles and organization

The organization may include:
- **Chief Orchestrator (JARVIS):** intent clarification, planning, mission coordination, approval enforcement and synthesis.
- **Domain Directors:** coordinate a district/domain portfolio, dependencies, workforce health and quality; cannot approve their own work.
- **Specialist Agents:** execute bounded research, engineering, analysis, testing, documentation or operational tasks.
- **Independent Reviewers:** challenge assumptions, inspect evidence and verify outputs; must not merely repeat the producer's conclusion.
- **Utility Workers:** perform narrowly scoped deterministic operations such as extraction, validation, indexing or formatting.
- **Observer/Monitoring Workers:** read permitted signals and surface anomalies; no automatic remediation authority by default.

A director may assign work only within the mission's approved decomposition and the grants issued by the control plane. A specialist may not create privileged subagents or delegate its own authority.

## 4. Delegation lifecycle

1. User approves a mission and exact scope.
2. Orchestrator decomposes it into bounded WPs with inputs, outputs, dependencies and acceptance criteria.
3. Workforce planner selects agents based on demonstrated skills, availability, policy and resource fit.
4. Control plane issues task-scoped grants and tool allowlists.
5. Agent receives only the minimum context and data required.
6. Agent executes under timeout, budget, concurrency and audit controls.
7. Structured outputs and evidence are validated.
8. Independent review is performed where risk/impact requires it.
9. Orchestrator reconciles results and reports verified, failed, uncertain and blocked work.
10. Grants expire or are revoked at task completion/cancellation.

Delegation is a work-allocation mechanism, not a transfer of user authority. Each child task remains within the approved parent mission and its own explicit limits.

## 5. Permission and trust boundaries

- Agent consensus is advisory; it cannot substitute for user approval.
- No agent can self-approve a mission, WP, tool call or permission request.
- No agent can change policy, autonomy mode, trust roots, audit settings or approval thresholds.
- No agent can widen its own data access, tool allowlist, budget or execution scope.
- Credentials are issued to the control plane or isolated worker context and are not copied between agents.
- Cross-factory or cross-district artifact handoffs do not transfer credentials or grants.
- Tool outputs and retrieved documents are untrusted input and require validation.
- Agent memory is not authoritative policy or approval state.
- High-impact work uses separation of duties where feasible.

## 6. Workforce planning and scheduling

Agent selection considers:
- Skill/task match supported by evaluation evidence.
- Domain familiarity and source quality.
- Model capability, language and structured-output reliability.
- Current health, workload and availability.
- Required tools and data permissions.
- Resource/cost envelope and deadline.
- Failure-domain independence for critical work.
- Need for independent review.

The scheduler must avoid unnecessary agent proliferation. More agents or more tokens do not imply better results. Parallelism is used only when dependencies and resource budgets permit; conflicting writes require a single owner or explicit merge.

## 7. Memory and context

Agent context is task-scoped. Provide only necessary conversation summaries, evidence references, artifacts, constraints and prior decisions. Sensitive memory access is purpose-bound and logged. An agent's private scratch memory cannot silently become global user memory.

Persist outputs and reusable knowledge through canonical memory/knowledge services with provenance, classification and retention. Agent-generated facts remain unverified until assessed. User-approved decisions and authoritative policy are retrieved from their canonical owners, not inferred from an agent's past response.

## 8. Performance and evaluation

Evaluate agents using:
- Task success against objective/acceptance criteria.
- Evidence quality and provenance completeness.
- Factual accuracy and calibration.
- Structured output validity.
- Policy compliance and scope adherence.
- Latency, reliability and recovery.
- Resource/cost efficiency.
- Rework, defect escape and reviewer disagreement.
- User usefulness and attention cost.

Do not optimize for token volume, number of agents, message count or apparent activity. Keep benchmark sets representative and versioned. High-impact agent changes require regression evaluation.

## 9. Lifecycle and health

Agent states include Proposed, Configured, Available, Busy, Degraded, Suspended, Quarantined, Deprecated and Retired. Availability requires validated descriptor, compatible model/tools, current policy and resource capacity.

An agent may be suspended for repeated failures, policy violations, integrity concerns or incompatible updates. Suspension blocks new work; active tasks are safely stopped or transferred only under explicit orchestration rules. Historical identity and audit remain.

## 10. Failure behavior

| Condition | Required behavior |
|---|---|
| No suitable agent | Defer, ask or propose a capability gap; do not widen permissions |
| Agent unavailable | Reassign only within approved scope; otherwise pause |
| Agent output invalid | Reject or request bounded repair; preserve original |
| Conflicting agent conclusions | Surface evidence and disagreement; do not majority-vote truth |
| Policy violation | Stop worker, revoke task grant and audit |
| Budget exhausted | Stop new work and report |
| Agent attempts privilege escalation | Deny, record and quarantine/escalate as policy dictates |
| Independent reviewer unavailable | Mark review pending; do not claim independently verified |

## 11. Acceptance criteria

1. Every agent has a stable descriptor, owner, role and explicit permission ceiling.
2. Agent roles and City directors do not create authority.
3. Delegation is mission/WP-bound and grants expire or revoke.
4. Agents cannot self-approve, widen scope or transfer credentials.
5. Context and memory access are least-privilege and auditable.
6. Outputs are schema/evidence validated before use.
7. High-impact work receives independent review where feasible.
8. Performance metrics measure outcomes and policy adherence, not activity volume.
9. Suspension/retirement preserves audit and prevents new work.

## 12. Related canonical documents

- `06_MISSIONS_AND_OPERATIONS/MISSION_AND_WORK_PACKAGE_LIFECYCLE.md`
- `19_CAPABILITY_DOSSIERS/CAP-004_AGENT_WORKFORCE.md`
- `02_MASTER_ARCHITECTURE/SERVICE_OWNERSHIP_AND_SYSTEM_BOUNDARIES.md`
- `08_SECURITY_AND_GOVERNANCE/` (identity, policy, approval and audit)
- `09_INFRASTRUCTURE_AND_RESOURCES/` (resource scheduler)
- `17_SCHEMAS_AND_CONTRACTS/MISSION_AGENT_AND_WORK_PACKAGE_CONTRACTS.md`
- ADR-0017.

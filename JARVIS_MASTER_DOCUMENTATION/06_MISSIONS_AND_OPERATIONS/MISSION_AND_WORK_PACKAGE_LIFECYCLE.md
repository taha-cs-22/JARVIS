# Mission and Work Package Lifecycle

**Status:** APPROVED DESIGN.  
**Decision owner:** User.  
**Implementation authorization:** None.  
**Scope:** Goal intake, planning, approval, mission decomposition, scheduling, delegation, execution, verification, cancellation and archival.

## 1. Purpose and definitions

A **Mission** is a user-approved outcome with a defined objective, scope, constraints, owner, risk, deadline, data class, resource budget and success criteria. A Mission expresses what outcome is authorized, not an unlimited mandate to pursue adjacent goals.

A **Work Package (WP)** is a bounded, independently trackable unit of work required by a Mission. It has one accountable owner/agent, typed inputs and outputs, dependencies, permitted tools, evidence obligations, resource limits, preconditions, stop conditions and acceptance tests.

A mission may be discussed or drafted without approval. It becomes executable only after explicit user approval binds to an immutable plan version and its scope.

## 2. Mission lifecycle

Canonical lifecycle:

**Idea → Clarification → Draft Plan → User Review → Approved Mission → Decomposition → Scheduled → Running → Awaiting Input/Approval → Verification → Completed / Partial / Failed / Cancelled → Archived.**

Additional states include Blocked, Paused, Expired and NeedsReview. State transitions are explicit, auditable and guarded by preconditions. A Mission cannot skip User Review and Approved Mission for executable work.

- **Idea:** capture a desired outcome; no execution authority.
- **Clarification:** resolve objective, constraints, exclusions, risk and unknowns.
- **Draft Plan:** create candidate steps, dependencies, resource estimate and verification strategy.
- **User Review:** show the exact plan, alternatives and consequences in conversational form and, where useful, Idea Workspace.
- **Approved Mission:** record explicit approval of the exact plan version and permission ceiling.
- **Decomposition:** create bounded WPs with typed contracts.
- **Scheduled:** reserve eligible resources within the approved budget.
- **Running:** execute only authorized WPs.
- **Awaiting Input/Approval:** pause when a decision, missing input or new approval is required.
- **Verification:** evaluate actual artifacts and effects against acceptance criteria.
- **Terminal:** record Completed, Partial, Failed or Cancelled with evidence and unresolved items.
- **Archived:** preserve provenance, versions and audit history under retention policy.

A mission's scope change creates a new plan version and may require renewed approval. A previous approval is not inherited by the changed version.

## 3. Mission contract

A Mission record includes:
- Stable mission ID and version.
- User-stated objective and measurable outcome.
- Scope, exclusions and explicit non-goals.
- Requesting user/principal and accountable orchestrator.
- Constraints, deadline and priority.
- Risk classification, data classification and affected assets.
- Required capabilities, skills, tools and external dependencies.
- Resource/cost budget and maximum duration.
- Evidence baseline and assumptions.
- Success criteria and verification method.
- Approval record, approved plan hash/version and expiry.
- Dependency graph and WP registry.
- Pause/cancel behavior and recovery strategy.
- Audit correlation ID and lifecycle history.

The objective and exclusions must be expressed in terms that can be checked at verification. Ambiguous outcomes remain in Clarification.

## 4. Work Package contract

Each WP includes:
- Stable WP ID/version and parent mission ID/version.
- One accountable owner and any bounded collaborators.
- Objective, inputs, expected outputs and excluded work.
- Dependencies and preconditions.
- Agent/tool/model allowlists and permission ceiling.
- Data classes, source/destination constraints and retention.
- Resource envelope: CPU/RAM/GPU, storage, network/API, tokens, cost and time.
- Evidence requirements and provenance obligations.
- Acceptance criteria and independent verification owner where required.
- Retry, timeout, checkpoint, cancellation and compensation policy.
- Idempotency key and external operation references.
- Stop conditions and escalation route.
- Audit correlation and execution environment/version.

A WP must be small enough to inspect, authorize and verify. If a WP requires materially different permissions, data destinations or risk class, split it.

## 5. Approval semantics

Approval must identify:
- Exact mission plan version/hash.
- Authorized objective and scope.
- Permitted WPs or bounded decomposition rules.
- Agent/tool delegation scope.
- Data access and external destinations.
- Resource and cost ceiling.
- Side effects, deadline and reversibility.
- Verification and stop conditions.

Approval is explicit and attributable. Silence, conversational enthusiasm, model confidence, agent consensus, successful simulation or approval of a previous mission is not approval.

The orchestrator rechecks approval and policy at each consequential boundary. A WP cannot exceed the mission grant. A delegated agent cannot transfer credentials or widen the grant. Any scope, target, data destination, cost or permission change beyond the approval requires pause and renewed approval.

## 6. Decomposition and scheduling

Decomposition creates a directed dependency graph. Each WP has prerequisites, outputs and downstream consumers. Detect cycles, missing inputs, conflicting ownership, unbounded fan-out and critical-path risk before scheduling.

Scheduling considers:
- Dependency readiness and critical path.
- Agent capability, current load and health.
- Tool/provider availability and policy.
- Resource reservations and user budget.
- Deadlines, priority and user attention.
- Failure domains and need for independent review.

The scheduler may defer or propose re-planning when capacity is insufficient. It cannot silently purchase capacity, enable a paid provider, create credentials or exceed budgets.

## 7. Execution controls

Before a WP starts, the control plane validates mission approval, policy, actor identity, tool allowlist, data class, resource reservation, preconditions and version compatibility.

During execution:
- Record start, checkpoints, tool calls, outputs and side effects.
- Enforce deadlines, concurrency, resource ceilings and cancellation.
- Treat model/agent output as untrusted until validated.
- Validate artifact schemas and provenance.
- Keep secrets outside prompts, outputs and logs.
- Detect scope drift and stop before unauthorized work.
- Preserve correlation IDs across agents and external operations.

The mission orchestrator owns scheduling and lifecycle, not the factual domain state of every artifact or external system.

## 8. Verification and completion

Completion requires evidence against the declared criteria. Verification distinguishes:
- **Verified:** criterion passed with evidence for the stated scope.
- **Failed:** criterion evaluated and failed.
- **Skipped:** not evaluated, with reason.
- **Unverified:** evidence insufficient or evaluation unavailable.
- **Not applicable:** explicitly justified.

A mission is Completed only when all mandatory criteria pass and no unresolved critical issue remains. Partial completion must list delivered outputs, failed/skipped/unverified criteria, remaining risks and next decisions. Agent self-report alone is insufficient for high-impact work; use independent tests/review where practical.

## 9. Retry, compensation and cancellation

Retries are bounded and classified by idempotency. Read-only work may be retried under a safe policy. External side effects require idempotency keys or reconciliation before retry. If outcome is uncertain, mark NeedsReview and do not blindly replay.

Compensation is not assumed to reverse every action. The plan must identify what can be rolled back, what requires a compensating action and what is irreversible. Cancellation stops new WPs, requests cooperative cancellation, checkpoints safe work and records unresolved side effects. It does not erase audit history.

## 10. Failure behavior

| Failure | Required behavior |
|---|---|
| Missing approval | Keep mission in review/blocked; do not schedule execution |
| Plan changed after approval | Invalidate approval for changed scope and request review |
| Dependency cycle | Block scheduling and report cycle |
| Agent/tool unavailable | Reassign only within approved scope or pause for approval |
| Budget exhausted | Stop new work and request decision |
| Output schema invalid | Reject artifact and mark WP failed/needs repair |
| External result uncertain | Mark NeedsReview; reconcile before retry |
| Verification unavailable | Do not mark Completed |
| Cancellation incomplete | Record pending side effects and escalate |

## 11. Acceptance criteria

1. Executable missions require explicit version-bound approval.
2. Mission and WP scope, permissions, budgets and exclusions are inspectable.
3. Dependency graphs are validated before scheduling.
4. Delegation cannot widen permissions or transfer credentials.
5. Retries are idempotent or reconciled before replay.
6. Completion is evidence-based and distinguishes verified/unverified criteria.
7. Partial/failed/cancelled outcomes preserve artifacts and audit history.
8. Scope drift and budget exhaustion stop execution.
9. The user can pause/cancel and receive a clear outcome report.

## 12. Related canonical documents

- `05_INTELLIGENCE_AND_AGENTS/AGENT_WORKFORCE_AND_ORGANIZATION.md`
- `08_SECURITY_AND_GOVERNANCE/` (approval, policy and audit)
- `09_INFRASTRUCTURE_AND_RESOURCES/` (scheduler and budgets)
- `13_TESTING_AND_ACCEPTANCE/`
- `14_OPERATIONS_AND_RECOVERY/RUNTIME_LIFECYCLE_AND_RECOVERY.md`
- `17_SCHEMAS_AND_CONTRACTS/MISSION_AGENT_AND_WORK_PACKAGE_CONTRACTS.md`
- ADR-0013 and ADR-0017.

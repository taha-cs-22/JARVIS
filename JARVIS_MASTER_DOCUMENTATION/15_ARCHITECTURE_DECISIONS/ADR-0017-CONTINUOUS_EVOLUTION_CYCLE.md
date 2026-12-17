# ADR-0017 — Continuous Evolution Cycle

**Status:** Accepted design principle.  
**Decision owner:** User.  
**Historical source:** JARVIS-ADR-013 (Batch 01); reconciled with the approved Suggest autonomy mode and Continuous Evolution & Authorization Ladder.  
**Implementation authorization:** None.  
**Scope:** Continuous observation, opportunity discovery, challenge/simulation, proposals, approval, bounded execution, evaluation and learning.

## 1. Context

JARVIS is intended to improve continuously rather than wait for explicit commands for every discovery. It should observe permitted information and outcomes, identify gaps and opportunities, challenge assumptions, simulate alternatives and present useful improvements. This creates value only if evolution remains evidence-based, controllable and subordinate to the user's authority.

The key risk is conflating the ability to discover or recommend a change with permission to make that change. Another risk is allowing agent consensus, prior approvals, simulations, memory or unattended operation to expand authority over time.

## 2. Decision

Adopt the continuous evolution loop:

**Observe permitted information/outcomes → Discover gaps/opportunities → Challenge assumptions → Simulate alternatives → Propose evidence-backed improvements → Human Approval → Build/Operate within approved scope → Evaluate/Learn.**

Default autonomy remains **Suggest**. JARVIS may perform bounded research, analysis, comparison, simulation and proposal preparation within granted access. Consequential execution, delegation that causes external side effects, implementation, policy changes and permission changes require explicit user approval.

The loop is continuous in discovery and evaluation, not in self-authorized execution.

## 3. Operating stages and contracts

### 3.1 Observe

Observe only sources and events permitted by the current data-access policy and user settings. Every observation has a source, purpose, time, collection method, classification, retention rule and access basis. Background observation must be visible/configurable and bounded by frequency, compute and attention budgets.

Observation does not imply permission to collect adjacent data, bypass application controls, inspect private content or expand retention.

### 3.2 Discover

Discovery may identify:
- Repeated friction or manual work.
- Missing capabilities, weak integrations or knowledge gaps.
- Reliability, security, privacy or resource risks.
- Learning opportunities and skill gaps.
- Product, business or engineering opportunities.
- Contradictions, stale assumptions and upcoming commitments.

A discovery is an unverified lead until assessed. JARVIS must avoid presenting correlation as causation or inferred user preference as a confirmed requirement.

### 3.3 Challenge

Challenge the proposal against counter-evidence, alternatives, constraints, failure cases, threat models, maintenance burden, opportunity cost and the no-change option. At least one independent review path should be used for high-impact proposals where feasible; agreement between agents is advisory evidence, never authorization.

### 3.4 Simulate

Simulation operates on an identified snapshot/branch with declared assumptions, inputs, model version, uncertainty and scope. Results must be labelled hypothetical and cannot mutate live state. A successful simulation does not constitute approval, proof of production safety or permission to execute.

### 3.5 Propose

A proposal must include:
- Unique proposal ID and version.
- Problem/opportunity statement and user-relevant outcome.
- Evidence references, provenance, freshness and confidence.
- Assumptions, unknowns and counter-evidence.
- Alternatives, including no change.
- Expected benefit and measurable success criteria.
- Risks, blast radius and systemic/cascade analysis.
- Required capabilities, agents, tools, data and external access.
- Resource/cost budget and duration.
- Dependencies, rollback/compensation and recovery plan.
- Exact requested approvals and explicit exclusions.
- Expiry/revalidation condition for stale proposals.

Proposals must be prioritized by value, urgency, risk and user attention—not by an agent's desire to execute.

### 3.6 Human approval

Approval must be explicit, attributable and bound to a specific immutable proposal version and scope. It must state the target, permitted actions, data access, agent/tool delegation, resource ceiling, external side effects, duration and rollback boundary.

Approval is invalid if the proposal materially changes after review. A changed scope requires a new proposal/version and renewed approval. Silence, wake-word detection, ordinary conversation, a positive reaction to an idea, agent consensus, a previous approval or a simulation result are not approval.

### 3.7 Build/operate

Execution is limited to the approved work package and policy. The orchestrator must enforce least privilege, scoped credentials, tool allowlists, budgets, deadlines, concurrency limits, cancellation and audit. A delegated agent cannot delegate beyond its grant or pass credentials/permissions to another agent.

Unexpected side effects, changed assumptions, scope drift, budget exhaustion, security signals or loss of required evidence cause pause/stop and escalation.

### 3.8 Evaluate/learn

Compare actual outcomes with the proposal's baseline and success criteria. Record failures, incidents, costs, user feedback, unintended consequences and confidence changes. Learning may update factual knowledge, estimates, recommendations and non-authoritative preferences according to retention rules. It may not silently modify policy, permissions, autonomy mode, identity, trust roots or approval requirements.

## 4. Authorization ladder

The continuous loop must respect the canonical L1–L5 authorization ladder defined in the governance/authorization specification. The operational interpretation is:

- Lower levels support observation, research, analysis and proposal preparation within permitted access.
- Higher levels cover bounded preparation and execution only when a user has explicitly approved the corresponding scope.
- Actions with external, destructive, financial, security, identity, permission or irreversible impact require the strongest applicable approval and confirmation.
- A task's risk, not the agent's confidence, determines the required approval.
- No level may be promoted by elapsed time, agent consensus, successful tests or repeated past approvals.

If the exact ladder mapping is not available to a component, it must fail closed and request clarification rather than infer a higher grant.

## 5. Governance invariants

1. **Human authority:** the user remains the final authority for consequential scope and policy.
2. **No self-modifying authority:** JARVIS cannot grant itself broader permissions, change approval thresholds or alter its autonomy mode.
3. **No hidden scope expansion:** every execution is traceable to a proposal and approval.
4. **No inherited approval:** approval of one task, artifact or version does not authorize adjacent tasks.
5. **No agent sovereignty:** agents, directors, factories and simulations cannot approve their own actions.
6. **Separation of duties:** proposal author, reviewer, approver and executor should be separated for high-impact work where feasible.
7. **Least privilege:** access is task-bound, time-bound and revocable.
8. **Auditability:** decisions, approvals, policy evaluations, tool invocations and outcomes are recorded.
9. **Reversibility preference:** prefer reversible and staged actions; explicitly identify irreversible operations.
10. **User attention protection:** background discovery is rate-limited and summarized without creating alert fatigue.

## 6. Continuous operation controls

The loop has independent controls for observation, discovery, simulation, notifications and execution. The user may pause or disable any of them. A global pause must stop new work packages and safely suspend cancellable work; it must not corrupt durable state or prevent emergency shutdown.

Each cycle has maximum runtime, concurrency, resource, network/API, storage and attention budgets. The scheduler prioritizes core voice/runtime reliability over speculative discovery. Quiet hours and notification preferences govern delivery, not authority.

## 7. Data and memory boundaries

Evidence is stored with provenance, timestamp, confidence, verification state, classification and retention. Personal memory is governed by data sovereignty and user controls. A discovery may reference sensitive data only if its access basis allows it; proposal summaries must minimize unnecessary personal details.

The system must distinguish:
- Observed fact.
- Derived inference.
- Agent hypothesis.
- Simulation output.
- User-stated preference/decision.
- Approved requirement.
- Execution result.

Conflicts and temporal changes remain visible; old facts are not silently rewritten as current.

## 8. Failure and stop conditions

Stop or pause the affected work when:
- Required approval is absent, expired, ambiguous or does not match the current proposal version.
- A policy evaluation denies the action.
- Data access is missing or its basis is uncertain.
- A tool/agent exceeds scope or attempts unauthorized delegation.
- Resource, cost, duration or external-call limits are reached.
- Evidence is materially stale or contradictory.
- A security incident, integrity failure or unexpected side effect occurs.
- Rollback cannot be safely performed within the approved plan.

The system must preserve the audit trail and report what completed, what did not, what remains uncertain and what decision is required. It must not silently retry a consequential action.

## 9. Consequences

**Benefits:** proactive improvement without uncontrolled autonomy; traceable evidence-to-outcome chain; safer delegation; measurable learning.

**Costs:** proposal lifecycle, policy evaluation, audit storage, simulation/versioning, review overhead and attention management.

**Rejected alternatives:**
- Fully autonomous self-improvement: rejected because it allows authority and scope to drift.
- User-command-only operation: rejected because it prevents the approved continuous discovery loop.
- Agent majority vote as approval: rejected because consensus is not user authorization.
- Simulation-as-permission: rejected because modeled outcomes cannot authorize real-world action.

## 10. Acceptance criteria

1. Every proposal has evidence, uncertainty, alternatives, risk, cost, dependencies and a no-change option.
2. Approval binds to an exact proposal version and scope.
3. Material scope changes invalidate prior approval.
4. Agents cannot self-approve, expand grants or delegate inherited credentials.
5. Simulations are isolated and labelled hypothetical.
6. All consequential actions have policy decisions and audit records.
7. User pause/disable controls work without corrupting durable state.
8. Evaluation compares outcomes with declared criteria and records uncertainty.
9. Learning cannot change permissions, policy, identity or autonomy mode.
10. Missing/ambiguous approval fails closed.

## 11. Revisit conditions

Revisit only through an explicit user decision or material evidence that the current loop cannot meet its safety, usefulness or resource goals. Any proposed change to autonomy or approval semantics requires a separate decision and must not be smuggled into a capability implementation.

## 12. Related canonical documents

- `01_PRODUCT_FOUNDATION/PRODUCT_VISION_AND_NON_NEGOTIABLES.md`
- `08_SECURITY_AND_GOVERNANCE/` (authorization, policy, approval and audit)
- `10_SIMULATION_AND_EVOLUTION/CONTINUOUS_EVOLUTION_AND_AUTHORIZATION_LADDER.md`
- `10_SIMULATION_AND_EVOLUTION/REALITY_VERSIONING_AND_SYSTEMIC_RISK.md`
- `19_CAPABILITY_DOSSIERS/CAP-027_JARVIS_META_ARCHITECTURE.md`
- `19_CAPABILITY_DOSSIERS/CAP-019_EVIDENCE_AND_TRUTH_PROVENANCE.md`

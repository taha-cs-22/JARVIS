# Reality Versioning and Systemic Risk

**Status:** APPROVED DESIGN.  
**Decision owner:** User.  
**Implementation authorization:** None.  
**Scope:** Branches of plans/configurations/world states, scenario comparison, controlled promotion, dependency-risk analysis and cascade modeling.

## 1. Purpose

JARVIS must support safe exploration of alternatives without confusing a proposed or simulated state with the live operational system. Reality Versioning allows the user and JARVIS to fork plans, designs, configurations, City layouts and digital-twin assumptions, compare alternatives, and promote a selected branch only through explicit approval.

Systemic Risk Analysis examines how failures and changes propagate across connected agents, services, devices, data, infrastructure, providers, missions and external dependencies. It provides decision support; it does not execute mitigations.

## 2. Reality and branch types

A branch is a named, versioned context derived from a known parent snapshot. Supported conceptual types include:
- **Live operational baseline:** authoritative current state read from owning services.
- **Planning branch:** proposed design, workflow, schedule or architecture.
- **Simulation branch:** hypothetical state with explicit model and assumptions.
- **Historical branch:** immutable reconstruction of a past state and evidence known at that time.
- **Experiment branch:** isolated test configuration/data with declared boundaries.
- **Release candidate branch:** verified proposed configuration/artifact awaiting release approval.

A branch must never be labelled live merely because it is the latest branch or because a simulation completed successfully.

## 3. Branch metadata and identity

Every branch records:
- Stable branch ID, name and type.
- Parent branch/snapshot ID and parent version.
- Creator/owner and creation time.
- Purpose, scope and affected entities.
- Baseline snapshot identity and capture time.
- Changed assumptions, parameters and artifacts.
- Evidence references, source freshness and confidence.
- Model/tool/runtime versions used for simulation.
- Data classification and access boundary.
- Approval state, approver reference and approved scope where applicable.
- Resource budget, execution environment and expiry.
- Merge/promotion status, conflict set and rollback reference.

Branches are immutable snapshots plus explicit change sets; edits create a new branch version. The system must retain lineage so a result can be reproduced or challenged.

## 4. Fork, compare, merge and promote

### 4.1 Fork

Fork from a named, versioned baseline. Declare included entities, excluded data, assumptions, model versions and whether any real external system is read. A fork is isolated by default and cannot write to the live system.

### 4.2 Compare

Comparison includes semantic differences, not only text/file diffs:
- Changed entities, fields, relationships and assumptions.
- Added/removed dependencies and permission requirements.
- Resource/cost and performance estimates.
- Evidence added, removed or expired.
- Risks, failure modes and blast radius.
- User-visible and operational impact.
- Compatibility and migration implications.

Every comparison identifies which facts are measured, inferred, simulated or unknown.

### 4.3 Merge

Merge is a reviewed operation. Detect conflicts in overlapping fields, incompatible assumptions, concurrent edits, changed source versions, permissions, dependencies and resource budgets. Never use blind last-write-wins for policy, approval, identity, user intent or authoritative operational state.

Resolve conflicts explicitly, preserve the source branches and produce a merge record with chosen changes and rejected alternatives.

### 4.4 Promote

Promotion from planning/simulation to a live project, configuration or release requires:
- Verified baseline and compatible target version.
- Evidence and impact review.
- Risk/cascade assessment.
- Migration, rollback and recovery plan.
- Exact scope, resource budget and permissions.
- Explicit user approval for the promotion and any consequential execution.
- Post-promotion verification against the declared acceptance criteria.

Promotion does not imply deployment unless deployment is separately within the explicit approval scope.

## 5. Simulation contract

Every simulation records model identity/version, input snapshot, parameters, assumptions, random seed where applicable, time horizon, constraints, scenario boundary, resource use, outputs and limitations. Results must state uncertainty and sensitivity to assumptions.

Simulations run in isolated contexts and cannot mutate live state. If a simulation requires real external calls or access to sensitive data, those actions require their own policy and approval checks. A scenario result is not evidence that the live system will behave identically.

## 6. System dependency and risk graph

Risk analysis builds a typed dependency view across:
- Runtime processes and services.
- Agents, directors, tools and delegated work.
- Data stores, knowledge indexes and backups.
- Devices, operating systems and local IPC.
- Model providers, APIs, connectors and external services.
- Missions, work packages, artifacts and release pipelines.
- Identity, policy, approval, trust roots and recovery paths.

Relationships must distinguish hard dependency, optional dependency, data flow, trust boundary, shared failure domain, operational sequence and visual/navigation link. A City transit path is not a service dependency.

## 7. Systemic and cascade analysis

For each scenario, identify:
- Initiating event and triggering conditions.
- Directly affected nodes and edges.
- Propagation paths and dependency depth.
- Shared failure domains and correlated risks.
- Single points of failure and common-mode failures.
- Blast radius, affected data and user workflows.
- Time-to-impact and detection/containment window.
- Recovery dependencies and restore ordering.
- Existing controls, gaps and residual risk.
- Uncertainty, confidence and alternative explanations.

Risk likelihood and impact must state their method and evidence. Numeric estimates are model outputs, not measurements unless directly measured. Avoid false precision where evidence is weak.

## 8. Risk treatment recommendations

The engine may recommend prevention, isolation, redundancy, staged rollout, monitoring, backup, rollback, rate limiting, manual review or no change. Each recommendation includes expected risk reduction, residual risk, cost, operational burden, side effects and reversibility.

The engine cannot:
- Execute containment or remediation by itself.
- Change permissions, firewall, startup, Defender, credentials or trust roots.
- Disable a service or isolate a device without explicit authorization.
- Treat a simulated successful mitigation as proof that it is safe to apply.
- Hide uncertainty or downgrade a risk to obtain approval.

## 9. Failure and integrity behavior

| Condition | Required behavior |
|---|---|
| Baseline incomplete | Mark branch incomplete and block promotion |
| Parent snapshot missing | Preserve metadata; mark branch unreproducible |
| Model/version changed | Record incompatibility and require re-run or explicit acceptance |
| Merge conflict | Block merge until explicit resolution |
| Live state changed since fork | Rebase/reconcile and repeat impact review |
| Risk graph has missing edges | Mark analysis partial; disclose blind spots |
| Simulation diverges | Preserve runs and investigate assumptions; do not overwrite |
| Promotion partially fails | Stop further steps, preserve audit and use approved compensation/rollback |

## 10. Acceptance criteria

1. Every branch has parent, snapshot, version, purpose, scope and provenance.
2. Simulation and planning branches cannot mutate live state.
3. Semantic comparisons expose changed assumptions, dependencies, permissions and risks.
4. Conflicts are explicit and cannot be silently overwritten.
5. Promotion requires exact approval and a rollback/recovery plan.
6. Risk analysis distinguishes evidence, estimate and uncertainty.
7. Cascade paths include shared dependencies and recovery dependencies.
8. Recommendations remain advisory until approved.
9. Historical branches preserve what was known at the historical decision time.

## 11. Related canonical documents

- `19_CAPABILITY_DOSSIERS/CAP-021_REALITY_VERSIONING_AND_BRANCH_MANAGEMENT.md`
- `19_CAPABILITY_DOSSIERS/CAP-022_SYSTEMIC_RISK_AND_CASCADE_ANALYSIS.md`
- `19_CAPABILITY_DOSSIERS/CAP-006_DIGITAL_TWIN_AND_SIMULATION.md`
- `19_CAPABILITY_DOSSIERS/CAP-016_WHAT_IF_SCENARIO_ENGINE.md`
- `17_SCHEMAS_AND_CONTRACTS/jsonschema/reality_branch.schema.json`
- `17_SCHEMAS_AND_CONTRACTS/jsonschema/simulation_snapshot.schema.json`
- ADR-0017.

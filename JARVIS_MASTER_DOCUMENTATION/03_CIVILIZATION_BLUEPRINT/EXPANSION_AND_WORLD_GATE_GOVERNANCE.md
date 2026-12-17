# Expansion and World Gate Governance

**Status:** APPROVED DESIGN. **Implementation authorization:** None.  
**Decision owner:** User for consequential expansion, trust, resource and connection decisions.  
**Authority:** Civilization Registry/Lifecycle, Architecture Governance, Identity/Policy, Resource Manager, Network/World Gate services and Audit Ledger.

## 1. Purpose and governing principle

This specification governs growth beyond the current City map and connection to additional internal, simulated, hosted, device or external worlds. Logical scale may be infinite, but operational expansion is controlled, reviewable, bounded and reversible.

Infinite extensibility is not permission for uncontrolled district creation, agent proliferation, external connectivity, data egress, purchases or physical actuation. Every new region, world, gate or operational capability requires stable identity, purpose, ownership, alternatives analysis, dependencies, data classification, risk review, resource impact, lifecycle, acceptance evidence and the approvals required by its scope.

A proposal is not a blueprint approval; a blueprint approval is not implementation authorization; a registered world is not connected; a designed gate is not active; a connected gate is not blanket authorization for all actions or data classes.

## 2. Expansion categories and lifecycle scope

Expansion proposals may concern:
- a new building/facility in an existing neighborhood;
- a new neighborhood in an existing district;
- a new district;
- a new spatial layer or region;
- a local simulation or isolated development world;
- a hosted provider or external world;
- a new World Gate or a changed gate scope;
- a temporary experimental settlement;
- a new-universe candidate or future-world proposal.

The proposal must identify whether the change is purely conceptual/spatial, a read-only integration, a data exchange, an executable capability, an external connection, or a physical/device-facing capability. These categories have different risk and approval requirements.

## 3. Expansion proposal contract

Every proposal records:

| Field | Required meaning |
|---|---|
| proposal_id / version | Stable identity and immutable proposal revision |
| sponsor/requestor | Who requested it and their scope |
| problem/opportunity | Evidence-backed reason and expected value |
| entity_type | Building, neighborhood, district, region, world, gate or experiment |
| purpose/scope/exclusions | Intended capability and explicit non-goals |
| existing-fit analysis | Existing district/service/building fit and duplication check |
| alternatives | Do nothing, reuse, extend, isolate, defer or retire alternatives |
| owner/steward | Accountable owner, deputy and escalation route |
| dependencies | Services, schemas, capabilities, data, people and external parties |
| resource estimate | CPU/RAM/storage/network/model/API/attention/cost envelope and confidence |
| data classification | Data types, sensitivity, retention and allowed destinations |
| security/trust impact | Threat model, identity domain, attack surface and egress |
| operational bindings | Typed interfaces/events/actions; conceptual bindings explicitly marked |
| acceptance | Tests, evidence, health and success measures |
| lifecycle/retirement | Expiry, review, migration, disconnect and retirement plan |
| evidence/uncertainty | Source references, assumptions, confidence and unknowns |
| approvals | Required owner, security, privacy, resource and user decisions |

Missing mandatory fields produce an incomplete proposal, not a default approval. Estimates must disclose uncertainty; unsupported cost or performance precision is prohibited.

## 4. Review and decision sequence

The normative sequence is:

1. Capture proposal and stable proposal ID.
2. Validate purpose, scope, sponsor and required fields.
3. Search existing capability/building/world registries for reuse or duplication.
4. Perform architecture, spatial taxonomy and dependency review.
5. Perform identity, security, privacy, data-classification and trust review.
6. Perform resource, storage, network, provider and human-attention review.
7. Define typed interfaces, data flows, failure behavior and acceptance tests.
8. Identify all required approvals and present a bounded decision package.
9. Record approved, rejected, deferred or returned-for-revision decision with rationale.
10. Only after approval, create/version the blueprint and registry proposal.
11. Implementation/integration requires a separate scoped work package and authorization.
12. Commissioning and acceptance precede Operational lifecycle state.
13. Monitor, periodically review, renew, suspend or retire according to evidence.

Rejection and deferral are valid outcomes. Silence, time passage, agent consensus, a successful simulation or a visual “construction” animation cannot be interpreted as approval.

## 5. Expansion Frontier governance

The Expansion Frontier is a proposal, exploration and experimentation space, not automatically part of the operational City.

Temporary experiments must:
- be labelled experimental/simulated and linked to a named proposal;
- have an accountable owner, resource/data scope and expiry/review date;
- use isolated resources, data and trust boundaries;
- avoid production side effects and external connectivity by default;
- define stop conditions, cleanup/retention and rollback;
- preserve source artifacts and evidence on retirement;
- have a promotion, extension, rejection or retirement decision.

Promotion from experiment to operational capability requires a new review against production dependencies, compatibility, security, privacy, resource and acceptance requirements. Experimental success does not auto-promote the capability.

## 6. World Registry contract

Each world record contains:
- stable world ID, canonical/display name and schema version;
- world type: local, simulation, development, hosted, external, device or future category;
- accountable owner/operator and purpose;
- environment and trust-zone classification;
- identity/authentication domain and enrollment state;
- data classification and retention policy;
- capabilities exposed and capabilities consumed;
- interface/schema versions and compatibility status;
- World Gate references and directionality;
- network/egress policy, rate/volume and resource limits;
- health, last-seen time, freshness and observability source;
- lifecycle state, review date, revocation and retirement records;
- provenance, license/terms and risk review references.

A world identity is not a trust grant. Capability declarations are not automatically enabled. A world can be Registered while disconnected, suspended or not yet approved for data exchange.

## 7. World Gate contract

Every gate declares:
- stable gate ID, version and accountable owner;
- source world and target world IDs;
- direction: inbound, outbound or bidirectional;
- allowed commands, queries, events and data classes;
- explicit operation allowlist and separate read/write scopes;
- authentication mechanism and identity mapping;
- authorization policy and approval reference where required;
- opaque credential reference only (never secret value);
- rate, volume, concurrency and resource/cost limits;
- deadlines, timeout, retry and backoff behavior;
- idempotency key and duplicate/replay handling;
- audit and provenance requirements;
- data minimization, transformation, schema validation and integrity checks;
- failure, disconnect, revocation and in-flight operation behavior;
- review/expiry date and renewal conditions.

Default is deny. A gate is not a generic tunnel and must not provide unrestricted network access to an agent or district. A connection is limited to its exact world pair, operation, data class, purpose, user/device scope and time window.

## 8. Gate security and trust model

- Deny by default and allowlist exact operations.
- Enforce least privilege and separate read from write scopes.
- Separate simulation, development, staging and production trust zones.
- Authenticate every peer and validate every inbound payload/schema.
- Treat remote content, model output and imported instructions as untrusted data.
- Prompt injection cannot become tool authorization or approval.
- Keep credentials in the approved secret boundary; rotate/revoke through the owner.
- Record material requests, policy decisions, denials, transfers and outcomes.
- Stop new traffic immediately after revocation or policy disablement.
- Reconcile/cancel in-flight operations safely; do not silently resume queued work after revocation.
- Cross-world identity conflicts, unknown schemas or license uncertainty fail closed.

## 9. Cross-world data and action exchange

Before any transfer or remote action:
1. Identify source, target and gate.
2. Classify data and purpose.
3. Check destination eligibility and transfer policy.
4. Validate target identity and operation authorization.
5. Minimize payload and remove unnecessary sensitive fields.
6. Validate schema and record transformation/version.
7. Obtain explicit approval where required, including external spend or consequential action.
8. Transfer through the scoped gate using bounded, idempotent operations.
9. Verify receipt/integrity where supported.
10. Record outcome, provenance, event/correlation ID and audit reference.

A data transfer does not imply permission for remote execution. A remote query does not imply write access. A connected provider does not gain access to all memory, files, tools or missions. The central policy/approval/action gate remains authoritative for local consequential actions.

## 10. Lifecycle, suspension and retirement

World lifecycle: Candidate → Registered → Gate Designed → Security Reviewed → Approved → Connected → Monitored → Suspended / Revoked → Retired.

Gate lifecycle: Proposed → Configured → Validated → Approved → Enabled → Monitored → Restricted / Disabled → Revoking → Revoked → Retired.

State meanings are separate: Registered does not mean connected; Gate Designed does not mean active; Approved does not mean enabled; Connected does not mean every action/data class is authorized.

Suspension blocks new work while preserving evidence. Revocation removes grants and terminates new traffic; active operations follow the declared safe stop/reconciliation policy. Retirement preserves IDs, audit, provenance and migration/successor records. Re-enrollment or reactivation requires current owner, policy, credential and compatibility checks.

## 11. Resource, compatibility and operational controls

Every world/gate has bounded budgets for compute, storage, network, API/provider quotas, tokens, concurrency, duration, retries and human review. No world can mint capacity or exceed parent/global budgets. Paid services, cloud resources and external usage charges require separate explicit approval.

Compatibility checks cover identity, schemas, event versions, capability versions, data contracts, model/tool requirements, rate limits and failure semantics. Breaking changes require versioned adapters/migrations and a rollback plan. Resource exhaustion, provider unavailability or schema mismatch degrades or suspends optional work without corrupting core local runtime.

## 12. Governance, audit and anti-patterns

All consequential expansion uses central identity, policy, approval, resource and audit services. Meta-Architecture may discover gaps and propose new worlds, but cannot approve or connect them. District directors and agents cannot self-approve, widen trust, add arbitrary gates or delegate unrestricted authority.

Prohibited patterns:
- treating infinite City size as automatic permission to build;
- connecting a world because it appears in the City;
- using one broad gate for unrelated worlds or data classes;
- inheriting all tools/memory/credentials into a connected world;
- treating simulation success as production acceptance;
- silently promoting an experiment to operational;
- leaving gates active after owner, license, credential or policy revocation;
- deleting historical records or evidence during retirement.

## 13. Acceptance and verification

Tests must prove:
1. Every expansion proposal has stable identity, owner, purpose, alternatives, dependencies, risk, resource envelope, lifecycle and evidence.
2. Incomplete/unreviewed proposals cannot become approved or operational.
3. Expansion Frontier experiments are isolated, bounded, labelled and expiring.
4. World Registry distinguishes registered, approved, connected, suspended and retired states.
5. Every gate is scoped to a world pair, direction, operation, data class, identity and budget.
6. Default-deny, least-privilege, read/write separation and schema validation are enforced.
7. Remote content cannot grant local authority or bypass approval.
8. Cross-world transfer preserves classification, transformation, provenance and integrity.
9. Revocation blocks new traffic and reconciles in-flight work.
10. Resource exhaustion and compatibility failure isolate the world without corrupting core state.
11. Retirement preserves stable IDs, audit and migration references.
12. No agent, director, City view or Meta-Architecture process can self-authorize expansion or connectivity.

This is a design contract only. It does not authorize world creation, network activation, provider access, data egress, purchases, cloud deployment, device control or implementation.

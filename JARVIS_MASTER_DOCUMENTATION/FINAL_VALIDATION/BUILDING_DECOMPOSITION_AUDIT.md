# Building Decomposition Audit — 2026-12-04

**Scope:** Read-only design-document audit of the canonical building catalog, all 14 grouped building-blueprint files, the Building Blueprint and Lifecycle Standard, the district/neighborhood directory, and the current open-decision register.  
**Branch:** `docs/adr-expansion-2026-12-03`.  
**Disposition:** OD-014 remains OPEN. This report does not claim implementation, commissioning, or operational readiness.

## 1. Inventory confirmed

The canonical catalog contains 87 building IDs in the current district-scoped format. They are grouped into 14 district/frontier blueprint files:

| Blueprint group | Canonical ID range | Registry entries |
|---|---|---:|
| JVC-00 Central Citadel | JVC-00-B01..B07 | 7 |
| JVC-01 Intelligence | JVC-01-B01..B07 | 7 |
| JVC-02 Creation | JVC-02-B01..B06 | 6 |
| JVC-03 Simulation Worlds | JVC-03-B01..B06 | 6 |
| JVC-04 Civilization | JVC-04-B01..B06 | 6 |
| JVC-05 Governance | JVC-05-B01..B06 | 6 |
| JVC-06 Infrastructure | JVC-06-B01..B06 | 6 |
| JVC-07 Exploration | JVC-07-B01..B06 | 6 |
| JVC-08 Resilience | JVC-08-B01..B06 | 6 |
| JVC-09 Assets | JVC-09-B01..B06 | 6 |
| JVC-10 External Relations | JVC-10-B01..B06 | 6 |
| JVC-11 Living Systems | JVC-11-B01..B07 | 7 |
| JVC-12 World Network | JVC-12-B01..B06 | 6 |
| JVC-Infinity Expansion Frontier | JVC-XF-B01..B06 | 6 |
| **Total** | | **87** |

The registry is a catalog of logical entities. Presence in the catalog does not prove that a corresponding service, agent, facility, runtime binding, or operational capability exists.

## 2. Required standard fields

The current Building Blueprint and Lifecycle Standard requires substantially more than a name and responsibility. Each building must define, as applicable:

1. **Identity:** immutable canonical ID, canonical/display name, district, neighborhood, spatial parent, type, schema/blueprint version, lifecycle and design state.
2. **Purpose and boundary:** mission, users, value, included responsibilities, exclusions, outputs, measurable success criteria and acceptance evidence.
3. **Stewardship:** accountable owner/steward role, deputy or backup where justified, escalation path, and decision limits.
4. **Workforce:** agent role categories, skill requirements, human review/escalation, capacity/concurrency and lifecycle. A visual population is not evidence of a real worker.
5. **Facilities:** facility IDs, purpose, inputs/outputs, owning service, access policy, resource needs, health/readiness signals, dependencies and failure behavior.
6. **Service contracts:** authoritative runtime owner, commands and approval gates, read models/freshness, emitted/consumed events and schema versions, availability/degradation/recovery, observability and audit.
7. **Resources and connections:** CPU/RAM/storage/network/GPU where available, model/API/tool quotas, concurrency, human attention, cost, allocation/saturation behavior, and typed spatial/service/knowledge/trust/mission/world-gate relationships.
8. **Governance:** data classes, identity/access, allowed operations, approvals, risk/isolation, audit, credentials, egress and emergency stop where applicable.
9. **Lifecycle and reliability:** state transitions, version/change history, dependency compatibility, health source, failure modes, degraded behavior, recovery/rollback and retirement.
10. **Acceptance:** observable criteria, exact verification method, evidence artifact or explicit NOT IMPLEMENTED / NOT TESTED state.

A building may declare a binding as `CONCEPTUAL_ONLY`, `SIMULATION_ONLY`, `READ_MODEL_REFERENCE` or `AUTHORITATIVE_REFERENCE` as appropriate. This is preferable to inventing a runtime service that does not exist.

## 3. Audit findings by group

| Group | Current documentation pattern | Audit result |
|---|---|---|
| JVC-00 | Most structured group: several entries specify facilities, inputs, outputs, controls and acceptance | **Partial.** Still lacks a uniform accountable-owner, service-binding, resource, lifecycle, dependency and failure/recovery record for every building |
| JVC-01 | Building-level mission/behavior, inputs or outputs, and acceptance prose | **Partial.** No consistent full standard-field record per building |
| JVC-02 | Mixed detail; some buildings include workflows, facilities, controls, metrics, failure modes and acceptance | **Partial.** Depth is uneven and fields are not normalized across all six |
| JVC-03 | Stronger twin/simulation descriptions with inputs, controls, outputs and acceptance in several entries | **Partial.** Per-building ownership, service binding, resource/lifecycle and operational health evidence are not consistently explicit |
| JVC-04 | Concise building responsibilities plus district-level interface/failure summary | **Partial.** District-level summary does not substitute for each building's owner, facilities, contracts, data, resources and recovery fields |
| JVC-05 | Governance responsibilities and controls are described for each building | **Partial.** Per-building interfaces, dependencies, resource profile, health source and failure/recovery evidence need normalization |
| JVC-06 | Runtime/infrastructure purpose and acceptance are described per building | **Partial.** Several acceptance items are future tests; owner, exact service contract, data classes and measured resource evidence remain incomplete |
| JVC-07 | Purpose, proposal/research boundaries and acceptance are described | **Partial.** Per-building ownership, facilities, service/data contracts, resources and recovery are not fully specified |
| JVC-08 | Defensive/resilience responsibilities and approval boundaries are described | **Partial.** Exact service bindings, operational metrics, owner, resource profile and recovery evidence need per-building records |
| JVC-09 | Asset/project/artifact responsibilities and acceptance are described | **Partial.** Data ownership, interfaces, retention, resource and failure semantics need consistent per-building detail |
| JVC-10 | Provider/connector/federation/egress responsibilities and controls are described | **Partial.** Per-building service contracts, data-flow schemas, owner, health and failure/revocation evidence need normalization |
| JVC-11 | User-facing Personal OS, learning, attention, accessibility and control responsibilities are described | **Partial.** Each building needs explicit interfaces, data classes, owner, resource/failure behavior and acceptance evidence |
| JVC-12 | Specialist-world federation and lifecycle responsibilities are described | **Partial.** Per-building contracts, version compatibility, data/permission rules, health and failure/revocation behavior need normalization |
| Expansion Frontier | Proposal/quarantine/review boundaries and acceptance are described | **Partial.** Needs explicit owner, service/data/resource contracts, lifecycle and failure evidence per building |

**Result:** The 14 grouped files provide meaningful design descriptions, but they do not demonstrate that all 87 building entries satisfy every mandatory standard field. The current evidence is insufficient to close OD-014.

## 4. Required closure work

For each of the 87 IDs, create or complete a normalized building record containing the standard fields above. Use a role-based accountable owner (not an invented person's name), and identify the authoritative service or explicitly mark the binding conceptual. Do not infer a permission from a district, building, relationship, visual control, or agent role.

The closure pass must also:

- Verify every ID, parent, neighborhood, alias and typed relationship against the canonical registries.
- Identify one authoritative owner for every command, data store and event stream; city projections remain read-only.
- Separate proposed design, approved design, implemented, commissioned and operational states.
- Mark future tests as **planned**, not passed; attach exact test IDs and evidence only after execution.
- Record data classification, allowed operations, approval gates, resource envelope and external egress for every relevant facility/service.
- Record failure, timeout, stale-input, dependency-loss, degraded-mode, recovery and rollback behavior.
- Preserve existing IDs under the CLOSED OD-032 decision. No bulk renaming, alias promotion or path migration is authorized.

## 5. Acceptance criteria for OD-014

OD-014 may be closed only when:

- 87/87 catalog entries map to exactly one canonical detailed record.
- 100% of applicable mandatory fields are populated or explicitly marked not applicable with rationale.
- Every service binding has an owner and a truthful binding type.
- Every data/permission/resource/dependency/lifecycle/failure field is explicit.
- Every building has measurable acceptance criteria and planned/executed verification status.
- All references, IDs, parent relationships and aliases resolve without collision.
- The audit is reproducible against a named Git tree SHA and reviewed by the owner.

## 6. Decisions that remain separate

- **OD-031 — District-count semantics: CLOSED (owner approved 2026-12-04).** JVC-00 Central Citadel is the Central Hub outside the 12 principal districts; JVC-01..JVC-12 are the 12 principal districts; JVC-∞ is the separate Expansion Frontier. Preserve all existing IDs; no renumbering or migration.
- **OD-032 — Identifier semantics: CLOSED (owner approved 2026-12-05).** Existing district-scoped IDs are the sole immutable canonical identities; spatial hierarchy/navigation paths are separate; historical nested IDs are aliases only after individual provenance and collision-free one-to-one verification. No ID change or migration occurred.

Neither decision is silently resolved by this audit.

## 7. Final status

- Registry inventory: **87/87 entries present**.
- Grouped blueprint files: **14/14 present**.
- Mandatory per-building decomposition: **NOT CLOSED**.
- OD-014: **OPEN — audit confirms further normalization is required**.
- OD-031: **CLOSED — owner approved 2026-12-04**. OD-032: **CLOSED — owner approved 2026-12-05**.
- Implementation/operational readiness: **NOT CLAIMED**.


## 8. Normalized 87-building register — 2026-12-04

Added [`03_CIVILIZATION_BLUEPRINT/BUILDING_DECOMPOSITION_REGISTER.md`](../03_CIVILIZATION_BLUEPRINT/BUILDING_DECOMPOSITION_REGISTER.md). It contains one normalized record for every catalog entry, preserving all 87 source building descriptions and adding a consistent governance/implementation envelope.

- Catalog entries matched to records: **87/87**.
- Source building sections matched: **87/87**.
- Missing source sections: **0**.
- Catalog/section name mismatches: **0**.
- Existing canonical IDs changed: **0**.
- Runtime bindings asserted: **0**; all records explicitly remain `CONCEPTUAL_ONLY` pending verified owner-backed service mapping.
- Implementation/commissioning/operational claims: **0**.
- Test passes claimed: **0**; source acceptance criteria remain planned and exact test/evidence references are pending.

This closes the one-record-per-catalog-entry coverage subtask, not OD-014 itself. The normalized records deliberately retain `TBD_*` blockers for owner role, workforce, facility/service IDs, data classification, resource envelope, typed dependencies, health source, visual/accessibility evidence and exact tests. These are not treated as completed mandatory fields. OD-014 remains **OPEN** until the acceptance criteria in this audit are met and the result is reviewed against a named tree SHA.


## 7. Owner decision closure — OD-032 (2026-12-05)

The owner approved Option A. Existing district-scoped building IDs are the sole immutable canonical identities; neighborhood/complex hierarchy is stored separately as typed spatial relationships and navigation paths are derived, mutable locators. Historical nested identifiers remain source-history text unless individually verified as collision-free one-to-one aliases. No ID was renamed, no alias was bulk promoted and no schema migration occurred. The three Batch 02 source blocks formerly held under OD-032 are now dispositioned; Batch 02 is 592/592 resolved. The binding decision is recorded in OD-032_DECISION_RECORD.md.

This closes OD-032 only. **OD-014 remains OPEN** because the 87 building records still contain unresolved owner, service, data, resource, dependency, health, failure/recovery, accessibility and test-evidence fields. All bindings remain CONCEPTUAL_ONLY; no implementation, commissioning or operational readiness is claimed.


## 9. Service ownership candidate crosswalk — 2026-12-05

Added [`03_CIVILIZATION_BLUEPRINT/BUILDING_TO_SERVICE_OWNERSHIP_CANDIDATE_CROSSWALK.md`](../03_CIVILIZATION_BLUEPRINT/BUILDING_TO_SERVICE_OWNERSHIP_CANDIDATE_CROSSWALK.md), covering **87/87** canonical building IDs. It maps each source-backed building responsibility to candidate existing logical services and supporting services, while explicitly distinguishing projection-only buildings, candidate mappings and service-catalog gaps. It creates no SVC IDs and asserts no live binding.

The crosswalk exposed missing or inconsistent catalog identities for Runtime Supervisor, Device Gateway, storage/persistence, network/IPC, simulation/twin/branching, sandbox execution, privacy/rights, backup/recovery, threat intelligence/defensive operations, asset/license provenance, partner collaboration, Personal OS, learning, attention/notification, routines, world handoff and quarantine. These are architectural reconciliation items; they do not automatically justify one new service per building.

**OD-014 progress:** building-to-service candidate mapping is now documented for all 87 records. Owner confirmation, final service IDs/contracts, facility-level data classification and permissions, resource envelopes, typed dependencies, health and failure/recovery sources, accessibility evidence, and exact acceptance-test fixtures remain unresolved. OD-014 stays OPEN. All candidate bindings remain non-authoritative and conceptual.


## 10. Data classification and resource baselines — 2026-12-05

Added two further 87-row design baselines:
- [`BUILDING_DATA_CLASSIFICATION_AND_ACCESS_BASELINE.md`](../03_CIVILIZATION_BLUEPRINT/BUILDING_DATA_CLASSIFICATION_AND_ACCESS_BASELINE.md) defines proposed minimum class floors and interaction boundaries for all 87 buildings. These are not enforced ACLs; field-level flows, retention and legal/contract constraints require review.
- [`BUILDING_RESOURCE_ENVELOPE_BASELINE.md`](../03_CIVILIZATION_BLUEPRINT/BUILDING_RESOURCE_ENVELOPE_BASELINE.md) assigns qualitative P0–P5 resource profiles to all 87 buildings, with local constrained-hardware degradation. No numeric budgets or measurements are claimed.

Together with the service-ownership candidate crosswalk, this establishes three reviewable 87-row baselines. They do not close OD-014: owner confirmation, facility-level contracts, workforce, typed dependencies, authoritative health/failure/recovery, accessibility and executed acceptance evidence remain open.


## 11. Stewardship, workforce and operational baseline coverage — 2026-12-05

Added two further 87-row design baselines:
- [`BUILDING_FAILURE_AND_RECOVERY_BASELINE.md`](../03_CIVILIZATION_BLUEPRINT/BUILDING_FAILURE_AND_RECOVERY_BASELINE.md) assigns a source-derived safe failure profile to every building and defines health/recovery contract requirements. No health endpoint, recovery run or test pass is asserted.
- [`BUILDING_STEWARDSHIP_AND_WORKFORCE_ROLE_BASELINE.md`](../03_CIVILIZATION_BLUEPRINT/BUILDING_STEWARDSHIP_AND_WORKFORCE_ROLE_BASELINE.md) proposes accountable role titles and skill categories for all 87 buildings. It invents no person, agent population, staffing number or permission.

**Current OD-014 design coverage:** normalized records 87/87; candidate service mapping 87/87; data-class/access baseline 87/87; qualitative resource profile 87/87; failure/recovery profile 87/87; stewardship/workforce role proposal 87/87. These are structural/design baselines, not authoritative owner confirmations, implementation evidence or executed acceptance. OD-014 remains OPEN.


## 12. Facility enumeration audit — 2026-12-05

Added [`BUILDING_FACILITY_INVENTORY_AND_GAP_REGISTER.md`](../03_CIVILIZATION_BLUEPRINT/BUILDING_FACILITY_INVENTORY_AND_GAP_REGISTER.md), which checks all 87 source-backed building records. **19/87** contain an explicitly labeled `Facilities:` list; **68/87** do not enumerate facilities in a structured source field. The missing lists are recorded as gaps, not silently inferred or fabricated. No facility IDs were created.

This gives OD-014 a measurable facility-enumeration baseline. The 19 explicit lists still need facility IDs, ownership, interfaces and lifecycle details; the 68 missing lists require an approved decomposition or a reasoned projection-only/not-applicable disposition. OD-014 remains OPEN.


## 13. Proposed decomposition for the 68 source gaps — 2026-12-05

Added [`PROPOSED_FACILITY_DECOMPOSITION_68_BUILDINGS.md`](../03_CIVILIZATION_BLUEPRINT/PROPOSED_FACILITY_DECOMPOSITION_68_BUILDINGS.md). It proposes functional facility groupings for all 68 buildings whose source descriptions did not explicitly enumerate a Facilities list. The proposals derive from existing purpose/responsibility/controls text and remain `CONCEPTUAL_ONLY`; no facility IDs, service owners, runtime processes or bindings were created. The 19 source-explicit facility lists remain intact.

This moves all 87 buildings to either source-explicit facility inventory (19) or proposed facility decomposition (68). It does **not** mean all facilities are approved or fully specified. Each proposed facility still needs review, owner/service assignment, interfaces, data/permissions, resource, dependencies, health/failure/recovery, accessibility and acceptance evidence. OD-014 remains OPEN.

# OD-032 — Owner Decision Brief: Canonical Building IDs vs Spatial Paths

**State:** CLOSED — owner approved 2026-12-05. **Prepared:** 2026-12-04; decision recorded 2026-12-05. **No identifier migration is authorized.**

## Decision to make
The current registry uses district-scoped immutable building IDs such as `JVC-00-B01`. The historical Batch 02 source proposes a nested path-like identifier embedding neighborhood/complex segments. The system needs one unambiguous rule for identity, navigation, compatibility and historical references.

## Recommended resolution

**Keep the existing district-scoped building ID as the immutable canonical identity. Treat neighborhood/complex hierarchy as separate spatial registry fields and navigation paths. Treat any historical nested identifier as a compatibility alias that resolves to exactly one canonical ID, never as a second building identity.**

Owner approval received on 2026-12-05. The normative decision is recorded in [`OD-032_DECISION_RECORD.md`](OD-032_DECISION_RECORD.md).

## Proposed normative rules

1. **Canonical identity:** `building_id` remains the existing registered ID (for example `JVC-00-B01`). It is immutable, globally unique within the JARVIS City namespace, never reused, and not derived from mutable display names or parent placement.
2. **Spatial placement:** `district_id`, `neighborhood_id`, `complex_id`, and optional deeper parent IDs are independent typed fields/relationships. A building has one spatial parent at a time; historical parent changes are versioned.
3. **Navigation path:** A route/path is a resolvable hierarchy assembled from current parent IDs. It is not the building's primary key and may change when the building is moved or the city is reorganized.
4. **Legacy compatibility:** A historical nested identifier may be stored as an alias only after exact source provenance, uniqueness and one-to-one resolution are checked. Aliases never create duplicate entities and never grant access.
5. **Operational references:** Services, data stores, events, missions and permissions reference canonical entity/service IDs, not display labels or navigation paths. A path may be used for navigation, then resolved to a canonical ID before authorization.
6. **Moves and renames:** Display-name changes do not change canonical IDs. Spatial reparenting changes the navigation path but preserves canonical identity, service bindings, history and audit lineage.
7. **Migration discipline:** No bulk rename, alias promotion, schema migration or historical source rewrite until a separately reviewed migration plan, compatibility tests, collision report and rollback plan exist.
8. **Security boundary:** Neither canonical IDs, aliases, paths nor spatial relationships confer trust, permission, service ownership or execution authority.

## Alternatives considered

| Option | Description | Assessment |
|---|---|---|
| A — District-scoped canonical ID (recommended) | Keep existing IDs; hierarchy is separate; historical nested IDs are aliases where verified | Preserves current registry and stable references; supports moving buildings without identity churn |
| B — Nested path as canonical ID | Encode district/neighborhood/complex/building ancestry in the primary identifier | Makes identity dependent on spatial organization; reparenting and historical references become migration-sensitive |
| C — Dual canonical identities | Treat both formats as primary identifiers | Creates ambiguity, duplicate-identity risk and authorization/reference inconsistencies; not recommended |

## Consequences if approved

- Existing 87 building IDs remain unchanged.
- Current catalog and all existing references remain valid.
- Navigation can reflect the spatial hierarchy without changing identity.
- Historical nested identifiers can be retained as provenance/aliases after validation.
- The registry schema, ID convention, crosswalk and tests must later be updated in a versioned change; this brief does not perform that migration.

## Required verification before closing OD-032

- Enumerate every historical nested identifier and its source location.
- Prove zero alias collisions and exactly one canonical target per accepted alias.
- Verify every canonical ID is unique and never reused.
- Validate parent existence, parent-type compatibility and acyclic spatial hierarchy.
- Confirm every operational reference uses canonical IDs.
- Add positive/negative fixtures for canonical IDs, aliases, unknown aliases, collisions and moved-parent paths.
- Document versioning, backward compatibility and rollback before any schema migration.

## Owner decision — 2026-12-05

**Approved: Option A.** Keep current district-scoped IDs (for example `JVC-00-B01`) as the only canonical building IDs; store neighborhood/complex hierarchy separately as spatial fields/navigation paths; treat historical nested IDs only as verified one-to-one compatibility aliases. See [`OD-032_DECISION_RECORD.md`](OD-032_DECISION_RECORD.md) for the binding decision and retained verification obligations.

OD-032 is CLOSED. Current IDs remain unchanged. This decision does not authorize alias promotion, schema migration, implementation or release.

# OD-032 — Owner Decision Record: Canonical Building Identity and Spatial Paths

**Decision ID:** OD-032  
**Decision status:** CLOSED — owner approved 2026-12-05  
**Authority:** Explicit owner approval in the project conversation on 2026-12-05  
**Scope:** JARVIS City building identity, spatial hierarchy, navigation and historical compatibility  
**Implementation status:** Design decision only; no schema migration or runtime implementation authorized.

## Decision

**Option A is approved. Existing district-scoped building IDs remain the sole immutable canonical identities. Neighborhood/complex hierarchy is represented separately through typed spatial fields and navigable paths. Historical nested identifiers may be retained only as verified compatibility aliases that resolve one-to-one to a canonical ID.**

## Normative rules

1. The existing registered building ID (for example, `JVC-00-B01`) is the only canonical identity. It is immutable, unique in the JARVIS City namespace, never reused and independent of display labels or spatial placement.
2. District, neighborhood, complex and deeper spatial-parent identifiers are separate typed relationships. The current path is derived from those relationships and may change when a building is moved or the City is reorganized.
3. A navigation path is not a primary key. Resolve it to a canonical ID before any authorization or operational reference.
4. A historical nested identifier is an alias only after provenance, collision-freedom and exactly-one-target resolution have been verified. Until then, preserve it as historical source text, not an accepted alias.
5. Services, data stores, events, missions and permissions refer to canonical entity/service IDs. Neither IDs, aliases, paths nor spatial relationships confer trust, permission, ownership or execution authority.
6. Renames and spatial reparenting do not change canonical IDs or erase history, audit lineage or service identity.
7. No bulk rename, alias promotion, schema migration or historical source rewrite is authorized by this decision. Any later migration requires a separate reviewed plan, collision report, compatibility tests and rollback plan.

## Consequences and source reconciliation

- All 87 existing building IDs remain unchanged.
- The three Batch 02 source blocks held under OD-032 are dispositioned by this identity/path/alias rule; Batch 02 remains 592/592 blocks dispositioned, with 592 resolved and zero owner-decision blocks remaining.
- Historical nested-ID examples are reconciled as descriptions of spatial/navigation composition, not alternate canonical identities. Individual aliases are not accepted until the verification criteria below are met.
- The building registry, schemas, crosswalks and tests may be updated only through a later versioned design/implementation work package. This closure does not itself perform that work.

## Verification obligations retained

Before any historical nested identifier is used as an alias or any schema migration is undertaken:
- enumerate the exact source identifier and source location;
- prove no alias collision and exactly one canonical target;
- verify canonical-ID uniqueness and parent existence/type compatibility;
- validate the spatial hierarchy is acyclic;
- confirm operational references use canonical IDs;
- add positive/negative fixtures for canonical IDs, verified aliases, unknown aliases, collisions and moved-parent paths;
- document compatibility, versioning and rollback.

These are follow-on verification tasks, not conditions that keep the owner policy decision open.

## Explicit non-claims

No building is thereby implemented, commissioned or operational. No alias has been bulk accepted. No schema, database, runtime, permissions or policy was changed. OD-014 and all independent validation/release gates remain separate.

**Final disposition: OD-032 CLOSED.**

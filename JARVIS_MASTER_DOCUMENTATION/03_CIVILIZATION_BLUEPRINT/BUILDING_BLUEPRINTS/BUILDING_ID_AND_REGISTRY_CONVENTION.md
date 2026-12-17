# Building ID and Registry Convention

**Status:** Canonical design convention. **Implementation authorization:** None.

## Canonical identifiers
Use the form JVC-XX-BNN:
- JVC = JARVIS Virtual Civilization.
- XX = stable district number 00–12; XF represents Expansion Frontier.
- BNN = two-digit building sequence within that district.

Examples: JVC-00-B01, JVC-01-B04, JVC-12-B03, JVC-XF-B02.

Neighborhood IDs use JVC-XX-N-AREA. Facilities use the parent building ID plus FNN. Operational bindings retain their own service/entity IDs and are referenced, not renamed.

## Existing shorthand in authored files
Some earlier building catalogs use shorthand such as B-00-01 or B-01-04. Treat these as display aliases only. Normalize them to canonical IDs:
- B-00-01 → JVC-00-B01
- B-01-04 → JVC-01-B04
- In general B-XX-NN → JVC-XX-BNN

The canonical ID is the registry key. Do not create duplicate entities for aliases.

## Registry invariants
IDs are immutable after registration. Renaming a building changes display metadata, not its ID. Retired IDs are never reused. Merges preserve redirects and history. A building may have one spatial parent and multiple semantic/operational relationships. IDs do not grant access or authority.

## Acceptance
No duplicate canonical IDs; all district/neighborhood/building references resolve; aliases map to one canonical record; retirement and migration preserve historical references.


## Spatial entity registry contract — Batch 02 source reconciliation

### Entity identity and hierarchy

Every persistent spatial entity shall have a stable, immutable canonical ID. Display names and localized labels are mutable metadata, not identifiers. Retired IDs are never reused. A spatial entity has one spatial parent for placement/navigation (except root/world entities); semantic, operational and transit relationships may be many-to-many.

Supported entity types include Civilization, World, Spatial Layer, Region/Zone, District, Neighborhood/Quarter, Complex/Campus, Building, Wing, Floor, Room/Facility, Public Space, Transit Node and Operational Node. A spatial hierarchy is a navigation/placement model; it does not determine service ownership, authorization or trust.

### Required registry fields

Every record should include:
- id, entity_type, canonical_name and display_name.
- parent_id, district_id and layer_id where applicable.
- purpose, lifecycle_state, design_state and blueprint_version.
- owner/director reference and visibility/access classification.
- coordinates/orientation/scale metadata where spatial placement applies.
- renderer asset reference and resource/LOD metadata where applicable.
- operational_bindings with explicit binding_type.
- created_at, updated_at, source/provenance and change/version history.

### Typed relationships

Relationships must be explicit and typed. Supported types include SPATIAL_PARENT_OF, ADJACENT_TO, CONNECTED_BY_TRANSIT, SERVES, HOSTS, OWNS_CAPABILITY, PROJECTS_STATE_OF, DEPENDS_ON, REPORTS_TO, GOVERNED_BY, STORES, PRODUCES, CONSUMES, COLLABORATES_WITH, GATED_TO, HISTORICAL_SUCCESSOR_OF, REPLACES and RELATED_TO.

Each relationship records direction, source, creation time and optional validity interval. Security-sensitive relationships are evaluated by governance services; their presence in the spatial registry does not grant trust or permission.

### Lifecycle and versioning

Spatial lifecycle states include PROPOSED, DESIGNED, UNDER_REVIEW, APPROVED, UNDER_CONSTRUCTION, COMMISSIONING, OPERATIONAL, DEGRADED, MAINTENANCE, SUSPENDED and RETIRED. APPROVED means design/creation review passed; it does not prove implementation, commissioning or operational readiness.

Blueprint versions are immutable snapshots. Metadata changes create change events. Structural moves require a recorded migration. Reparenting preserves historical links and operational bindings. Replacement creates a successor relationship; retired records remain available for history and audit.

### Operational binding types

Every operational binding declares one of:
- AUTHORITATIVE_REFERENCE — points to the owning system of record; does not transfer ownership.
- READ_MODEL_REFERENCE — read-only projection for display.
- CONCEPTUAL_ONLY — design concept without an implemented service/entity.
- SIMULATION_ONLY — entity exists only in an isolated simulation.

City actions route to the owning service through the governed command path. The renderer cannot directly execute an operation.

### Registry validation

Reject duplicate IDs; missing or invalid parents; incompatible parent/entity-type combinations; cyclic spatial parent relationships; unknown lifecycle states; bindings without a declared type; retired entities presented as operational; ID reuse; and operational visual claims without a source binding. Registry acceptance requires searchable/versioned entities, resolvable parent links, preserved history and traceability to authoritative operational sources.

### Identifier format decision pending

The historical Batch 02 source proposes IDs embedding neighborhood/complex segments (for example JVC-00-N-CORE-B-...). The current canonical building convention uses district-scoped building keys (for example JVC-00-B01) with neighborhood and parent IDs stored as separate registry fields. This is tracked as OD-032. The current canonical IDs remain unchanged; no bulk rename, migration or alias promotion is authorized until the owner confirms the intended canonical format.

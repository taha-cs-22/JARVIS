# Capability, Version and Compatibility Contracts

**Status:** APPROVED DESIGN — conceptual contract.  
**Decision owner:** User.  
**Implementation authorization:** None.  
**Scope:** Capability identity, lifecycle, semantic versioning, compatibility, dependency resolution, migration, upgrade and retirement.

## 1. Purpose

JARVIS capabilities evolve independently but must remain compatible with the runtime, APIs, schemas, providers, platforms, agents and data they depend on. Capability Lifecycle & Compatibility makes each capability discoverable, versioned, testable, governed and reversible where possible.

The registry is authoritative for capability identity and lifecycle metadata. A City building or agent profile may project this metadata but cannot create a second registry or independently activate a capability.

## 2. Capability descriptor

Each capability descriptor includes:
- Stable capability ID and canonical name.
- Semantic version and release/build identity.
- Owner, purpose, supported task classes and boundaries.
- Public interfaces, APIs, events and schema references.
- Runtime/platform compatibility range.
- Required and optional dependencies with version constraints.
- Permission declarations and data classes.
- Resource envelope and concurrency limits.
- Model/provider/tool requirements where applicable.
- License, provenance and supply-chain metadata.
- Security/privacy/accessibility review state.
- Quality/acceptance suite and benchmark evidence.
- Lifecycle state, deprecation date and support policy.
- Migration, rollback, export and removal instructions.
- Change history, approval and verification references.

A capability's display name or City location may change; its stable ID does not.

## 3. Lifecycle states

Canonical lifecycle:

**Proposed → Designed → UnderReview → Validated → Available → Deprecated → Retired.**

Additional states: Blocked, Disabled, Quarantined and Superseded.

- **Proposed:** concept only; no runtime availability.
- **Designed:** contract and dependencies documented.
- **UnderReview:** security, privacy, resource, accessibility and compatibility checks in progress.
- **Validated:** required tests and review evidence passed for a stated environment/version.
- **Available:** explicitly approved and enabled for the defined scope.
- **Disabled:** present but not active; state and reason are visible.
- **Blocked/Quarantined:** safety, integrity or compatibility issue prevents use.
- **Deprecated:** supported temporarily but replacement path is documented.
- **Retired:** no longer offered for new work; historical references remain.
- **Superseded:** a new capability/version replaces it; lineage remains resolvable.

Presence in the registry or repository does not mean Available. A design-approved capability is not automatically implemented or enabled.

## 4. Versioning rules

Use semantic versioning where the public contract permits:
- **Major:** incompatible API/schema/behavior or permission changes.
- **Minor:** backward-compatible capability addition.
- **Patch:** backward-compatible correction with no permission expansion.

Pre-release and build metadata must be explicit. If a component cannot follow SemVer, define a version policy and compatibility guarantees rather than pretending.

A version identifies more than a package number: record source commit/artifact digest, dependency lock, schema versions, runtime compatibility and configuration contract. Mutable tags such as latest are not sufficient for reproducible deployment.

## 5. Compatibility dimensions

Compatibility must be evaluated across:
- Runtime and operating system.
- Public API and event contracts.
- Input/output schema versions.
- Database/storage schema and migration state.
- Model/provider capability and tool-call semantics.
- Agent skill/role contract.
- Permission and data-class requirements.
- Resource envelope and hardware profile.
- Device/IPC protocol.
- Accessibility and user-interface behavior.
- Backup/export/restore format.
- Dependent capabilities and consumers.

A capability is compatible only when all mandatory dimensions pass for the target environment. Compatibility is directional: an old consumer may read a new additive schema but cannot necessarily execute a new behavior.

## 6. Dependency and activation rules

Dependencies are typed as required, optional, peer or development/test. Each dependency declares a version range, capability ID, purpose, failure behavior and resource impact.

Before activation:
1. Resolve the dependency graph and detect cycles.
2. Verify all required capabilities exist and are compatible.
3. Validate license/security/provenance.
4. Check permissions and data-flow boundaries.
5. Evaluate resource and cost budget.
6. Run contract and integration tests.
7. Verify migration and rollback.
8. Obtain required user approval.
9. Record activation and exact dependency resolution.

Optional dependency failure must degrade only the dependent feature where possible. It must not silently disable core safety, audit or policy services.

## 7. Upgrade and migration

An update is a proposal containing:
- Current and target versions.
- Change summary and source/artifact identity.
- API/schema/permission differences.
- Consumer impact and dependency graph.
- Security/privacy/license review.
- Resource/performance change.
- Migration steps and estimated duration.
- Backup and restore preconditions.
- Test/verification plan.
- Rollback or forward-fix strategy.
- Required approval and downtime/side effects.

Breaking changes require an explicit migration boundary and major version or equivalent. Migrations must be tested on representative copies, be idempotent where possible and preserve user data/provenance. Authoritative user data must never be silently rewritten. Automatic dependency updates cannot alter execution behavior, tool permissions, provider routing or autonomy.

## 8. Rollback and compatibility windows

Rollback must define:
- Compatible prior runtime and schema versions.
- Data downgrade support or forward-only migration limits.
- Artifact/configuration restore point.
- External side effects that cannot be reversed.
- Validation after rollback.
- Conditions requiring user review.

If rollback is unsafe or impossible, the proposal must state that before approval and provide a forward-recovery plan. Retain old versions only under an explicit storage/security policy; do not keep vulnerable binaries indefinitely.

## 9. Capability removal and retirement

Removal requires impact analysis of missions, agents, City buildings, saved workflows, schemas, artifacts and user data. Retired IDs remain resolvable as historical references. Data export and migration options are provided before destructive cleanup. No capability may remove another capability's records or credentials outside its grant.

## 10. Failure behavior

| Condition | Required behavior |
|---|---|
| Required dependency missing | Block activation |
| Version range conflict | Report incompatible consumers; do not force install |
| Schema migration fails | Stop and restore/reconcile from verified backup |
| Security review unresolved | Keep blocked/quarantined |
| Resource envelope exceeded | Reject or propose bounded alternative |
| Upgrade breaks consumer contract | Block release and retain current version |
| Rollback unavailable | Disclose before approval; require explicit risk decision |
| Retired capability referenced | Resolve historical record and suggest supported replacement |

## 11. Acceptance criteria

1. Every capability has stable identity, owner, version and lifecycle state.
2. Version and artifact identity are reproducible.
3. Compatibility is tested across all declared mandatory dimensions.
4. Dependency cycles and incompatible version ranges are detected.
5. Updates cannot silently widen permissions or change autonomy.
6. Migrations preserve provenance and are rehearsed before activation.
7. Rollback limitations and irreversible effects are disclosed.
8. Retired/superseded IDs remain historically traceable.
9. Availability requires validation and explicit approval for the stated scope.

## 12. Related canonical documents

- `19_CAPABILITY_DOSSIERS/CAP-025_CAPABILITY_LIFECYCLE_AND_COMPATIBILITY.md`
- `02_MASTER_ARCHITECTURE/SERVICE_OWNERSHIP_AND_SYSTEM_BOUNDARIES.md`
- `17_SCHEMAS_AND_CONTRACTS/jsonschema/capability_descriptor.schema.json`
- `17_SCHEMAS_AND_CONTRACTS/` (API, event and schema contracts)
- `09_INFRASTRUCTURE_AND_RESOURCES/`
- `13_TESTING_AND_ACCEPTANCE/`
- ADR-0011 and ADR-0017.

# JVC-09 — Assets District

**Status:** APPROVED DESIGN.  
**Implementation authorization:** None.  
**District director:** Assets Director (catalog/lifecycle coordination; not blanket data access).  
**Canonical detailed blueprint:** `JVC-09_ASSETS_DETAILED_BLUEPRINT.md`.

## 1. Purpose

Assets District governs the inventory, ownership, provenance, lifecycle, discoverability and controlled use of user-owned and JARVIS-generated digital assets. It includes project deliverables, source artifacts, datasets, model references, knowledge collections, capability records, resource records and designated Digital Legacy materials.

Registration does not grant access. An asset being visible in a catalog does not mean every agent may inspect, transform, export or publish it.

## 2. Neighborhoods

- **Project Estates:** project portfolios, project metadata, ownership and relationships.
- **Artifact Gallery/Vault:** source files, documents, media, builds, design assets and release packages.
- **Dataset Conservatory:** datasets, lineage, consent, license, quality and benchmark partitions.
- **Model Repository:** model cards, weights/references, quantization, license, provenance and evaluation.
- **Knowledge Collections:** curated documents, notes, evidence bundles and reference libraries.
- **Capability Registry:** canonical capability descriptors, versions, lifecycle and compatibility links.
- **Resource Treasury:** resource budgets, usage projections and accounting views; estimates remain distinct from actual usage.
- **Digital Legacy Archive:** user-selected knowledge and artifacts prepared for preservation/export.
- **Secret Reference Enclave:** references to secrets held in a dedicated secret manager; no plaintext credentials in ordinary asset metadata.

## 3. Asset contract and lifecycle

Every asset has stable ID, type, owner, source, content hash, version, location/reference, data class, license/rights/consent, related project/capability, dependencies, access policy, retention, integrity status, provenance, backup status and lifecycle.

Lifecycle:

**Discovered/Imported → Classified → Quarantined or Reviewed → Accepted/Registered → Active/Referenced → Superseded → Archived/Retired.**

Unknown license/provenance restricts use. Untrusted executables and documents remain data during ingestion and are not run merely because they are registered. Derived artifacts retain links to parent sources and transformation metadata.

## 4. Ownership, access and reuse

Access is purpose- and project-scoped, enforced by the policy layer. Read, transform, export, share, publish and delete are separate operations. Cross-factory use follows typed artifact contracts and preserves source ownership, license, classification and provenance.

Credentials are referenced through scoped, short-lived grants and never copied into prompts, logs or ordinary asset records. Estimates and planned allocations are distinct from actual resource balances.

## 5. Digital Legacy and preservation

Digital Legacy is user-directed. The user selects what is preserved, who may access it, the export format, destination and retention. JARVIS may propose collections and identify missing metadata, but cannot export private archives or upload them to external destinations without approval.

Preservation packages should include manifest, content hashes, provenance, version history, license/rights metadata, schema versions and restore/read instructions. Verify package integrity after creation and before restore.

## 6. Dependencies and relationships

Assets District depends on Data Sovereignty, Evidence Provenance, Knowledge Graph, storage adapters, encryption, secret manager, project/capability registry, audit, policy, backup/recovery and tool registry.

It exposes typed asset references to Creation, Intelligence, Simulation, Personal OS and External Relations. A link does not transfer access or ownership.

## 7. Failure behavior

| Condition | Required behavior |
|---|---|
| Hash mismatch | Quarantine asset from trusted use; preserve evidence |
| License unknown | Restrict transformation/reuse/export |
| Owner ambiguous | Mark pending review; do not infer ownership |
| Storage unavailable | Show cached inventory as stale/read-only |
| Duplicate detected | Preserve provenance and propose deduplication |
| Retention conflict | Report hold and do not claim deletion |
| Export incomplete | Mark package incomplete; do not claim successful preservation |
| Secret reference exposed | Revoke/rotate through authorized secret workflow and audit |

## 8. Resource, privacy and lifecycle controls

Track storage growth, duplicate content, backup footprint, indexing cost, access frequency and retention obligations. Apply encryption and least privilege by data class. Caches/indexes inherit source restrictions and must support revocation/deletion propagation.

Archive and retirement must preserve historical references without keeping unnecessary sensitive copies indefinitely.

## 9. Acceptance criteria

- Ownership, provenance, version and rights are traceable.
- Integrity checks and duplicate detection are available.
- Unknown license/provenance restricts use.
- Read/write/export/share/delete scopes are distinct.
- Digital Legacy export is user-selected and destination-approved.
- Credentials remain isolated from asset metadata.
- Retention/deletion and backup/restore outcomes are auditable.
- No catalog entry silently grants an agent access.

## 10. Related documents

- `JVC-09_ASSETS_DETAILED_BLUEPRINT.md`
- `../BUILDING_BLUEPRINTS/JVC-09_ASSETS_BUILDINGS.md`
- `../../07_DATA_MEMORY_AND_KNOWLEDGE/` (sovereignty, evidence and memory)
- `../../19_CAPABILITY_DOSSIERS/CAP-012_DIGITAL_LEGACY_AND_KNOWLEDGE_PRESERVATION.md`
- `../../19_CAPABILITY_DOSSIERS/CAP-018_PERSONAL_DATA_SOVEREIGNTY.md`

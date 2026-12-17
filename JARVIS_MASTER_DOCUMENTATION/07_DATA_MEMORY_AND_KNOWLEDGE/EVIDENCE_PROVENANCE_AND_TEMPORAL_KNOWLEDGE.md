# Evidence Provenance and Temporal Knowledge

**Status:** APPROVED DESIGN.  
**Decision owner:** User.  
**Implementation authorization:** None.  
**Scope:** Evidence records, claims, verification, temporal validity, contradiction handling, provenance and retention.

## 1. Purpose

JARVIS must distinguish what was observed, what a source claimed, what was inferred, what was simulated, what the user decided and what was verified in the running system. A fluent answer or high confidence score is not proof. Evidence and temporal knowledge provide the traceable basis for research, proposals, decisions, missions, incident analysis and learning.

Evidence & Truth Provenance extends the existing Knowledge Verification Engine and audit model. Temporal Intelligence extends scheduling, events, commitments and knowledge validity. These capabilities must not create duplicate authoritative stores.

## 2. Core concepts

- **Source:** origin of information, such as a document, user statement, API, device sensor, repository, model output or external publication.
- **Evidence item:** preserved reference or permitted capture supporting or challenging one or more claims.
- **Claim:** a proposition about an entity, event, system or relationship.
- **Observation:** a time-bounded record of something directly observed through an identified method.
- **Inference:** a conclusion derived from evidence and explicit reasoning.
- **Assessment:** evaluation of claim support, contradiction, freshness and confidence.
- **Decision:** user or authorized policy outcome; distinct from a factual claim.
- **Verification:** a defined procedure and result for a specific purpose and scope.
- **Temporal assertion:** a claim whose validity applies during a declared interval or as-of time.

## 3. Evidence record contract

Each evidence record includes, where applicable:
- Stable evidence ID and record version.
- Source identity, URI/reference and publisher/author when known.
- Capture/observation time, ingestion time and collector.
- Collection method, query/context and extraction method/version.
- Content hash or stable artifact reference; never assume a hash proves truth.
- Scope, covered entities and claim links.
- Sensitivity/data classification and access policy.
- Integrity status and chain-of-custody metadata where relevant.
- Confidence/quality assessment and verification status.
- License/usage constraints for external materials.
- Retention, expiry, deletion and legal/operational hold state.
- Supersession and correction relationships.

Preserve original source content only when permitted and necessary. Otherwise retain a stable reference, minimal extract, hash and provenance. A hash supports integrity comparison; it does not establish source authenticity or factual accuracy.

## 4. Claim lifecycle

A claim progresses through explicit states:

**Observed → Extracted → Candidate → Corroborated / Contradicted / Unverified → Accepted for a defined purpose / Rejected / Superseded.**

Acceptance is purpose-scoped. A claim may be useful for a low-risk summary while insufficient for a security, financial or destructive decision. Rejected and superseded claims remain traceable with the reason and replacement link; they are not silently erased from history.

Every assessment identifies:
- The exact claim and version.
- Evidence supporting and opposing it.
- Source reliability and independence.
- Scope and temporal applicability.
- Verification method and result.
- Confidence and uncertainty.
- Reviewer/agent and timestamp.
- Intended decision context and residual limitations.

Confidence is not truth. Model-generated confidence is not a substitute for independent evidence.

## 5. Temporal model

Record at least:
- **Event time:** when the described event occurred.
- **Observation time:** when a collector observed it.
- **Ingestion time:** when JARVIS stored/processed it.
- **Valid-from / valid-to:** when the claim is asserted to hold in the modeled world.
- **Expiry/review time:** when it should be rechecked.
- **Last verified time:** most recent successful verification for the stated purpose.

These timestamps are not interchangeable. A document published today may describe an event from years ago; a fact ingested late may have been valid earlier. Use explicit time zone/offset and preserve original source time where available.

Temporal queries must support “known at time T” and “valid at time T” separately. Historical reconstruction must not use later evidence as though it was available at the historical decision time.

## 6. Verification and source assessment

Verification should consider:
- Source authority and directness for the claim.
- Publication/capture provenance and integrity.
- Recency and validity interval.
- Independent corroboration rather than duplicated syndication.
- Scope, jurisdiction, version and environment.
- Reproducibility of the method.
- Counter-evidence and known limitations.

Source ranking is claim-specific. An official source may be authoritative for its own policy but not independent evidence of an incident's cause. A local test may verify behavior for one commit/environment, not general product quality.

Verification outcomes include verified-for-scope, partially-verified, contradicted, stale, inconclusive and not-verified. Never collapse these into a single green status.

## 7. Conflict and change handling

When claims conflict:
1. Preserve each claim and its evidence.
2. Compare scope, valid time, source authority, independence and version.
3. Determine whether both claims can be true under different contexts or times.
4. Seek additional evidence if material.
5. Record resolution, remaining uncertainty and reviewer.
6. Keep unresolved conflict visible in dependent answers and proposals.

Facts that change over time are appended/versioned; old facts are not overwritten as if they had never been true. If a correction is issued, preserve the correction source and the claim it supersedes.

## 8. Relationship to the Knowledge Graph and decision systems

The Universal Knowledge Graph stores typed entities and relationships with provenance references. Evidence records support claims; they do not replace entity ownership. The Decision Intelligence and What-if Engine consume evidence assessments and temporal snapshots, but cannot change evidence status to authorize their own recommendation.

Operational facts (mission state, approval state, resource usage) remain owned by their domain services. The knowledge layer may index and project them with source/version/freshness metadata; it cannot become a competing system of record.

## 9. Privacy, sovereignty and retention

Evidence collection follows purpose limitation, least privilege, data minimization, user controls and classification. Sensitive audio, private messages, credentials, incident artifacts and personal data must not be copied into general-purpose indexes without an explicit approved basis.

Retention is purpose-specific and may differ for raw capture, extracted facts, derived claims and audit metadata. Deletion requests must propagate to eligible copies, caches and indexes while preserving only what must lawfully or operationally remain, with a visible tombstone/retention explanation. Export must preserve provenance and temporal semantics.

## 10. Failure behavior

| Condition | Required behavior |
|---|---|
| Source unavailable | Preserve reference and mark unavailable; do not invent content |
| Hash mismatch | Mark integrity failure and quarantine the affected evidence from trusted use |
| Extraction uncertain | Retain source link and mark extracted claim unverified |
| Evidence stale | Recheck or surface stale status; do not present as current |
| Conflicting sources | Preserve both and expose conflict/resolution status |
| Clock uncertainty | Store source time and uncertainty; avoid false ordering |
| Permission revoked | Stop access and invalidate unauthorized derived projections |
| Retention expiry | Apply approved retention action and record the outcome |

## 11. Acceptance criteria

1. Every material claim can be traced to evidence or explicitly labelled as inference/hypothesis.
2. Evidence records distinguish source time, observation time and ingestion time.
3. Temporal queries can reconstruct what was known and what was valid at a specified time.
4. Contradictions and supersession remain auditable.
5. Confidence never substitutes for verification.
6. Verification is scoped to a defined purpose, environment and version.
7. Knowledge Graph relationships retain provenance and do not override domain ownership.
8. Privacy, retention and export controls apply to evidence and derived indexes.
9. Stale, unavailable, incomplete and contradicted information is not represented as verified truth.

## 12. Related canonical documents

- `19_CAPABILITY_DOSSIERS/CAP-019_EVIDENCE_AND_TRUTH_PROVENANCE.md`
- `19_CAPABILITY_DOSSIERS/CAP-014_KNOWLEDGE_VERIFICATION_ENGINE.md`
- `19_CAPABILITY_DOSSIERS/CAP-020_TEMPORAL_INTELLIGENCE.md`
- `07_DATA_MEMORY_AND_KNOWLEDGE/` (Knowledge Graph, memory and sovereignty)
- `17_SCHEMAS_AND_CONTRACTS/MEMORY_KNOWLEDGE_AND_EVIDENCE_CONTRACTS.md`
- ADR-0013 and ADR-0017.

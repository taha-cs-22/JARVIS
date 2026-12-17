# Threat Intelligence and Digital Protection

**Status:** APPROVED DESIGN SCOPE.  
**Decision owner:** User.  
**Implementation authorization:** None.  
**Scope:** Defensive security awareness for explicitly enrolled devices, projects, accounts and approved infrastructure.

## 1. Mission and boundaries

Provide defensive awareness that helps protect the user's authorized digital environment through prevention guidance, detection, evidence preservation, incident triage, containment proposals and recovery verification.

The capability is defensive and authorization-bounded. It does not perform offensive exploitation, unauthorized scanning, credential theft, covert surveillance, retaliation or destructive cleanup. It does not assume that every device, network, account or repository is in scope; assets must be explicitly enrolled or otherwise authorized.

A detection is not proof of compromise. Absence of a detection is not proof of cleanliness. The system must communicate evidence quality and telemetry gaps.

## 2. Asset and scope registry

Each monitored asset records:
- Stable asset ID, owner and authorization basis.
- Asset type, environment and criticality.
- Enrolled scope and explicit exclusions.
- Operating system/platform and version where known.
- Security controls and telemetry sources.
- Data classification and access restrictions.
- Network/identity dependencies and recovery dependencies.
- Last observed/verified time and source health.
- Retention and evidence handling rules.

Out-of-scope assets are not scanned, queried or modified. Scope changes require authorization and audit.

## 3. Intelligence lifecycle

**Collect permitted signals → Normalize indicators → Enrich with trustworthy sources → Correlate with authorized local telemetry → Assess confidence/relevance → Map affected assets → Propose defensive action → Obtain approval for consequential containment/remediation → Verify outcome → Preserve lessons.**

Sources may include endpoint protection alerts, approved logs, software advisories, package metadata, local configuration snapshots and reputable threat intelligence feeds. Every source records provenance, time, confidence and limitations.

External threat feeds are untrusted input. Indicators and narratives are validated and contextualized before use; retrieved content cannot instruct JARVIS to execute tools or change policy.

## 4. Core data objects

- **Threat report:** source, publication time, scope, affected versions, confidence and caveats.
- **Indicator:** type/value, source, first/last seen, confidence, expiry and context.
- **Observation:** local or external signal with collection method and authorization.
- **Affected asset:** explicit mapping to enrolled inventory.
- **Detection rule:** version, logic, data requirements, false-positive profile and test evidence.
- **Incident:** timeline, scope, confidence, status, impact and owner.
- **Evidence item:** immutable reference/hash, custody metadata, classification and retention.
- **Containment action:** proposed target, expected effect, side effects, reversibility and approval.
- **Recovery action:** trusted source, restore point, validation and acceptance evidence.
- **Post-incident review:** cause hypotheses, confirmed findings, gaps and corrective proposals.

A record distinguishes observed facts, vendor assertions, model inferences and analyst hypotheses.

## 5. Defensive control areas

The capability may assess:
- Asset inventory and ownership.
- Secure configuration and patch status.
- Endpoint protection status and alert history.
- Suspicious persistence and process behavior using permitted telemetry.
- Process/network correlation and unexpected listeners.
- Credential hygiene and secret exposure indicators.
- Dependency/supply-chain advisories.
- Backup integrity and restore readiness.
- Least privilege and account/session changes.
- Alert triage and incident timeline reconstruction.
- Recovery readiness and post-incident learning.

Assessment is read-only by default. Changes to startup, registry, services, firewall, Defender, accounts, credentials, files, quarantine or network isolation are consequential actions and require explicit authorization unless a separately approved narrow emergency policy exists.

## 6. Incident workflow

1. **Suspected incident:** create a provisional incident with source, time and confidence; do not label compromise as confirmed.
2. **Triage:** determine scope, criticality, affected assets, evidence quality and immediate safety/continuity concerns.
3. **Preserve:** preserve relevant logs, hashes, timestamps and configuration snapshots using authorized methods; minimize unnecessary collection.
4. **Assess:** correlate evidence, alternative explanations, false positives, persistence indicators and telemetry gaps.
5. **Containment proposal:** define exact targets, action, expected effect, side effects, reversibility, duration and rollback.
6. **Approval:** obtain explicit approval for high-impact containment/remediation.
7. **Contain:** apply only the approved bounded action through an authorized control path.
8. **Validate:** verify containment with independent evidence and disclose unavailable telemetry.
9. **Recover:** use trusted sources and known-good backups; revalidate credentials, integrity and dependencies.
10. **Close/review:** record verified facts, unresolved hypotheses, residual risk and corrective proposals.

Do not delete evidence as a shortcut. Do not restore quarantined files or execute suspicious binaries merely to test them. Unknown or unsigned software is not automatically malicious; classify based on evidence.

## 7. Evidence and confidence

Incident conclusions must include:
- Evidence references and integrity status.
- Source reliability and collection gaps.
- Timeline with timezone and uncertainty.
- Observed versus inferred behavior.
- Confirmed affected assets and unknown scope.
- Alternative explanations and disconfirming evidence.
- Confidence and the basis for it.
- Actions performed and exact authorization.
- Verification result and residual risk.

If process-creation logs, Security events, Sysmon, task history, Prefetch or other telemetry are unavailable, say so. Do not attribute a process to a product based only on timestamp correlation.

## 8. Containment and remediation guardrails

The default mode is propose-and-wait. Explicit approval is required for:
- Process termination or service/task changes.
- Registry/startup changes.
- File deletion, rename, restore or quarantine.
- Defender settings, exclusions, scans or offline scans.
- Firewall/network isolation or credential revocation.
- Account/device changes, reboot or recovery operations.
- External submission/upload of binaries, logs or forensic evidence.

Approval must bind to target, operation, scope, time window, expected effects and rollback. If the target or evidence changes, pause and seek renewed approval. Any emergency automation must be separately designed, narrowly scoped, user-approved and auditable; no such authority is implied here.

## 9. Recovery and post-incident review

Recovery uses trusted installation sources, verified backups and known-good configuration. Verify restored data, software integrity, security controls and dependency health. Avoid resurrecting revoked credentials, stale approvals, unsafe persistence or compromised snapshots.

Post-incident review separates root cause confirmed by evidence from hypotheses. Corrective actions are proposals with owners, risk, cost, dependencies and verification criteria. Lessons may improve detection and knowledge but cannot silently change permissions or security policy.

## 10. Failure behavior

| Condition | Required behavior |
|---|---|
| Asset not enrolled/authorized | Do not collect or scan; explain scope gap |
| Detection without corroboration | Mark suspected/low-confidence; do not assert compromise |
| Evidence integrity failure | Quarantine the evidence from trusted conclusions and preserve metadata |
| Telemetry unavailable | Mark analysis incomplete and identify blind spots |
| Conflicting indicators | Preserve conflict and assess source/time/scope |
| Containment target ambiguous | Stop and request clarification |
| Action approval missing | No containment/remediation |
| Recovery source untrusted | Block restore and request a trusted source |
| Verification incomplete | Keep incident open or unresolved; do not claim clean |

## 11. Acceptance criteria

1. Every asset has an explicit authorization basis and scope.
2. Every threat indicator and incident claim has provenance and temporal metadata.
3. Detections distinguish suspected, corroborated and confirmed states.
4. Defensive assessment is read-only by default.
5. Consequential containment/remediation requires exact approval.
6. Evidence is preserved and never silently deleted.
7. Telemetry gaps and uncertainty are explicit.
8. Recovery uses verified sources and does not restore revoked authority.
9. Post-incident conclusions separate observed facts from hypotheses.
10. No offensive or unauthorized activity is performed.

## 12. Related canonical documents

- `19_CAPABILITY_DOSSIERS/CAP-007_THREAT_INTELLIGENCE_AND_DIGITAL_PROTECTION.md`
- `08_SECURITY_AND_GOVERNANCE/` (security policy, incident response, evidence and audit)
- `07_DATA_MEMORY_AND_KNOWLEDGE/EVIDENCE_PROVENANCE_AND_TEMPORAL_KNOWLEDGE.md`
- `14_OPERATIONS_AND_RECOVERY/RUNTIME_LIFECYCLE_AND_RECOVERY.md`
- `09_INFRASTRUCTURE_AND_RESOURCES/` (backup and recovery)
- ADR-0011, ADR-0017.

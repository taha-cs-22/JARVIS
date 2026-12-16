# Start Here

This public repository is the cumulative design blueprint and OpenCode handoff for JARVIS. It is separate from the current local implementation workspace and does not replace or modify that workspace.

## Read in order

1. [OpenCode Master Handoff](OPENCODE_MASTER_HANDOFF.md) — complete product intent, locked decisions and non-negotiable boundaries.
2. [Documentation Index](DOCUMENTATION_INDEX.md) — canonical navigation across the complete documentation set.
3. [Master Status](MASTER_STATUS.md) — current completion, blockers and validation state.
4. [Documentation Rules](DOCUMENTATION_RULES.md) — provenance, status, change-control and evidence requirements.
5. [OpenCode Implementation Contract](OPENCODE_IMPLEMENTATION_CONTRACT.md) — mandatory authorization and safe-work rules.
6. [OpenCode First-Run Checklist](OPENCODE_FIRST_RUN_CHECKLIST.md) and [OpenCode Read Order](OPENCODE_READ_ORDER.md).
7. [Master Capability Registry](MASTER_CAPABILITY_REGISTRY.md), product foundation, master architecture, accepted ADRs, subsystem specifications, capability dossiers, schemas, tests and validation reports.
8. [Authority Tree and Sequence Reconciliation](AUTHORITY_TREE_AND_SEQUENCE_RECONCILIATION.md) — recorded duplicate-prefix and gate-sequence conflicts; no renumbering or roadmap selection is implied.

## Authority order

Explicit user-approved decisions; accepted/locked ADRs and security/governance invariants; product requirements and master architecture; subsystem contracts; roadmaps and proposals; labelled historical/reconstructed notes. Record unresolved conflicts in the Open Decisions Register. Preserve historical status distinctions.

## Important authorization boundary

No document in this repository grants implementation, deployment, spending, external data transfer, dependency installation, connector activation, credential access or permission-change authority. Obtain separate explicit approval for the exact work package and action class. Design approval, implementation approval and operational approval are distinct and non-transitive.

## Local workspace and documentation repository

The public GitHub repository is the canonical cumulative JARVIS repository. The current local implementation workspace remains separate and is not modified by documentation work. Public visibility and continuous feature-branch delivery are governed by ADR-0019; the historical private-repository boundary in ADR-0015 is superseded for visibility, identity, repository structure and documentation/schema/test CI. The security exclusions, no-deployment boundary, and separate implementation authorization remain in force. Do not place credentials, personal data, host incident evidence or unreviewed sensitive material in this public repository.

## Host safety and P3 gate

Host-security remediation, P3 and Windows Sandbox readiness are separate from documentation work. Do not infer host clearance from this repository. Follow the separate host-validation report and explicit user approvals before resuming blocked local operations.

## Provenance and current reconciliation

Historical Batch 01–08 archives are inventoried in 90_SOURCE_ARCHIVES. Authored integrations and reconstructions are not represented as verbatim originals. Batch 01 paragraph-level reconciliation is tracked in SOURCE_TO_CANONICAL_CROSSWALK.md and the Batch Completion Reports. As of Batch 71, all 598/598 Batch 01 Markdown blocks have explicit dispositions, and the original JSON manifest passed field-by-field verification (11/11 file records). Registered Batch 01–08 source reconciliation is complete; independent final-release validation remains open. This does not constitute final repository release approval.

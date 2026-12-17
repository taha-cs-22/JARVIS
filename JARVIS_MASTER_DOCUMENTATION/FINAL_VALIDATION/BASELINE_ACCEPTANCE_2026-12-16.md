# Baseline Acceptance — Repaired Documentation Baseline Candidate B1

**Record ID:** BDR-2026-12-16-01  
**Date:** 2026-12-16  
**Decision owner:** Repository owner (directive of 2026-12-16)  
**Status:** Owner decisions D1 and D2 recorded. B1 is a documentation baseline candidate, not a release and not implementation authorization.  
**Related:** PR #1, PR #2, repair commit `cfb566d`, exclusion commit `5f3987c`.

**2026-12-17 remediation note:** Current-state statements below were updated for repository rename completion, Draft PR #2 delivery, the 446/445 remediated inventory and the added documentation validation workflow. Original dated decisions D1/D2 and historical count tables are preserved.

## 1. Verified inputs

| Item | Verified value |
|---|---|
| Repair branch | `docs/baseline-repair-2026-12-13` |
| Repair commit | `cfb566de3357332e5adfcb28cf16a91c9b9a5322` |
| Repair parent | `85da87c234fba31e728c80da1864b5db9c853019` |
| Repair tree | `5f392d539e1bb9445b7b0a0bf5f0833c0f67b29f` |
| Repair diff | 21 files, `+264/-247` |
| B1 branch | `docs/baseline-acceptance-2026-12-16` |
| B1 commit | `5f3987cbb657c33cd004efd211af1e0649f57582` |
| B1 tree | `6894c135efbdcccf23b18aedaf915b499ab85d8d` |
| B1 parent | `cfb566de3357332e5adfcb28cf16a91c9b9a5322` |
| B1 commit diff | 1 file changed, 78 deletions |
| PR #1 | Open, Draft, unmerged, head `85da87c`, base `22ffd37` |
| Main | `3346a23b3e6d02731d01618884ae5c5a4e02abe4` |

A temporary-index reconstruction of `cfb566d` with the Batch 67 path removed produced tree `6894c135efbdcccf23b18aedaf915b499ab85d8d`, exactly matching B1's tree. `git diff --name-status cfb566d 5f3987c` returns only the Batch 67 deletion.

## 2. Counter reconciliation

The earlier assessment reported a GitHub/local discrepancy. It was a same-commit alignment error, not a GitHub calculation error.

| Source | Commit compared | Files | Additions | Deletions |
|---|---|---:|---:|---:|
| GitHub PR #1 API | `85da87c` | 127 | 15,583 | 646 |
| Local `git diff 3346a23...85da87c` | `85da87c` | 127 | 15,583 | 646 |
| Local `git diff 3346a23...cfb566d` | `cfb566d` | 127 | 15,615 | 661 |
| B1 after exclusion | `5f3987c` | 126 | 15,537 | 661 |

The PR head and repair head differ by the net effect of the 21-file repair commit. GitHub and local Git agree exactly when the same commit is compared.

## 3. Batch 67 exclusion

**Path:** `JARVIS_MASTER_DOCUMENTATION/BATCH_COMPLETION_REPORTS/BATCH_67_BATCH01_ARCHITECTURE_PRINCIPLES_PARAGRAPH_RECONCILIATION.md`

| Revision | Blob size | SHA-256 | State |
|---|---:|---|---|
| `73767d3` | 8,461 bytes | `ec20c6ee5ed72e2e79be2ed7cdf6ea2c87fcf964a98bcdad21e0827907ce5157` | Original addition |
| `3346a23` | absent | — | Reverted as accidental on `main` |
| `85da87c` | 6,281 bytes | `54aea6870d6e5a06d1b0ef9b5b3406a4a3a3d7f07599e9525dd5ee8014e2f3d7` | PR #1 variant |
| `cfb566d` | 6,281 bytes | `54aea6870d6e5a06d1b0ef9b5b3406a4a3a3d7f07599e9525dd5ee8014e2f3d7` | Unchanged by repair |
| `5f3987c` | absent | — | Excluded from B1 by forward commit |

**Decision D1:** Exclude the Batch 67 PR variant from the accepted baseline. `main` reverted the original addition as accidental; PR #1 re-added a materially different variant (31 insertions / 32 deletions relative to the original). Retaining it would reintroduce a document the base branch rejected.

**Method:** A forward deletion commit removes the file from B1. No history is rewritten. Both historical variants remain retrievable at `73767d3` and `85da87c`, and byte-for-byte copies are preserved in the external program evidence pack, including the original and PR-head SHA-256 values above.

## 4. Baseline candidate B1

**Decision D2:** Accept `cfb566d` as the repaired documentation baseline candidate, subject to the Batch 67 exclusion and the identity/manifest work in the follow-up phases. This is not a release, not a Gate 0 pass, and not implementation authorization.

| Count | PR #1 head | Repair head | B1 |
|---|---:|---:|---:|
| Files changed vs `main` | 127 | 127 | 126 |
| Insertions vs `main` | 15,583 | 15,615 | 15,537 |
| Deletions vs `main` | 646 | 661 | 661 |
| Tracked files | 442 | 442 | 441 |
| Integrity entries after regeneration | 441 | 441 | 440 |

The B1 tree does not itself include the Phase 2 governance documents (ADR-0019, the authority-tree reconciliation, or this record's repository copy). Phase 2 added them and Phase 3 regenerated the manifests for a 444-file tree (444/443). The 2026-12-17 remediation added `.github/workflows/documentation-validation.yml` and `scripts/validate_documentation.py` and regenerated the manifests for the 446-file tree: the documentation manifest records 446 and the integrity manifest contains 445 self-excluded entries. The exact integrity baseline commit and tree are recorded in the integrity manifest itself.

## 5. Residual risks and open items

1. **Resolved in Phase 3, refreshed in the 2026-12-17 remediation:** `DOCUMENTATION_MANIFEST.json` and `CURRENT_GIT_BLOB_INTEGRITY_MANIFEST.json` now describe the 446-file remediated tree (`446/445`); the Phase 2/3 `444/443` tree and B1's own `441/440` counts remain historical checkpoints. The integrity manifest records its own baseline commit and tree. This does not make the baseline releasable.
2. Batch 67's historical report is absent from B1. This is intentional; it remains in Git history and in the external evidence pack.
3. PR #1 remains untouched and is not part of B1. The replacement Draft PR is PR #2 (`docs/public-identity-adr-0019`), open and unmerged, carrying B1 in its pushed ancestry.
4. A least-privilege documentation validation workflow is added on 2026-12-17 (hosted run evidence is recorded in the external remediation pack). Branch protection/required-check enforcement, full-history secret scan, host/P3 clearance, backup/restore drill, disk/resource headroom, isolated dependency/project baseline, license decision and owner sign-off remain open. Gate 0 remains blocked.
5. The repository has been renamed to `taha-cs-22/JARVIS` (rename complete). Current-status documents use `taha-cs-22/JARVIS`; historical text and the preserved ADR-0015 decision body retain `JARVIS-Master-Blueprint` as provenance ("renamed from").

## 6. Sign-off

| Decision | Owner direction | Recorded |
|---|---|---|
| D1 — Exclude Batch 67 from accepted baseline | Granted 2026-12-16 | Yes |
| D2 — Accept `cfb566d` as baseline candidate, not release | Granted 2026-12-16 | Yes |
| Release approval | Not granted | No |
| Implementation authorization | Not granted | No |
| PR merge authorization | Not granted | No |

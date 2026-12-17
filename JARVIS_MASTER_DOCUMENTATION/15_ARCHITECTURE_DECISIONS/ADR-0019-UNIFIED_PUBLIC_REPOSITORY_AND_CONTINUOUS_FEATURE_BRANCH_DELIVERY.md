# ADR-0019 — Unified Public Repository and Continuous Feature-Branch Delivery

**Status:** Accepted — owner directive of 2026-12-16.  
**Decision owner:** User (repository owner).  
**Supersedes:** ADR-0015 for repository visibility, hosted identity, the documentation-only hosting boundary, and the blanket prohibition on documentation/CI foundation work. The remaining security, local-workspace, deployment and implementation-authorization boundaries in ADR-0015 continue in force.  
**Implementation authorization:** Repository governance and documentation delivery only. This ADR does not authorize WP-01 code, runtime changes, deployment, external services, spending, host changes or permission changes.  
**Scope:** One public JARVIS repository, its canonical identity, continuous feature-branch delivery, review and CI requirements, merge authority, and the relationship to PR #1.

> **Delivery implementation note (2026-12-17):** The replacement Draft PR is PR #2 (`docs/public-identity-adr-0019`), whose pushed ancestry includes B1 `5f3987c`; the separate local `docs/baseline-acceptance-2026-12-16` branch was not pushed as its own remote branch. This note and the §5 item 3 implementation annotation record implementation of the existing decision; the original decision rationale and status are unchanged.

## 1. Context

JARVIS documentation has been hosted in the existing repository `taha-cs-22/JARVIS-Master-Blueprint`. The owner has decided that the repository is intentionally public and that the canonical repository identity shall be `taha-cs-22/JARVIS`. The rename is a repository rename, not a new repository. A second repository, a `JARVIS-Core` repository, or a documentation/implementation split is not authorized by this decision.

The repository is currently a documentation baseline with no application source tree, no CI, and no accepted implementation baseline. PR #1 is an open, unmerged Draft that carries a large historical documentation delta and must remain untouched during baseline repair. Continuing to treat PR #1 as the delivery path would preserve historical ambiguity and prevent a clean reviewed baseline.

The owner has also authorized continuous GitHub delivery: scoped feature branches, commits, pushes, and Draft pull requests may be used for approved work. That authorization is not permission to push directly to `main`, force-push, rewrite published history, bypass checks, or merge without explicit owner approval.

## 2. Decision

### 2.1 One canonical public repository

1. The canonical repository is `taha-cs-22/JARVIS`, created by renaming the existing `taha-cs-22/JARVIS-Master-Blueprint` repository.
2. Public visibility is intentional and is not an open decision. No new repository and no `JARVIS-Core` repository shall be created.
3. Documentation and implementation shall share the one repository. The existing documentation tree remains at `JARVIS_MASTER_DOCUMENTATION/` until a separate, reviewed migration decision changes it.
4. No bulk move, duplicate authority tree, or competing specification set is authorized by this ADR. Documentation navigation remains governed by `00_START_HERE/DOCUMENTATION_INDEX.md` and the authority order in the OpenCode Implementation Contract.

### 2.2 Continuous feature-branch delivery

1. `main` is the integration branch. Direct commits and direct pushes to `main` are prohibited.
2. Every work package or documentation change uses a dedicated branch named for its scope, for example `feature/wp-01-authority-kernel`, `docs/<topic>`, `fix/<topic>`, or `test/<topic>`.
3. Scoped commits, pushes of feature branches, and creation or update of Draft pull requests are authorized for approved work.
4. A pull request must state its scope, changed paths, tests and evidence, known limitations, skipped checks, and rollback or residual risk. It must not hide failing or skipped tests.
5. Force pushes, deletion of remote branches, rewriting published history, and direct pushes to `main` remain prohibited.
6. PR #1 is not the delivery vehicle for the repaired baseline. It remains open, Draft and untouched until a replacement baseline PR is accepted. It must not be merged. It may be closed as superseded only with separate explicit owner approval after the replacement is integrated.

### 2.3 Review and CI requirements

1. A pull request requires owner review and explicit owner merge approval. Agent review is advisory and cannot satisfy the owner-approval requirement.
2. Required GitHub Actions checks must pass before merge. A failing or skipped required check blocks merge; it must not be bypassed or concealed.
3. CI shall use least-privilege permissions, default to `contents: read`, disable checkout credential persistence where appropriate, and avoid untrusted code execution with write credentials.
4. CI shall cover, as applicable to the repository contents: documentation link and structure validation, JSON and JSON Schema validation, secret scanning, and executable tests. A required aggregate check shall represent the full required set.
5. CI is not operational until a real GitHub Actions run succeeds and the required checks are visible. Documentation claims must not precede that evidence.
6. Merge authority belongs to the repository owner. No agent, model, automation, bot, or delegated reviewer may merge, approve on the owner's behalf, dismiss a required review, or bypass a required check.

### 2.4 Public-content and security boundary

1. Everything committed to a public repository is public. Secrets, credentials, tokens, private keys, personal data, host incident evidence, malware samples, forensic exports, and unreviewed sensitive material must never be committed.
2. The content exclusions and review duties in ADR-0015 remain in force. Public visibility increases the consequence of an accidental commit; it does not relax any exclusion.
3. Public visibility does not authorize publishing installers, model weights, datasets, user data, operational evidence, or third-party material without documented rights.
4. Security findings and incident evidence remain outside the repository unless a separate owner decision explicitly approves a sanitized, reviewed publication.

### 2.5 Repository foundation and implementation boundary

1. Documentation/schema/CI foundation files may be added in separately scoped commits after this ADR: repository instructions, license (only after an explicit owner license decision), security and contribution policies, code ownership, ignore rules, OpenCode permissions, Python project metadata, validation scripts, and CI.
2. Application source, runtime code, tests that imply application functionality, deployment automation, and release automation remain unauthorized until Gate 0 passes, the baseline PR is merged, and the owner explicitly authorizes the work package.
3. This ADR does not move or modify the separate local workspace `D:\Courses\reverse engineering\jarvis-workspace`. It remains protected and untouched until a separate migration decision.
4. No deployment, service installation, Windows service registration, external provider activation, spending, or host-security change is authorized by this ADR.

## 3. Consequences

**Benefits:** one unambiguous public identity; a clean reviewed baseline path independent of PR #1; auditable feature-branch delivery; CI and review controls suitable for a public repository; explicit separation between repository preparation and implementation authorization.

**Costs:** every change must pass through a branch, PR, review and CI; public visibility requires disciplined secret and sensitive-data review; the repository rename and remote updates require coordinated verification; the large historical PR remains open until the replacement baseline is accepted.

**Risks:** accidental publication of sensitive material; branch protection or CI configured incorrectly; confusion between the old and new repository names during the redirect period; treating a green documentation job as implementation evidence. These are mitigated by content review, least-privilege CI, required checks, owner merge authority, explicit non-claims, and preservation of historical evidence.

## 4. Supersession of ADR-0015

ADR-0015 is superseded as follows:

| ADR-0015 element | Status under ADR-0019 |
|---|---|
| Repository remains private | **Superseded.** The repository is intentionally public. |
| Canonical hosted identity is `taha-cs-22/JARVIS-Master-Blueprint` | **Superseded.** Canonical identity is `taha-cs-22/JARVIS` after the rename. |
| Documentation-only hosting boundary; no source tree in the repository | **Superseded for repository structure.** Documentation and implementation share one repository, subject to separate implementation authorization. |
| Blanket prohibition on CI/CD and GitHub Actions | **Superseded for documentation/schema/test CI.** CI is required for the foundation. Deployment and release automation remain unauthorized. |
| Local implementation workspace remains separate and protected | **Retained** for the current program; the separate dirty workspace is not modified or migrated. |
| No secrets, credentials, host incident evidence, private data or malware | **Retained.** |
| No deployment, service activation, host-security change or spending | **Retained.** |
| Documentation approval is not implementation approval | **Retained.** |
| Draft PRs remain unmerged without explicit approval | **Retained.** |

The original ADR-0015 text is preserved unchanged below its dated supersession notice. Its historical status and decision history are not rewritten.

## 5. Relationship to the repaired baseline and PR #1

1. Baseline candidate B1 is commit `5f3987cbb657c33cd004efd211af1e0649f57582` on `docs/baseline-acceptance-2026-12-16`, based on repair commit `cfb566d` with the Batch 67 PR variant excluded by forward commit.
2. B1 is a documentation baseline candidate, not a release and not implementation authorization.
3. A replacement Draft PR from the repaired baseline branch to `main` supersedes PR #1 for review purposes; this was implemented as Draft PR #2 on branch `docs/public-identity-adr-0019`, whose pushed ancestry includes B1. PR #1 remains untouched until the replacement is accepted; it is not merged.
4. Any merge of the baseline PR requires explicit owner approval after required checks pass.
5. Closing PR #1 as superseded requires separate owner approval.

## 6. Acceptance criteria

- The existing repository is renamed to `taha-cs-22/JARVIS`; no second repository exists.
- Public visibility and the new canonical URL are verified.
- Local remotes are updated consistently and remote refs are fetched and verified.
- Branches and PR #1 remain accessible through the rename redirect; PR #1 is not modified or merged.
- `main` is protected against direct pushes, force pushes and deletion before implementation begins.
- Required CI checks are configured and have passed in a real GitHub Actions run.
- No secret, credential, personal data or host incident evidence is present in the public tree.
- Feature-branch delivery, review, merge authority and non-bypass rules are documented and followed.
- No implementation work is claimed or started before Gate 0, baseline integration and explicit WP-01 authorization.

## 7. Revisit conditions

Revisit this ADR only with an explicit owner decision that changes repository identity, visibility, repository split/merge, delivery model, review authority, CI requirements, or public-content boundaries. Record the exact authorization, exclusions and migration consequences before acting.

## 8. Related documents

- `15_ARCHITECTURE_DECISIONS/ADR-0015-LOCAL_DEVELOPMENT_AND_DOCUMENTATION_REPOSITORY_BOUNDARY.md`
- `00_START_HERE/AUTHORITY_TREE_AND_SEQUENCE_RECONCILIATION.md`
- `00_START_HERE/OPENCODE_MASTER_HANDOFF.md`
- `00_START_HERE/OPENCODE_IMPLEMENTATION_CONTRACT.md`
- `FINAL_VALIDATION/BASELINE_ACCEPTANCE_2026-12-16.md`
- `FINAL_VALIDATION/RELEASE_MANIFEST.md`

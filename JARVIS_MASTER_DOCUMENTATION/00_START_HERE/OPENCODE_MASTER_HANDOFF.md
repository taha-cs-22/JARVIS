# JARVIS Master Handoff for OpenCode

**Document ID:** JARVIS-HANDOFF-MASTER-001  
**Status:** Authoritative orientation and implementation guardrail.  
**Product design:** Approved baseline, subject to explicit ADRs and open decisions.  
**Implementation authorization:** NONE granted by this document or by documentation completion.

## Current repository and baseline status — 2026-12-17

- Canonical repository identity: public `taha-cs-22/JARVIS` (renamed from `taha-cs-22/JARVIS-Master-Blueprint`; rename complete; no second repository). Public visibility and continuous feature-branch delivery are governed by ADR-0019.
- Baseline candidate B1: commit `5f3987cbb657c33cd004efd211af1e0649f57582` (created on local branch `docs/baseline-acceptance-2026-12-16` and carried in Draft PR #2's branch `docs/public-identity-adr-0019`), based on repair commit `cfb566d` with the Batch 67 PR variant excluded by forward commit. B1 is a documentation candidate, not a release and not implementation authorization.
- B1 is pushed as an ancestor of open Draft PR #2; it is not merged, not a release and not implementation authorization. The separate local `docs/baseline-acceptance-2026-12-16` branch itself has not been pushed as its own remote branch.
- PR #1 remains open, Draft and unmerged at `85da87c`. It is untouched and is not the baseline delivery path. Draft PR #2 (`docs/public-identity-adr-0019`) supersedes PR #1 for review; PR #1 is not merged.
- A least-privilege documentation validation workflow and script were added on 2026-12-17; hosted run evidence is recorded in the external remediation pack. Branch protection/ruleset and required-check enforcement on `main` remain pending owner approval. Gate 0 remains blocked; no implementation is authorized.
- The documentation tree remains at `JARVIS_MASTER_DOCUMENTATION/`; no bulk move or duplicate authority tree is authorized. See `AUTHORITY_TREE_AND_SEQUENCE_RECONCILIATION.md` for unresolved directory-prefix and gate-sequence conflicts.

## 1. What JARVIS is
JARVIS is a premium, local-first, personal desktop intelligent operations platform / personal intelligent OS. It is not a generic chatbot, typed-prompt-first web app, static dashboard, or autonomous agent swarm. It is a persistent voice-first partner that helps the user think, learn, research, design, build, coordinate and operate complex projects through natural conversation and governed specialist capabilities.

The product's visual civilization metaphor represents the underlying system. It must not become an independent authority or a decorative fiction disconnected from real runtime state.

## 2. Primary interaction
- Voice-first, natural conversational interaction. Typing remains a fallback and accessibility path.
- Egyptian Arabic is first-class, with adaptive Arabic/English technical code-switching and cinematic-but-clear delivery. Optional speaker recognition/voice identity is documented separately but is not approved or locked; keep it disabled unless the user explicitly decides otherwise.
- Local wake-word is approved.
- One coherent JARVIS identity and default persona/voice first. Future personas must not split core identity, memory authority or permissions.
- Conversation distinguishes discussion, clarification, planning, proposal, approval, execution and verified completion.
- JARVIS asks useful clarifying questions, co-plans, challenges unsupported assumptions and communicates uncertainty.

## 3. Locked experience decisions
### Visibility modes — do not change
1. **Immersive:** large central purple holographic Energy Core.
2. **Compact:** small floating circular Energy Core in a screen corner.
3. **Hidden:** no visible UI while authorized background runtime and local wake-word continue; never auto-open the UI.

### Adaptive presentation — separate dimension
Energy Core Mode, Holographic Avatar Mode (inspired by the user's supplied Lisa reference), and Hybrid Mode may adaptively switch according to context, activity, attention, accessibility, user override and resource constraints. This changes presentation only. It must never change identity, persona, voice, memory, permissions, autonomy, approval policy or runtime authority.

### Idea Workspace
Optional split-screen collaboration: JARVIS conversation/voice on one side; a dynamic visual model of the idea/project on the other. Add/edit/compare/refine with versioning and provenance. Material changes invalidate prior approval. Work-package creation requires explicit user approval; execution then follows normal action gates.

## 4. JARVIS City and civilization
“Show work” opens JARVIS City, not a generic command center. City is a read-model/projection of registered runtime entities, capabilities, agents, missions, projects, resources, events, relationships and history. It is not a source of truth, orchestrator, policy engine or execution authority.

Approved City design:
- Infinite logical scale; hybrid urban planning; hybrid city personality.
- 12 principal districts plus JVC-∞ Expansion Frontier.
- Surface City, Subterranean Network, Sky/Orbital Layer.
- Physical, Neural, Knowledge, Trust and Mission transit.
- Buildings have purpose, owner/director, workforce, facilities, connections, governance, resources, performance, memory/history and lifecycle.
- Day/night/weather/activity, agent population, economy/resources, archives/history, construction/expansion, connected worlds, events/missions and multi-scale views.
- Unknown Vault, Possibility Observatory, Nexus and Regeneration Complex.
- Visual activity must be grounded in authoritative runtime evidence; no fabricated agents, progress or health.

Read the canonical district directory, all district blueprints and all 14 building blueprint files. Read ADR-0001 through ADR-0019 and the historical 21-decision ADR crosswalk. ADR-0019 governs the current public repository identity and delivery model; ADR-0015 is retained as the superseded historical boundary. All 43 original Batch 01 requirement IDs have a separate historical requirement crosswalk; original FR/NFR ID families remain in the detailed requirements. The district directory was reconciled with JVC-04 Civilization and JVC-11 Living Systems detailed blueprints.

## 5. System architecture and capabilities
Architecture is organized around Intelligence, Civilization, Operations, Experience, Governance and Infrastructure. Shared services include identity/access, policy, approval/action gate, event bus, workflow/mission engine, resource scheduler, model gateway, tool registry, knowledge graph, memory, audit, observability, notification, backup/recovery, evaluation and capability lifecycle.

The approved-for-exploration JARVIS Digital Industries overlay includes JARVIS Core, Virtual Universe (City/Labs/Factories/Companies/Markets), Digital Factories, Innovation Engine, Simulation & Testing, Knowledge & Asset System, Universal Product Genesis, Cross-Factory Collaboration and Digital Twin of Everything. Device & Invention Factory is a proposed JVC-02 complex with no canonical building ID yet; these concepts do not authorize purchases, manufacturing, physical actuation or external commerce.

The 27 canonical capability dossiers (CAP-001..CAP-027) cover conversation, voice/presence, Civilization OS/City, agents, knowledge graph, digital twins, threat protection, Personal OS, Venture Studio, Engineering Lab, strategic foresight, digital legacy, device ecosystem, knowledge verification, decision intelligence, what-if, attention, data sovereignty, evidence provenance, temporal intelligence, reality branches, systemic risk, personal mastery, context continuity, capability lifecycle, accessibility and Meta-Architecture.

Professional-domain intelligence initially covers defensive cybersecurity, software engineering, AI/ML, cloud/infrastructure/systems, business/entrepreneurship/monetization and research/science. Each domain requires curricula, skills, tools, safe labs, datasets/references, projects, benchmarks and evaluation evidence.

## 6. Autonomy and governance — non-negotiable
Default autonomy is **Suggest**. JARVIS may research, analyze, discover, challenge, simulate and propose within permitted scope. Explicit, scoped human approval is required before implementation, delegation, external writes, deployment, purchases, publication, permission changes or consequential actions.

Approval binds exact proposal version, action, target, scope, data classes, tools/agents, external destinations, budget and validity. Material changes invalidate approval. Silence, inferred intent, enthusiasm, model confidence, memory and agent consensus are not approval. Fail closed if identity, policy, approval, scope, budget or audit is unavailable.

Continuous evolution is Observe → Discover → Challenge/Simulate → Propose → Human Approval → Execute → Evaluate/Learn. Meta-Architecture may discover and propose changes but cannot self-authorize policy, identity, permission, trust-root, audit or autonomy changes.

## 7. Runtime and infrastructure decisions
- Approved startup: per-user Scheduled Task after logon, 20-second delay accepted; no pre-logon runtime.
- Runtime starts in background; Desktop UI does not auto-open.
- Runtime and UI have separate lifecycles; UI attaches/reconnects to one existing runtime; no duplicate process/state owner.
- Existing DODAIOS Desktop shell is the preferred reuse baseline: preserve proven window lifecycle, Windows integration, settings, events, notifications, hotkeys and backend connectivity where audit confirms fit; replace only the chat UI as intended. Do not modify DODAIOS before baseline, dependency and architecture audit. After P3 safety/acceptance, perform a dedicated Desktop Reuse & Transformation Audit.
- Local-first/privacy-first. Prefer low-cost/free options initially. No paid provider, subscription, cloud deployment, model download or external account is selected by implication.
- Hindsight client adapter and deterministic mock first; real backend deferred.
- Candidate technologies are candidates only; benchmark license, security, privacy, Windows compatibility, resource footprint, cost and exit strategy before proposing adoption.

Current target hardware was previously reported as an HP EliteBook 745 G6 with Ryzen 5 PRO 3500U, integrated AMD Vega graphics, about 14 GB RAM and no NVIDIA GPU. Treat this as a planning baseline only; verify the actual machine and current Windows version/build before implementation (historical reports differ). Never assume CUDA/high VRAM. Keep workloads bounded and prefer D: where appropriate if confirmed. Free hosted model APIs, including NVIDIA-hosted options, may be evaluated through the provider gateway but are not selected.

## 8. Current implementation and host gate
This repository is a design/documentation baseline. It does not authorize source changes, dependency installation, deployment, service activation, spending, external data transfer or permission changes.

P3 acceptance is incomplete. A separate host security validation gate remains open following a reported security incident. Do not resume P3 or Windows Sandbox operations until the owner has reviewed the separate read-only validation report and explicitly approved resumption. Incident evidence and malware samples are intentionally kept outside this documentation repository.

## 9. Mandatory reading
Read `00_START_HERE/OPENCODE_IMPLEMENTATION_CONTRACT.md` and `OPENCODE_READ_ORDER.md` in full. Also read `90_SOURCE_ARCHIVES/SOURCE_ARCHIVE_REGISTER.md`, `SOURCE_TO_CANONICAL_CROSSWALK.md`, `18_REQUIREMENT_TRACEABILITY/HISTORICAL_BATCH_01_REQUIREMENT_ID_CROSSWALK.md` and `HISTORICAL_BATCH_01_ADR_CROSSWALK.md` to distinguish historical source, canonical integration and superseded material. Read all 27 capability dossiers, all 12 district blueprints plus Frontier, all 14 building blueprint files, relevant subsystem specifications, all 47 JSON Schemas, diagrams, acceptance criteria, ADRs, open decisions and final validation reports. Do not infer requirements from filenames or summaries.

## 10. Required workflow before any implementation
1. Complete the read-only P0 baseline: branch/working tree, repository and module inventory, dependencies/licenses, tests/build baseline, runtime/data/API/event maps, security/permissions, host/hardware/resource state, and a requirements-to-code matrix for every approved requirement.
2. Identify the authoritative requirement, ADR, capability, schema and acceptance evidence.
3. Produce a scoped work package with objective, exact files/modules, exclusions, current-code evidence, reuse plan, dependencies, data classes, tools, permission ceiling, resource/cost budget, acceptance tests, rollback and stop conditions.
4. Obtain explicit approval for that exact work package and action class.
5. Work in isolated bounded changes; preserve user work; do not install or deploy beyond approval.
6. Run focused and required integration/security/performance/accessibility/recovery tests.
7. Report exact commands, selections, results, skips, failures, evidence, limitations and risks.
8. Update ADRs, status, manifest, changelog, traceability and acceptance evidence.

OpenCode should continue through already-authorized read-only and documentation phases without unnecessary pauses. A completed phase advances to the next authorized phase unless a blocker or human decision is required. P0 does not authorize code changes; after P0, wait for approval of the exact work package.

## 11. Conflict and stop rules
Use authority order: explicit user decisions → locked ADRs and governance invariants → product requirements/master architecture → subsystem contracts → roadmap/proposals → historical notes. Record conflicts; do not silently resolve them. Stop for security findings, host uncertainty, missing approval, unplanned cost/network, destructive action, resource breach, policy/audit failure or proposed change to a locked decision.

## 12. Source of truth
The public GitHub repository `taha-cs-22/JARVIS` (renamed from `taha-cs-22/JARVIS-Master-Blueprint`; rename complete) is the cumulative documentation source of truth. Historical source archives are registered separately. Newly authored/reconstructed content must be labeled as such and never represented as verbatim historical text. Registered Batch 01–08 source reconciliation is complete: Batch 01–06 source blocks have explicit dispositions; Batch 07–08 ten Markdown source documents were manually compared in full with substantive content preserved and formatting/serialization differences only (byte identity is not claimed). The eleven Batch 02 owner-decision items were resolved by the owner closures of OD-031 (2026-12-04) and OD-032 (2026-12-05). Full-repository Markdown link/anchor validation, JSON parsing and 47/47 Draft 2020-12 meta-schema validation pass and are automated in the 2026-12-17 documentation validation workflow. Final release still requires requirement/ID/acceptance traceability, dependency/contradiction checks, schema instance tests, API/event compatibility, benchmark/license/consent review, reproducible snapshot and human review.

## 13. Current documentation branch and provenance status — 2026-12-03

- Canonical hosted repository at this 2026-12-03 checkpoint: private `taha-cs-22/JARVIS-Master-Blueprint`. Current identity is public `taha-cs-22/JARVIS` (renamed from `taha-cs-22/JARVIS-Master-Blueprint`; rename complete); see the 2026-12-17 status section and ADR-0019.
- Working branch at this 2026-12-03 checkpoint: `docs/adr-expansion-2026-12-03`; PR #1 is Draft and unmerged. The default `main` content tree remains identical to the PR base; all active documentation work is on the feature branch.
- Working-branch inventory at this checkpoint: 427 tracked files; the Git blob integrity inventory then contained 426 entries and excluded its own entry. The repair head `cfb566d` later reached 442 tracked files / 441 integrity entries. Baseline candidate B1 (`5f3987c`) has 441 tracked files after the Batch 67 exclusion; Phase 2 added three governance documents and Phase 3 regenerated the manifests at 444 tracked files / 443 self-excluded entries. The 2026-12-17 remediation added the validation workflow/script and refreshed the manifests to 446 tracked files / 445 self-excluded entries. The recursive tree was not truncated; the comparisons reported zero missing, mismatched or unlisted entries.
- Batch 56 expanded ADR-0010, ADR-0012, ADR-0014 and ADR-0015. ADR-0015 is now superseded by ADR-0019 (2026-12-16); preserve its historical text and original status. ADR-0010 remains Proposed and ADR-0012/ADR-0014 remain Baseline. Do not treat these expansions as implementation authorization.
- All ten ZIP copies in the historical archive register passed size, SHA-256, entry-count and unique-path checks. The two large Batch 07 cumulative copies are byte-identical.
- A Git-blob comparison found all ten Batch 07–08 Markdown files byte-different from their original ZIP members. Manual full-text comparison of all ten confirmed substantive content preservation; observed differences are Markdown formatting/serialization only. Content reconciliation is complete for these ten documents, but byte identity is not claimed. Batch 01–06 source-block accounting is complete with per-batch disposition reports; Batch 03 totals 311 distinct blocks including its separate 13-block index version. Batch 01–06 deduplicated inventory totals 2,407/2,407 blocks. Registered Batch 01–08 source reconciliation is complete; OD-031 and OD-032 are CLOSED owner decisions (2026-12-04 and 2026-12-05).
- Keep original ZIPs as historical evidence. Do not silently overwrite, discard or reinterpret original decisions.
- Host-security remediation is a separate local-machine workflow. Do not place its reports, malware samples, forensic evidence or credentials in this repository. P3 and Windows Sandbox remain blocked until the user reviews the separate host-security result and explicitly approves resumption.
- The documentation release is not final. Passed checks include independent Draft 2020-12 meta-schema validation (47/47) and the 2026-12-17 local documentation validation of JSON parsing, documentation/integrity manifests and relative Markdown links/anchors. Open gates include ID/requirement/acceptance/dependency/contradiction checks, positive/negative JSON Schema instance fixtures and reference/business-rule checks, API/event compatibility, specialist benchmark/reference and license/consent review, reproducible final snapshot and human release approval. OD-031 and OD-032 are CLOSED.


## Batch 57 source reconciliation update

The Batch 01–06 archive inventory baseline is recorded in `90_SOURCE_ARCHIVES/BATCH_01_06_SOURCE_INVENTORY_BASELINE.md`. At this historical Batch 57 checkpoint, six registered ZIPs were reverified; the deduplicated set contains 78 unique Markdown members and six JSON manifests (2,407 raw paragraph blocks / 63,661 whitespace-delimited words). Batch 01 identifier checks covered 43 historical JARVIS-REQ IDs, 67 FR IDs, 46 NFR IDs and 21 historical ADR decisions. These were inventory/identifier checks only at the time. Registered Batch 01–08 source reconciliation is now complete: Batch 01–06 account for 2,407/2,407 distinct blocks, and Batch 07–08 ten Markdown documents were content-reconciled (formatting/serialization differences only; byte identity is not claimed).


## Batch 71 — Batch 01 source reconciliation closure

Batch 01's 11 Markdown source members (598 non-empty blocks) now have explicit dispositions across Batches 61–71. The original JSON manifest was verified field-by-field against all 11 ZIP members. Batch 01 is closed for source reconciliation only; at this historical checkpoint Batch 02–06 remained open. Registered Batch 01–08 source reconciliation is now complete; the repository is not released and independent validation gates remain open.


## Batch 90 — Current handoff and source-reconciliation status

- Registered Batch 01–08 source reconciliation is complete. Batch 01–06 source blocks have explicit dispositions and archive/manifest evidence; Batch 07–08 ten Markdown source documents were manually compared in full, with substantive content preserved and formatting/serialization differences only.
- Batch 03 totals 311 distinct source blocks (298 new specifications + 13-block cumulative index version). Batch 01–06 totals 2,407/2,407 distinct source blocks.
- OD-031 (JVC-00 Central Citadel district-count interpretation) and OD-032 (building ID versus navigational path/alias semantics) are CLOSED owner decisions (2026-12-04 and 2026-12-05). Preserve all existing IDs and do not perform bulk renaming/reclassification.
- Historical working-branch inventory recorded at the 2026-12-16 repair checkpoint: 442 tracked files / 441 Git blob integrity entries at HEAD `85da87c`; the 21-file repair edits were not yet reflected at that checkpoint. Baseline candidate B1 (`5f3987c`) has 441 tracked files after the Batch 67 exclusion. Phase 2 added three governance documents; Phase 3 regenerated the manifests at 444 tracked files / 443 self-excluded entries, with the exact integrity baseline recorded in the manifest itself. The 2026-12-17 remediation refreshed the manifests for the 446-file tree / 445 self-excluded entries.
- 47/47 JSON Schemas passed independent Draft 2020-12 meta-schema validation in addition to JSON parsing and bounded static structural checks; positive/negative instance, business-rule, compatibility and migration validation remain open. Seven key navigation documents passed a local relative-target smoke check at that checkpoint; the 2026-12-17 remediation adds full-repository relative Markdown link/anchor and explicit internal path validation to the documentation workflow.
- The repository remains a design/documentation baseline. No implementation is authorized. Host security/P3/Windows Sandbox are separate and remain blocked pending the user's review and explicit approval of the local readiness report.

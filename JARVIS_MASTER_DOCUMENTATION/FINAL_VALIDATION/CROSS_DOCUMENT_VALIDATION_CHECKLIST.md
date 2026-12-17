# Cross-Document Validation Checklist

**Status:** Required final validation procedure; not yet fully executed. Relative Markdown link/anchor, manifest and integrity automation was added on 2026-12-17; semantic, instance-fixture, compatibility and human release checks remain open.

## Identity and naming
- [ ] Unique capability IDs and canonical names.
- [ ] District, neighborhood, building, facility, service, and event IDs resolve.
- [ ] Building shorthand aliases normalize to canonical JVC-XX-BNN IDs.
- [ ] ADR IDs and status values are unique and consistent.

## Requirement traceability
- [ ] Every PRD/FR/NFR maps to a capability owner and design file.
- [ ] Every capability maps to interfaces, dependencies, data classes, permissions, resources, lifecycle, failure behavior, and tests.
- [ ] Every accepted ADR maps to affected requirements and components.
- [ ] No test is described as passing without an execution record.

## Architecture consistency
- [ ] One owner per authoritative service and data store.
- [ ] No circular critical synchronous dependencies.
- [ ] UI, City, memory, agents, and models cannot bypass policy/approval/action gate.
- [ ] Simulation and reality branches cannot mutate production.
- [ ] Presentation changes cannot alter identity or authority.

## Security and privacy
- [ ] Every external transfer has data classification, destination, scope, and policy.
- [ ] Secrets and incident evidence are excluded from documentation/repository.
- [ ] Retention/export/deletion semantics align across memory, artifacts, logs, backups, and connectors.
- [ ] Device handoff does not transfer credentials or approval authority.

## Contracts and diagrams
- [ ] JSON Schemas pass meta-schema validation and positive/negative instance tests.
- [ ] API/event versions and compatibility are explicit.
- [ ] Sequence diagrams include failure, cancellation, timeout, and recovery paths.
- [ ] Every diagram is labeled intended design, not implementation evidence.

## Repository integrity
- [ ] Markdown links resolve.
- [ ] Manifest counts match Git tree.
- [ ] Per-file checksums are generated and verified.
- [x] Source archive provenance and reconciliation state are accurate for registered Batch 01–08 material; Batch 01–06 source blocks dispositioned, Batch 07–08 ten Markdown documents manually content-reconciled (formatting-only differences; byte identity not claimed).
- [ ] Release manifest and completeness report match actual repository state.

## Final release
- [ ] All open decisions are resolved or explicitly accepted as deferred.
- [ ] Human owner reviews the final report and approves release declaration.
- [ ] Documentation-only status remains distinct from implementation authorization.

## Partial verification completed (Batch 56; not full sign-off)

- [x] Archive register: all ten registered ZIP copies matched size, SHA-256 and entry count; unique internal paths verified.
- [x] Batch 07–08 source content: all ten Markdown documents manually compared with original ZIP members; substantive content preserved, formatting/serialization differences only. Byte identity is not claimed.
- [x] Expanded ADR references: 14/14 direct document targets resolved on the working branch.
- [x] JSON Schema basic static scan: 47/47 parse; Draft 2020-12; unique non-empty IDs; no reference keywords; basic recursive type/enum/required-properties/pattern checks reported no issues. Independent Draft 2020-12 meta-schema validation subsequently passed 47/47; positive/negative instance fixtures, cross-field/business-rule, compatibility and migration tests remain open.
- [x] Documentation-only scope and host-evidence exclusion preserved in the working branch/PR.

These completed checks do not complete the broader categories above. All unchecked repository-wide, compatibility, architecture, security, traceability and release checks remain mandatory.


## Batch 57 — source inventory evidence

- [x] Six registered Batch 01–06 ZIPs reverified for byte size, entry count and SHA-256.
- [x] Cumulative archive members deduplicated by exact content hash; 78 unique Markdown files and six unique JSON manifests inventoried.
- [x] Raw source review volume recorded: 2,407 non-empty Markdown blocks and 63,661 whitespace-delimited words.
- [x] Map every registered Batch 01–08 source paragraph/decision to a canonical destination or explicit owner-decision disposition; see Batches 59–89 and archive crosswalk.
- [x] Record preserved, superseded, rejected, duplicate and unresolved dispositions with provenance for registered Batch 01–08 source set; at this Batch 57 checkpoint OD-031/OD-032 remained explicitly unresolved and were subsequently CLOSED by owner approval on 2026-12-04 and 2026-12-05.
- [ ] Resolve conflicts and verify no material requirement or decision was silently dropped.

Inventory evidence is recorded in `90_SOURCE_ARCHIVES/BATCH_01_06_SOURCE_INVENTORY_BASELINE.md`. The checked inventory items do not mark the unchecked semantic reconciliation items as complete.


## Batch 90 source reconciliation closure

- [x] Registered Batch 01–06 source blocks have per-batch completion reports and archive/manifest verification.
- [x] Ten Batch 07–08 Markdown source documents were manually content-reconciled; substantive content preserved with formatting/serialization differences only. Byte identity is not claimed.
- [x] At this Batch 90 checkpoint OD-031/OD-032 were explicitly tracked owner decisions; both were subsequently CLOSED by owner approval (2026-12-04 and 2026-12-05). Existing IDs and taxonomy are preserved; no automatic renumbering or migration.
- [x] Full-repository relative Markdown link/anchor and explicit internal path scan automated in the 2026-12-17 validation workflow (9 documented historical/excluded inline references excepted; external-link and semantic checks remain open).
- [ ] Global stable-ID and requirement-to-acceptance traceability validation.
- [ ] Dependency-cycle, duplicate-authority and semantic contradiction review.
- [x] Independent JSON Schema Draft 2020-12 meta-schema validation: 47/47 passed.
- [ ] Positive/negative instance fixtures and cross-field/business-rule tests.
- [ ] Specialist reference/benchmark and license/consent review.
- [ ] Reproducible final snapshot and human release approval.


## Batch 90 — historical source closure (not final release sign-off)

- [x] Batch 01–06: 2,407/2,407 distinct source blocks have explicit dispositions; Batch 03 includes its distinct 13-block updated Documentation Index version.
- [x] Batch 07–08: ten source Markdown documents manually compared in full; substantive content preserved, formatting/serialization differences only; byte identity not claimed.
- [x] Archive identities, manifests, source crosswalks and per-batch completion reports are linked from the current branch.
- [x] OD-031 and OD-032 are CLOSED by owner approval (2026-12-04 and 2026-12-05); existing IDs and taxonomy were preserved and no renumbering or migration occurred.
- [ ] Complete requirement/ID/acceptance traceability, dependency-cycle and semantic contradiction checks (relative Markdown links/anchors and explicit internal paths pass in the 2026-12-17 validation workflow).
- [x] Independent JSON Schema Draft 2020-12 meta-schema validation: 47/47 passed.
- [ ] Complete positive/negative instance and cross-field/business-rule tests, API/event consumer compatibility, benchmark/reference fixtures, license/consent review and final human release approval.


- [x] Distinct Batch 03 Documentation Index source version reconciled: 13/13 blocks; Batch 03 total 311/311 distinct blocks.


## Finalization audit addendum — 2026-12-04 (historical checkpoint)

### Verified on the working branch at this checkpoint
- Recursive Git tree at this 2026-12-04 checkpoint: 429 tracked blobs; not truncated. Later inventories superseded this checkpoint: 442/441 (historical PR #1 head), 444/443 (Phase 2/3), and 446/445 (2026-12-17 remediation manifests).
- Structural counts: 27 capability dossiers, 87 building registry entries, 14 grouped building-blueprint files, 47 JSON Schemas, six domain playbooks and six tool catalogs.
- All 27 capability dossiers were inspected at heading/structure level; each contains a dedicated Acceptance section. This does not establish implementation or test completion.
- All 14 grouped building-blueprint files were inspected. Coverage is uneven: several districts provide per-building purpose/controls/acceptance prose, while a number of entries omit mandatory standard fields such as accountable owner, explicit facilities/interfaces, data classes/permissions, resource envelope, dependencies, lifecycle/health source and failure/recovery behavior. OD-014 remains OPEN.
- The canonical building catalog contains 87 IDs in district-scoped form. Do not treat catalog presence as operational existence or acceptance evidence.
- Traceability baseline contains 35 REQ rows with design mapping and verification descriptions; component IDs, exact test IDs, evidence artifact references and human acceptance are not complete.
- The top-level Master Status inconsistency about Batch 06 / historical reconciliation was corrected. Registered Batch 01–08 source reconciliation remains closed; this does not close independent validation.

### Not run / not proven by this 2026-12-04 audit
- Full-repository Markdown link and anchor validation.
- Global uniqueness and cross-reference checks for every requirement, capability, district, neighborhood, building, facility, service and event ID.
- Complete dependency-cycle, duplicate authoritative ownership, semantic contradiction and authority-boundary scan.
- Official JSON Schema Draft 2020-12 meta-schema validation (subsequently passed independently 47/47); positive/negative instances; cross-field, policy, compatibility and migration tests.
- API/event consumer compatibility and migration tests.
- Per-building completion against every mandatory standard field.
- Licensed reference-by-reference verification and held-out benchmark execution.
- Target-hardware measurements, host security clearance, P3/Sandbox approval or implementation readiness.

### Decision and release state
At this 2026-12-04 audit checkpoint, OD-031 and OD-032 were recorded as open pending owner decisions; OD-031 was subsequently CLOSED on 2026-12-04 and OD-032 on 2026-12-05 (current closed status is recorded in the later sections below). Existing IDs and taxonomy are preserved; no renumbering or migration was performed. PR #1 remains Draft and unmerged. Release remains NOT FINAL / NOT RELEASED.


## 2026-12-04 building decomposition follow-up
- [x] Every catalog building has one normalized source-backed record: 87/87.
- [x] All 87 records match their source blueprint section and catalog name; zero missing sections or name mismatches.
- [x] Existing canonical IDs preserved; no renumbering or migration.
- [ ] Complete owner-backed service/facility mappings, workforce, data classes, permissions, resources, typed dependencies, health, failure/recovery and test evidence. OD-014 remains open.
- [x] OD-032 owner decision recorded and closed; preserve canonical IDs and verify aliases individually before use.

## Current owner and release state
OD-031 and OD-032 are CLOSED by owner approvals (2026-12-04 and 2026-12-05). PR #1 remains Draft/open/unmerged. Release remains NOT FINAL / NOT RELEASED.


## OD-032 owner decision closure — 2026-12-05
- [x] Owner-approved canonical building identity rule recorded in OD-032_DECISION_RECORD.md.
- [x] Existing district-scoped IDs retained as sole immutable canonical identities; no renumbering.
- [x] Spatial hierarchy/navigation paths separated from canonical identity.
- [x] Historical nested identifiers constrained to individually verified one-to-one aliases; no bulk promotion.
- [x] Three remaining Batch 02 source blocks dispositioned; Batch 02 592/592 resolved.
- [ ] Individual historical alias provenance/collision/target verification before any alias is accepted.
- [ ] Parent existence/type and acyclic hierarchy validation; canonical-ID uniqueness scan.
- [ ] Positive/negative fixtures for canonical IDs, aliases, unknown aliases, collisions and moved-parent paths.
- [ ] No schema migration until separate plan, compatibility tests and rollback are reviewed.

OD-032 is CLOSED as an owner policy decision. These technical verification tasks remain prerequisites to using aliases or changing schemas; they do not reopen the owner decision. OD-014 remains OPEN.


## OD-014 design baseline coverage — 2026-12-05 (not final sign-off)

- [x] 87/87 canonical building IDs map to 87/87 normalized records and source sections.
- [x] 87/87 candidate service ownership rows documented, with explicit catalog gaps and projection-only boundaries.
- [x] 87/87 proposed data-class/access rows documented; not enforced ACLs.
- [x] 87/87 qualitative resource profiles assigned; no numeric budgets or target-hardware measurements claimed.
- [x] 87/87 failure/recovery design profiles assigned; no health sources or recovery tests claimed.
- [x] 87/87 stewardship/workforce role candidates documented; no named people or staffing/agent counts invented.
- [ ] Owner confirms/rejects candidate service and stewardship roles.
- [ ] Facility-level IDs, API/query/event contracts, schema versions and authoritative health sources verified.
- [ ] Field-level data classification, retention, exact permissions and external egress validated.
- [ ] Numeric resource budgets measured on target hardware and resource admission tested.
- [ ] Typed dependency graph, parent references and acyclicity validated.
- [ ] Failure/recovery procedures and restore sources verified; failure-injection tests executed.
- [ ] Accessibility evidence and exact acceptance fixtures executed and recorded.

These checked items represent document coverage only. OD-014 remains OPEN; no implementation or operational readiness is claimed.

## Latest bounded validation — 2026-12-05

- [x] All 47 JSON Schemas individually re-fetched and parsed; 47/47 declare Draft 2020-12; no `$ref` keywords found in the set.
- [x] Independent Draft 2020-12 meta-schema validation passed 47/47 (verified during the baseline audit).
- [x] Ten core City/decomposition/navigation documents checked for relative Markdown link targets: 7 relative links checked, zero broken targets.
- [x] Full-repository relative Markdown link/anchor and explicit internal path scan added in the 2026-12-17 validation workflow (9 documented historical/excluded inline references excepted); external-link checking and semantic ID/relationship validation remain open.
- [ ] Positive/negative instance fixtures, cross-field/business-rule checks, compatibility/migration tests and runtime enforcement remain open.


## Facility decomposition checkpoint — 2026-12-05
- [x] 87/87 source-backed building descriptions checked for explicit facility enumeration.
- [x] 19 source-explicit facility lists inventoried; 68 missing structured facility lists recorded as gaps.
- [ ] Approve facility decomposition or projection-only/not-applicable rationale for each of the 68 gaps.
- [ ] Assign stable facility IDs only through an approved convention; map each facility to owner/service, contracts, data, permissions, resources, dependencies, health/failure/recovery and acceptance evidence.

This is a source inventory, not a completed facility architecture. OD-014 remains OPEN.


## Facility proposal coverage — 2026-12-05
- [x] Preserve 19 source-explicit Facilities lists in the source-backed inventory.
- [x] Provide conceptual functional facility groupings for the 68 source entries lacking a structured Facilities list.
- [ ] Owner/architecture review of each proposed facility; merge/split/reject with rationale.
- [ ] Assign facility IDs only after the identity convention is approved and record owner/service/contracts, data/permissions, resource, dependencies, health/failure/recovery and acceptance.

Proposal coverage is not approval or implementation. OD-014 remains OPEN.


## Requirement traceability expansion — 2026-12-05
- [x] 35/35 canonical requirements mapped to one or more canonical capability IDs.
- [x] Acceptance test themes linked for each requirement.
- [ ] Exact executable test IDs and fixtures assigned for every requirement.
- [ ] Requirement-to-component/service implementation links populated after implementation authorization.
- [ ] Test execution evidence, environment/build, pass/fail/skip and reviewer recorded.
- [ ] Human acceptance recorded per requirement/capability.

The new matrix is design-level only; no implementation or test pass is claimed.


## Service contract consumer mapping — 2026-12-05
- [x] Parse 24 logical service definitions from the component catalog.
- [x] Map candidate building consumers from the 87-row crosswalk (337 candidate service/building links; all 24 logical services have at least one candidate building consumer).
- [ ] Confirm service owners and candidate consumers.
- [ ] Define concrete endpoint/IPC transport, request/response schemas, event producers/consumers and versions.
- [ ] Define auth scopes, idempotency, retries, cancellation, timeout, health/freshness and failure semantics per operation.
- [ ] Execute consumer contract, compatibility, migration and rollback tests.

OD-017 remains OPEN; this matrix is logical design traceability only.


## 2026-12-17 validation automation update

- [x] Full-repository JSON parse, Draft 2020-12 schema meta-validation (47/47), documentation manifest counts/direct-directory counts, Git blob integrity manifest, relative Markdown links/anchors, explicit internal path references, conflict-marker scan and safe targeted sensitive-pattern scan are implemented in `scripts/validate_documentation.py` and the least-privilege workflow `.github/workflows/documentation-validation.yml`.
- [x] Local validation evidence and hosted run evidence are collected in the external 2026-12-17 remediation evidence pack.
- [ ] Full-history secret clearance, positive/negative JSON Schema instance fixtures, cross-field/business-rule checks, API/event compatibility, global ID/ownership/dependency-cycle/contradiction validation, reproducible release snapshot and human owner release approval remain open.

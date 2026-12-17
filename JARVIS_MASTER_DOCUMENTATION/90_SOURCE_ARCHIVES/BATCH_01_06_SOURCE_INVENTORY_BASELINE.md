# Batch 01–06 Source Inventory Baseline

**Status:** Archive and source inventory verified. Batch 01–06 source-block accounting is closed at 2,407/2,407 distinct blocks; the eleven Batch 02 owner-decision items are resolved, with OD-031 and OD-032 CLOSED by owner approval on 2026-12-04 and 2026-12-05. Independent repository validation and human release approval remain pending.

**Prepared:** 2026-12-03  
**Working branch:** `docs/adr-expansion-2026-12-03`

## Scope and method

This baseline was produced from the original Batch 01, Batch 02, Batch 03 cumulative, Batch 04 cumulative, Batch 05 cumulative, and Batch 06 cumulative ZIPs in the user's Library. The six inspected ZIP copies matched the registered byte sizes, entry counts, and SHA-256 values. Repeated cumulative members were deduplicated by exact member-byte SHA-256 before counting unique source content.

The inventory counts Markdown files and their raw text structure. A paragraph block means a non-empty block separated by blank lines; headings are included as blocks. Word counts are whitespace-token counts. These figures measure review volume only; they do not indicate semantic coverage or successful reconciliation.

## Verified source inventory

| Source batch | ZIP size | ZIP entries | Unique Markdown files introduced | Paragraph blocks | Words | SHA-256 |
|---|---:|---:|---:|---:|---:|---|
| Batch 01 | 45,668 B | 12 | 11 | 598 | 13,754 | `ef872b889c7cdb015c05fd44fc7a209b34accbfe52ff1a5eb8ce2122cdacbe90` |
| Batch 02 | 47,929 B | 15 | 14 | 592 | 14,341 | `5587390b085cae56024f11163db98e4cfcb64f40ef0047b652e05b787ed943f8` |
| Batch 03 cumulative | 118,111 B | 37 | 11 | 311 | 7,725 | `05a422af7012f57be5221f4c135d20173caa934b96f131491e67315adc503a02` |
| Batch 04 cumulative | 38,975 B | 15 | 14 | 405 | 10,466 | `22d3a5fdb941f1795348bfecdf46128204fe2b01d9526e2c844dc349ad6f06f8` |
| Batch 05 cumulative | 64,850 B | 28 | 12 | 281 | 6,477 | `5bd8254c0f8eeba604ef313750b6aff31204abbcb4dcb7e94617fb0fce3d7512` |
| Batch 06 cumulative | 105,405 B | 45 | 16 | 220 | 10,898 | `2c828d6306ced599389b65076d8abc88bed139b16b9a9d6b2c04d62d405d1b9f` |
| **Total unique source set** | — | — | **78** | **2,407** | **63,661** | — |

The unique source set also contains six distinct JSON manifest files (84 unique content members in total: 78 Markdown plus six JSON). Cumulative ZIPs repeat earlier members; the table counts only byte-distinct Markdown members first introduced by each archive. The updated Batch 02/03 Documentation Index files are distinct source versions and are retained as separate historical inputs.

## Canonical destination groups

| Historical source group | Canonical destination group |
|---|---|
| Batch 01 — product vision, PRD/FR/NFR, system context, master architecture, initial ADRs and traceability | `01_PRODUCT_FOUNDATION/`, `02_MASTER_ARCHITECTURE/`, `15_ARCHITECTURE_DECISIONS/`, `18_REQUIREMENT_TRACEABILITY/`, plus `00_START_HERE/` |
| Batch 02 — civilization map, spatial hierarchy, district/neighborhood taxonomy, buildings, city operating systems | `03_CIVILIZATION_BLUEPRINT/` including district and building blueprints |
| Batch 03 — identity/persona, Egyptian Arabic, local wake/audio, STT/TTS, dialogue, Energy Core, workspaces, visual presentation, accessibility | `04_VOICE_AND_EXPERIENCE/` |
| Batch 04 — runtime, services, domain data, memory, knowledge graph, events, model gateway, agents, API/IPC, storage, observability | `03_TECHNICAL_DATA_ARCHITECTURE/`, with current cross-system contracts in `17_SCHEMAS_AND_CONTRACTS/` and capability/architecture documents |
| Batch 05 — threat model, identity/access, policy/approval, zero-trust execution, secrets, privacy, audit, recovery, incident response, security gates | `04_SECURITY_GOVERNANCE_RELIABILITY/` and linked security/capability/ADR contracts |
| Batch 06 — local/hybrid infrastructure, compute, model hosting, Windows runtime, workers, storage, networking, rendering, devices, updates, scaling, cost and recovery | `05_INFRASTRUCTURE_DEPLOYMENT_RESOURCE_ARCHITECTURE/` |

The existing `SOURCE_TO_CANONICAL_CROSSWALK.md` remains the navigation map. This inventory does not replace it and does not imply that every source paragraph has already been located in a canonical destination.

## Reconciliation status and required disposition

- **Archive integrity:** verified for the six inspected source ZIPs against the published register.
- **Duplicate handling:** exact-byte duplicates from cumulative ZIPs were excluded from unique-source counts; distinct versions were retained.
- **Structural inventory:** 78 unique Markdown source members and six unique JSON manifests inventoried.
- **Paragraph-level semantic reconciliation:** not yet complete. Every source paragraph still requires one explicit disposition:
  1. preserved in a canonical document (with destination heading/anchor);
  2. intentionally superseded (with the newer decision and authority source);
  3. rejected or out of scope (with rationale and approval provenance);
  4. duplicate of another source paragraph (with the primary source reference); or
  5. unresolved (with an owner and next action).
- **Conflict handling:** do not silently normalize historical decisions. Explicit user decisions and locked governance constraints take precedence; conflicts and supersession must be recorded.
- **Release claim:** this inventory is not a final source reconciliation report and does not clear the release gate.

## Next reconciliation sequence

1. Batch 01: reconcile product/requirement IDs, FR/NFR statements, architecture principles and all historical ADR decisions against current canonical requirements, ADRs and traceability.
2. Batch 02: reconcile City taxonomy, district/neighborhood/building rules, city systems and expansion governance against current City v2.0 documents.
3. Batch 03: reconcile persona, Arabic voice, wake/audio privacy, dialogue, visual modes, workspaces and accessibility; preserve the user's later locked decisions where they supersede early wording.
4. Batch 04: reconcile service ownership, data authority, event delivery, model/provider routing, agents, IPC/API, storage and observability.
5. Batch 05: reconcile security, policy, approval, least privilege, secret handling, privacy, audit, recovery and incident gates.
6. Batch 06: reconcile hardware/resource envelopes, local/cloud trust boundaries, Windows lifecycle, device integration, rendering, installation/update, scaling and cost.
7. Record every paragraph disposition and evidence reference, then run contradiction, ID, requirement-to-acceptance and authority-boundary checks.

## Reproducibility

The source ZIPs remain in the user's Library and were not copied into this repository. SHA-256 values above match the existing archive register. The paragraph and word counts can be reproduced by extracting the registered ZIPs, deduplicating Markdown members by SHA-256, splitting non-empty blocks on blank lines, and counting whitespace-delimited tokens.


## Batch 01 — identifier-level reconciliation checkpoint

A targeted identifier check was performed against the original Batch 01 source members and the current canonical files:

| Historical identifier family | Original Batch 01 count | Current canonical evidence | Result |
|---|---:|---|---|
| `JARVIS-REQ-*` | 43 | `18_REQUIREMENT_TRACEABILITY/HISTORICAL_BATCH_01_REQUIREMENT_ID_CROSSWALK.md` contains 43 distinct historical IDs | Count parity; crosswalk mapping exists |
| `FR-*` | 67 | `01_PRODUCT_FOUNDATION/FUNCTIONAL_REQUIREMENTS_DETAILED.md` contains the 67 historical identifiers plus 10 later-added identifiers (77 total) | All historical identifiers represented; later additions remain separately identifiable |
| `NFR-*` | 46 | `01_PRODUCT_FOUNDATION/NON_FUNCTIONAL_REQUIREMENTS_DETAILED.md` contains 46 identifiers | Count parity and identifier preservation |
| `JARVIS-ADR-*` | 21 | `18_REQUIREMENT_TRACEABILITY/HISTORICAL_BATCH_01_ADR_CROSSWALK.md` contains the 21 historical decision IDs | Historical decision crosswalk exists |

This checkpoint verifies identifier presence/counts and the existence of the corresponding crosswalks. It does not prove that every historical paragraph, rationale, acceptance statement, or decision consequence has been semantically preserved. Batch 01 paragraph-level dispositions and conflict/supersession review remain open.


## Batch 01 paragraph-level closure — Batch 71

The 11 unique Batch 01 Markdown source members contain 598 non-empty blocks. Batches 61–71 assigned explicit dispositions to all 598 blocks; no block remains unaccounted for or unresolved. The Batch 01 JSON manifest was independently parsed and all 11 document entries matched the actual archive members by exact path, byte size, whitespace-token word count and SHA-256. The archive contains 12 entries: 11 Markdown documents plus the manifest.

Batch 01 is closed for source paragraph reconciliation. This does not close Batch 02–06, the full repository validation gates, or final human release approval.


## Batch 90 — distinct Batch 03 Documentation Index version closure

The 78 byte-distinct Markdown source members in the verified Batch 01–06 inventory contain 2,407 non-empty blocks. The per-batch block totals are Batch 01: 598; Batch 02: 592; Batch 03: 311; Batch 04: 405; Batch 05: 281; Batch 06: 220. Batch 03's 311 consists of 298 blocks across its ten new voice/experience specifications plus 13 blocks in its distinct updated Documentation Index version. The latter is explicitly reconciled in BATCH_COMPLETION_REPORTS/BATCH_90_BATCH03_DOCUMENTATION_INDEX_VERSION_RECONCILIATION.md. Therefore all 2,407/2,407 Batch 01–06 distinct source blocks have explicit dispositions. The eleven Batch 02 owner-decision items are resolved (OD-031 and OD-032 are CLOSED), so no source block is unaccounted for.

The next work is independent repository validation (full link/anchor, identifier, traceability, dependency-cycle and contradiction scans; independent Draft 2020-12 meta-schema validation has passed 47/47, while instance and compatibility tests remain pending; API/event consumer compatibility; benchmark/license/consent evidence; reproducible release snapshot; human review). This does not authorize implementation or deployment.

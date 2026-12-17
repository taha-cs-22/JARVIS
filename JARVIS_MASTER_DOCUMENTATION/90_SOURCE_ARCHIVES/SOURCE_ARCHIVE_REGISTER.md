# Historical JARVIS Documentation Archive Register

**Purpose:** Preserve provenance for the original documentation batches and distinguish source archives from current canonical integrations.  
**Source location:** User's ChatGPT Library. **Repository copy:** This register and crosswalk only; original ZIP bytes remain in the user's Library.  
**Security:** No host incident evidence, malware samples, credentials or secrets are included.

## Archive inventory

| Archive | Size (bytes) | Entries | SHA-256 | Notes |
|---|---:|---:|---|---|
| JARVIS_Documentation_Batch_01.zip | 45,668 | 12 | `ef872b889c7cdb015c05fd44fc7a209b34accbfe52ff1a5eb8ce2122cdacbe90` | Product foundation, requirements, system context, master architecture and initial ADRs |
| JARVIS_Documentation_Batch_02.zip | 47,929 | 15 | `5587390b085cae56024f11163db98e4cfcb64f40ef0047b652e05b787ed943f8` | Civilization master map, spatial hierarchy, districts, neighborhoods, building standard and city systems |
| JARVIS_Documentation_Batch_03_Cumulative.zip | 118,111 | 37 | `05a422af7012f57be5221f4c135d20173caa934b96f131491e67315adc503a02` | Cumulative Batches 01–03 plus 10 voice/human-experience specifications |
| JARVIS_Documentation_Batch_04_Cumulative.zip | 38,975 | 15 | `22d3a5fdb941f1795348bfecdf46128204fe2b01d9526e2c844dc349ad6f06f8` | Technical/data architecture baseline |
| JARVIS_Documentation_Batch_05_Cumulative.zip | 64,850 | 28 | `5bd8254c0f8eeba604ef313750b6aff31204abbcb4dcb7e94617fb0fce3d7512` | Cumulative technical/data architecture plus security/governance/reliability |
| JARVIS_Documentation_Batch_06_Cumulative.zip | 105,405 | 45 | `2c828d6306ced599389b65076d8abc88bed139b16b9a9d6b2c04d62d405d1b9f` | Cumulative Batches 04–06: technical/data, security/governance, infrastructure/deployment |
| JARVIS_Documentation_Batch_07_Cumulative(2).zip | 13,766 | 7 | `625eae5ee865f98ef3b0178f3fc902d4af0b1a88df36589aaf6f6b461c84e0fe` | Actual small Batch 07 package: four implementation/quality/work-package docs, index, manifest and checksum file |
| JARVIS_Documentation_Batch_07_Cumulative.zip | 135,856 | 58 | `287776323818c75f3c84754aba0c763d75a982ba40a34d5a343602d40b1d1e20` | Cumulative technical/security/infrastructure plus Phase 07; byte-identical to the (1) copy below |
| JARVIS_Documentation_Batch_07_Cumulative(1).zip | 135,856 | 58 | `287776323818c75f3c84754aba0c763d75a982ba40a34d5a343602d40b1d1e20` | Duplicate of the preceding 135,856-byte archive; identical SHA-256 |
| JARVIS_Documentation_Batch_08_Cumulative.zip | 27,963 | 13 | `671daf129cd939439810be39b6eaeeaa4a94112653345eb14e37188a87886ed8` | Batch 07 implementation docs plus runtime, model gateway, agent workforce and memory architecture |

## Reconciliation observations
- Batch 03 is cumulative: it contains the Batch 01 and Batch 02 documents plus Batch 03 voice/experience specifications.
- Batch 05 is cumulative: it contains the technical/data architecture set plus the security/governance/reliability set.
- Batch 06 is cumulative: it adds the infrastructure/deployment/resource set.
- The 135,856-byte Batch 07 archive contains the 45 Batch 06 entries plus 13 Phase 07 entries. Its two Library copies have identical SHA-256.
- The 13,766-byte Batch 07 archive is the distinct implementation-blueprint package; it is not the same archive as the 135,856-byte cumulative archive.
- Batch 08 contains the five Batch 07 implementation documents plus five runtime/intelligence/agent documents and supporting index/manifest files.
- Original ZIPs were inspected and extracted locally for inventory and source reconciliation. They are not embedded in this GitHub repository. The current canonical documents are reconstructed/expanded integrations, not claims of byte-for-byte copies.

## Legacy checksum file note
The historical `MANIFEST_SHA256.txt` shipped with Batch 07 is a source-archive artifact, not a current checksum manifest for the evolving GitHub tree. Use the current Git tree and final integrity manifest generated at release.

## Source-of-truth rule
Use the current canonical specifications in this repository for implementation planning. Use the original archives in the user's Library as historical source evidence when a provenance or wording question remains. Any unresolved conflict must be recorded in `FINAL_VALIDATION/OPEN_DECISIONS_REGISTER.md`; do not silently choose between versions.

## Batch 56 follow-up — source-file identity

The archive ZIP hashes, byte sizes and entry counts were reverified against this register for all ten listed ZIP copies. In addition, the ten Batch 07–08 Markdown documents currently represented in GitHub were compared to their original ZIP-member bytes using Git blob SHA-1. All ten GitHub blobs differ from their corresponding original ZIP members, so byte identity is not claimed. A manual full-text comparison of all ten confirmed that substantive sections, requirements, decisions and acceptance content are preserved; observed differences are Markdown formatting/serialization (list indentation, table syntax and line wrapping). Content reconciliation for these ten documents is complete. The original archives remain the historical source of truth; paragraph-level reconciliation for Batch 01–06 and other historical material remains open.


## Batch 01 manifest and paragraph reconciliation — Batch 71

The original Batch 01 ZIP was re-materialized from the user's Library and its registered SHA-256 verified. Its 11 Markdown members contain 598 non-empty blocks; all 598 now have explicit paragraph-level dispositions in Batch 61–71 reports. The original 2,511-byte BATCH_01_MANIFEST.json was parsed; all 11 listed paths exist and all per-file byte sizes, whitespace-token word counts and SHA-256 hashes match the actual ZIP member bytes. The archive contains 12 entries total: 11 Markdown files plus the JSON manifest. Batch 01 source reconciliation is complete; Batch 02–06 remain open.

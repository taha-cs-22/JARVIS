# Authority Tree and Sequence Reconciliation

**Status:** Current reconciliation record — 2026-12-16.  
**Decision authority:** This document records unresolved structural conflicts; it does not renumber directories, merge specifications, select a roadmap, or authorize implementation.  
**Scope:** Duplicate numeric directory prefixes and conflicting implementation/gate sequences in the current documentation tree.

## 1. Purpose and rule

The documentation tree grew through historical batches. Several directories share a numeric prefix, and several documents describe different gate sequences. Neither the numeric prefix nor the most recently edited document is, by itself, an authority signal.

Until a separate accepted ADR resolves these conflicts:

1. Explicit owner decisions and accepted ADRs remain the highest authority.
2. `00_START_HERE/DOCUMENTATION_INDEX.md` is the navigation authority for the current documentation set.
3. A directory's numeric prefix is a historical filing label, not a precedence rank.
4. Both sides of a duplicate prefix remain in place. No bulk move, renumber, merge, or deletion is authorized.
5. A gate label is not authoritative merely because it appears in a roadmap document. The conflicts below must be resolved before a single implementation sequence is treated as canonical.

## 2. Duplicate numeric directory prefixes

| Prefix | Directory A | Directory B | Current handling |
|---|---|---|---|
| `03_` | `03_CIVILIZATION_BLUEPRINT` | `03_TECHNICAL_DATA_ARCHITECTURE` | Both retained. City and technical-data content are distinct domains; the prefix does not order them. |
| `04_` | `04_SECURITY_GOVERNANCE_RELIABILITY` | `04_VOICE_AND_EXPERIENCE` | Both retained. Security/governance and voice/experience are distinct domains. |
| `05_` | `05_INFRASTRUCTURE_DEPLOYMENT_RESOURCE_ARCHITECTURE` | `05_INTELLIGENCE_AND_AGENTS` | Both retained. Infrastructure and intelligence are distinct domains. |
| `07_` | `07_DATA_MEMORY_AND_KNOWLEDGE` | `07_IMPLEMENTATION_BLUEPRINT_AND_DEPENDENCY_SEQUENCING` | Both retained. Data/memory and implementation sequencing are distinct domains. |
| `08_` | `08_RUNTIME_INTELLIGENCE_AND_AGENT_WORKFORCE` | `08_SECURITY_AND_GOVERNANCE` | Both retained. Runtime intelligence and security/governance are distinct domains. |

**Unresolved conflict:** the tree cannot be read as a single numeric sequence. A future ADR must decide whether to renumber, group, or alias these directories. Until then, readers must use the Documentation Index and domain names, not prefix order.

## 3. Conflicting implementation and gate sequences

| Source | Sequence shape | Distinguishing content | Status |
|---|---|---|---|
| `12_IMPLEMENTATION_ROADMAP/MASTER_DEPENDENCY_AND_DELIVERY_SEQUENCE.md` | Gate 0 through Gate 8 | Gate 0 trustworthy baseline/host safety; Gate 1 runtime/control plane; Gate 2 desktop/voice; Gate 3 model/knowledge; Gate 4 missions/workforce; Gate 5 City/Idea Workspace; Gate 6 specialist capabilities; Gate 7 simulation/evolution; Gate 8 productization/release | Proposed; not owner-accepted as the sole canonical sequence |
| `07_IMPLEMENTATION_BLUEPRINT_AND_DEPENDENCY_SEQUENCING/JARVIS_Implementation_Blueprint_v1.0.md` | Gate 0 through Gate 9 | Gate 2 is Windows lifecycle and P3; Gate 3 identity/conversation/voice; Gate 4 governance/approvals; Gate 5 model/agent workforce; Gate 6 memory/knowledge; Gate 7 adaptive visual experience; Gate 8 Idea Workspace/Virtual Civilization; Gate 9 extended systems | Proposed engineering baseline; requires explicit approval |
| `12_IMPLEMENTATION_ROADMAP/INFRASTRUCTURE_AND_RUNTIME_READINESS_GATES.md` | Gate A through Gate H | Host, runtime, voice, data, worker, desktop/visual, external/hybrid, release/recovery readiness | Planning only; not an implementation sequence |
| `12_IMPLEMENTATION_ROADMAP/ROADMAP_AND_DEPENDENCY_GATES.md` | Nine numbered stages | Trusted runtime foundation; voice; Idea Workspace; agents; knowledge/memory; City; specialist domains; simulation/evolution; hardening/release | Planning only; no gate IDs |

**Unresolved conflict:** the same gate numbers mean different things in different documents. For example, “Gate 2” is desktop/voice in the 0–8 sequence but Windows lifecycle/P3 in the 0–9 sequence.

## 4. Working interpretation for the current repository-preparation program

The 2026-12-16 repository-preparation program uses the following labels only as working references:

- **Gate 0** means the trustworthy baseline and host-safety gate described in `MASTER_DEPENDENCY_AND_DELIVERY_SEQUENCE.md`: repository state, secret scan, dependency inventory, baseline tests, host health, disk/resource headroom, recovery/rollback baseline, and no unresolved critical security blocker.
- **WP-01** maps to the runtime foundation work described in the same document's Gate 1: singleton runtime, identity/session context, policy, approval verification, action gate, audit, resource budgets, deterministic mocks, and protected local IPC.

This interpretation is a program-planning convenience. It does not declare the 0–8 sequence canonical, does not invalidate the 0–9 or A–H sequences, and does not authorize implementation. A future ADR must reconcile the sequences before a product-wide roadmap is treated as accepted.

## 5. Required future resolution

A future accepted ADR must:

1. Select or reconcile one implementation sequence.
2. Define whether gate IDs are stable identifiers or document-local labels.
3. Decide the fate of duplicate numeric prefixes without breaking stable document links.
4. Preserve historical provenance and avoid silently rewriting batch reports.
5. Record migration, redirect, and link-rewrite consequences before any bulk move.

Until that ADR exists, this record is the authoritative statement of the conflict.

## 6. Related documents

- `00_START_HERE/DOCUMENTATION_INDEX.md`
- `00_START_HERE/OPENCODE_READ_ORDER.md`
- `12_IMPLEMENTATION_ROADMAP/MASTER_DEPENDENCY_AND_DELIVERY_SEQUENCE.md`
- `12_IMPLEMENTATION_ROADMAP/ROADMAP_AND_DEPENDENCY_GATES.md`
- `12_IMPLEMENTATION_ROADMAP/INFRASTRUCTURE_AND_RUNTIME_READINESS_GATES.md`
- `07_IMPLEMENTATION_BLUEPRINT_AND_DEPENDENCY_SEQUENCING/JARVIS_Implementation_Blueprint_v1.0.md`
- `15_ARCHITECTURE_DECISIONS/ADR-0019-UNIFIED_PUBLIC_REPOSITORY_AND_CONTINUOUS_FEATURE_BRANCH_DELIVERY.md`

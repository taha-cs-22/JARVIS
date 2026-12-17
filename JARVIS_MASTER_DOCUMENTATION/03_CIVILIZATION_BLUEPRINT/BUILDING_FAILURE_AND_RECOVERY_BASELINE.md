# Building Failure and Recovery Baseline — 87 Buildings

**Status:** Proposed design-level failure semantics; not evidence of a live health source, tested recovery, or operational service.  
**Scope:** All 87 canonical buildings.  
**Authority rule:** The owning service—not the City building or its visual Director—owns health, failure detection, state mutation and recovery execution.

## 1. Failure profiles

| Profile | Failure class | Required safe response |
|---|---|---|
| **F0** | Projection/read-model stale or missing | Mark stale/unknown with source timestamp; stop asserting live state; keep view read-only; recover by refetch/replay from authoritative owner. |
| **F1** | Model/provider unavailable or policy-incompatible | Preserve conversation/work state; mark provider unavailable; retry within bounded policy; fallback only to an already approved provider with equal-or-narrower data exposure; otherwise ask user. |
| **F2** | Knowledge/source/index unavailable or conflicting | Do not fabricate or promote unsupported claims; mark coverage incomplete/stale; preserve source lineage; retry/reindex within budget; expose conflicts and unknowns. |
| **F3** | Approval/policy/action gate or decision workflow failure | Block consequential transition; do not treat timeout as approval; preserve exact request/scope and audit evidence; require fresh authorization after scope change. |
| **F4** | Integrity, audit, registry or persistence failure | Fail closed for affected writes/exports/transitions; preserve last verified snapshot and evidence; never silently rewrite/delete; restore only from verified source with explicit recovery gate. |
| **F5** | Sandbox, experiment, simulation or engineering execution failure | Stop or contain the isolated job; preserve logs/artifacts and seed/config; verify cleanup and resource release; never retry against live targets or outside approved scope. |
| **F6** | Resource pressure, runtime or scheduler degradation | Protect OS/voice/identity/policy/audit headroom; shed visuals/background jobs first; checkpoint/pause; stop at hard caps; never claim capacity that was not measured. |
| **F7** | Identity, device trust, credential or federation failure | Deny enrollment/handoff/privileged access; revoke or quarantine affected trust assertion; do not transfer credentials/approval; require reauthentication/re-enrollment through owner service. |
| **F8** | Connector, network, API or external transfer failure | Block or pause transfer; retain cursor/idempotency key; validate signatures/schema/scope before resume; do not broaden destination, retries or permissions. |
| **F9** | Personal data, preference, learning or user-rights workflow failure | Preserve user-owned data and prior committed state; disclose partial status; do not silently overwrite, commit, export or delete; retry/rollback through authoritative owner with user confirmation. |
| **F10** | World/capability lifecycle or compatibility failure | Mark unavailable/incompatible/degraded; block activation/handoff; retain version and dependency evidence; require compatibility review and explicit approval before re-entry. |
| **F11** | Untrusted input, security indicator or quarantine failure | Keep content non-executable and isolated; preserve provenance/evidence; block promotion/cleanup/response until validated; no automatic remediation or trust elevation. |

## 2. Per-building failure profile assignment

The profile is selected from each building's source-backed responsibility. It is a design baseline for later owner review and failure-injection tests. It does not imply a dedicated service or that the failure has been tested.

| Canonical ID | Building | Profile | Required response |
|---|---|---|---|
| `JVC-00-B01` | Core Chamber | F0 | Mark stale/unknown with source timestamp; stop asserting live state; keep view read-only; recover by refetch/replay from authoritative owner. |
| `JVC-00-B02` | Orchestration Plaza | F0 | Mark stale/unknown with source timestamp; stop asserting live state; keep view read-only; recover by refetch/replay from authoritative owner. |
| `JVC-00-B03` | Identity Atrium | F7 | Deny enrollment/handoff/privileged access; revoke or quarantine affected trust assertion; do not transfer credentials/approval; require reauthentication/re-enrollment through owner service. |
| `JVC-00-B04` | Policy Hall | F0 | Mark stale/unknown with source timestamp; stop asserting live state; keep view read-only; recover by refetch/replay from authoritative owner. |
| `JVC-00-B05` | Approval Forum | F3 | Block consequential transition; do not treat timeout as approval; preserve exact request/scope and audit evidence; require fresh authorization after scope change. |
| `JVC-00-B06` | Audit Archive | F4 | Fail closed for affected writes/exports/transitions; preserve last verified snapshot and evidence; never silently rewrite/delete; restore only from verified source with explicit recovery gate. |
| `JVC-00-B07` | Nexus Concourse | F0 | Mark stale/unknown with source timestamp; stop asserting live state; keep view read-only; recover by refetch/replay from authoritative owner. |
| `JVC-01-B01` | Reasoning Quarter | F1 | Preserve conversation/work state; mark provider unavailable; retry within bounded policy; fallback only to an already approved provider with equal-or-narrower data exposure; otherwise ask user. |
| `JVC-01-B02` | Research Library | F2 | Do not fabricate or promote unsupported claims; mark coverage incomplete/stale; preserve source lineage; retry/reindex within budget; expose conflicts and unknowns. |
| `JVC-01-B03` | Knowledge Graph Conservatory | F2 | Do not fabricate or promote unsupported claims; mark coverage incomplete/stale; preserve source lineage; retry/reindex within budget; expose conflicts and unknowns. |
| `JVC-01-B04` | Model Gateway Exchange | F1 | Preserve conversation/work state; mark provider unavailable; retry within bounded policy; fallback only to an already approved provider with equal-or-narrower data exposure; otherwise ask user. |
| `JVC-01-B05` | Verification Observatory | F2 | Do not fabricate or promote unsupported claims; mark coverage incomplete/stale; preserve source lineage; retry/reindex within budget; expose conflicts and unknowns. |
| `JVC-01-B06` | Decision Studio | F3 | Block consequential transition; do not treat timeout as approval; preserve exact request/scope and audit evidence; require fresh authorization after scope change. |
| `JVC-01-B07` | Professional Domain Academy | F9 | Preserve user-owned data and prior committed state; disclose partial status; do not silently overwrite, commit, export or delete; retry/rollback through authoritative owner with user confirmation. |
| `JVC-02-B01` | Software Foundry | F5 | Stop or contain the isolated job; preserve logs/artifacts and seed/config; verify cleanup and resource release; never retry against live targets or outside approved scope. |
| `JVC-02-B02` | Product Factory | F3 | Block consequential transition; do not treat timeout as approval; preserve exact request/scope and audit evidence; require fresh authorization after scope change. |
| `JVC-02-B03` | Design Atelier | F0 | Mark stale/unknown with source timestamp; stop asserting live state; keep view read-only; recover by refetch/replay from authoritative owner. |
| `JVC-02-B04` | Engineering Workshop | F5 | Stop or contain the isolated job; preserve logs/artifacts and seed/config; verify cleanup and resource release; never retry against live targets or outside approved scope. |
| `JVC-02-B05` | Quality Works | F5 | Stop or contain the isolated job; preserve logs/artifacts and seed/config; verify cleanup and resource release; never retry against live targets or outside approved scope. |
| `JVC-02-B06` | Artifact Vault | F4 | Fail closed for affected writes/exports/transitions; preserve last verified snapshot and evidence; never silently rewrite/delete; restore only from verified source with explicit recovery gate. |
| `JVC-03-B01` | Digital Twin Harbor | F5 | Stop or contain the isolated job; preserve logs/artifacts and seed/config; verify cleanup and resource release; never retry against live targets or outside approved scope. |
| `JVC-03-B02` | What-if Laboratory | F5 | Stop or contain the isolated job; preserve logs/artifacts and seed/config; verify cleanup and resource release; never retry against live targets or outside approved scope. |
| `JVC-03-B03` | Scenario Theater | F0 | Mark stale/unknown with source timestamp; stop asserting live state; keep view read-only; recover by refetch/replay from authoritative owner. |
| `JVC-03-B04` | Experiment Range | F5 | Stop or contain the isolated job; preserve logs/artifacts and seed/config; verify cleanup and resource release; never retry against live targets or outside approved scope. |
| `JVC-03-B05` | Reality Branch Registry | F4 | Fail closed for affected writes/exports/transitions; preserve last verified snapshot and evidence; never silently rewrite/delete; restore only from verified source with explicit recovery gate. |
| `JVC-03-B06` | Risk Observatory | F3 | Block consequential transition; do not treat timeout as approval; preserve exact request/scope and audit evidence; require fresh authorization after scope change. |
| `JVC-04-B01` | Capability Registry Hall | F4 | Fail closed for affected writes/exports/transitions; preserve last verified snapshot and evidence; never silently rewrite/delete; restore only from verified source with explicit recovery gate. |
| `JVC-04-B02` | Lifecycle Quarter | F3 | Block consequential transition; do not treat timeout as approval; preserve exact request/scope and audit evidence; require fresh authorization after scope change. |
| `JVC-04-B03` | Agent Society Commons | F0 | Mark stale/unknown with source timestamp; stop asserting live state; keep view read-only; recover by refetch/replay from authoritative owner. |
| `JVC-04-B04` | Economy Exchange | F0 | Mark stale/unknown with source timestamp; stop asserting live state; keep view read-only; recover by refetch/replay from authoritative owner. |
| `JVC-04-B05` | City History Museum | F4 | Fail closed for affected writes/exports/transitions; preserve last verified snapshot and evidence; never silently rewrite/delete; restore only from verified source with explicit recovery gate. |
| `JVC-04-B06` | Archive and Regeneration Complex | F4 | Fail closed for affected writes/exports/transitions; preserve last verified snapshot and evidence; never silently rewrite/delete; restore only from verified source with explicit recovery gate. |
| `JVC-05-B01` | Trust Citadel | F7 | Deny enrollment/handoff/privileged access; revoke or quarantine affected trust assertion; do not transfer credentials/approval; require reauthentication/re-enrollment through owner service. |
| `JVC-05-B02` | Policy Court | F3 | Block consequential transition; do not treat timeout as approval; preserve exact request/scope and audit evidence; require fresh authorization after scope change. |
| `JVC-05-B03` | Approval Chamber | F3 | Block consequential transition; do not treat timeout as approval; preserve exact request/scope and audit evidence; require fresh authorization after scope change. |
| `JVC-05-B04` | Privacy Office | F9 | Preserve user-owned data and prior committed state; disclose partial status; do not silently overwrite, commit, export or delete; retry/rollback through authoritative owner with user confirmation. |
| `JVC-05-B05` | Compliance Observatory | F4 | Fail closed for affected writes/exports/transitions; preserve last verified snapshot and evidence; never silently rewrite/delete; restore only from verified source with explicit recovery gate. |
| `JVC-05-B06` | Rights and Sovereignty Center | F9 | Preserve user-owned data and prior committed state; disclose partial status; do not silently overwrite, commit, export or delete; retry/rollback through authoritative owner with user confirmation. |
| `JVC-06-B01` | Runtime Station | F6 | Protect OS/voice/identity/policy/audit headroom; shed visuals/background jobs first; checkpoint/pause; stop at hard caps; never claim capacity that was not measured. |
| `JVC-06-B02` | Compute Campus | F6 | Protect OS/voice/identity/policy/audit headroom; shed visuals/background jobs first; checkpoint/pause; stop at hard caps; never claim capacity that was not measured. |
| `JVC-06-B03` | Storage District | F4 | Fail closed for affected writes/exports/transitions; preserve last verified snapshot and evidence; never silently rewrite/delete; restore only from verified source with explicit recovery gate. |
| `JVC-06-B04` | Network Exchange | F8 | Block or pause transfer; retain cursor/idempotency key; validate signatures/schema/scope before resume; do not broaden destination, retries or permissions. |
| `JVC-06-B05` | Device Integration Hub | F7 | Deny enrollment/handoff/privileged access; revoke or quarantine affected trust assertion; do not transfer credentials/approval; require reauthentication/re-enrollment through owner service. |
| `JVC-06-B06` | Reliability Control | F4 | Fail closed for affected writes/exports/transitions; preserve last verified snapshot and evidence; never silently rewrite/delete; restore only from verified source with explicit recovery gate. |
| `JVC-07-B01` | Discovery Frontier | F2 | Do not fabricate or promote unsupported claims; mark coverage incomplete/stale; preserve source lineage; retry/reindex within budget; expose conflicts and unknowns. |
| `JVC-07-B02` | Opportunity Observatory | F2 | Do not fabricate or promote unsupported claims; mark coverage incomplete/stale; preserve source lineage; retry/reindex within budget; expose conflicts and unknowns. |
| `JVC-07-B03` | Research Expeditions | F2 | Do not fabricate or promote unsupported claims; mark coverage incomplete/stale; preserve source lineage; retry/reindex within budget; expose conflicts and unknowns. |
| `JVC-07-B04` | External Intelligence Port | F11 | Keep content non-executable and isolated; preserve provenance/evidence; block promotion/cleanup/response until validated; no automatic remediation or trust elevation. |
| `JVC-07-B05` | Unknown Vault | F2 | Do not fabricate or promote unsupported claims; mark coverage incomplete/stale; preserve source lineage; retry/reindex within budget; expose conflicts and unknowns. |
| `JVC-07-B06` | Possibility Observatory | F3 | Block consequential transition; do not treat timeout as approval; preserve exact request/scope and audit evidence; require fresh authorization after scope change. |
| `JVC-08-B01` | Threat Intelligence Bastion | F11 | Keep content non-executable and isolated; preserve provenance/evidence; block promotion/cleanup/response until validated; no automatic remediation or trust elevation. |
| `JVC-08-B02` | Defensive Operations Center | F11 | Keep content non-executable and isolated; preserve provenance/evidence; block promotion/cleanup/response until validated; no automatic remediation or trust elevation. |
| `JVC-08-B03` | Backup Sanctuary | F4 | Fail closed for affected writes/exports/transitions; preserve last verified snapshot and evidence; never silently rewrite/delete; restore only from verified source with explicit recovery gate. |
| `JVC-08-B04` | Recovery Foundry | F4 | Fail closed for affected writes/exports/transitions; preserve last verified snapshot and evidence; never silently rewrite/delete; restore only from verified source with explicit recovery gate. |
| `JVC-08-B05` | Continuity Watch | F6 | Protect OS/voice/identity/policy/audit headroom; shed visuals/background jobs first; checkpoint/pause; stop at hard caps; never claim capacity that was not measured. |
| `JVC-08-B06` | Regeneration Complex | F4 | Fail closed for affected writes/exports/transitions; preserve last verified snapshot and evidence; never silently rewrite/delete; restore only from verified source with explicit recovery gate. |
| `JVC-09-B01` | Project Estates | F9 | Preserve user-owned data and prior committed state; disclose partial status; do not silently overwrite, commit, export or delete; retry/rollback through authoritative owner with user confirmation. |
| `JVC-09-B02` | Artifact Gallery | F4 | Fail closed for affected writes/exports/transitions; preserve last verified snapshot and evidence; never silently rewrite/delete; restore only from verified source with explicit recovery gate. |
| `JVC-09-B03` | Capability Registry Annex | F0 | Mark stale/unknown with source timestamp; stop asserting live state; keep view read-only; recover by refetch/replay from authoritative owner. |
| `JVC-09-B04` | Resource Treasury | F0 | Mark stale/unknown with source timestamp; stop asserting live state; keep view read-only; recover by refetch/replay from authoritative owner. |
| `JVC-09-B05` | Digital Legacy Archive | F4 | Fail closed for affected writes/exports/transitions; preserve last verified snapshot and evidence; never silently rewrite/delete; restore only from verified source with explicit recovery gate. |
| `JVC-09-B06` | Ownership and Provenance Registry | F4 | Fail closed for affected writes/exports/transitions; preserve last verified snapshot and evidence; never silently rewrite/delete; restore only from verified source with explicit recovery gate. |
| `JVC-10-B01` | Provider Embassy | F1 | Preserve conversation/work state; mark provider unavailable; retry within bounded policy; fallback only to an already approved provider with equal-or-narrower data exposure; otherwise ask user. |
| `JVC-10-B02` | Connector Port | F8 | Block or pause transfer; retain cursor/idempotency key; validate signatures/schema/scope before resume; do not broaden destination, retries or permissions. |
| `JVC-10-B03` | Partner Exchange | F8 | Block or pause transfer; retain cursor/idempotency key; validate signatures/schema/scope before resume; do not broaden destination, retries or permissions. |
| `JVC-10-B04` | API Customs | F8 | Block or pause transfer; retain cursor/idempotency key; validate signatures/schema/scope before resume; do not broaden destination, retries or permissions. |
| `JVC-10-B05` | Trust Federation Gate | F7 | Deny enrollment/handoff/privileged access; revoke or quarantine affected trust assertion; do not transfer credentials/approval; require reauthentication/re-enrollment through owner service. |
| `JVC-10-B06` | External Data Review Office | F3 | Block consequential transition; do not treat timeout as approval; preserve exact request/scope and audit evidence; require fresh authorization after scope change. |
| `JVC-11-B01` | Personal OS Quarter | F9 | Preserve user-owned data and prior committed state; disclose partial status; do not silently overwrite, commit, export or delete; retry/rollback through authoritative owner with user confirmation. |
| `JVC-11-B02` | Learning Academy | F9 | Preserve user-owned data and prior committed state; disclose partial status; do not silently overwrite, commit, export or delete; retry/rollback through authoritative owner with user confirmation. |
| `JVC-11-B03` | Mastery Garden | F9 | Preserve user-owned data and prior committed state; disclose partial status; do not silently overwrite, commit, export or delete; retry/rollback through authoritative owner with user confirmation. |
| `JVC-11-B04` | Attention Sanctuary | F9 | Preserve user-owned data and prior committed state; disclose partial status; do not silently overwrite, commit, export or delete; retry/rollback through authoritative owner with user confirmation. |
| `JVC-11-B05` | Accessibility Commons | F0 | Mark stale/unknown with source timestamp; stop asserting live state; keep view read-only; recover by refetch/replay from authoritative owner. |
| `JVC-11-B06` | Routine and Reflection Studio | F9 | Preserve user-owned data and prior committed state; disclose partial status; do not silently overwrite, commit, export or delete; retry/rollback through authoritative owner with user confirmation. |
| `JVC-11-B07` | Human Control Center | F3 | Block consequential transition; do not treat timeout as approval; preserve exact request/scope and audit evidence; require fresh authorization after scope change. |
| `JVC-12-B01` | Specialist World Gateways | F10 | Mark unavailable/incompatible/degraded; block activation/handoff; retain version and dependency evidence; require compatibility review and explicit approval before re-entry. |
| `JVC-12-B02` | Domain Network | F2 | Do not fabricate or promote unsupported claims; mark coverage incomplete/stale; preserve source lineage; retry/reindex within budget; expose conflicts and unknowns. |
| `JVC-12-B03` | Cross-World Transit | F8 | Block or pause transfer; retain cursor/idempotency key; validate signatures/schema/scope before resume; do not broaden destination, retries or permissions. |
| `JVC-12-B04` | Shared Research Nexus | F2 | Do not fabricate or promote unsupported claims; mark coverage incomplete/stale; preserve source lineage; retry/reindex within budget; expose conflicts and unknowns. |
| `JVC-12-B05` | Federation Trust Exchange | F7 | Deny enrollment/handoff/privileged access; revoke or quarantine affected trust assertion; do not transfer credentials/approval; require reauthentication/re-enrollment through owner service. |
| `JVC-12-B06` | World Lifecycle Observatory | F10 | Mark unavailable/incompatible/degraded; block activation/handoff; retain version and dependency evidence; require compatibility review and explicit approval before re-entry. |
| `JVC-XF-B01` | Unmapped Territories | F11 | Keep content non-executable and isolated; preserve provenance/evidence; block promotion/cleanup/response until validated; no automatic remediation or trust elevation. |
| `JVC-XF-B02` | Possibility Observatory | F3 | Block consequential transition; do not treat timeout as approval; preserve exact request/scope and audit evidence; require fresh authorization after scope change. |
| `JVC-XF-B03` | New World Incubator | F5 | Stop or contain the isolated job; preserve logs/artifacts and seed/config; verify cleanup and resource release; never retry against live targets or outside approved scope. |
| `JVC-XF-B04` | Frontier Quarantine Zone | F11 | Keep content non-executable and isolated; preserve provenance/evidence; block promotion/cleanup/response until validated; no automatic remediation or trust elevation. |
| `JVC-XF-B05` | Frontier Review Council | F3 | Block consequential transition; do not treat timeout as approval; preserve exact request/scope and audit evidence; require fresh authorization after scope change. |
| `JVC-XF-B06` | Expansion Registry | F4 | Fail closed for affected writes/exports/transitions; preserve last verified snapshot and evidence; never silently rewrite/delete; restore only from verified source with explicit recovery gate. |

## 3. Mandatory health and recovery contract

For every eventual authoritative binding, define:
- health owner/service ID, endpoint or event, schema version, timestamp and freshness limit;
- states: healthy, degraded, unavailable, stale, unknown, maintenance and recovery;
- detection threshold, debounce/deduplication, alert priority and false-positive handling;
- failure modes: timeout, crash, stale/conflicting data, dependency loss, quota exhaustion, disk pressure, integrity failure, authorization failure and cancellation;
- retry budget, idempotency, backoff, checkpoint, compensation and stop conditions;
- recovery authority, verified restore source, rollback, audit continuity and post-recovery acceptance;
- user-visible partial completion and explicit distinction between observed, inferred, simulated and unknown state.

No missing signal may be rendered as healthy. No recovery action may broaden permissions or use unverified backup content. A timeout or unavailable approval service never counts as approval.

## 4. Verification requirements

Required future fixtures include positive and negative tests for each applicable profile: stale/missing health, timeout, dependency outage, conflicting state, resource exhaustion, cancellation, recovery from verified snapshot, rollback, duplicate event/replay, authorization denial, audit unavailability and partial data transfer. Exact test IDs, environment, results and evidence remain pending; all checks are planned, not passed.

## 5. Validation

- Building rows assigned: **87/87**.
- Failure profiles: **12**.
- Authoritative health sources asserted: **0**.
- Recovery tests claimed as passed: **0**.
- Runtime recovery/host settings changed: **0**.
- OD-014: **OPEN** pending owner-backed health sources, exact service contracts, verified recovery procedures, accessibility and acceptance evidence.

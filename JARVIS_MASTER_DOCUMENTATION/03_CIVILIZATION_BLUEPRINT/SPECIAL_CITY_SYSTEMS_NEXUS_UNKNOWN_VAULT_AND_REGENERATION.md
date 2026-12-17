# Special City Systems — Nexus, Unknown Vault, Possibility Observatory and Regeneration Complex

**Status:** APPROVED DESIGN. **Implementation authorization:** None.

## 1. Nexus
A city-wide coordination and navigation hub connecting runtime-backed services, districts, missions, knowledge, devices and specialist worlds. It resolves typed references and shows relationships, dependencies, trust paths and current read-model status. It is not a parallel orchestrator. Every link resolves to a registered capability or an explicitly labeled proposal.

**Inputs:** Capability registry, service catalog, event bus, mission graph, device registry, knowledge graph.  
**Outputs:** Navigation intents, relationship views, route proposals, cross-domain context pointers.  
**Failure:** Unresolved ID or stale source is shown as unavailable; never invent a destination.

## 2. Unknown Vault
A governed registry for unresolved questions, ambiguous entities, missing evidence, contradictions, unknown dependencies, unclassified components and incomplete source mappings.

Each entry contains unknown_id, statement/question, domain, source, evidence refs, uncertainty type, impact, owner, review priority, sensitivity, expiry/review date and resolution path. States: New, Triaged, Investigating, Awaiting Evidence, Contested, Resolved, Accepted Unknown, Superseded.

Unknowns are not silently converted into facts. “Accepted Unknown” means consciously left unresolved, not verified.

## 3. Possibility Observatory
A foresight and opportunity surface showing plausible scenarios, emerging signals, capability gaps and user-approved watch topics. Each item is labeled Fact, Signal, Hypothesis, Forecast or Speculation and links to evidence, assumptions, model version and confidence. It proposes experiments and decisions; it does not initiate them.

## 4. Regeneration Complex
A resilience capability for restoration, capability repair proposals, documentation reconciliation, migration planning, post-incident learning and verified recovery.

**Workflow:** Select restore objective → identify known-good snapshot/artifacts → verify hashes and provenance → inspect dependency compatibility → prepare isolated restore → test → produce recovery proposal → obtain approval → execute bounded restore → verify → record outcome. It cannot erase audit history or perform broad destructive cleanup.

## 5. Shared governance
All systems use common identity, policy, audit, data classification, resource budgets and lifecycle governance. City visuals are read-only projections. Operational claims must cite authoritative runtime records. External sources and imported files are untrusted data.

## 6. Acceptance
Unknowns remain explicit; Nexus has no hidden execution path; forecasts expose uncertainty; recovery is evidence-verified; no automatic capability activation; all consequential actions pass the normal approval gate.


## Expansion and World Gate governance

Nexus, Possibility Observatory and the Expansion Frontier may surface candidate worlds and expansion proposals, but proposal lifecycle, trust review, owner approval, resource commitment, connection, revocation and retirement follow EXPANSION_AND_WORLD_GATE_GOVERNANCE.md. Unknown Vault records unresolved compatibility, provenance, license or trust questions; it cannot convert an unresolved item into approval.

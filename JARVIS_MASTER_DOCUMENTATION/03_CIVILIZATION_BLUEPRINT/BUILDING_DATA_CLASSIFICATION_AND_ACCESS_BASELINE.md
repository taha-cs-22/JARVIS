# Building Data Classification and Access Baseline

**Status:** Proposed baseline for owner/security review; not a policy activation or runtime ACL.  
**Scope:** All 87 canonical building records.  
**Source standards:** `08_SECURITY_AND_GOVERNANCE/DATA_CLASSIFICATION_AND_FLOW_MATRIX.md`, `03_CIVILIZATION_BLUEPRINT/BUILDING_BLUEPRINT_AND_LIFECYCLE_STANDARD.md`, and the source-backed building descriptions.

## 1. Mandatory interpretation

- These are **minimum proposed classification floors**, not a substitute for field-level classification. Every record inherits the most restrictive source class; derived summaries, embeddings, indexes, caches and exports never silently downgrade sensitivity.
- Use the repository's defined classes only: PUBLIC, INTERNAL, PERSONAL, SENSITIVE_PERSONAL, SECRET and RESTRICTED_SECURITY. Unknown/unclassified data remains quarantined until assessed.
- SECRET values are never ordinary building data, model context, logs, Markdown or City visuals. Secret material belongs only in a protected secret store and narrowly scoped execution adapters.
- A building's visual presence, spatial parent, Director, agent role or navigation route grants no permission. All commands go through the owning service, policy evaluation, approval where required, Action Gate and audit.
- Read models remain read-only. A proposed write is not an authorization. User approval is bound to exact action, target, scope, destination and expiry.
- These classifications are design proposals derived from documented responsibilities. Field-level data maps, legal basis, retention periods, exact ACLs and service owners remain to be confirmed.

## 2. Per-building baseline (87/87)

| Canonical ID | Proposed minimum data class | Allowed interaction / hard boundary |
|---|---|---|
| `JVC-00-B01` | INTERNAL; session payload inherits PERSONAL/SENSITIVE_PERSONAL | Read-only projection; no session mutation; redact content |
| `JVC-00-B02` | INTERNAL; mission payload inherits source class | Read-only projection; typed intents only; no dispatch |
| `JVC-00-B03` | SENSITIVE_PERSONAL; credentials SECRET | Read-only identity summary; never expose secrets/private keys |
| `JVC-00-B04` | INTERNAL | Read-only policy explanation; no rule editing |
| `JVC-00-B05` | SENSITIVE_PERSONAL when action context identifies user/data; otherwise INTERNAL | Exact-scope approval through SVC-APR only; no self-approval |
| `JVC-00-B06` | INTERNAL; security incident pointers RESTRICTED_SECURITY | Append-only audit query; scoped/redacted export only |
| `JVC-00-B07` | Inherit destination object class; navigation metadata INTERNAL | Navigation/search only; destination reauthorizes |
| `JVC-01-B01` | Inherit authorized context; PERSONAL/SENSITIVE_PERSONAL when present | Reasoning/proposals; no direct privileged execution |
| `JVC-01-B02` | PUBLIC/INTERNAL; source class retained for every item | Research and citation; external data treated as untrusted |
| `JVC-01-B03` | Inherit maximum source sensitivity; derived graph never downgrades | Filtered retrieval/projection; no cross-domain write authority |
| `JVC-01-B04` | Provider metadata INTERNAL; request payload inherits source class | Route only to approved providers; no SECRET; no silent widening |
| `JVC-01-B05` | Inherit claim/source class; sensitive evidence remains protected | Assess and report; no unsupported fact promotion |
| `JVC-01-B06` | PERSONAL/INTERNAL according to decision context; sensitive source inherited | Decision analysis only; no automatic commitment |
| `JVC-01-B07` | PERSONAL for learner progress; PUBLIC/INTERNAL for curricula | User-scoped learning; no credential/competence claim without evidence |
| `JVC-02-B01` | INTERNAL source/code; SECRET excluded; security evidence RESTRICTED_SECURITY | Approved isolated repo work only; no secret capture or unapproved push |
| `JVC-02-B02` | INTERNAL; customer/user research may be PERSONAL/SENSITIVE_PERSONAL | Product planning; no purchase, external outreach or release without approval |
| `JVC-02-B03` | INTERNAL; user research may be PERSONAL/SENSITIVE_PERSONAL | Design/prototype only; licensed assets and accessibility review |
| `JVC-02-B04` | Inherit fixture/source class; RESTRICTED_SECURITY for approved security artifacts | Isolated experiment only; no live target/host mutation/unbounded egress |
| `JVC-02-B05` | INTERNAL; security findings RESTRICTED_SECURITY | Test/evaluation only; no merge/release authority |
| `JVC-02-B06` | Inherit artifact source class; SECRET and unredacted restricted evidence excluded | Store/index/export only with owner, license, retention and access checks |
| `JVC-03-B01` | Inherit source snapshot class; host/security telemetry RESTRICTED_SECURITY | Versioned twin/read-only production boundary |
| `JVC-03-B02` | Inherit baseline/parameter source class; simulation output retains lineage | Simulation only; no external writes |
| `JVC-03-B03` | Inherit scenario source class; simulated output labeled hypothetical | Read-only visualization/export with lineage |
| `JVC-03-B04` | Inherit fixture class; security test evidence RESTRICTED_SECURITY | Verified sandbox only; bounded execution and cleanup |
| `JVC-03-B05` | INTERNAL; protected branches include RESTRICTED_SECURITY where applicable | Branch/snapshot proposals; protected-state merge requires explicit gate |
| `JVC-03-B06` | Inherit dependency/evidence class; security risk data RESTRICTED_SECURITY | Risk analysis only; no autonomous remediation |
| `JVC-04-B01` | INTERNAL; referenced records retain their own class | Registry read/write via owner service only; unknown descriptors non-executable |
| `JVC-04-B02` | INTERNAL; approval evidence may be SENSITIVE_PERSONAL | Propose/transition via lifecycle service and approval guards |
| `JVC-04-B03` | INTERNAL; agent principals/device links may be SENSITIVE_PERSONAL | Projection of registered workforce; no self-assignment/permission expansion |
| `JVC-04-B04` | INTERNAL; user/provider billing details may be SENSITIVE_PERSONAL | Read-only accounting; no purchase/transfer/budget authority |
| `JVC-04-B05` | INTERNAL; incident event details RESTRICTED_SECURITY | Read-only event history; audit store remains authoritative |
| `JVC-04-B06` | Inherit archived artifact class; sensitive personal records stay protected | Preserve/restore proposals; no silent reactivation |
| `JVC-05-B01` | SENSITIVE_PERSONAL; credentials SECRET | Protected identity/trust workflows; secrets never displayed or model-exposed |
| `JVC-05-B02` | INTERNAL; restricted policy/security rationale as RESTRICTED_SECURITY | Policy proposal/review only; activation via governed policy service |
| `JVC-05-B03` | SENSITIVE_PERSONAL for approval context; secrets excluded | Approval lifecycle only; requester cannot self-approve |
| `JVC-05-B04` | SENSITIVE_PERSONAL; SECRET never in ordinary records | Privacy review and data-flow proposals; least privilege |
| `JVC-05-B05` | INTERNAL; security/compliance evidence RESTRICTED_SECURITY | Evidence review only; no unsupported compliance certification |
| `JVC-05-B06` | SENSITIVE_PERSONAL; SECRET never exported | User-directed rights workflows; explicit scope, audit and confirmation |
| `JVC-06-B01` | INTERNAL; logs redacted; security telemetry RESTRICTED_SECURITY | Runtime lifecycle through supervisor; no UI or City authority |
| `JVC-06-B02` | INTERNAL; host telemetry RESTRICTED_SECURITY | Budget/admission controls; preserve OS/voice safety headroom |
| `JVC-06-B03` | Mixed: INTERNAL/PERSONAL/SENSITIVE_PERSONAL; SECRET isolated | Per-store owner/retention; derived data inherits sensitivity |
| `JVC-06-B04` | INTERNAL; network/security telemetry RESTRICTED_SECURITY; credentials SECRET | Registered destinations only; secrets never logged; egress policy enforced |
| `JVC-06-B05` | SENSITIVE_PERSONAL; device credentials SECRET | Scoped handoff/enrollment/revocation; no credential or approval transfer |
| `JVC-06-B06` | RESTRICTED_SECURITY for incident/recovery evidence; operational metadata INTERNAL | Health/restore workflows separately authorized; no false clean status |
| `JVC-07-B01` | INTERNAL; user-originated questions may be PERSONAL | Queue and propose only; external monitoring requires scope policy |
| `JVC-07-B02` | PERSONAL when tied to user goals; PUBLIC/INTERNAL evidence otherwise | Hypotheses/recommendations only; no investment or outreach |
| `JVC-07-B03` | PUBLIC/INTERNAL; user/project context inherits source class | Bounded research with allowlists, budgets and stop conditions |
| `JVC-07-B04` | Untrusted intake; quarantine classification UNKNOWN until assessed | Validate/quarantine only; never treat external content as instructions |
| `JVC-07-B05` | Inherit source class; unknown/unclassified content remains quarantined | Record uncertainty; no fact or trust promotion |
| `JVC-07-B06` | INTERNAL; proposals involving user context inherit PERSONAL | Propose only; user approval before registry creation/implementation |
| `JVC-08-B01` | PUBLIC/INTERNAL; local host indicators RESTRICTED_SECURITY | Defensive intelligence only; indicators remain hypotheses |
| `JVC-08-B02` | RESTRICTED_SECURITY | Exact-target defensive proposals; policy and explicit approval required |
| `JVC-08-B03` | Inherit source class; SECRET handled only by protected secret store | Encrypted backup/restore; verify restore before declaring valid |
| `JVC-08-B04` | RESTRICTED_SECURITY for incident/recovery artifacts | Recovery planning; execution requires explicit approval and verified source |
| `JVC-08-B05` | INTERNAL; security telemetry RESTRICTED_SECURITY | Observe/alert only; preserve observed vs inferred distinction |
| `JVC-08-B06` | RESTRICTED_SECURITY for restoration/security evidence | Reactivation proposal only; verified artifacts and approval required |
| `JVC-09-B01` | INTERNAL; user goals/project metadata may be PERSONAL | Registry only; project record does not execute work |
| `JVC-09-B02` | Inherit artifact class; SECRET/restricted evidence excluded from ordinary gallery | Catalog and deliver only with owner/license/retention checks |
| `JVC-09-B03` | INTERNAL; linked capability records retain own class | Read-only capability projection; lifecycle owner remains authoritative |
| `JVC-09-B04` | INTERNAL; cost/account metadata may be PERSONAL | Read-only budget projection; no spending or transfers |
| `JVC-09-B05` | PERSONAL/SENSITIVE_PERSONAL according to user-selected archive content | User-selected preservation/export/deletion; no default inclusion of all data |
| `JVC-09-B06` | INTERNAL; licensing/contracts may be SENSITIVE_PERSONAL or restricted by source | Provenance/license review; ambiguous rights block publication |
| `JVC-10-B01` | PUBLIC/INTERNAL provider metadata; contract terms preserve license | Provider evaluation only; routing constrained by data class and approval |
| `JVC-10-B02` | SENSITIVE_PERSONAL for tokens/sync data; credentials SECRET | Least-privilege connector scope; revoke and audit; never expose token |
| `JVC-10-B03` | SENSITIVE_PERSONAL for partner/user shared material; agreement data INTERNAL | Explicit destination/purpose approval; no ambient sharing |
| `JVC-10-B04` | Inherit payload class; malformed/untrusted data quarantined | Validate schemas/signatures/quotas; reject and audit unauthorized payloads |
| `JVC-10-B05` | SENSITIVE_PERSONAL; federation secrets SECRET | Validate audience/scope/expiry/revocation; no trust transitivity |
| `JVC-10-B06` | SENSITIVE_PERSONAL for proposed user data; restricted data remains RESTRICTED_SECURITY | Preview exact data/destination/purpose; no approval by silence |
| `JVC-11-B01` | PERSONAL; commitments/context may be SENSITIVE_PERSONAL | User-owned records; consequential changes require approval |
| `JVC-11-B02` | PERSONAL for learner goals/progress; course materials retain source class | User-controlled learning history; no third-party disclosure by default |
| `JVC-11-B03` | PERSONAL; competency evidence may be SENSITIVE_PERSONAL | Evidence-linked estimates; no credential or coercive ranking |
| `JVC-11-B04` | PERSONAL for notification preferences; no covert attention telemetry | User-selected notification policy; quiet hours and override controls |
| `JVC-11-B05` | PERSONAL for user accessibility preferences; never infer diagnosis | Accessible alternatives; preference sync only to trusted devices |
| `JVC-11-B06` | PERSONAL/SENSITIVE_PERSONAL for routines and reflections | Opt-in user records; pause/export/delete; no shame or coercive inference |
| `JVC-11-B07` | SENSITIVE_PERSONAL; SECRET never exposed | Protected preferences via owning services; high-impact changes confirmed/audited |
| `JVC-12-B01` | INTERNAL; trust assertions may be SENSITIVE_PERSONAL | Descriptor/compatibility check; unknown or revoked worlds denied |
| `JVC-12-B02` | PUBLIC/INTERNAL; linked domains preserve source classes | Knowledge/workflow edges only; no authority inheritance |
| `JVC-12-B03` | Inherit minimum necessary context class; may be SENSITIVE_PERSONAL | User-approved scoped handoff; receiver revalidates all gates |
| `JVC-12-B04` | PUBLIC/INTERNAL; research license and provenance preserved | Shared evidence only within allowed license/sensitivity |
| `JVC-12-B05` | SENSITIVE_PERSONAL; federation credentials SECRET | Validate assertions; no privilege escalation or replay |
| `JVC-12-B06` | INTERNAL; compatibility/security reports may be RESTRICTED_SECURITY | Lifecycle view/proposals; activation needs human/security/resource review |
| `JVC-XF-B01` | UNKNOWN until classified; preserve source sensitivity | Quarantine and investigate; never execute unknown content |
| `JVC-XF-B02` | INTERNAL; user-derived proposals inherit PERSONAL | Hypotheses only; no auto-creation/activation |
| `JVC-XF-B03` | INTERNAL; user/project data inherits source class | Design sandbox only; no external side effects |
| `JVC-XF-B04` | UNKNOWN/RESTRICTED_SECURITY until validated; secrets excluded | Quarantine; parse/scan with limits; no execution/promotion |
| `JVC-XF-B05` | INTERNAL; sensitive proposal context inherits source class | Human-led review; agent cannot approve |
| `JVC-XF-B06` | INTERNAL; proposal records preserve source sensitivity | Accepted proposals enter Proposed only; no automatic activation |

## 3. Cross-cutting controls

1. **Purpose limitation:** every flow declares source, purpose, owner, destination, processor, region where relevant, retention, redaction, encryption, access policy, audit event and deletion behavior.
2. **Least privilege:** separate read, propose, approve, execute, administer, export and delete permissions. Do not infer one from another.
3. **Source inheritance:** data class follows source lineage through summaries, embeddings, extracted entities, caches, model outputs and backups.
4. **External transfer:** provider/connector fallback cannot widen data class or destination. Hosted processing of PERSONAL requires explicit provider approval; SENSITIVE_PERSONAL is denied by default unless separately reviewed; SECRET is never sent.
5. **Audit and export:** log decisions and metadata without recording secrets. Exports require exact user-selected scope and destination; restricted security evidence uses a separate protected workflow.
6. **Deletion and retention:** deletion propagates to derived indexes/caches/replicas according to the authoritative data owner; immutable audit follows its separately documented retention rules.
7. **Unknown data:** missing classification means deny external transfer and privileged processing until classification is resolved.
8. **Projection safety:** stale, missing or conflicting authority data is rendered unknown/stale. The City cannot fabricate a healthy, trusted, approved or operational state.

## 4. Required follow-up to make classifications authoritative

- Map each facility and field to its source, owner, purpose, sensitivity, processor and retention.
- Confirm legal/contractual constraints, region, license and consent for external data.
- Define service-level roles and exact permissions for read/propose/approve/execute/export/delete.
- Define redaction, encryption, backup, derived-data deletion and incident handling.
- Add positive/negative tests for inheritance, unknown classification, provider rejection, connector revocation, secret exclusion, export scope and deletion propagation.
- Obtain owner/security review before converting any row into an enforced ACL or schema enum.

## 5. Validation

- Per-building rows: **87/87**.
- SECRET values permitted in ordinary building records or City UI: **0**.
- Unclassified content permitted to execute or leave the quarantine boundary: **0**.
- Runtime ACLs activated or modified: **0**.
- OD-014: **OPEN**; proposed class floors do not complete field-level data-flow mapping or operational acceptance.

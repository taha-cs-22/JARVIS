# Universal Interface and Device Ecosystem

**Status:** APPROVED DESIGN SCOPE.  
**Decision owner:** User.  
**Implementation authorization:** None.  
**Scope:** Consistent JARVIS interaction and context continuity across enrolled devices and interface surfaces.

## 1. Mission and principles

Provide consistent JARVIS identity, context and task continuity across desktop, optional mobile companion, browser surfaces, voice endpoints and future approved devices while preserving one authoritative runtime, one policy model and explicit device trust.

The ecosystem is not a collection of independent JARVIS installations. Clients are interfaces to the user's authorized runtime and services. Device diversity changes presentation and available input/output capabilities, not task ownership, permission or autonomy.

Principles:
- One canonical user identity and operational reality.
- Runtime and domain services own state; clients own presentation and local transient input.
- Enroll explicitly; deny unknown/revoked devices by default.
- Share minimum context needed for the active task.
- Read permission and write permission are separate.
- Revalidate policy and approval at action time.
- Offline work is bounded and reconciled, never blindly replayed.
- Accessibility and privacy apply consistently across all surfaces.

## 2. Architecture and responsibilities

- **Central Runtime:** owns conversation/session coordination, mission state, agent orchestration and event continuity.
- **Identity & Policy:** authenticates principals/devices and authorizes data/actions.
- **Device Gateway:** enrollment, pairing, trust, capability negotiation, connectivity, handoff and revocation.
- **Context Continuity Service:** packages minimum task context and tracks handoff lineage/expiry.
- **Client surfaces:** desktop, mobile, browser, voice-only and future interfaces; render authorized projections and submit typed commands.
- **External Relations:** governs connector/provider/device relationships and data egress.
- **Audit/Observability:** records enrollment, grants, handoffs, revocation and consequential commands.

No client becomes a second source of truth for mission, approval, identity, capability or artifact state.

## 3. Device identity and enrollment

A device record includes:
- Stable device ID, user/owner and device type.
- Human-readable name and enrollment time.
- Authentication/pairing method and credential reference.
- Trust state and security posture evidence where available.
- Supported input/output modalities and capabilities.
- OS/platform/version and protocol compatibility.
- Data scope, permitted task classes and access policy.
- Local storage/encryption and offline capability.
- Last seen/verified time and risk signals.
- Revocation state, reason and audit history.

Enrollment requires user presence and explicit pairing/consent. The user chooses device name, capabilities to enable, data scope and trust level. A successful account login alone does not imply permission to access all personal data or execute actions.

Unknown, untrusted, lost or revoked devices receive no sensitive context. Device replacement and re-enrollment create a new trust decision rather than inheriting old grants.

## 4. Capability negotiation and presentation

A client advertises screen size, audio input/output, camera availability if explicitly enabled, keyboard/pointer, assistive technology support, resource class, connectivity and offline behavior. Runtime selects a suitable interface representation without changing the underlying mission or approval state.

Examples:
- Desktop may provide full Idea Workspace and City navigation.
- Mobile may provide compact voice interaction, notifications and bounded task review.
- Browser surfaces may provide selected read-only or explicitly scoped workflows.
- Voice-only endpoints may converse and request clarification but cannot expose hidden visual context.
- Future device/embedded endpoints require their own enrollment and safety review.

Capability downgrade must not silently remove critical warnings or bypass a required confirmation. If a device cannot present an approval detail adequately, the action remains pending for a suitable interface.

## 5. Context handoff contract

A handoff package contains only the minimum necessary:
- Handoff ID, source and destination device IDs.
- Runtime/session and conversation/task references.
- Current mission/WP state and canonical version.
- Concise task summary, constraints and unresolved questions.
- Approved scope reference (not an ambient transferable permission).
- Artifact pointers and access requirements.
- Provenance/freshness and data classification.
- Expiry, revocation and replay protection metadata.

Sensitive payloads are fetched from the authoritative owner after destination authorization; avoid copying full histories by default. Approval tokens are not transferable as ambient authority. Receiving devices reauthenticate as required and recheck policy at the moment of action.

## 6. Continuity and synchronization

Handoff is a context transfer, not a runtime transfer. The runtime remains authoritative. The destination attaches to the same runtime/session or creates a new explicitly linked session according to user choice.

State synchronization uses canonical IDs, versions, event cursors and conflict detection. Clients may cache bounded projections with freshness metadata. Edits are submitted as versioned commands to the owner. Conflicts preserve both versions and require resolution; never silently overwrite user work.

Multiple clients may be connected concurrently, but concurrent consequential actions are serialized or guarded by optimistic concurrency and policy revalidation.

## 7. Offline behavior

Offline clients may hold encrypted, bounded drafts or explicitly permitted cached content. They must:
- Clearly show offline/stale state.
- Enforce local retention and storage limits.
- Prevent expired approvals or credentials from being replayed.
- Queue only actions whose offline queuing was explicitly allowed.
- Require online policy revalidation before consequential execution.
- Preserve conflicting edits for review.
- Purge or invalidate sensitive caches on revocation when connectivity returns.

Offline mode is not a bypass for access control, payment, publication, external messaging or destructive actions.

## 8. Device loss, revocation and incident handling

The user can revoke a device or session. Revocation invalidates refresh credentials, context packages, pending handoffs and cached authorization where feasible. The runtime denies new access and records the event.

If device compromise is suspected, stop sensitive sync, invalidate grants, assess exposed context and require explicit re-enrollment. Remote wipe or account-level actions are separate consequential operations and require approval unless governed by a separately approved emergency policy.

## 9. Privacy, security and resource constraints

- Encrypt device-to-runtime transport and local sensitive storage.
- Bind requests to authenticated device identity and session context.
- Use replay protection, nonce/expiry and request idempotency.
- Separate display permission from action permission.
- Apply data classification and field-level projection filtering.
- Avoid sending private audio/history to devices that do not need it.
- Bound sync frequency, background network use, local cache and battery/CPU consumption.
- Do not infer speaker identity or disability as authentication/authorization.
- Keep credentials in protected secret facilities; never in handoff summaries.

## 10. Failure behavior

| Failure | Required behavior |
|---|---|
| Pairing incomplete | Device remains untrusted |
| Device capability mismatch | Restrict feature; retain safe alternative |
| Handoff expired/revoked | Reject package and fetch fresh authorized context |
| Runtime unavailable | Show unavailable; do not create shadow authority |
| Offline conflict | Preserve both versions and request reconciliation |
| Credential revoked | Stop access and invalidate pending handoffs |
| Destination loses trust | Stop sensitive context delivery |
| Protocol/schema mismatch | Fail closed and report compatible versions |

## 11. Acceptance criteria

1. Enrollment requires explicit user presence and scoped consent.
2. Device identity, trust and revocation are auditable.
3. Context handoff includes minimum context, provenance and expiry.
4. Approval/credentials do not transfer as ambient authority.
5. Multiple clients attach to one operational reality.
6. Offline drafts are encrypted/bounded and consequential actions revalidate online.
7. Revocation blocks future access and invalidates handoffs.
8. Capability negotiation preserves warnings and accessibility.
9. No device becomes an independent mission or approval authority.

## 12. Related canonical documents

- `19_CAPABILITY_DOSSIERS/CAP-013_UNIVERSAL_INTERFACE_AND_DEVICE_ECOSYSTEM.md`
- `19_CAPABILITY_DOSSIERS/CAP-024_UNIVERSAL_CONTEXT_CONTINUITY.md`
- `05_INTELLIGENCE_AND_AGENTS/THREAT_INTELLIGENCE_AND_DIGITAL_PROTECTION.md`
- `07_DATA_MEMORY_AND_KNOWLEDGE/` (sovereignty and temporal context)
- `08_SECURITY_AND_GOVERNANCE/` (identity, grants, policy and audit)
- `14_OPERATIONS_AND_RECOVERY/RUNTIME_LIFECYCLE_AND_RECOVERY.md`
- ADR-0013.

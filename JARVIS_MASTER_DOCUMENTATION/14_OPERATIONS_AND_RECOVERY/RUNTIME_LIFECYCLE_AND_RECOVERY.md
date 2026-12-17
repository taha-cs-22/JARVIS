# Runtime Lifecycle and Recovery

**Status:** APPROVED DESIGN.  
**Decision owner:** User.  
**Implementation authorization:** None.  
**Scope:** Per-user runtime startup, supervision, Desktop attachment, session continuity, health, interruption recovery, backup and restoration.

## 1. Purpose and non-negotiable behavior

JARVIS runtime is a persistent per-user background process that owns operational state and continues independently of the Desktop presentation. The Desktop is a client: opening, closing, crashing or reconnecting the UI must not create a second runtime or duplicate active work.

Approved startup direction:
- Start after the user's interactive logon through a per-user Windows Scheduled Task.
- No pre-logon execution or service-account operation is required.
- A 20-second post-logon delay is accepted to avoid racing the desktop/session environment.
- Runtime starts in the background; the Desktop window does not auto-open.
- Local wake-word and voice interaction become available only after the user session is established and runtime readiness is confirmed.
- Hidden Mode keeps runtime and wake-word operation available without forcing visible UI.
- Startup, recovery and shutdown behavior must be observable and controllable by the user.

These are design decisions, not evidence that the current host is clean or that any particular task is presently installed/enabled.

## 2. Process and ownership model

Separate responsibilities:
- **Runtime Supervisor:** process lifecycle, startup, health, shutdown, restart policy and child-process supervision.
- **Core Runtime:** session orchestration, conversation context, mission/work-package coordination, event processing and durable operational state.
- **Voice subsystem:** wake-word, audio capture, STT/TTS and interruption lifecycle under explicit privacy controls.
- **Agent workers:** bounded task execution; never become the owner of global runtime state.
- **Desktop client:** presentation, input, navigation and command requests; reconnects to the existing runtime.
- **Persistence layer:** durable records, event/checkpoint state and recovery metadata.
- **Policy/approval services:** authoritative permissions and action decisions.

A single per-user runtime identity/instance lease prevents duplicate startup. The lease must be tied to process identity and recoverable after crash; stale leases may be reclaimed only after confirming the previous owner is gone. A PID alone is not a durable identity.

## 3. Lifecycle state machine

Runtime states:
1. **NotConfigured** — no approved runtime configuration exists.
2. **Disabled** — user or policy disabled startup.
3. **Starting** — prerequisites and process initialization underway.
4. **Initializing** — configuration, storage, policy and core services loading.
5. **Ready** — core services healthy and accepting authorized requests.
6. **Degraded** — core runtime remains available but one or more noncritical subsystems are impaired.
7. **Stopping** — new work admission is closed; active work is checkpointed/cancelled according to policy.
8. **Stopped** — process exited normally.
9. **Recovering** — reconciling durable state and interrupted operations.
10. **Unavailable** — readiness could not be established safely.

Health must distinguish healthy, degraded, unavailable, disabled and not configured. A process existing is not equivalent to Ready. Voice readiness, Desktop connectivity, provider availability and agent capacity are separate health dimensions.

## 4. Startup sequence

1. Windows interactive user logon occurs.
2. The per-user Scheduled Task waits the approved delay.
3. Supervisor checks configuration location, schema/version, user profile availability and required storage access.
4. Supervisor acquires the single-instance lease.
5. Runtime validates durable state and performs recovery/reconciliation before accepting new missions.
6. Policy, approval, audit and identity services initialize before tools/agents can perform consequential actions.
7. Local voice components initialize under the current privacy and device-permission settings.
8. Runtime publishes a readiness snapshot with subsystem-level status.
9. Desktop may attach when launched by the user; no window is opened automatically.
10. Local wake-word listening is enabled only after voice readiness and applicable privacy settings are confirmed.

If a required security, integrity, policy or storage prerequisite fails, runtime remains unavailable or degraded and reports the exact reason. It must not bypass the failed gate to appear Ready.

## 5. Desktop attach, reconnect and Hidden Mode

The Desktop client discovers the current runtime through an authenticated local IPC boundary. The handshake establishes runtime instance ID, protocol version, session identity, capabilities, authorization context and last-known event cursor.

On UI restart:
- Discover and authenticate to the existing runtime.
- Reconcile the UI's last event cursor with the runtime.
- Request a fresh authorized projection.
- Rebuild transient presentation state without duplicating missions or agents.
- Show stale/unavailable status if reconciliation is incomplete.

If the runtime is absent, the UI may offer the user a controlled start/recovery action. It must not silently spawn multiple runtimes. Hidden Mode means no visible window, not a stopped runtime; changing visibility must not alter identity, memory, permissions, autonomy or approval policy.

## 6. Durable state and interruption handling

Persist, as appropriate:
- Runtime/session identity and lifecycle transitions.
- Mission/work-package state and dependency progress.
- Approval references and policy decisions (with validity/revocation checks).
- Event sequence/cursors and idempotency keys.
- Agent assignment and checkpoint metadata.
- Artifact references and versions.
- Resource reservations/usage and external operation receipts.
- Audit records and recovery decisions.

A checkpoint must identify the last known completed step, input/output artifact references, side effects, idempotency key, owner/version and evidence needed to resume. Sensitive payloads are minimized and encrypted according to data classification.

Interrupted work is classified as:
- **Resumable:** safe to continue from a verified checkpoint.
- **NeedsReview:** external side effect or state is uncertain; require reconciliation or user decision.
- **Interrupted:** no safe automatic continuation.
- **Terminal:** completed, failed, cancelled or expired.

Never blindly replay an uncertain external action. Before retry, query/reconcile the external system where authorized, use idempotency guarantees where available, and obtain renewed approval if scope or assumptions changed.

## 7. Shutdown, pause and cancellation

Graceful shutdown closes admission for new work, emits a lifecycle event, stops new delegation, checkpoints resumable tasks, cancels cancellable operations and records unresolved work. Hard termination may leave work needing review; startup recovery must detect this.

A user pause can stop new missions or background discovery without disabling emergency shutdown or corrupting durable state. Cancellation is cooperative and bounded; a tool that cannot confirm cancellation remains in an uncertain state rather than being marked stopped.

## 8. Recovery and reconciliation

Recovery proceeds in controlled stages:
1. Establish runtime identity and storage integrity.
2. Load durable snapshots and replay valid events after the checkpoint.
3. Validate schema and version compatibility.
4. Reconcile incomplete commands and external side effects.
5. Recheck current permissions, approval expiry and policy; never resurrect revoked grants.
6. Rebuild disposable projections and caches.
7. Mark uncertain work NeedsReview.
8. Restore subsystem readiness only after its own checks pass.

Recovery must be idempotent. Repeating recovery cannot create duplicate missions, duplicate payments/requests, duplicate agents or conflicting artifacts.

## 9. Backup and restore

Backups require encryption, integrity verification, retention rules, restore drills and explicit consent for cross-device migration. Backup scope must distinguish durable user data from caches, temporary audio, logs and credentials.

Restore must:
- Verify package integrity and schema compatibility.
- Preserve provenance and version history.
- Avoid restoring revoked credentials, expired approvals, old sessions or unsafe executable state.
- Revalidate connector/device grants with the current policy authority.
- Offer selective restore and conflict reporting.
- Keep the source backup immutable until verification completes.

A successful backup is not proof that restore works; restore drills are required. No cloud backup or external storage destination is assumed or authorized by this specification.

## 10. Observability and resource behavior

Expose runtime state, startup duration, subsystem readiness, restart count, last successful checkpoint, pending recovery items, queue depth, CPU/RAM/disk/network use and error categories. Logs must be structured, timestamped, correlated and redacted.

The runtime prioritizes core voice/session reliability over speculative discovery, City ambience and optional visual effects. Under pressure, throttle optional agents, background indexing, simulation and rendering before compromising policy, audit or durable state.

## 11. Failure behavior

| Failure | Required behavior |
|---|---|
| Duplicate start request | Reuse/attach to existing instance; do not spawn another |
| Lease owner uncertain | Fail closed and report; do not steal lease based on timeout alone |
| Storage unavailable/corrupt | Do not accept consequential work; preserve diagnostic evidence |
| Policy service unavailable | Block protected actions; expose degraded state |
| Voice device unavailable | Runtime remains available with voice degraded; no false wake readiness |
| Desktop crash | Runtime continues; client reconnects and reconciles |
| Runtime crash | Supervisor recovery follows bounded restart policy; uncertain work needs review |
| Provider unavailable | Use only an authorized fallback or report unavailable |
| Event gap/schema mismatch | Mark projections incomplete and reconcile before trusted display |
| Backup integrity failure | Reject restore and preserve original backup |

## 12. Acceptance criteria

1. Runtime starts only after interactive logon with the accepted delay and does not open the UI.
2. Desktop close/reopen does not duplicate runtime, mission or agent state.
3. Hidden Mode preserves background runtime and local wake-word subject to privacy settings.
4. Readiness reflects subsystem health and never fabricates success.
5. Crash recovery is idempotent and marks uncertain side effects NeedsReview.
6. Expired/revoked approvals and credentials are not resurrected.
7. Backup integrity and restore drills are independently verified.
8. Resource pressure degrades optional work before core safety/runtime behavior.
9. Every lifecycle/recovery transition is auditable and privacy-filtered.

## 13. Related canonical documents

- `02_MASTER_ARCHITECTURE/MASTER_ARCHITECTURE_DETAILED.md`
- `04_VOICE_AND_EXPERIENCE/` (voice readiness and Desktop lifecycle)
- `06_MISSIONS_AND_OPERATIONS/MISSION_AND_WORK_PACKAGE_LIFECYCLE.md`
- `08_SECURITY_AND_GOVERNANCE/` (identity, policy, approvals and audit)
- `09_INFRASTRUCTURE_AND_RESOURCES/`
- `13_TESTING_AND_ACCEPTANCE/`
- ADR-0013.

# System Context and External Actors

**Document ID:** JARVIS-ARCH-CONTEXT-001
**Status:** Approved design context; implementation authorization: none.
**Purpose:** Define JARVIS in relation to its human owner, local operating environment, model providers, external tools, storage, connected devices and future specialist worlds. This is the system boundary and trust model, not a final process/deployment topology.

## 1. System boundary

JARVIS is a local-first personal desktop intelligent operations platform. Its authoritative runtime, identity, policy, approval, audit and mission state remain under the user's control. Voice, Desktop, City, Idea Workspace and device clients are interaction/presentation surfaces over that governed system.

The system includes six coordinated logical domains: Experience, Intelligence, Operations, Governance, Data and Infrastructure. Their logical separation does not require separate processes or microservices. Domain ownership and authority remain explicit even when components share a process.

## 2. System context

```mermaid
flowchart TB
    USER[Human Owner]
    subgraph JARVIS[JARVIS Governed Personal AI Environment]
        EXP[Experience: Voice / Desktop / Civilization / Idea Workspace]
        INTEL[Intelligence: Intent / Context / Reasoning / Planning / Verification]
        OPS[Operations: Projects / Missions / Work Packages / Agents / Tools]
        GOV[Governance: Identity / Policy / Approval / Audit / Data Rights]
        DATA[Data: Memory / Knowledge / Events / Artifacts / Provenance]
        INFRA[Infrastructure: Runtime / Resources / Storage / Gateways / Recovery]
        EXP <--> INTEL
        INTEL <--> OPS
        OPS <--> GOV
        INTEL <--> DATA
        OPS <--> DATA
        INFRA --- EXP
        INFRA --- INTEL
        INFRA --- OPS
        INFRA --- GOV
        INFRA --- DATA
    end
    OS[Local Operating System and Devices]
    MODELS[Configured Model Providers]
    EXT[External APIs and Services]
    FILES[Local Files and Project Workspaces]
    USER <--> EXP
    INFRA <--> OS
    INTEL <--> MODELS
    OPS <--> EXT
    DATA <--> FILES
```

This diagram shows logical relationships only. It does not authorize unrestricted access, imply every integration is enabled, or select a process topology.

## 3. Primary human actor

### Human Owner / Product Owner

The human owner:
- Defines goals, priorities, constraints and acceptable trade-offs.
- Reviews proposals, plans, evidence and mission outcomes.
- Grants approvals when required, bound to the exact scope and version.
- Controls identity, settings, provider configuration, permissions and data rights.
- Reviews audit history, exceptions, uncertainty and recovery outcomes.
- Retains authority over core policies, trust roots and permissions.

The system shall make user control understandable and practical, not merely technically possible. Silence, agent consensus, model output, memory or a successful simulation cannot substitute for required approval.

## 4. Internal logical domains

### 4.1 Experience domain
Provides voice interaction, Energy Core visibility modes, adaptive visual presentation, Desktop workspaces, Civilization visualization, Idea Workspace, dashboards, notifications, accessibility and device interaction. It may create typed intents and display authoritative read models; it is not an authority for mission state, permissions or execution.

### 4.2 Intelligence domain
Interprets intent, manages scoped context, reasons, researches, verifies claims, plans, compares alternatives, simulates options and prepares recommendations. It may request operations but cannot bypass governance. Model output is untrusted data.

### 4.3 Operations domain
Owns project, mission, work-package, task, workflow, agent invocation, tool execution, artifact, verification, delivery and evaluation lifecycles. Execution is mediated by policy, scoped approval, isolation, budgets and audit.

### 4.4 Governance domain
Owns identity, authentication, authorization, policy decisions, approval records, action admission, audit requirements, data sovereignty and security controls. This domain is authoritative for permission decisions and fails closed when required authority evidence is missing or ambiguous.

### 4.5 Data domain
Owns structured operational records, memory adapters, knowledge, event history, artifact metadata, provenance and retention metadata. Data access is policy-aware. Memory and derived knowledge are not substitutes for authoritative source records.

### 4.6 Infrastructure domain
Owns runtime lifecycle, singleton/process supervision, local IPC, provider gateways, local device access, resource accounting, storage, networking, backup/recovery and controlled external connections. Infrastructure supplies capabilities but does not independently grant their use.

## 5. External systems and trust boundaries

| External party/system | Typical interaction | Trust posture | Required controls |
|---|---|---|---|
| Local operating system | Startup, files, audio, processes, devices, notifications, credential facilities | Privileged local boundary | Explicit scopes, process isolation, least privilege, audit |
| Local project files | Read/write source and artifacts | User-data boundary | Workspace scope, path validation, backup, provenance |
| Hosted model provider | Inference requests/responses | External data processor; output untrusted | Provider policy, data classification, minimization, secret protection, disclosed egress |
| External APIs/services | Read/write operations and events | Untrusted external boundary | Registered tool/connector, least privilege, approval, quotas, validation, audit |
| External agents | Delegated analysis or work | Untrusted collaborator | Identity, scoped task, isolation, output validation, independent review |
| Cloud infrastructure | Optional compute/storage | External infrastructure | Explicit deployment authorization, encryption, access controls, cost and retention limits |
| Simulation world | Synthetic state and what-if execution | Isolated environment | No implicit production credentials, network or side effects |
| Future physical devices | Commands and telemetry | High-impact safety boundary | Device identity, safety interlocks, bounded commands, explicit authorization and emergency stop |
| Trusted devices | Context and approved interaction | Separate device trust boundary | Enrollment, revocation, minimum scopes, session and audit controls |

No external actor or provider may become an authority over JARVIS identity, policy, approval or audit.

## 6. Trust-boundary rules

- Model output is untrusted input, not policy or permission.
- Agent output is untrusted until validated against task scope and evidence.
- External tool responses are untrusted until schema, content and provenance validation.
- Retrieved memory is advisory, access-controlled and freshness-aware.
- Visual state, City ambience and dashboards are projections, not authority.
- User approval is valid only within its recorded operation, target, environment, limits and validity.
- Credentials are secret references, never ordinary prompt context.
- Simulated environments must not silently connect to production resources.
- Context crossing a project, agent, device, provider or trust zone requires explicit data and access checks.
- Missing or ambiguous authorization evidence denies protected actions.

## 7. Context-level data flow

1. User requests enter through an authorized Experience interface.
2. Identity, device, language, intent, sensitivity and session context are resolved.
3. Intelligence interprets the request and retrieves only authorized data.
4. Ambiguity is clarified; discussion, research, preparation and execution intent remain distinct.
5. Read operations and analysis use authorized data paths.
6. Proposed operations become explicit missions/work packages when complexity warrants.
7. The policy engine evaluates protected actions and obtains approval when required.
8. The action gate revalidates scope and dispatches registered tools/agents.
9. Results are independently verified and stored as artifacts/events with provenance.
10. Dashboards and Civilization views read authoritative state and expose freshness.
11. Appropriate experiences/outcomes may be retained for advisory memory, subject to consent, sensitivity and retention policy.

## 8. Deployment boundary

The initial deployment is local-first on Windows, with optional configured online model/API providers. The runtime is independent from the Desktop UI process and starts through the approved per-user after-logon background-startup direction; the UI does not auto-open. The exact process/service topology and technology choices remain governed by current runtime specifications, ADRs and target-hardware evidence.

This document does not authorize pre-logon services, cloud deployment, external account setup, paid services, device actuation or unrestricted OS/network access.

## 9. Context-level failure scenarios

- Local OS audio device unavailable.
- Model provider unavailable, rate-limited or returns malformed output.
- Internet disconnected or external API returns hostile/invalid data.
- Local disk reaches configured low-space threshold.
- Runtime process crashes or singleton ownership is uncertain.
- UI process crashes independently.
- Agent stalls, conflicts or exceeds its budget.
- Event delivery is duplicated, delayed or missing.
- Memory/knowledge service is unavailable or stale.
- Visual engine fails while authorized missions continue.
- User revokes an integration during an active mission.
- Credential expires or approval becomes invalid during work.
- Simulation attempts to access production resources.

Each scenario must have explicit degradation, notification, audit and recovery behavior in the detailed subsystem documents. Uncertain side effects are reconciled or marked for review, not blindly replayed.

## 10. Technology decisions outside this context baseline

This document does not select a particular database, 3D engine, speech provider, cloud provider, message broker, desktop framework or agent framework. Those decisions require detailed subsystem analysis and, where performance-sensitive, comparative benchmark evidence. License, privacy, security, compatibility, Windows support, resource use, cost and reversibility are mandatory review dimensions.

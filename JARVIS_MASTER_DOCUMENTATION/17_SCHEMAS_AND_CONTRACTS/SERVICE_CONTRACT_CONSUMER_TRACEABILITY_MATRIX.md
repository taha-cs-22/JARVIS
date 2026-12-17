# Service Contract and Consumer Traceability Matrix

**Status:** Logical design traceability only; no endpoint, transport, implementation or compatibility-test evidence is claimed.  
**Service catalog source:** `03_TECHNICAL_DATA_ARCHITECTURE/02_SERVICE_BOUNDARIES_AND_COMPONENT_CATALOG.md`.  
**Building candidate source:** `03_CIVILIZATION_BLUEPRINT/BUILDING_TO_SERVICE_OWNERSHIP_CANDIDATE_CROSSWALK.md`.

## 1. Contract interpretation

- SVC IDs and interface names are logical contracts, not deployed endpoints or runtime bindings.
- Building consumers are candidate relationships from the 87-row crosswalk; they are not owner-approved dependencies.
- Each service remains the sole authoritative owner of its domain. Other buildings consume typed APIs/events or read models; no cross-service private-store writes.
- A service may be consolidated into the same process as another service without collapsing its logical ownership boundary.
- City buildings are projections/entry points and do not automatically own the underlying service.
- A service with no candidate building consumer requires an explicit domain-placement decision or documented non-City rationale.

## 2. Service catalog and candidate building consumers

| Service ID | Logical service | Owns | Declared logical interfaces | Candidate building consumers | Contract status |
|---|---|---|---|---|---|
| `SVC-IDN` | Identity Service | User, agent, device and service principals | ResolvePrincipal, AuthenticateSession | `JVC-00-B03`, `JVC-00-B07`, `JVC-05-B01`, `JVC-05-B06`, `JVC-06-B04`, `JVC-06-B05`, `JVC-08-B03`, `JVC-09-B01`, `JVC-10-B02`, `JVC-10-B03`, `JVC-10-B05`, `JVC-11-B07`, `JVC-12-B01`, `JVC-12-B03`, `JVC-12-B05` | LOGICAL_ONLY / NOT_BOUND |
| `SVC-POL` | Policy Engine | Policy evaluation and capability decisions | EvaluatePolicy | `JVC-00-B04`, `JVC-00-B05`, `JVC-01-B04`, `JVC-05-B01`, `JVC-05-B02`, `JVC-05-B03`, `JVC-05-B04`, `JVC-05-B06`, `JVC-06-B04`, `JVC-06-B05`, `JVC-06-B06`, `JVC-07-B04`, `JVC-08-B02`, `JVC-08-B06`, `JVC-09-B01`, `JVC-10-B01`, `JVC-10-B02`, `JVC-10-B03`, `JVC-10-B04`, `JVC-10-B05`, `JVC-10-B06`, `JVC-11-B04`, `JVC-11-B07`, `JVC-12-B01`, `JVC-12-B03`, `JVC-12-B05`, `JVC-XF-B04`, `JVC-XF-B05` | LOGICAL_ONLY / NOT_BOUND |
| `SVC-APR` | Approval Engine | Approval requests, scope, expiry and decision | RequestApproval, ResolveApproval | `JVC-00-B02`, `JVC-00-B03`, `JVC-00-B05`, `JVC-02-B02`, `JVC-03-B05`, `JVC-04-B02`, `JVC-05-B02`, `JVC-05-B03`, `JVC-08-B02`, `JVC-08-B04`, `JVC-08-B06`, `JVC-10-B03`, `JVC-10-B06`, `JVC-11-B01`, `JVC-11-B06`, `JVC-11-B07`, `JVC-12-B03`, `JVC-12-B06`, `JVC-XF-B05`, `JVC-XF-B06` | LOGICAL_ONLY / NOT_BOUND |
| `SVC-AUD` | Audit Ledger | Append-only action and decision records | AppendAudit, QueryAudit | `JVC-00-B03`, `JVC-00-B04`, `JVC-00-B05`, `JVC-00-B06`, `JVC-01-B04`, `JVC-01-B05`, `JVC-03-B05`, `JVC-03-B06`, `JVC-04-B01`, `JVC-04-B02`, `JVC-04-B05`, `JVC-05-B01`, `JVC-05-B02`, `JVC-05-B03`, `JVC-05-B04`, `JVC-05-B05`, `JVC-06-B03`, `JVC-06-B05`, `JVC-06-B06`, `JVC-07-B05`, `JVC-08-B02`, `JVC-08-B03`, `JVC-09-B04`, `JVC-09-B05`, `JVC-09-B06`, `JVC-10-B01`, `JVC-10-B02`, `JVC-10-B04`, `JVC-10-B05`, `JVC-10-B06`, `JVC-11-B07`, `JVC-12-B05`, `JVC-XF-B05`, `JVC-XF-B06` | LOGICAL_ONLY / NOT_BOUND |
| `SVC-INT` | Intent Service | Parsed user intent and ambiguity state | InterpretIntent | `JVC-01-B01`, `JVC-07-B01`, `JVC-XF-B01` | LOGICAL_ONLY / NOT_BOUND |
| `SVC-CTX` | Context Service | Session and task context assembly | BuildContext | `JVC-01-B01`, `JVC-01-B03`, `JVC-12-B03` | LOGICAL_ONLY / NOT_BOUND |
| `SVC-REA` | Reasoning Service | Candidate analyses and structured conclusions | ProduceAnalysis | `JVC-01-B01`, `JVC-01-B06`, `JVC-07-B02`, `JVC-07-B06`, `JVC-XF-B02` | LOGICAL_ONLY / NOT_BOUND |
| `SVC-PLN` | Planning Service | Plans, dependencies and estimates | CreatePlan, ValidatePlan | `JVC-00-B02`, `JVC-01-B01`, `JVC-01-B06`, `JVC-02-B02`, `JVC-07-B02`, `JVC-07-B06`, `JVC-XF-B02`, `JVC-XF-B03` | LOGICAL_ONLY / NOT_BOUND |
| `SVC-MIS` | Mission Service | Mission/task lifecycle and assignments | CreateMission, TransitionMission | `JVC-00-B02`, `JVC-00-B07`, `JVC-02-B01`, `JVC-02-B02`, `JVC-04-B03`, `JVC-08-B02`, `JVC-08-B04`, `JVC-09-B01`, `JVC-11-B01`, `JVC-12-B03` | LOGICAL_ONLY / NOT_BOUND |
| `SVC-AGT` | Agent Registry & Runtime | Agent definitions, invocation and state | ResolveAgent, InvokeAgent | `JVC-00-B02`, `JVC-02-B01`, `JVC-04-B03`, `JVC-06-B02` | LOGICAL_ONLY / NOT_BOUND |
| `SVC-SKL` | Skill Registry | Skill contracts, versions and tests | ResolveSkill | `JVC-01-B07`, `JVC-02-B01`, `JVC-04-B03`, `JVC-12-B01` | LOGICAL_ONLY / NOT_BOUND |
| `SVC-WFL` | Workflow Service | Durable workflow definitions and runs | StartWorkflow, ResumeWorkflow | `JVC-00-B02`, `JVC-02-B01`, `JVC-02-B02`, `JVC-06-B01`, `JVC-08-B02`, `JVC-12-B03`, `JVC-XF-B03` | LOGICAL_ONLY / NOT_BOUND |
| `SVC-TOL` | Tool Registry & Broker | Tool metadata and governed invocation | DiscoverTool, InvokeTool | `JVC-01-B02`, `JVC-01-B07`, `JVC-02-B01`, `JVC-02-B04`, `JVC-02-B05`, `JVC-03-B04`, `JVC-05-B04`, `JVC-05-B05`, `JVC-06-B04`, `JVC-07-B03`, `JVC-07-B04`, `JVC-08-B01`, `JVC-08-B02`, `JVC-09-B06`, `JVC-10-B02`, `JVC-10-B04`, `JVC-XF-B04` | LOGICAL_ONLY / NOT_BOUND |
| `SVC-MDL` | Model Gateway | Provider abstraction, routing and usage | Generate, Embed, Stream | `JVC-00-B01`, `JVC-01-B04`, `JVC-04-B04`, `JVC-06-B02`, `JVC-10-B01` | LOGICAL_ONLY / NOT_BOUND |
| `SVC-KNW` | Knowledge Service | Sources, evidence, indexing and retrieval | IngestSource, RetrieveEvidence | `JVC-00-B07`, `JVC-01-B02`, `JVC-01-B03`, `JVC-01-B05`, `JVC-01-B06`, `JVC-01-B07`, `JVC-02-B06`, `JVC-03-B01`, `JVC-03-B03`, `JVC-03-B06`, `JVC-04-B01`, `JVC-05-B04`, `JVC-05-B05`, `JVC-05-B06`, `JVC-06-B03`, `JVC-07-B01`, `JVC-07-B02`, `JVC-07-B03`, `JVC-07-B04`, `JVC-07-B05`, `JVC-07-B06`, `JVC-08-B01`, `JVC-09-B02`, `JVC-09-B03`, `JVC-09-B06`, `JVC-10-B06`, `JVC-11-B02`, `JVC-11-B03`, `JVC-12-B02`, `JVC-12-B04`, `JVC-XF-B01`, `JVC-XF-B02`, `JVC-XF-B04` | LOGICAL_ONLY / NOT_BOUND |
| `SVC-MEM` | Memory Service | Episodic/semantic memory and Hindsight adapter | RecordExperience, Recall | `JVC-05-B04`, `JVC-05-B06`, `JVC-06-B03`, `JVC-09-B05`, `JVC-11-B01`, `JVC-11-B02`, `JVC-11-B03`, `JVC-11-B06`, `JVC-11-B07` | LOGICAL_ONLY / NOT_BOUND |
| `SVC-PRJ` | Project Service | Project workspaces and artifacts | GetProject, LinkArtifact | `JVC-01-B07`, `JVC-02-B01`, `JVC-02-B02`, `JVC-02-B03`, `JVC-02-B04`, `JVC-02-B05`, `JVC-02-B06`, `JVC-03-B02`, `JVC-03-B05`, `JVC-04-B06`, `JVC-09-B01`, `JVC-09-B02`, `JVC-09-B05`, `JVC-09-B06`, `JVC-10-B03`, `JVC-11-B01`, `JVC-11-B02`, `JVC-11-B05`, `JVC-11-B06`, `JVC-12-B02`, `JVC-12-B04`, `JVC-XF-B03` | LOGICAL_ONLY / NOT_BOUND |
| `SVC-CIV` | Civilization OS | District, building and world state | GetEntity, UpdateProjection | `JVC-00-B01`, `JVC-00-B02`, `JVC-00-B03`, `JVC-00-B04`, `JVC-00-B05`, `JVC-00-B06`, `JVC-00-B07`, `JVC-03-B01`, `JVC-03-B05`, `JVC-04-B01`, `JVC-04-B02`, `JVC-04-B05`, `JVC-04-B06`, `JVC-08-B06`, `JVC-09-B03`, `JVC-12-B01`, `JVC-12-B06`, `JVC-XF-B03`, `JVC-XF-B06` | LOGICAL_ONLY / NOT_BOUND |
| `SVC-EVT` | Event Service | Event publication, subscription and replay | Publish, Subscribe | `JVC-01-B03`, `JVC-04-B05`, `JVC-06-B01`, `JVC-08-B05`, `JVC-11-B04`, `JVC-12-B02` | LOGICAL_ONLY / NOT_BOUND |
| `SVC-RSC` | Resource Scheduler | Budgets, quotas and job admission | Estimate, Reserve, Release | `JVC-01-B04`, `JVC-01-B06`, `JVC-02-B01`, `JVC-02-B04`, `JVC-03-B01`, `JVC-03-B02`, `JVC-03-B04`, `JVC-03-B06`, `JVC-04-B03`, `JVC-04-B04`, `JVC-06-B02`, `JVC-07-B01`, `JVC-07-B02`, `JVC-07-B03`, `JVC-07-B06`, `JVC-08-B03`, `JVC-08-B05`, `JVC-09-B04`, `JVC-10-B01`, `JVC-12-B06`, `JVC-XF-B02` | LOGICAL_ONLY / NOT_BOUND |
| `SVC-EVL` | Evaluation Service | Quality, safety and outcome evaluation | EvaluateResult | `JVC-00-B02`, `JVC-01-B02`, `JVC-01-B05`, `JVC-01-B07`, `JVC-02-B01`, `JVC-02-B02`, `JVC-02-B03`, `JVC-02-B04`, `JVC-02-B05`, `JVC-03-B02`, `JVC-03-B03`, `JVC-03-B04`, `JVC-03-B06`, `JVC-04-B02`, `JVC-04-B03`, `JVC-04-B06`, `JVC-05-B05`, `JVC-07-B01`, `JVC-07-B03`, `JVC-07-B04`, `JVC-07-B05`, `JVC-08-B01`, `JVC-08-B04`, `JVC-08-B06`, `JVC-09-B03`, `JVC-10-B04`, `JVC-11-B02`, `JVC-11-B03`, `JVC-11-B05`, `JVC-12-B01`, `JVC-12-B04`, `JVC-12-B06`, `JVC-XF-B01`, `JVC-XF-B03`, `JVC-XF-B04`, `JVC-XF-B05`, `JVC-XF-B06` | LOGICAL_ONLY / NOT_BOUND |
| `SVC-OBS` | Observability Service | Metrics, traces, health and diagnostics | ReportHealth, QueryTelemetry | `JVC-00-B01`, `JVC-03-B01`, `JVC-04-B04`, `JVC-06-B01`, `JVC-06-B02`, `JVC-06-B04`, `JVC-06-B06`, `JVC-08-B01`, `JVC-08-B05`, `JVC-09-B04` | LOGICAL_ONLY / NOT_BOUND |
| `SVC-DEL` | Delivery Service | Verified output packages and handoff | PrepareDelivery, AcknowledgeReceipt | `JVC-00-B06`, `JVC-02-B06`, `JVC-04-B06`, `JVC-05-B06`, `JVC-06-B03`, `JVC-06-B06`, `JVC-08-B03`, `JVC-08-B04`, `JVC-08-B06`, `JVC-09-B02`, `JVC-09-B05` | LOGICAL_ONLY / NOT_BOUND |
| `SVC-VIS` | Visual Presentation Service | View resolution and presentation models | ResolveView, ComposeViews | `JVC-00-B07`, `JVC-02-B03`, `JVC-03-B03`, `JVC-11-B04`, `JVC-11-B05`, `JVC-11-B07` | LOGICAL_ONLY / NOT_BOUND |

## 3. Required contract record for every service interface

Before implementation or consumption, define:
1. Stable operation/event name and major/minor schema version.
2. Command/query/stream/artifact-transfer/admin classification.
3. Request/response/event schema, required/optional fields and unknown-field behavior.
4. Authenticated principal, scope, data class, permission and approval requirements.
5. Idempotency key, correlation/causation IDs, ordering/partition guarantees and replay behavior.
6. Timeout, cancellation, retry/backoff, dead-letter, partial-result and compensation semantics.
7. Health/capability endpoint, freshness limit, availability and degraded/unavailable behavior.
8. Data ownership, retention, audit event, redaction and deletion propagation.
9. Consumer compatibility, deprecation window, migration and rollback.
10. Positive/negative fixtures, consumer contract tests, failure injection and attributable evidence.

## 4. Current cross-catalog gaps

- **Service identity gaps:** Runtime Supervisor and Device Gateway are named in the high-level service ownership overview but have no SVC ID in the coded component catalog.
- **Domain service gaps:** Storage/persistence, network/IPC, simulation/twin/branching, sandbox, privacy/rights, backup/recovery, threat intelligence/defensive operations, asset/license provenance, partner collaboration, egress review, Personal OS, learning, attention/notification, routines, world handoff and quarantine have no dedicated coded SVC ID. Reuse existing services where justified; do not create one service per building.
- **API binding gaps:** Logical interface names do not specify HTTP/IPC route, method, message framing, payload schemas, transport security, timeout or compatibility details.
- **Event binding gaps:** The event catalog is conceptual and does not map every producer/consumer pair, schema version, partition key, replay retention or delivery guarantee to a service.
- **Health gaps:** Exact health endpoints, signal owners and freshness thresholds are not specified.
- **Compatibility gaps:** No downstream consumer contract-test or migration result is claimed.

## 5. Validation

- Logical services parsed from catalog: **24**.
- Candidate service/building links: **337**.
- Services with no candidate building consumer: **0**.
- Runtime endpoints/transport bindings asserted: **0**.
- Consumer compatibility tests claimed: **0**.
- Migration tests claimed: **0**.
- OD-017: **OPEN** pending concrete endpoint/event catalog, owner-confirmed consumer mapping, compatibility tests and migration evidence.

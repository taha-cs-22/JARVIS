# Architecture Principles and Invariants

**Status:** Approved design principles and engineering rules; implementation authorization: none.
**Scope:** Governs subsystem specifications, architecture proposals, implementation planning and verification. A principle does not independently grant permission to execute, deploy, spend or change policy.

1. **One operational reality, multiple governed views.** Projects, missions, agents, buildings, dashboards, reports and visualizations refer to the same authoritative entities. Views may cache or derive data but must not become competing sources of truth.
2. **Separate reasoning from execution.** Models and agents may interpret, plan, analyze and propose. Protected side effects pass through the controlled execution broker, policy evaluation and required approval.
3. **Human authority is explicit.** Autonomy defaults to Suggest. JARVIS may discover and propose but cannot self-authorize execution, policy changes, permission changes or sensitive operations.
4. **Memory is advisory.** Hindsight and other retrieval systems may inform reasoning. They are not policy engines, approval systems, identity authorities or audit ledgers.
5. **Least privilege by default.** Every user, agent, service, tool, integration and process receives only the access required for its declared responsibility.
6. **Local-first, hybrid-capable.** Prefer local processing and storage where practical. Essential local capabilities should remain useful offline; external providers are optional dependencies with explicit configuration, privacy rules and failure handling.
7. **Runtime independent from presentation.** Closing or changing Desktop UI must not implicitly stop permitted background runtime work. Background operation remains bounded, observable, single-instance and authorized.
8. **Resource priority over spectacle.** Voice, governance, data integrity, recovery and authorized operations outrank decorative visual effects. The Civilization degrades gracefully under resource pressure.
9. **Infinite logical world, finite loaded scene.** City may expand without a fixed logical boundary, but the renderer loads only relevant regions and detail using streaming, LOD, culling and measured budgets.
10. **Modular monolith before distributed complexity.** Begin with explicit module boundaries and replaceable adapters. Extract processes/services only when isolation, reliability, scale or measured performance justifies it. This is a starting recommendation; ADR-0010 remains Proposed pending evidence.
11. **Contract-first integration.** Modules exchange typed commands, queries, events and versioned schemas. No component depends on undocumented internal behavior of another.
12. **Evidence before claims.** A feature is implemented only when repository evidence and tests demonstrate it. A design, mock, screenshot, animation or agent statement is not proof of operational capability.
13. **Fail closed for protected actions.** Unknown permission state, missing/expired approval, malformed scope, unavailable policy service or ambiguous target must not result in an allow decision.
14. **Idempotency and safe retries.** Retries account for side effects, duplicate messages, process restarts and partial completion. Use idempotency keys or equivalent operation records; never blindly replay uncertain external effects.
15. **Provenance travels with knowledge.** Important knowledge retains origin, capture time, provenance, confidence, verification, sensitivity, access policy and version metadata as applicable.
16. **Simulation is isolated.** Simulation and Digital Twin environments must not accidentally affect production resources, files, accounts or external systems. Synthetic state is clearly labeled.
17. **Visual activity must be truthful.** Operational animation maps to real events or clearly identified simulation. Decorative activity must not imply an operation occurred.
18. **No silent data staleness.** Views distinguish current, delayed, cached, estimated, unavailable and unknown data where material.
19. **Human-readable and machine-checkable documentation.** Specifications provide prose for human review and schemas, IDs and examples for tooling. Open decisions and evidence status are explicit.
20. **Preserve user data and existing functionality.** Repository analysis and cleanup begin with evidence. Do not delete, move, rename or replace existing content without impact analysis, backup/quarantine strategy and required approval.
21. **Technology choices follow requirements and benchmarks.** Do not select a framework, engine, model, database or provider based only on popularity. Evaluate functionality, hardware fit, privacy, cost, license, compatibility, maintainability and replaceability.
22. **No hidden scope expansion.** A request to analyze, document or prepare does not authorize execution, deployment, spending, account creation or external side effects.
23. **Separate design, implementation and operational authorization.** Design approval accepts a specification; implementation authorization permits a defined code/configuration change; operational authorization permits a defined real-world action. These permissions are distinct and non-transitive.
24. **Trace every requirement to verification.** Each requirement maps to an architecture component and a test or acceptance method. A requirement without a verification approach is incomplete.
25. **Make uncertainty visible.** Agent disagreement, model uncertainty, stale evidence, unavailable providers and incomplete verification are represented explicitly rather than hidden behind a confident summary.
26. **Voice-first, not voice-only.** Natural voice conversation is the primary interaction, with Egyptian Arabic as a first-class language and adaptive technical terminology; accessible non-voice paths remain available.
27. **Accessibility is system-wide.** Essential tasks have equivalent paths through voice, keyboard, text, assistive input and structured non-spatial views. User-selected accessibility settings override automatic presentation.
28. **Human sovereignty governs data and attention.** The user controls data access, correction, export, retention, deletion, notifications and consequential decisions. Do not covertly optimize or score the user's life.
29. **Continuous evolution without self-authorization.** JARVIS may observe permitted information, discover gaps, challenge assumptions, simulate and propose evidence-backed improvements. Execution requires explicit approval; learning cannot mutate its own authority.

## Conflict and change control

Any design trade-off that materially violates a principle requires a documented ADR and explicit human decision. Security, data integrity and human approval are hard constraints, not optional optimization criteria.

Historical ADR statuses remain authoritative. A principle or later expansion does not silently promote a Proposed, Open or Benchmark Required decision. Technology choices require the evidence and approval gates defined by their ADRs.

Documentation approval is not implementation, deployment, spending or operational authorization.

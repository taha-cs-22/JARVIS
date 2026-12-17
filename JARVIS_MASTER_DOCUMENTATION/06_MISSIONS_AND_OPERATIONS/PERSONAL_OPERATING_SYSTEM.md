# Personal Operating System

**Status:** APPROVED DESIGN SCOPE.  
**Decision owner:** User.  
**Implementation authorization:** None.  
**Scope:** User-directed goals, projects, commitments, routines, learning, personal knowledge and attention-aware planning.

## 1. Mission and boundaries

The Personal Operating System (Personal OS) helps the user understand and coordinate goals, projects, commitments, learning, routines, decisions and personal knowledge. It is a user-directed support layer, not an authority that controls the user's life, judges productivity or silently optimizes personal behavior.

The user chooses what to track, what matters, what remains private and which recommendations to accept. JARVIS may clarify, organize, surface conflicts and propose plans; it does not silently reschedule commitments, send messages, purchase, publish or make promises on the user's behalf.

## 2. Domains and canonical objects

Domains include:
- Goals, values and priorities.
- Project portfolio and outcomes.
- Tasks, commitments and deadlines.
- Calendar and time planning.
- Learning plans, skills and mastery evidence.
- Routines and recurring practices.
- Notes, personal knowledge and decision records.
- Reviews, reflections and progress summaries.
- Resource, energy and attention budgets.
- Personal archives and digital legacy.

Canonical objects include Goal, Outcome, Project, Commitment, Task, Routine, Note, Decision, Review, Learning Path and Context Package. Each object has stable ID, owner, source, timestamps, status, sensitivity, relationships, version, retention and access policy.

## 3. Planning lifecycle

**Capture → Clarify → Relate to goals → Estimate effort/dependencies → Explore alternatives → Propose plan → User confirms → Track → Review → Adjust or archive.**

- Capture preserves the user's wording and source.
- Clarification separates desired outcome from assumptions.
- Goal alignment is suggested, not imposed.
- Estimates expose uncertainty and assumptions.
- Planning identifies conflicts, dependencies, capacity and opportunity cost.
- User confirmation establishes the chosen plan and any external commitments.
- Tracking uses evidence and user-approved integrations.
- Reviews focus on learning and next decisions, not shame or opaque scoring.

The user may override priority, postpone, pause, archive or delete according to data policy. JARVIS should support deliberate non-action as a valid choice.

## 4. Goals, projects and commitments

Goals express direction and desired outcomes; projects organize work toward outcomes; tasks are actionable steps; commitments are promises or time-bound obligations. Do not conflate an aspiration with a commitment.

A commitment records who made it, to whom, when, scope, due date/time zone, status, source and whether it is externally visible. Only the user can authorize creating, changing or communicating a commitment on their behalf.

Project portfolios should expose dependencies, blocked work, resource needs and trade-offs. Avoid treating every interest as an active project. JARVIS may recommend limiting work in progress but cannot enforce priorities.

## 5. Learning and personal growth

Learning plans connect goals, domain competencies, prerequisites, practice, projects and evaluation evidence. Recommendations should be grounded in the user's stated objective and available time, with alternatives for depth and pacing.

Mastery is supported by demonstrated work, recall, transfer and review—not content consumption alone. The system must distinguish self-assessment, model assessment, automated tests and human review. It must not create covert personality, ability or employability scores.

## 6. Temporal and attention intelligence

Temporal Intelligence supports time zones, recurrence, deadlines, validity intervals, reminders and conflict detection. A scheduled time is not proof that a task occurred. Imported calendar data retains source and freshness.

Human Attention Management controls notification priority, batching, quiet hours and interruption cost. The user chooses which domains may generate reminders and how often. No alert should imply urgency without a declared basis. Quiet hours and notification settings govern delivery, not authorization.

## 7. Integrations and data sovereignty

Calendar, email, files, task managers, learning platforms and devices are optional connectors with explicit scopes. Read and write grants are separate. Imported information remains attributable to its source and can be corrected, exported or deleted under retention policy.

The Personal OS should:
- Minimize personal data collection.
- Keep private notes and sensitive goals access-controlled.
- Avoid using personal context for unrelated model-provider requests.
- Provide transparent sync and connector health.
- Detect duplicates and conflicting edits.
- Preserve provenance through summaries and exports.
- Avoid covert productivity scoring or unsolicited messaging.

Connector outage must not cause silent data loss or duplicate external actions.

## 8. Planning and recommendation contract

A recommendation includes the user's stated goal, evidence/context used, assumptions, time/effort estimate, dependencies, risks, opportunity cost, alternative paths and no-change option. Estimates are uncertain and must be labelled.

JARVIS should ask before assuming a preference, priority or commitment. It should not infer sensitive traits or make decisions about health, employment, finances or relationships from incomplete signals.

## 9. Failure behavior

| Condition | Required behavior |
|---|---|
| Calendar unavailable | Mark schedule stale; do not infer free time |
| Duplicate import | Detect and reconcile without silently deleting |
| Conflicting edits | Preserve versions and ask for resolution |
| Connector permission revoked | Stop access and invalidate cached grants |
| Time zone ambiguity | Ask or retain unresolved time; do not guess |
| Deadline passed | Update status transparently; do not fabricate completion |
| Attention budget exceeded | Batch/defer low-priority notifications |
| User changes goal | Re-plan with consent; preserve prior version |

## 10. Acceptance criteria

1. User controls tracked domains, goals, priorities and retention.
2. Goals, projects, tasks and commitments remain distinct.
3. External commitments and connector writes require scoped approval.
4. Recommendations expose assumptions, uncertainty and opportunity cost.
5. Temporal data preserves time zone, source and freshness.
6. Learning progress is evidence-based and non-covert.
7. Conflicts and duplicate imports are detected without silent overwrite.
8. Export, correction, deletion and revocation are supported.
9. Non-action, postponement and archive remain valid user choices.

## 11. Related canonical documents

- `19_CAPABILITY_DOSSIERS/CAP-008_PERSONAL_OPERATING_SYSTEM.md`
- `19_CAPABILITY_DOSSIERS/CAP-020_TEMPORAL_INTELLIGENCE.md`
- `19_CAPABILITY_DOSSIERS/CAP-017_HUMAN_ATTENTION_MANAGEMENT.md`
- `19_CAPABILITY_DOSSIERS/CAP-023_PERSONAL_GROWTH_AND_MASTERY.md`
- `07_DATA_MEMORY_AND_KNOWLEDGE/` (data sovereignty, evidence and memory)
- `04_VOICE_AND_EXPERIENCE/UNIVERSAL_INTERFACE_AND_DEVICE_ECOSYSTEM.md`
- ADR-0013 and ADR-0017.

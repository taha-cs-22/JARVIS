# CAP-026 — Universal Accessibility

**Status:** Approved design.  
**Owner:** Experience and Accessibility.  
**Implementation authorization:** None.  
**Dependencies:** Voice, visual engine, device ecosystem, runtime, notifications, data governance and testing.

## 1. Mission

Ensure that core JARVIS capabilities are usable across different abilities, input/output preferences, environments, devices and resource constraints. Accessibility is a system-wide quality and safety requirement, not a separate optional mode or a cosmetic setting.

The system must not infer disability, health status or identity from interaction patterns. User-selected preferences take precedence over automatic adaptation and are changeable by the user.

## 2. Accessibility principles

- **Equivalent task access:** essential tasks do not require one sensory or motor channel.
- **User control:** preferences are explicit, persistent according to user choice and reversible.
- **Perceivable status:** critical state is not conveyed by color, sound, animation or spatial location alone.
- **Predictable interaction:** focus, navigation, shortcuts and feedback are consistent.
- **Error prevention/recovery:** consequential actions are clear, reversible where possible and accessible to confirm/cancel.
- **Privacy parity:** accessibility features do not require unnecessary data sharing.
- **Performance resilience:** reduced motion/quality modes preserve semantic information.
- **Multilingual inclusion:** Egyptian Arabic, Modern Standard Arabic where needed, English and mixed technical terminology are supported in voice and text experiences.

## 3. Input alternatives

Core tasks must support suitable alternatives:
- Voice input with visible/accessible listening, mute and cancellation state.
- Keyboard navigation and shortcuts for all essential desktop flows.
- Pointer/touch alternatives where supported.
- Text input as a first-class fallback for voice failures.
- Switch/assistive input compatibility where platform support permits.
- Clear focus order, focus restoration and visible focus indicators.
- No required gesture, drag, hover or precise pointer movement without an alternative.

Voice is primary product interaction but never the only route to an essential action or safety control.

## 4. Output alternatives

Provide:
- Captions/transcripts for spoken responses where appropriate.
- Screen-reader semantics and meaningful accessible names/roles.
- Scalable text and layout reflow.
- High-contrast themes and non-color state indicators.
- Adjustable voice speed, volume and speech interruption.
- Text alternatives for audio-only notifications.
- Reduced motion and animation controls.
- Haptic cues only as optional redundant feedback on supported devices.
- Structured lists/search/details as alternatives to spatial City exploration.

Critical status uses at least two independent cues where practical (for example text label plus icon/shape), not color alone.

## 5. Locked visibility and adaptive presentation

Accessibility must work across all approved visibility modes:
- Immersive Mode retains accessible controls, readable status, keyboard alternatives and reduced-motion behavior.
- Compact Mode exposes discoverable focus/keyboard access and does not hide critical state behind hover-only controls.
- Hidden Mode preserves user-configured accessible audio/notification feedback without opening a visible UI unexpectedly.

Energy Core, Holographic Avatar and Hybrid presentation forms may adapt visually, but user-selected accessibility preferences override automatic presentation selection. No avatar animation is required to understand system state. Presentation form cannot change identity, voice, memory or authority.

## 6. City and Idea Workspace accessibility

City exploration must have structured alternatives:
- Searchable district/neighborhood/building directory.
- Hierarchical lists and breadcrumbs.
- Textual operational summaries with source/freshness.
- Keyboard navigation and direct entity search.
- Non-spatial access to missions, agents, resources and artifacts.
- Clear labels separating ambient simulation, live operations, history and scenarios.

Idea Workspace supports keyboard editing, semantic selection, accessible comparisons, change summaries and approval review. Visual diffs must have textual equivalents. A design cannot be approved solely through an inaccessible visual gesture.

## 7. Voice and language accessibility

Voice testing covers Egyptian Arabic dialect, code-switching, English technical terms, variable speaking pace, background noise, interruptions and recognition uncertainty. The interface must expose when recognition is uncertain and allow correction without penalty.

Do not assume one speaker/accent is the standard. Wake-word, speaker recognition, authentication and approval remain separate concepts. Voice matching cannot grant permissions or approve actions.

## 8. Accessible approvals and safety controls

Approval dialogs and spoken confirmations must clearly state:
- What action will occur.
- Target and scope.
- External side effects and data destinations.
- Cost/resource implications.
- Reversibility and known risks.
- What is excluded.
- How to approve, cancel or request clarification.

The same approval semantics apply regardless of input modality. A voice "yes" is valid only when it is an explicit response to a clearly presented approval request within the active session and policy requires no additional authentication. Ambiguous speech, background audio or an unrelated positive phrase is not approval.

Cancel, pause, mute and emergency stop controls must be accessible and must not depend on color or fine motor precision.

## 9. Device and environment adaptation

Device capability negotiation considers screen/audio, input methods, assistive technologies, network, resource class and offline behavior. Adaptation may change layout or fidelity but must not remove warnings, permissions checks or required confirmations.

Support user-configured quiet hours, caption defaults, reduced motion, contrast and text scale. Do not silently enable cameras, microphones or accessibility telemetry beyond the user's selected scope.

## 10. Testing and acceptance matrix

| Area | Required test evidence |
|---|---|
| Keyboard | All core flows operable; visible focus; logical order; no keyboard trap |
| Screen reader | Semantic names/roles/states for navigation, missions, approvals and errors |
| Captions/transcripts | Accurate enough for the stated purpose; editable/correctable where needed |
| Contrast | Critical text/status remains distinguishable in supported themes |
| Color independence | No critical state conveyed by color alone |
| Motion | Reduced-motion mode suppresses nonessential animation without losing state |
| Voice | Dialect/code-switch/noise/interruption coverage with uncertainty handling |
| City | Search/list/breadcrumb alternatives to spatial navigation |
| Idea Workspace | Keyboard editing and textual comparison/approval path |
| Hidden Mode | Accessible configured alerts without unexpected window opening |
| Approvals | Clear action/scope/cost/side-effect presentation and accessible cancel |
| Device handoff | Preferences and semantic context persist without transferring authority |

Include automated semantic checks and human testing with representative users and assistive technologies. Report platform limitations rather than claiming universal support without evidence.

## 11. Failure behavior

| Condition | Required behavior |
|---|---|
| Voice recognition uncertain | Show/listen correction path; do not infer intent |
| Screen reader unsupported | Provide structured textual fallback |
| Animation disabled | Preserve status and feedback through text/icon/state |
| Device lacks modality | Offer an alternative or mark task unavailable |
| Accessibility preference conflict | User preference wins; ask if settings conflict |
| Approval detail cannot be presented | Keep action pending; do not approve on partial information |

## 12. Acceptance criteria

1. Core tasks have non-voice and non-spatial alternatives.
2. Keyboard and screen-reader paths cover core flows.
3. Captions/transcripts, scalable text, high contrast and reduced motion are supported where platform allows.
4. Critical state never depends on color or animation alone.
5. City and Idea Workspace expose structured alternatives.
6. Accessibility preferences override automatic visual adaptation.
7. Approvals and cancellation are accessible and semantically equivalent across modalities.
8. Dialect/code-switch recognition uncertainty can be corrected.
9. No sensitive trait is inferred or stored without explicit user choice.
10. Platform support claims are backed by automated and human evidence.

## 13. Related canonical documents

- `04_VOICE_AND_EXPERIENCE/` (voice, visibility and Idea Workspace)
- `11_VISUAL_AND_SPATIAL_ENGINE/`
- `04_VOICE_AND_EXPERIENCE/UNIVERSAL_INTERFACE_AND_DEVICE_ECOSYSTEM.md`
- `19_CAPABILITY_DOSSIERS/CAP-002_VOICE_AND_PRESENCE.md`
- `13_TESTING_AND_ACCEPTANCE/`

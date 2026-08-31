# Interface Design Foundations

## Purpose and Use

This Reference provides deeper UI/UX knowledge for the design, evaluation, asset,
and handoff capabilities. Load only the sections needed for the current decision.
Project evidence, applicable Instructions, and the active capability remain more
authoritative than this supporting material.

The material is vendor-neutral. It distinguishes standards requirements,
established heuristics, common design patterns, and project-dependent choices so
that a familiar convention is not misrepresented as a universal rule.

## Evidence Discipline

Label inputs and conclusions with one of these evidence states:

| State | Meaning | Permitted use |
|---|---|---|
| Observed | Directly inspected artifact, behavior, research record, or metric | May support a finding within the observed scope |
| Supplied | Stated by the user or project but not independently inspected | May guide work with attribution |
| Established | Applicable standard, project contract, or cited authoritative guidance | May define a requirement within its stated scope |
| Inferred | Reasonable conclusion from available evidence | Must include rationale and uncertainty |
| Hypothesis | Design belief requiring validation | May guide a prototype, not a factual claim |
| Unknown | Decision-relevant information is absent | Must remain visible; block only when material |

Do not turn a demographic description into a behavioral claim. A persona is
useful only when its goals, behaviors, barriers, and contexts derive from real
research or are clearly marked as provisional hypotheses. Prefer task scenarios
when the evidence does not support a durable persona.

## Design Brief and Traceability

A useful design brief answers:

- What product outcome should change?
- Who needs to complete which task, and what evidence supports that need?
- What constitutes successful completion and an unacceptable failure?
- Which content, data, permissions, business rules, platforms, languages, and
  project constraints apply?
- What existing components, tokens, patterns, and assets are available?
- Which facts are observed or supplied, which are assumptions, and which are
  unknown?

Maintain a trace from requirement or user need to design decision, artifact, and
validation method. Traceability prevents attractive but unmotivated UI and makes
later evidence easier to incorporate.

## Users, Tasks, and Context

Model context only when it changes a design decision. Useful dimensions include:

- goal, task frequency, consequence of error, and time pressure
- domain proficiency and familiarity with the product
- visual, auditory, motor, speech, cognitive, and learning access needs
- viewport, zoom, orientation, input modes, connectivity, and interruption risk
- language, reading direction, content length, local formats, and cultural context
- expressed preferences for theme, contrast, motion, data usage, and density

Design novice and expert support as progressive disclosure where appropriate:
keep the primary path understandable while making frequent actions efficient.
Avoid separate experiences based on stereotypes when adaptable controls,
shortcuts, or disclosed settings can serve both.

Sensitive or behavioral context must not be silently inferred. Location, health,
ambient conditions, habits, disability, or expertise can require a legitimate
purpose, data minimization, transparency, consent, and user control depending on
the product and jurisdiction. A design convenience is not sufficient evidence.

## Information Architecture and Flows

Start with the user's object and task model, not a page template. Define:

- content objects, relationships, labels, hierarchy, and ownership
- primary entry points and the critical path
- alternate paths, saved progress, cancellation, undo, and return behavior
- permissions, prerequisites, dependencies, and destructive consequences
- how the system communicates status, delay, partial completion, and recovery

For each screen or step, include applicable states:

| State family | Questions |
|---|---|
| Initial | Is the purpose, next action, and required information clear? |
| Loading / processing | Is progress or delay communicated without trapping the user? |
| Empty | Is the absence expected, explained, and paired with a useful next action? |
| Partial | Can incomplete or stale data be understood safely? |
| Validation | Is the problem located, described, and correctable without losing work? |
| Permission / authentication | Is the reason, scope, alternative, and retry path clear? |
| Error / offline | Can the user recover, retry, save, or leave with confidence? |
| Success | Is the outcome confirmed and the next relevant action apparent? |
| Destructive | Are consequences clear, accidental activation prevented, and undo offered when feasible? |

Nielsen's ten usability heuristics are broad inspection principles, not a
conformance checklist: system status; real-world language; user control;
consistency; error prevention; recognition; flexibility; focused presentation;
error recovery; and contextual help. A heuristic finding still needs a precise
location, user impact, confidence, and verification path.

## Responsive and Adaptive Behavior

Responsive design changes layout to fit content, user needs, and device
capabilities across a continuous range. Adaptive design may introduce discrete
compositions when the interaction model genuinely changes. Use both deliberately.

1. Prioritize content and actions before choosing breakpoints.
2. Begin with a robust narrow layout, then add space where it improves the task.
3. Introduce a breakpoint where content or interaction stops working, not because
   a popular device width exists.
4. Test between named breakpoints and at zoomed or enlarged text sizes.
5. Account for pointer accuracy, hover availability, keyboard use, orientation,
   virtual keyboards, safe areas, and interrupted connectivity where relevant.
6. Preserve task meaning and access across layouts; relocation must not hide or
   reorder essential controls unpredictably.

Use CSS and platform preference signals such as color scheme, contrast, and
reduced motion as user-expressed inputs when supported. Always preserve an
explicit in-product preference when the product offers one. Time of day, screen
technology, or ambient assumptions should not silently override the user.

## Visual Foundations and Design Tokens

Visual decisions should expose hierarchy and relationships:

- Typography: choose readable sizes and line heights for the actual typeface,
  language, density, and platform. Preserve semantic heading order and user text
  scaling. Do not enforce `16px`, `1.5` line height, or a fixed line length as a
  universal rule; verify legibility with the content and users.
- Spacing and grid: reuse project tokens. A 4- or 8-unit rhythm is a common
  starting convention when no system exists, not a requirement. Optical
  alignment and content needs can justify exceptions.
- Color: use semantic roles, not raw values, for surfaces, text, borders, actions,
  focus, feedback, and destructive states. Do not use color alone for meaning.
- Hierarchy: vary position, grouping, size, weight, contrast, and whitespace with
  restraint. Every visual emphasis should correspond to user or content priority.
- Motion: explain change, continuity, or feedback. Avoid unnecessary motion,
  support reduced-motion preferences, and preserve function without animation.

Design tokens provide human-readable names for reusable design decisions. Prefer
layers that separate base values, semantic roles, and component-specific usage
when the project already supports that architecture. Inspect the project's real
format before proposing names. The Design Tokens Community Group published a
stable 2025.10 exchange format, but it is a Community Group report rather than a
W3C Recommendation; project adoption remains a local decision.

## Accessibility Baseline

Use the latest project-required accessibility standard. As of the source review
record below, WCAG 2.2 is a W3C Recommendation and organizes testable success
criteria under four principles: perceivable, operable, understandable, and
robust.

Common UI-relevant checks include:

- semantic structure, programmatic names, roles, values, relationships, and
  status messages
- meaningful alternative text and silent treatment for decorative imagery
- complete keyboard access, visible focus, logical focus order, and sensible
  focus movement after dynamic changes
- zoom, text resize, reflow, orientation, and content that does not require
  avoidable two-dimensional scrolling
- instructions and validation that do not rely only on color, shape, location,
  sound, or placeholder text
- error identification, correction guidance, preserved input, and prevention or
  confirmation for consequential submissions
- pause, stop, timing, flashing, animation, dragging, and motion alternatives
- consistent navigation, identification, and help placement

WCAG 2.2 contrast thresholds frequently relevant to interface design include
4.5:1 for regular text, 3:1 for qualifying large text, and 3:1 for visual
information required to identify active controls and meaningful graphics, subject
to the criteria's exceptions. Verify the actual criterion and rendered states;
do not apply a single ratio to every color pair.

WCAG 2.2 Success Criterion 2.5.8 at Level AA requires pointer targets to contain
at least a 24 by 24 CSS pixel area or satisfy one of its defined exceptions,
including sufficient spacing in specific circumstances. Treat 24 CSS pixels as a
minimum criterion with exceptions, not as an ideal target size. User needs and
platform guidance may justify larger controls.

Automated tools can detect some semantic, contrast, and structural failures.
They cannot establish complete conformance or usable accessibility. Combine
automation with keyboard inspection, screen-reader or other assistive-technology
testing, zoom and reflow checks, and participation by disabled users appropriate
to the risk.

## Localization and Cultural Resilience

Design for internationalization before translation:

- separate translatable content from presentation and images
- allow text expansion, wrapping, different word lengths, and scripts whose
  typography does not follow Latin assumptions
- support document and component language metadata and bidirectional text
- mirror directional layout only where meaning and platform conventions require
  it; some icons and data remain direction-independent
- use local name, address, number, currency, date, time, and plural conventions
- avoid concatenating sentence fragments that translators cannot reorder
- test with representative translated content, not only pseudolocalization
- review imagery, gesture, color, humor, symbols, examples, and personal data
  requests with people familiar with the target culture

Icons are not automatically universal. Pair ambiguous icons with labels and test
meaning in each material audience.

## Ethical Personalization, Privacy, and Trust

An ethical interface supports informed, voluntary, and reversible choice.

- Explain why data or permission is requested at the decision point.
- Request the minimum necessary data and offer a meaningful alternative when the
  task permits one.
- Give acceptance and refusal comparable clarity; do not use obstruction,
  emotional pressure, false scarcity, hidden information, or confirm-shaming.
- Do not preselect consent that must be affirmative or make account deletion,
  cancellation, or privacy controls disproportionately difficult.
- Expose personalization, allow correction or reset, and preserve a usable
  non-personalized path when appropriate.
- Treat legal review as a separate owning process. Design guidance may identify
  risks but cannot certify jurisdictional compliance.

The European Data Protection Board's deceptive-design guidance is scoped to
social-media platform interfaces but offers useful patterns for examining
fairness, transparency, purpose limitation, and data minimization. Apply its
exact legal conclusions only within their actual scope.

## Interface Asset Principles

Classify assets by purpose:

| Purpose | Design and accessibility implication |
|---|---|
| Decorative | Adds no information; avoid redundant alternative text |
| Informative | Convey the same essential meaning in text or an accessible equivalent |
| Functional | Name the action or destination, not the visual appearance |
| Complex | Provide a concise alternative plus an adjacent detailed explanation when needed |
| Brand | Follow authorized brand use and rights constraints |

Prefer project libraries before external sourcing. A coherent set aligns
geometry, stroke, perspective, palette, detail, optical scale, and state
behavior. Maintain provenance, license or rights status, modifications, and
theme or locale variants. Avoid flattened text in images that must be translated
or resized.

## Evaluation Method Selection

Choose the method based on the question:

| Question | Useful method | Evidence produced | Important limit |
|---|---|---|---|
| Does the design violate known principles? | Heuristic inspection | Expert findings with locations and rationale | Does not observe users |
| Can representative users complete a task? | Moderated or unmoderated usability test | Completion, errors, time, behavior, and feedback | Sample and protocol limit generalization |
| Does implementation meet detectable criteria? | Automated and manual accessibility checks | Specific technical findings | Automation covers only part of accessibility |
| Which variant changes a defined outcome? | Controlled A/B experiment | Comparative behavior for a defined population and period | Requires sound assignment, power, metrics, and guardrails |
| Where do users abandon or repeat actions? | Product analytics and event review | Behavioral patterns at scale | Explains what happened, not necessarily why |
| How do people perceive ease or satisfaction? | SUS or other validated questionnaire | Standardized self-report measure | Does not replace observed task performance |

For usability work, define representative tasks and participants, success and
error criteria, assistance rules, environments, consent, and analysis before
testing. Useful measures may include task completion, time on task, critical
errors, recovery, satisfaction, and confidence. Choose measures tied to the
product decision; do not collect every metric by default.

For A/B testing, specify the hypothesis, primary metric, guardrails, population,
assignment unit, duration or stopping rule, and practical decision threshold in
advance. Report uncertainty and adverse effects, not only the winning metric.

## Tool-Neutral Deliverables

Common artifacts include:

- a task-flow diagram with alternate and recovery paths
- a screen/state inventory
- wireframe annotations or a structured view specification
- a responsive behavior matrix
- an evaluation findings table
- an asset manifest
- a screen-to-component and state-to-variant mapping
- semantic token mappings and evidenced system gaps
- implementation acceptance criteria and a validation plan

HTML, CSS, React, Vue, native UI code, Figma nodes, Storybook stories, storage
actions, and API calls belong to the applicable project process or runtime
adapter. A canonical design artifact may describe their required outcome without
hardcoding their mechanics.

## Source Notes

The following sources materially informed this Reference and were reviewed on
2026-08-31. Recheck them when a task depends on current normative status.

- [Web Content Accessibility Guidelines (WCAG) 2.2](https://www.w3.org/TR/WCAG22/)
- [Understanding SC 2.5.8: Target Size (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html)
- [Accessibility, Usability, and Inclusion](https://www.w3.org/WAI/fundamentals/accessibility-usability-inclusion/)
- [How People with Disabilities Use the Web](https://www.w3.org/WAI/people-use-web/)
- [Involving Users in Web Projects for Better, Easier Accessibility](https://www.w3.org/WAI/planning/involving-users/)
- [W3C Internationalization Quick Tips](https://www.w3.org/International/quicktips/index.en)
- [Responsive Web Design Basics](https://web.dev/articles/responsive-web-design-basics)
- [Nielsen Norman Group: 10 Usability Heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/)
- [Nielsen Norman Group: How to Conduct a Heuristic Evaluation](https://www.nngroup.com/articles/how-to-conduct-a-heuristic-evaluation/)
- [EDPB Guidelines 03/2022 on Deceptive Design Patterns](https://www.edpb.europa.eu/documents/guideline/guidelines-032022-on-deceptive-design-patterns-in-social-media-platform_en)
- [Design Tokens Format Module 2025.10](https://www.w3.org/community/reports/design-tokens/CG-FINAL-format-20251028/)
- [U.S. Web Design System: Design Tokens](https://designsystem.digital.gov/design-tokens/)
- [Storybook: How to Document Components](https://storybook.js.org/docs/writing-docs/index)

## Maintaining This Reference

When adding or changing guidance:

1. State whether it is a standard requirement, authoritative guidance, common
   pattern, project-dependent choice, or hypothesis.
2. Link the primary source and record the review date for time-sensitive claims.
3. Preserve scope and exceptions; do not convert a recommendation into a rule.
4. Prefer a new case in `interface-casebook.md` when the contribution is an
   example rather than general knowledge.
5. Remove superseded advice instead of preserving contradictory versions without
   an explicit historical need.

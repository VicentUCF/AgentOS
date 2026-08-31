# Interface Casebook

## Purpose

This casebook is an extensible library of UI/UX decision examples. Cases support
comparison and prompt useful questions; they are not templates, standards, or
evidence that the same decision will work elsewhere.

Every case records its evidence quality, confidence, and limits. The initial
entries are illustrative syntheses seeded from the user-supplied UI/UX brief, not
observed research or measured product outcomes.

## How to Use a Case

1. Match the user task, consequence of error, constraints, and evidence—not only
   the product category.
2. Reuse the questions and decision logic before reusing a layout or pattern.
3. Identify the material differences between the case and the current task.
4. Treat an illustrative or hypothesis-level outcome as a validation candidate.
5. Cite the case identifier and the limits that still apply.

## Case Index

| ID | Scenario | Primary design question | Evidence status |
|---|---|---|---|
| `CASE-COMMERCE-001` | Mobile ticket purchase | How can occasional buyers complete a time-sensitive purchase safely? | Illustrative hypothesis |
| `CASE-FITNESS-001` | Daily activity logging | How can novice and frequent users share one flow without overload? | Illustrative hypothesis |
| `CASE-B2B-001` | Dense operations dashboard | How can experts scan and act without excluding keyboard and zoom users? | Illustrative hypothesis |
| `CASE-PRIVACY-001` | Personalization consent | How can optional personalization remain transparent and reversible? | Illustrative hypothesis |

## CASE-COMMERCE-001 — Time-Sensitive Ticket Purchase

### Problem

An occasional mobile-web customer wants to find an event, select a valid ticket,
pay, and retain proof of purchase. Inventory may change during the flow, payment
may fail, and a completed charge is consequential.

### Audience and Context

- occasional rather than expert use
- narrow viewport and possible one-handed touch
- interruption, weak connectivity, and time pressure are plausible
- localized dates, currency, fees, and venue information may apply

### Evidence

- Source: user-supplied executive brief and general design foundations
- Status: illustrative; no product analytics, interviews, or usability sessions
- Confidence: hypothesis

### Constraints

- price, fees, availability, and seat or quantity consequences must remain clear
- payment and order states must prevent accidental duplicate submission
- account creation may not be necessary for the core purchase task

### Design Decision

Use a short, explicit flow:

```text
Search or event entry
  -> Event and availability
  -> Ticket or seat selection
  -> Order review with total and policy
  -> Payment
  -> Processing
  -> Confirmation and retrievable receipt
```

Keep the primary action close to the current decision, preserve entered data
after recoverable errors, show inventory changes before commitment, and separate
processing from success. Offer guest checkout when business and risk constraints
permit it rather than forcing an unrelated account-creation detour.

### Alternatives Considered

- A single long page may reduce navigation but can hide step boundaries, error
  location, and total-cost confirmation.
- A highly segmented wizard may improve focus but create excess friction and
  poor recovery if state is not preserved.
- Seat maps can support spatial choice but require a non-dragging, keyboard-usable
  alternative and clear availability states.

### Required States

- no results and alternative search
- sold out or availability changed
- reservation timer, if real and justified
- fee or policy disclosure
- validation and declined payment
- network interruption and safe retry
- processing without duplicate submission
- confirmed, pending, and failed order outcomes

### Accessibility and Localization

- label inputs visibly and associate error guidance programmatically
- do not use color alone for availability or seat categories
- keep totals and changed prices announced and easy to review
- support local date, time, currency, address, and name formats
- ensure targets and spacing meet the applicable criteria and actual user need

### Validation

Test finding a specified event and completing or safely recovering from a
purchase. Observe completion, critical errors, duplicated actions, fee
comprehension, recovery, time, and confidence. Include keyboard and screen-reader
walkthroughs and narrow/zoomed layouts.

### Outcome and Limits

No measured outcome exists. The flow is a prototype hypothesis. Inventory model,
regulation, payment risk, event complexity, and audience evidence could change
the recommended structure.

## CASE-FITNESS-001 — Daily Activity Logging

### Problem

People with different product proficiency need to record daily activity quickly
while understanding what was saved and how to correct it.

### Audience and Context

- a first-time user needs explanation and confidence
- a frequent user values speed, defaults, and repeat actions
- use while moving is possible but must not be silently assumed
- health-related information may be sensitive

### Evidence

- Source: user-supplied executive brief and general design foundations
- Status: illustrative; user segments and behaviors are not validated
- Confidence: hypothesis

### Constraints

- collection and personalization of health-related data require explicit product,
  privacy, security, and jurisdictional review
- an activity may be entered manually or imported, creating source and conflict
  states
- accessibility cannot depend on a user declaring a disability

### Design Decision

Use progressive disclosure within one coherent flow. Present a clear default
entry for activity type, duration or distance, time, and save confirmation. Keep
advanced fields available but collapsed when they are not required. For frequent
users, offer disclosed shortcuts such as repeat-last or saved templates that can
be reviewed before saving.

Avoid switching layouts based on a guessed skill level. Let people choose density
or shortcuts, and learn from behavior only when the product has a transparent,
authorized basis and an easy reset.

### Alternatives Considered

- Separate novice and expert products create maintenance and classification risk.
- A single dense form exposes control but increases initial cognitive load.
- A conversational entry may feel approachable but can obscure structured values,
  correction, accessibility semantics, and privacy boundaries.

### Required States

- first use and permission explanation
- manual and imported activity
- partial input, validation, and units change
- duplicate or conflicting activity
- offline save and later synchronization
- saved confirmation, edit, and undo or delete

### Accessibility and Localization

- support local units, dates, times, decimal separators, and translated activity
  labels
- preserve text scaling and avoid motion-dependent confirmation
- make charts supplemental to accessible summaries
- do not encode intensity only by color

### Validation

Compare first-time completion and repeat logging without assuming that speed is
the only success measure. Observe comprehension, correction, error recovery,
confidence, and discoverability of advanced options and shortcuts.

### Outcome and Limits

No measured outcome exists. Medical, coaching, competitive, or clinical use would
materially change safety, content, consent, and validation requirements.

## CASE-B2B-001 — Dense Operations Dashboard

### Problem

Experienced operators monitor many items, detect exceptions, investigate detail,
and take consequential actions. They need high information density without losing
scanability, keyboard efficiency, or error control.

### Audience and Context

- frequent desktop use with domain expertise
- large data sets, saved views, filters, and asynchronous updates
- keyboard use, zoom, multiple windows, and interruption are plausible
- consequences of an incorrect bulk action may be high

### Evidence

- Source: general design foundations; not based on a supplied product study
- Status: illustrative
- Confidence: hypothesis

### Constraints

- data freshness, permission, selection, and partial-action outcomes must be clear
- density preferences and column visibility may require persistence
- tables must preserve semantics and usable reflow or an alternate presentation

### Design Decision

Build the experience around objects, status, exceptions, and actions rather than
decorative cards. Keep a stable global frame, explicit data freshness, query and
filter state, a semantic results table or list, and a detail surface that does not
destroy the operator's working context. Support keyboard navigation and documented
shortcuts without hiding the same actions from pointer users.

Use semantic status tokens and redundant text or symbols. Require review or undo
for high-consequence bulk actions. Allow user-controlled density and saved views
when the project can preserve and explain them reliably.

### Alternatives Considered

- Card grids aid summary comparison but can reduce density and tabular scanning.
- A permanently open inspector preserves context but competes for narrow space.
- A modal can focus a short action but is poor for long investigation or
  cross-record comparison.

### Required States

- first load, refresh, stale data, and live-update pause
- no results, filtered-empty, and permission-limited data
- selected rows across pagination or virtualization
- partial bulk success and item-level failure
- concurrent changes or optimistic-update rollback
- saved-view conflict or invalid filter

### Accessibility and Localization

- retain programmatic table or list relationships and meaningful headers
- make sorting, filtering, selection, and expansion keyboard operable
- announce significant result and status changes without overwhelming users
- accommodate longer labels, local formats, zoom, and high-contrast modes
- document any virtualized-content limitations and test with assistive technology

### Validation

Use representative exception-detection, filtering, comparison, and bulk-action
tasks. Measure critical errors and recovery as well as time. Test keyboard-only,
zoomed, high-contrast, and screen-reader paths with realistic data volume.

### Outcome and Limits

No measured outcome exists. Domain risk, data volume, operator environment,
collaboration model, and existing system patterns determine whether this structure
is suitable.

## CASE-PRIVACY-001 — Optional Personalization Consent

### Problem

A product can tailor recommendations using optional behavior or location data,
but the core service can operate without it. People need to understand the choice,
decline it without obstruction, and later review or reset it.

### Audience and Context

- consent may appear during onboarding or at the moment a feature needs data
- the relevant jurisdiction, age, vulnerability, and data type are unspecified
- legal and privacy review is required outside the design capability

### Evidence

- Source: user-supplied ethical/privacy requirements, W3C people-centered
  guidance, and EDPB deceptive-design guidance
- Status: illustrative design-risk case, not legal advice
- Confidence: moderate for general autonomy principles; unknown for legal details

### Constraints

- personalization is optional for the core task in this scenario
- purpose, data, retention, sharing, and control details must come from the real
  product and privacy owners
- acceptance must not be inferred from inactivity or a visually dominant choice

### Design Decision

Ask when the benefit and data need can be explained in context. Name the purpose,
data categories, practical effect, and where the choice can be changed. Present
accept and decline actions with comparable clarity. Keep the unpersonalized path
functional and expose a settings view for review, pause, correction, and reset.

Do not enable location, behavioral tracking, or inferred profiles merely because
they could alter theme, content, or layout. Prefer system-expressed preferences
and direct user settings for theme, contrast, motion, language, and density.

### Alternatives Considered

- A first-launch global consent wall may request data before its value is clear.
- Repeated prompts can become coercive even if each individual prompt has a close
  action.
- Privacy controls buried in account settings technically exist but may not give
  meaningful control.

### Required States

- pre-choice explanation
- accepted, declined, dismissed, unavailable, and permission-denied
- partial data availability or expired permission
- settings review, withdrawal, reset, and deletion request
- downstream behavior after a choice changes

### Accessibility and Localization

- use plain, translatable language and explicit labels
- preserve keyboard focus and avoid time pressure
- do not encode the recommended choice only through color or size
- test longer legal or explanatory content without hiding the actual actions
- review cultural meaning without weakening autonomy or applicable requirements

### Validation

Assess comprehension of purpose, data use, optionality, consequences, and reversal.
Observe whether people can decline and continue, later find the setting, and
predict what changes. Pair design testing with qualified privacy and legal review.

### Outcome and Limits

This is not a compliance pattern. The correct wording, timing, lawful basis,
recordkeeping, age handling, withdrawal behavior, and required disclosures depend
on the actual product and applicable law.

## Adding a Case

Add a case only when it contributes reusable decision evidence or a meaningfully
different failure mode. Do not add a gallery entry whose only value is visual
inspiration.

Use this structure:

```markdown
## CASE-DOMAIN-NNN — Short Title

### Problem
[Task, consequence, and decision to make.]

### Audience and Context
[Research-supported users and material operating conditions.]

### Evidence
- Source: [research record, project artifact, publication, or supplied brief]
- Date or version: [when applicable]
- Status: [observed / supplied / established / inferred / hypothesis]
- Confidence: [high / moderate / low / hypothesis]

### Constraints
[Business, content, platform, system, accessibility, privacy, or localization constraints.]

### Design Decision
[Decision and traceable rationale.]

### Alternatives Considered
[Material alternatives and why they were not selected.]

### Required States
[Ideal, alternate, asynchronous, empty, error, permission, recovery, and success states.]

### Accessibility and Localization
[Relevant implications and evidence.]

### Validation
[Question, method, participants or population, tasks, measures, and acceptance signal.]

### Outcome and Limits
[Observed outcome if one exists, uncertainty, confounds, and limits on generalization.]
```

## Case Quality Rules

- Link primary evidence when it can be shared safely; never include personal or
  sensitive participant data.
- Record outcomes only when they were actually measured. Keep proposed measures
  in Validation, not Outcome.
- Preserve unsuccessful cases and adverse effects when they teach a reusable
  decision lesson.
- Separate the design decision from the surrounding brand style so the case can
  transfer without visual imitation.
- State the audience, product version, date, and constraints that bound the
  result.
- Revalidate older cases when standards, platform behavior, user populations, or
  project constraints change materially.
- Split the casebook into targeted domain files only when retrieval evidence shows
  that the single file has become costly or ambiguous.

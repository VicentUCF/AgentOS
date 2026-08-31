# Web Accessibility Engineering

Load this Reference when an implemented Web surface requires deeper technical
accessibility analysis or remediation evidence. It provides supporting knowledge
for `frontend-accessibility` and `frontend-implementation`; it is not an audit
process or a legal interpretation.

## Standards and Claims

Use the accessibility standard required by the project, contract, or applicable
owner. When none is supplied, WCAG 2.2 Level AA is the default engineering target
for AgentOS frontend work.

Keep these evidence types distinct:

- WCAG success criteria are normative, technology-independent requirements.
- Understanding documents explain intent and are informative.
- Techniques and common failures show known approaches but are not the only ways
  to satisfy a criterion.
- Automated rules test bounded conditions and do not establish complete
  conformance.
- Manual and assistive-technology testing provide behavioral evidence for the
  tested environment, not every user or configuration.
- Legal obligations and formal conformance claims require their authorized
  owners and complete scope.

## Technical Surfaces

### Structure and Semantics

- Use the native element whose semantics and behavior match the control or
  content before creating a custom role.
- Preserve a meaningful document, landmark, heading, list, table, and form
  structure independent of visual layout.
- Ensure accessible names, descriptions, roles, states, values, relationships,
  and status updates are derived from the rendered accessibility tree.
- Keep DOM order, reading order, focus order, and visual order intentionally
  aligned; CSS reordering does not repair semantic order.

### Keyboard, Focus, and Input

- Every required action needs an operable input path that does not depend on a
  specific pointer gesture, hover, drag, device orientation, or motion.
- Focus must be visible, predictable, not obscured, and moved only for an
  evidenced interaction reason.
- Dialogs, menus, disclosures, composite widgets, routing, errors, and dynamic
  insertion need deliberate entry, internal navigation, dismissal, and focus
  restoration behavior.
- Keyboard handling must not trap users or override browser and assistive-
  technology commands without a necessary, documented pattern.

### Forms and Dynamic State

- Inputs need persistent programmatic labels, appropriate instructions, and
  errors connected to the affected fields.
- Required state, validation, format, and recovery cannot rely on color or
  placeholder text alone.
- Async updates, loading, progress, success, and errors need timely, non-
  disruptive exposure; avoid duplicate announcements and focus theft.
- Authentication and high-impact submissions need understandable, recoverable,
  and non-duplicating behavior.

### Visual and Preference Resilience

- Evaluate text and non-text contrast in actual states, including focus,
  disabled, validation, hover, and selected behavior where applicable.
- Check zoom, reflow, text spacing, content expansion, orientation, and viewport
  changes without clipping essential content or requiring avoidable two-axis
  scrolling.
- Respect reduced-motion, forced-color, contrast, color-scheme, and input
  preferences where the project and platform expose them.
- Target size and spacing must be evaluated with the applicable WCAG criterion,
  exceptions, task context, and available input modes rather than one folklore
  pixel value.

## Evidence Layers

No one layer replaces the others:

| Layer | Strong evidence for | Important limit |
|---|---|---|
| Source inspection | semantics, attributes, state logic, likely focus paths | cannot prove rendered tree or interaction |
| Automated rules | detectable markup, name, contrast, and relationship failures | covers only a subset of criteria |
| Keyboard and browser tests | order, reachability, focus, zoom, reflow, preferences | bounded to tested states and environments |
| Accessibility-tree inspection | computed names, roles, states, relationships | not equivalent to user interaction |
| Assistive-technology tests | actual announcements and operability in a combination | results vary by browser, platform, and tool |
| User evaluation | task impact and usability with relevant participants | requires appropriate recruitment and method |

Record page or component, state, browser, platform, viewport or zoom, input,
assistive technology and version, tool and version, expected result, observed
result, and untested combinations.

## Primary Sources

- [WCAG 2.2](https://www.w3.org/TR/WCAG22/)
- [Understanding WCAG 2.2](https://www.w3.org/WAI/WCAG22/Understanding/)
- [WCAG 2 techniques](https://www.w3.org/WAI/WCAG22/Techniques/)
- [WAI-ARIA](https://www.w3.org/TR/wai-aria-1.2/)
- [ARIA Authoring Practices Guide](https://www.w3.org/WAI/ARIA/apg/)
- [Accessibility Conformance Testing overview](https://www.w3.org/WAI/standards-guidelines/act/)
- [HTML Accessibility API Mappings](https://www.w3.org/TR/html-aam-1.0/)

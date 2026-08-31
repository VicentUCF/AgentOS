---
name: web-platform-compatibility
description: Determines whether a Web platform feature is appropriate for a project's target environments using current specifications, compatibility data, interoperability evidence, and fallback analysis. Use for consequential HTML, CSS, JavaScript, or Web API adoption decisions; not for general implementation or memorized browser-version advice.
---

# Web Platform Compatibility

## Purpose

Produce a dated, evidence-backed adoption decision for a Web platform feature
without confusing specification status, implementation availability, and
fitness for a project's actual audience.

## Activation

- Use when HTML, CSS, JavaScript syntax, or a Web API could behave differently
  across target browsers, webviews, devices, or assistive technologies.
- Use when deciding whether to adopt, progressively enhance, fall back, polyfill,
  retain, or replace a platform feature.
- Do not use for routine frontend implementation whose compatibility is already
  established by project evidence, or for static advice based only on memory.

## Scope

- Owns target-environment framing, current source retrieval, support and
  interoperability comparison, failure-mode analysis, adoption decision, and
  compatibility test requirements.
- Does not own product requirements, dependency authorization, implementation,
  broad accessibility or performance audits, or project browser policy.

## Required Inputs

- candidate feature and required user-visible behavior
- project browser, device, webview, and assistive-technology targets when known
- rendering or execution context and acceptable degradation
- project build, transpilation, polyfill, test, and monitoring capabilities

## Process

1. **Frame the required behavior.** Separate the desired outcome from the
   candidate API or syntax. Record target environments, criticality, acceptable
   degradation, security-context needs, and failure consequences.
2. **Inspect project evidence first.** Locate declared browser policy, analytics
   or audience evidence, build targets, existing feature detection, polyfills,
   test matrices, and precedent. Do not replace an explicit project matrix with
   a generic browser list.
3. **Retrieve current external evidence.** Consult the relevant Living Standard
   or W3C specification, then current MDN Baseline and compatibility data, known
   implementation notes, and Web Platform Test or interoperability evidence as
   needed. Record source URLs and consultation date.
4. **Compare semantics and failure modes.** Distinguish parsing support, exposed
   API shape, interoperable behavior, mobile or webview gaps, accessibility
   implications, and partial or buggy implementations. Identify whether feature
   detection can test the required behavior.
5. **Choose the adoption posture.** Return one decision: native use, progressive
   enhancement, fallback, authorized polyfill, alternative, or defer. State the
   base experience, enhancement boundary, cost, and residual risk.
6. **Define proof.** Specify the smallest target-browser, device, automated, and
   manual checks needed before release and any monitoring needed afterward.

## Decision Defaults

- Explicit project targets and observed audience evidence take precedence.
- When no target policy exists, Baseline Widely Available is the conservative
  default for the base experience, not a compatibility guarantee.
- Baseline Newly Available or limited features require an explicit enhancement,
  fallback, or evidenced audience decision.
- User-agent sniffing is not a substitute for capability or behavior detection.

## Constraints

- Never provide current support claims without current source consultation; if
  retrieval is unavailable, label the result provisional and name the evidence
  still required.
- Specification presence does not prove browser implementation, and a Baseline
  label does not prove accessibility, performance, webview, or older-device fit.
- Do not recommend a polyfill before inspecting its behavior, maintenance,
  security, licensing, payload, and project authorization.
- Do not freeze browser-version tables into the canonical Skill or Reference.

## Verification

- Trace the recommendation to project targets, dated authoritative sources, the
  required behavior, fallback semantics, and an executable test plan.
- Confirm the base path remains understandable and operable when the enhancement
  is absent or fails, where progressive enhancement is selected.
- Report gaps among desktop, mobile, embedded webviews, secure contexts, input
  modes, and assistive technology only when relevant and evidenced.

## Exit Criteria

- The adoption decision, base behavior, enhancement or fallback, sources,
  consultation date, test coverage, and residual risk are explicit.
- Missing target policy or unavailable current evidence is reported as a
  decision limitation rather than hidden behind generic compatibility claims.

## References

- When evaluating platform semantics, browser execution, compatibility evidence, or progressive enhancement, read [`web-platform-foundations.md`](../../../references/frontend/web-platform-foundations.md).

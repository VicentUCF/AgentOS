# Web Platform Foundations

Load this Reference when browser lifecycle, feature semantics, compatibility, or
progressive enhancement materially affects a frontend decision. It supports the
owning Agent and Skills; it does not override project instructions or replace
their processes.

## Evidence Authority

Use the smallest source set that proves the decision:

1. the project's declared targets, runtime architecture, analytics, tests, and
   observed behavior
2. the current WHATWG Living Standard or applicable W3C specification for
   normative semantics
3. current MDN documentation, Baseline status, and browser compatibility data
4. Web Platform Tests, interoperability dashboards, and browser implementation
   notes when behavior or partial support is disputed
5. focused execution in the project's target browsers, devices, webviews, and
   assistive technologies

Record the consultation date for time-sensitive support claims. A specification
defines intended semantics; it does not establish that every target environment
implements them correctly.

## Navigation and Network Model

A document navigation crosses several independently observable boundaries:

- URL parsing, redirects, DNS, connection setup, TLS, request headers, cookies,
  authentication, caches, service workers, and server response timing
- response status, content type, compression, streaming, cache policy, security
  policy, resource discovery, prioritization, and cancellation
- session history, same-document versus cross-document navigation, scroll and
  focus restoration, bfcache eligibility, and page lifecycle events

Client-side routing does not remove browser navigation semantics. Verify deep
links, reload, history traversal, canonical URLs, document metadata, server
fallbacks, and failure behavior in the chosen architecture.

## Parsing, Rendering, and Lifecycle

The browser incrementally parses HTML and constructs the DOM while discovering
resources. CSS participates in the cascade and CSSOM; style calculation, layout,
paint, rasterization, and composition have different invalidation costs. The
exact pipeline and scheduling are implementation details, so diagnose with
browser evidence instead of relying on a single universal diagram.

Important engineering boundaries include:

- semantic document order versus visual reordering
- render-blocking and discovery timing for styles, scripts, fonts, and images
- intrinsic sizes and reserved space for replaced content
- containing blocks, stacking contexts, overflow, viewport changes, and writing
  modes
- server-rendered markup, client hydration, mismatch recovery, and the period
  before interactive behavior becomes available
- visibility, lifecycle, memory pressure, background throttling, and restoration
  from browser caches

## JavaScript and the Event Loop

JavaScript execution shares the main thread with much browser work. Tasks,
microtasks, rendering opportunities, input dispatch, observers, timers, network
callbacks, and framework scheduling can interact without a simple source-order
guarantee.

Protect against:

- stale responses, duplicate submissions, lost cancellation, and out-of-order
  asynchronous updates
- long tasks and synchronous work that delay input or rendering
- event-listener, observer, timer, and resource cleanup failures
- focus or selection changes that occur before the intended DOM is rendered
- hydration or lazy-loading gaps where controls appear before they work
- assumptions that timing tricks such as arbitrary delays prove readiness

Use platform cancellation, idempotency, explicit state transitions, and
observable readiness where the project and contract support them.

## State, Storage, and Security Context

URL and history state, in-memory state, server state, cookies, Web Storage,
IndexedDB, Cache Storage, and service-worker caches have different lifetimes,
quotas, concurrency, privacy, serialization, and invalidation behavior. Choose
the owner from the user and system requirement, not convenience.

Treat storage availability, quota, private modes, multiple tabs, stale data,
offline transitions, and schema evolution as failure surfaces. Do not put
secrets into client-delivered code or assume that browser storage is a trusted
authorization boundary. Many powerful features also require secure contexts,
permissions, user activation, or policy headers.

## Resilience and Progressive Enhancement

Define the essential task first, then select the richest implementation whose
absence has an intentional result:

- **Native base:** semantic elements, links, forms, URLs, and browser behavior
  provide the required operation where feasible.
- **Progressive enhancement:** newer capabilities improve the base without
  making it incoherent or inoperable when unavailable.
- **Fallback:** an alternate implementation preserves the requirement when the
  preferred capability is missing.
- **Polyfill:** code emulates a sufficiently compatible contract and is treated
  as a dependency with payload, maintenance, security, and licensing costs.
- **Alternative or defer:** the feature is not adopted when semantic,
  accessibility, compatibility, or maintenance gaps remain unacceptable.

Feature detection must test the capability relevant to the required behavior.
An exposed property can coexist with partial, buggy, policy-gated, or
non-interoperable behavior.

## Baseline and Compatibility Evidence

Baseline summarizes availability across its defined core browser set. Widely
Available is a useful default when no project target exists; Newly Available is
a signal to examine audience, fallbacks, and tests. Neither state guarantees:

- older browsers, operating systems, embedded webviews, or unusual devices
- interoperable behavior beyond the feature-level classification
- accessibility or assistive-technology support
- acceptable performance, privacy, security, or usability

Never copy a current version matrix into stable AgentOS guidance. Retrieve the
current feature record and retain the dated evidence in the task artifact.

## Primary Sources

- [WHATWG standards](https://spec.whatwg.org/)
- [HTML Living Standard](https://html.spec.whatwg.org/)
- [DOM Living Standard](https://dom.spec.whatwg.org/)
- [Fetch Living Standard](https://fetch.spec.whatwg.org/)
- [W3C technical reports](https://www.w3.org/TR/)
- [MDN Baseline compatibility](https://developer.mozilla.org/en-US/docs/Glossary/Baseline/Compatibility)
- [MDN browser compatibility data](https://github.com/mdn/browser-compat-data)
- [Web Platform Tests](https://web-platform-tests.org/)
- [Web platform status](https://webstatus.dev/)

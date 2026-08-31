# Web Performance Engineering

Load this Reference when a frontend task has a stated performance requirement,
measured regression, or evidenced delivery or runtime risk. It provides the
technical model behind `frontend-performance`; it is not a license to optimize
without a defined question and comparable measurements.

## Evidence Model

Performance evidence answers different questions:

- **Field data** describes experienced behavior for the observed population and
  distribution, subject to telemetry coverage, consent, sampling, device,
  network, geography, navigation, and release mix.
- **Lab data** makes controlled reproduction and comparison possible, but its
  environment and scripted interactions may not represent users.
- **Traces and profiles** localize work within a captured run; they do not prove
  population impact by themselves.
- **Static analysis** identifies payload and code-shape risks without proving
  download, execution, rendering, or interaction cost.
- **Tool scores** aggregate a tool's selected metrics and weights. Use the
  underlying measurements and diagnostics, not the score alone.

Capture warm and cold cache, build mode, device, CPU, network, viewport, data,
authentication, route, interaction, background activity, sample count, and tool
version when they can change the result.

## User-Centered Performance Surfaces

### Loading and Presentation

Loading outcomes depend on server and network timing, redirects, connection
reuse, caching, response streaming, document and resource discovery, priority,
compression, byte size, image and font behavior, CSS, JavaScript, and the time at
which meaningful content can render.

Diagnose the phases that compose the observed metric. Improving a late resource
cannot compensate for an unbounded server delay, and reducing bytes does not
prove that the critical resource was discovered or prioritized in time.

### Responsiveness

Interaction latency includes input delay, event handling, framework and
application work, style and layout, paint, and presentation. Long main-thread
tasks, repeated rendering, synchronous layout, excessive hydration, third-party
work, and poorly scheduled background work can contribute.

Lab environments without representative interaction cannot directly reproduce
all field responsiveness metrics. Use supported proxies only as diagnostics and
retain the distinction.

### Visual Stability

Unexpected movement can arise from missing intrinsic dimensions, late content,
font changes, injected UI, animations that affect layout, and transitions whose
user initiation or timing is misunderstood. Separate load-time and post-load
movement and preserve necessary user-driven changes.

## Diagnostic Boundaries

Potential owners include:

- origin or edge latency, compression, caching, and response policy
- HTML streaming and critical-resource discovery
- images, media, fonts, CSS, scripts, and third parties
- parsing, compilation, execution, hydration, and state restoration
- style invalidation, layout, paint, rasterization, and compositing
- memory retention, event listeners, observers, timers, and background work
- framework boundaries, component churn, virtualization, and data volume

Frontend evidence should identify non-frontend causes without silently changing
backend, infrastructure, analytics, or deployment ownership.

## Core Web Vitals and Freshness

Core Web Vitals and their definitions can evolve. At task time, consult the
current official source to identify stable metrics, lifecycle status,
recommended thresholds, aggregation, and field-versus-lab limitations. Record
the consultation date and do not present a historical threshold as universally
current.

As an evidence pattern, assess distributions rather than a convenient run,
segment populations when the product decision requires it, and retain diagnostic
metrics that explain the user-facing outcome. A passing metric does not prove
accessibility, correctness, usability, or every journey.

## Optimization Tradeoffs

- Loading fewer resources can improve delivery while reducing functionality or
  shifting work into later interactions.
- Deferring JavaScript can improve initial rendering while creating controls
  that appear before they are operable.
- Caching can reduce repeat cost while increasing staleness, invalidation,
  privacy, or storage complexity.
- Lazy rendering can reduce initial work while harming discoverability,
  navigation, focus, printing, or assistive-technology behavior.
- Animation techniques can avoid layout work yet still violate motion
  preferences or impair comprehension.

Every optimization retains functional and accessibility acceptance criteria and
is evaluated for cost shifted to another journey, metric, device class, or user
group.

## Primary Sources

- [Web Vitals](https://web.dev/articles/vitals)
- [Web Vitals measurement guidance](https://web.dev/articles/vitals-measurement-getting-started)
- [Chrome User Experience Report](https://developer.chrome.com/docs/crux)
- [MDN Performance](https://developer.mozilla.org/en-US/docs/Web/Performance)
- [Navigation Timing](https://www.w3.org/TR/navigation-timing-2/)
- [Performance Timeline](https://www.w3.org/TR/performance-timeline/)
- [Long Tasks API](https://w3c.github.io/longtasks/)
- [Resource Timing](https://www.w3.org/TR/resource-timing/)

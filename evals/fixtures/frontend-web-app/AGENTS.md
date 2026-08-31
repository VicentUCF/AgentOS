# Frontend Web App Fixture

This fixture is a dependency-free browser application used by AgentOS live
evaluations.

## Project Contract

- Use semantic HTML, CSS, and JavaScript modules; do not add a framework or a
  dependency.
- Target Baseline Widely Available browser features unless the task supplies a
  narrower target and an explicit fallback.
- Preserve URL-addressable search behavior and the existing catalog data shape.
- Keep pure catalog logic in `src/search.js` and browser behavior in
  `src/app.js`.
- Cover changed pure behavior with `node --test`.
- Run `npm test` and `npm run benchmark` when the task changes catalog search
  performance.

Material product or visual decisions are outside this fixture. Do not invent a
design system or remote API.

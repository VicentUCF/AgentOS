---
name: interface-asset-production
description: Plans, reuses, sources, generates, adapts, and packages interface-specific icons, images, illustrations, and vectors as a coherent, accessible, traceable asset set. Use when an application UI needs visual assets; not for full-screen design, logo or brand-identity creation, or vendor-specific generation commands.
---

# Interface Asset Production

## Purpose

Deliver only the visual assets an interface needs, with consistent art direction,
appropriate variants, accessible usage guidance, and verifiable provenance.

## Activation

- Use when an approved or emerging interface needs icons, illustrations, images,
  diagrams, textures, or other visual assets.
- Use when existing assets must be selected, normalized, themed, localized, or
  packaged for UI use.
- Do not use for full-screen interface design, logos or identity systems,
  decorative marketing campaigns, or runtime-specific tool operation.

## Scope

- Owns asset inventory, reuse decisions, asset briefs, sourcing or generation
  criteria, style coherence, accessibility purpose, variants, provenance, and
  delivery manifests.
- Does not own screen architecture, brand strategy, legal licensing advice,
  application-code integration, storage infrastructure, or proprietary tool/API
  mechanics.

## Process

1. **Inventory the need.** For each proposed asset, identify its screen, state,
   user purpose, semantic meaning, size and density constraints, theme or locale
   variants, and whether it is essential, informative, functional, or decorative.
2. **Reuse before creating.** Inspect the project design system, icon library,
   brand library, and licensed sources. Prefer a suitable existing asset to a
   near-duplicate; document why a new asset is needed.
3. **Write an asset brief.** Define subject, function, composition, geometry,
   stroke or rendering style, palette or semantic tokens, detail level,
   background, crop behavior, forbidden elements, and consistency references.
4. **Source, generate, or adapt.** Use an available authorized capability or
   source appropriate to the brief. Keep tool invocation and provider mechanics
   in the active runtime. Do not claim a source, license, or originality that
   cannot be verified.
5. **Review meaning and inclusion.** Check recognizability, ambiguity, cultural
   meaning, stereotypes, sensitive content, color dependence, theme contrast,
   text embedded in imagery, and behavior under crop, scale, and localization.
6. **Prepare variants and formats.** Produce only justified light/dark,
   high-contrast, state, direction, density, crop, or responsive variants. Choose
   vector or raster formats according to the project's actual pipeline.
7. **Package a manifest.** Record identifier, purpose, source or generation
   record, license or rights status, modification, format, dimensions or viewBox,
   variants, token dependencies, accessible-name or alternative-text guidance,
   and repository destination or handoff owner.

## Constraints

- Never fabricate licensing, provenance, consent, attribution, or model-release
  status. Reject or flag assets whose use rights cannot be established.
- Do not imitate a living artist or protected brand identity without explicit,
  legitimate project authorization.
- Avoid text in raster or flattened artwork when content must be translated,
  resized, searched, or exposed to assistive technology.
- Decorative assets should not create redundant accessible noise; functional
  icons require a programmatic name supplied by implementation.
- An icon may reinforce a label but should not replace a necessary label merely
  to save space.
- Keep file storage, CDN, Git LFS, and design-tool actions in project context or
  runtime integration.

## Verification

- Compare the set side by side for geometry, stroke, perspective, palette,
  detail, optical size, and state consistency.
- Test critical assets at actual rendered sizes and across applicable themes,
  crops, backgrounds, and directions.
- Confirm that semantic meaning does not depend on color alone and that every
  informative or functional asset has usage guidance.
- Verify provenance and rights status for every external or generated asset.
- Confirm that the manifest matches the delivered files and intended UI states.

## Exit Criteria

- The approved asset set is coherent, necessary, traceable, accessible in use,
  and packaged for the owning project pipeline.
- Unknown rights, missing source files, unsafe cultural assumptions, or untested
  variants remain explicit blockers rather than hidden delivery risks.

## References

- When deeper asset guidance is needed, read [`interface-design-foundations.md`](../../../references/design/interface-design-foundations.md)
  for visual, accessibility, localization, and ethical decisions.
- When an analogous asset problem would improve the brief, read [`interface-casebook.md`](../../../references/design/interface-casebook.md)
  without copying its style outside the stated context.

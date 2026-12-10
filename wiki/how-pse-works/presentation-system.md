# The PSE presentation system

PSE keeps a distinction between **what your book contains** and **how that material looks on the page**. A contributor, chapter, verse line, locator, translation alignment, or apparatus note keeps its semantic identity even when presentation changes.

## One contract, two synchronized surfaces

Every book profile carries a `presentation.json` descriptor written against the public `presentation-profile-1.0` schema. The descriptor records eight presentation dimensions:

1. preset
2. hierarchy
3. publication-unit metadata
4. page grid
5. side material
6. apparatus
7. locator presentation
8. parallel-text presentation

The profile package then calls `\PSEConfigureIntegratedPresentation` in TeX with the same eight values, and the core exposes read-only accessors such as `\PSEPresentationPreset`, `\PSEPresentationGridMode`, and `\PSEPresentationApparatusMode`. The JSON descriptor serves the CLI and tooling; the TeX runtime sees the same contract.

## Profiles compose, they do not reprogram

A descriptor states how a profile expects active capabilities to be presented; it does not activate semantic modules. A critical edition can declare a compact hierarchy, an asymmetric scholarly grid, outer-margin side material, visible primary locators, and multi-stream apparatus. A literary-fiction profile can instead keep narrative flow primary and defer specialist scholarly furniture. Both use the same framework boundaries.

Because descriptors are not semantic configuration, `pse check` fails closed when a presentation requires a deactivated capability, for example multi-stream apparatus without the `apparatus` module.

## Inspecting the contract

`pse profiles --presentation` prints the presentation contract for every registered profile. `pse profiles --presentation --json` returns the same descriptors for tooling.

## Stability rule

Changing profile presentation may change pagination, typography, margins, or the visual treatment of scholarly furniture. It must never silently rewrite manuscript semantics, stable IDs, contributor relations, apparatus stream names, or parallel-text alignments.

For the role each dimension plays in the finished book, see the [book features](../book-features/index.md) section. For the wider layer model, see the [architecture overview](architecture-overview.md).

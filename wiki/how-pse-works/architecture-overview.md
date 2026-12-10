---
title: How PSE works
description: Understand the core, profiles, semantic modules, and presentation layers in PSE.
---

# Architecture overview

PSE separates three concerns: the shared **core**, reusable **semantic modules**, and publication-type **profiles**. Project configuration chooses which supported features are active for a particular book.

A semantic module owns meaning and stable data. A profile owns presentation. For example, contributor identity is reusable semantic data; the way contributor names appear beneath an edited-volume chapter title belongs to the edited-collection profile.

## The production lifecycle

PSE treats publication production as an engineered lifecycle rather than a set of one-off templates:

`content → metadata → title configuration → profile + semantic modules → core → build → QA → proof/release`

1. You write a **semantic source** manuscript: PSE commands describe structure (chapters, speakers, verse, apparatus, parallel text) without any visual formatting.
2. The **non-executing parser** reads that source with exact source locations; nothing in the manuscript executes.
3. The resolver composes the active **semantic modules** with the chosen **profile**.
4. **Core plus LuaLaTeX** produces a print-ready PDF.
5. **QA and human review** gate the result (`pse check`, `pse check --human`, `pse inspect-output`).
6. **Release** is deterministic: promotion with manifests and SHA-256 integrity, watermarked recipient proofs (`pse proof`), and tamper verification (`pse verify-release`).

## Where the pieces live

| Layer | Location | Owns |
| --- | --- | --- |
| Core engine | `core/` | shared LuaLaTeX structures and the integrated presentation contract |
| Profiles | `profiles/` | the six presentation profiles and their `presentation.json` descriptors |
| Schemas | `schema/` | the semantic IR schema and the presentation profile schema |
| Command line | `tools/pse_cli/` | `pse new`, `pse doctor`, `pse build`, `pse check`, `pse proof`, `pse release`, `pse verify-release` |
| Developer contracts | `docs/architecture/` | architecture decisions and the detailed contracts |

## Design principles

- **Meaning is separate from presentation.** Presentation changes may re-typeset a book, but they must never rewrite stable IDs, contributor relations, apparatus stream names, or parallel-text alignments. See [the presentation system](presentation-system.md).
- **Fail closed.** An invalid or contradictory configuration produces an explicit error, never silent visual aliasing.
- **Reproducibility.** Clean builds, deterministic releases, and hash-bound artifacts keep every published PDF verifiable.
- **Frozen surface.** The current stabilization window holds at six profiles and fourteen semantic modules; new features wait for gate clearance.

For the detailed developer contract, see `/docs/architecture/`.

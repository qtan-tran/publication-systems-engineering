# Publication Systems Engineering

Đọc README này bằng tiếng Việt: [README.vi.md](README.vi.md).

**Publication Systems Engineering (PSE)** is an open-source framework for building reliable, extensible, sustainable book-production systems.

PSE treats publication production as an engineered lifecycle rather than a collection of one-off templates:

`content → metadata → title configuration → profile + semantic modules → core → build → QA → proof/release`

The current production target is deliberately narrow: **print-ready PDF with LuaLaTeX** on Windows, macOS, and Linux.

> **Status — 1.48.0-alpha (public beta v1.48.0-beta.1 released, 2026-12-14):** PSE is **open-source software under the Apache License 2.0**. The first public licensed beta is tagged on the exact candidate commit with complete live release evidence: cross-platform exact-commit CI, full-history credential scans, and a verified documentation build and deployment. The public surface stays frozen at 6 profiles / 14 semantic modules; stabilization only unless a documented corrective migration is required.

## Supported book profiles (six)

| Profile | Use case | PDF demonstration |
| --- | --- | --- |
| `academic-monograph` | Scholarly and general structured nonfiction | [Demo](examples/profiles/academic-monograph/output/academic-monograph-demo.pdf) |
| `bilingual-edition` | Parallel source and translation | [Demo](examples/profiles/bilingual-edition/output/bilingual-edition-demo.pdf) |
| `critical-edition` | Critically edited **or annotated** source text | [Demo](examples/profiles/critical-edition/output/critical-edition-demo.pdf) |
| `drama` | Dramatic works | [Demo](examples/profiles/drama/output/drama-demo.pdf) |
| `edited-collection` | Multi-contributor volumes | [Demo](examples/profiles/edited-collection/output/edited-collection-demo.pdf) |
| `literary-fiction` | Reading-oriented narrative prose | [Demo](examples/profiles/literary-fiction/output/literary-fiction-demo.pdf) |

The `basic-book`, `poetry` and `scholarly-edition` presentation profiles are not supported. The reusable `verse-structure` module remains available for semantic markup.

## Why PSE exists

PSE is designed for editors, layout professionals, independent/small publishing teams, and scholarly editors who need:

- consistent series production;
- reusable core architecture rather than copied templates;
- secure-by-default manuscript and proof workflows;
- clean builds and reproducible release artifacts;
- regression testing and human-review gates;
- profiles that control presentation without owning security or semantic QA;
- semantic modules that can be composed without rewriting the backbone.

## Current capabilities

The alpha backbone includes:

- `pse new` secure project generation;
- installed-runtime discovery and `pse doctor`;
- six presentation profiles for literary fiction, academic monographs, critically edited or annotated editions, edited collections, drama, and bilingual editions;
- semantic modules for locators, apparatus, multilingual text, bibliography, index, scholarly matter, verse, drama, and parallel text;
- non-executing semantic source parsing with source locations;
- `pse build`, `pse check`, visual/regression QA;
- `pse inspect-output` for a limited PDF metadata/navigation/text-extractability baseline without accessibility certification; release artifacts bind the resulting inspection evidence to the exact final PDF SHA-256;
- recipient-specific watermarked `pse proof` artifacts;
- deterministic local `pse release` promotion with manifests and SHA-256 integrity checks;
- `pse verify-release` tamper/integrity verification.
- `pse contracts` for installed release-schema discovery, `pse release-migration` for non-mutating historical-release assessment, and `pse audit-release` for separate hash-bound audit evidence.
- `pse audit-index` creates an external portable batch audit index for a collection of releases.

All public fixtures are synthetic. PSE does not include private downstream publishing architecture or unpublished manuscript material.

## Quick start

**Prerequisites:** Python 3.11 or newer, and a TeX distribution that provides LuaLaTeX (TeX Live or MiKTeX). See [Install and check PSE](wiki/getting-started/install.md) for a step-by-step setup with the exact packages to install.

Install from a checked-out candidate:

```text
python -m pip install .
pse doctor
```

Create a project in private storage:

```text
pse new /path/to/private-projects
```

Then:

```text
pse build .
pse check . --human
# When a recipient needs a review proof:
pse proof . --recipient "Recipient Name"

# Only once the publication is approved:
pse release .
pse verify-release release/<release-id>
```

For a beginner-friendly, command-by-command tour of `pse new`, `pse build`, `pse check`, and `pse inspect-output` applied to a complete textbook project (an Ancient Greek course with five chapters and public-domain illustrations), see [A complete worked example](wiki/getting-started/worked-example.md). The finished demo project lives under `examples/tutorials/greek-textbook` in this repository.

See [Onboarding](docs/workflows/ONBOARDING.md) for the complete workflow. For finished-PDF inspection, see [Output inspection and accessibility baseline](docs/getting-started/OUTPUT-INSPECTION-ACCESSIBILITY.md). Audit evidence can be checked with `pse verify-audit-record` / `pse verify-audit-index` and exported reproducibly with `pse export-audit-evidence`; see [Audit evidence verification and deterministic export](docs/release/AUDIT-EVIDENCE-VERIFICATION-AND-EXPORT.md).

## Architecture boundaries

- **Core** provides shared production infrastructure.
- **Profiles** provide presentation/page architecture.
- **Semantic modules** provide meaning-aware structures and QA contracts.
- **Titles** provide canonical content, metadata, and title-local configuration.
- **Security, QA, runtime, proof, and release provenance** remain backbone responsibilities and must not be duplicated by profiles/modules.

See [Architecture Specification](docs/architecture/ARCHITECTURE-SPECIFICATION.md), [Profile API](docs/architecture/PROFILE-API-CONTRACT.md), and [Semantic Module Architecture](docs/architecture/SEMANTIC-MODULE-ARCHITECTURE.md).

## Security model

PSE is designed to run inside publisher-controlled infrastructure. LuaLaTeX shell escape is disabled by default; YAML parsing and metadata bridges are validated; unpublished manuscripts do not need to leave the publisher's environment. Recipient-specific proof watermarking is a deterrence and traceability mechanism, **not unremovable DRM**.

Never attach unpublished manuscripts, recipient proofs, secrets, or proprietary production data to public issues. See [Security](SECURITY.md) and `docs/security/`.

## QA and release philosophy

Machine findings use four severities:

- `error` — blocking;
- `warning` — technical warning;
- `review` — human production/editorial judgement required;
- `info` — recorded evidence/status.

A successful working build is not automatically a publication release. Use `pse release` and `pse verify-release` for the release artifact boundary.

## Licensing, citation, and attribution

PSE is **open-source software released under the Apache License 2.0** (see [`LICENSE`](LICENSE)). The public bilingual wiki is licensed **CC BY 4.0**. Boilerplate that `pse new` generates into user projects carries an **MIT-0** grant. Manuscripts, translations, images, metadata, and publication content produced with PSE remain entirely the user's property. The project name and marks are not part of the licence grant and are governed by [`TRADEMARKS.md`](TRADEMARKS.md).

Ebooks produced by the PSE publication-release pipeline include a courtesy attribution banner by default:

> **Produced with Publication Systems Engineering.**

This is an operational framework default, not a licence obligation: the Apache-2.0 licence imposes no attribution requirement. See [Brand and Attribution](docs/design/BRAND-AND-ATTRIBUTION.md), [Licensing Overview](docs/licensing/OVERVIEW.md), [Legal Architecture](docs/licensing/LEGAL-ARCHITECTURE.md), [Support and Sponsorship](docs/licensing/SUPPORT-AND-SPONSORSHIP.md), and [`LICENSE-STATUS.md`](LICENSE-STATUS.md). Citation metadata is in [`CITATION.cff`](CITATION.cff).

## Beta-candidate contracts

The public command/schema surface is frozen for the public beta; stabilization only unless a documented corrective migration is required. See:

- [Beta Candidate Freeze](docs/beta/BETA-CANDIDATE-FREEZE.md)
- [Public Beta Checklist](docs/beta/PUBLIC-BETA-CHECKLIST.md)
- [CLI Compatibility Matrix](docs/reference/CLI-COMPATIBILITY-MATRIX.md)
- [API & Schema Compatibility](docs/reference/API-SCHEMA-COMPATIBILITY.md)
- [Compatibility & Migration Policy](docs/architecture/COMPATIBILITY-MIGRATION-POLICY.md)
- [Support Matrix](docs/reference/SUPPORT-MATRIX.md)

## Contributing

PSE is maintainer-led and contribution-friendly. External contributions are accepted under the Apache-2.0 licence (inbound = outbound) with DCO sign-off. Small reproducible bug reports and architecture-aligned proposals are welcome. Use synthetic reproductions only.

See [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Project origin

Publication Systems Engineering is a public contribution developed as part of the broader publishing work surrounding **Marginalia – Trật tự ẩn**. No private architecture, title-specific source, production code, or internal materials from that project are included here.

## Maintainer

This repository was created and is maintained by **Quoc-Tan Tran**, Open Science Researcher at the Faculty of Sociology, Bielefeld University


## Documentation

Public explanatory documentation is maintained from [`wiki/`](wiki/index.md). Technical contracts remain under [`docs/`](docs/).

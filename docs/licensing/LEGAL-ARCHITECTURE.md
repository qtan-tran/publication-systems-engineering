# Legal Architecture v2

Status: **operative**. This document records the maintainer's licensing decisions for PSE and supersedes the staged Legal Architecture v1 (the three-tier community / institutional-commercial / enterprise model captured before the public beta).

Decision date: 2026-12-12. Maintainer: Quoc-Tan Tran.

## Decision

PSE is **open-source software under the Apache License 2.0** for every user. The previously staged three-tier model (qualifying community use, institutional/commercial publishing use, and enterprise/embedding/OEM/hosted use) is **dropped**. There is no reserved commercial tier, no dual licensing and no separate commercial licence.

## Licence scope

| Material | Licence |
| --- | --- |
| Source code, tests, engineering documentation, examples, repository metadata | Apache-2.0 (`LICENSE`) |
| Public bilingual wiki (English and Vietnamese pages) | CC BY 4.0 (`LICENSES/CC-BY-4.0.txt`) |
| Boilerplate that `pse new` generates into user projects | MIT-0 (`LICENSES/MIT-0.txt`; ready-to-copy notice: [BOILERPLATE-MIT-0.txt](BOILERPLATE-MIT-0.txt)) |
| Manuscripts, translations, images, datasets, metadata and produced publication content | Remain the user's own property; PSE claims no ownership |
| Third-party components and fonts | Remain governed by their own licences (see [Third-party notices](../legal/THIRD-PARTY-NOTICES.md)) |
| Project names, wordmark, logo and the Marginalia mark | Excluded from the licence grant (see [`TRADEMARKS.md`](../../TRADEMARKS.md)) |

After this decision, PSE may truthfully be described as OSI-style open source under Apache-2.0.

## Attribution

The canonical publication-attribution banner ("Produced with Publication Systems Engineering.") is an **operational courtesy default**, not a licence condition. Apache-2.0 imposes no attribution obligation. The standard publication page inserts the banner by default; a configuration switch to disable it is planned for a later release, and until then `pse release` continues to require banner render evidence. See [Brand and attribution](../design/BRAND-AND-ATTRIBUTION.md).

## Contributor rights

Inbound = outbound: contributions are accepted under Apache-2.0 with **DCO sign-off** (`Signed-off-by:` trailers, enforced in CI). No CLA is required. Because the licence is a single standard permissive licence, no dual-licensing permissions are needed.

## Warranty, liability and jurisdiction

Apache-2.0 sections 7 (disclaimer of warranty) and 8 (limitation of liability) apply as written. No additional warranty, liability or governing-law terms are added. The wiki's CC BY 4.0 disclaimer and limitation apply to the wiki content.

## Review and follow-ups

The maintainer's compliance review for this architecture is automated and committed with it: canonical licence texts, REUSE licensing metadata (`REUSE.toml`), third-party notices, DCO enforcement and licence-consistency CI checks. A short independent legal consult on trademark registration and the EU Cyber Resilience Act is planned as an **advisory follow-up**; it does not block the licensed beta, and the lawyer's confirmation will be filed under `docs/legal/evidence/`.

## Why Apache-2.0

- A standard, widely understood permissive licence maximizes adoption for an editorial/publishing toolchain and avoids friction with downstream dependencies.
- The explicit patent grant and NOTICE mechanics fit a framework that other publishing systems may embed.
- Dropping the staged three-tier model removes the last hard blocker on the public beta while keeping attribution as a friendly default rather than a legal requirement.

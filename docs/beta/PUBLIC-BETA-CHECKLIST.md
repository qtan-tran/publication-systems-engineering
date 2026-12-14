> Technical note: PSE 1.48 has six supported profiles. The licensing instruments are operative (Apache-2.0) and the live exact-commit CI and documentation-render gates have passed on candidate commit `bfd383c`; the public beta tag targets that exact commit per [PUBLIC-BETA-RUNBOOK.md](PUBLIC-BETA-RUNBOOK.md).

# Public Beta Checklist

A candidate may be technically ready while live release evidence is still outstanding.

## Technical gates

- [x] repository beta-candidate regression passes;
- [x] RC-readiness report passes its internally checkable gates and still reports external gates truthfully;
- [x] stabilization surface remains frozen at the six supported profiles / 14 semantic modules unless a documented corrective migration is required;
- [x] exact candidate commit is recorded by `scripts/release/candidate_evidence.py` from a clean, non-shallow checkout;
- [x] full-history credential/key scan passes on that exact candidate commit;
- [x] `pse doctor --deep` passes in candidate environment;
- [x] Windows CI passes on candidate commit;
- [x] macOS CI passes on candidate commit;
- [x] Linux CI passes on candidate commit;
- [x] installed-wheel registry/discovery passes;
- [x] security regression passes;
- [x] release/tamper regression passes;
- [x] README EN/VI version/status synchronized;
- [x] public API/schema matrix matches runtime;
- [x] repository contains no confidential downstream material.

## Legal/licensing gates

- [x] Legal Architecture v2 captured from maintainer decisions; supersedes the staged three-tier Legal Architecture v1;
- [x] community licence finalized: Apache License 2.0 for every user, no reserved commercial tiers;
- [x] final `LICENSE` committed (canonical Apache-2.0 text);
- [x] content scope finalized: wiki CC BY 4.0, generated project boilerplate MIT-0, user content owned by users;
- [x] citation/attribution reviewed: the banner is an operational courtesy default, not a licence obligation;
- [x] commercial-use boundary resolved: no separate commercial licence exists;
- [x] contributor rights finalized: DCO with inbound = outbound Apache-2.0, no CLA;
- [x] project contact channels published (`SECURITY.md`, `docs/licensing/SUPPORT-AND-SPONSORSHIP.md`);
- [x] warranty/liability/jurisdiction language: Apache-2.0 sections 7–8 apply as written;
- [x] trademark policy published (`TRADEMARKS.md`).
- [ ] Advisory follow-up (non-blocking): short legal consult on trademark registration and the EU Cyber Resilience Act, confirmation filed under `docs/legal/evidence/`.

## Release approval (2026-12-14)

Evidence on candidate commit `bfd383c`: `release-evidence` run #6 (exact-commit Windows/macOS/Linux matrix, built-in Git-history scan, Gitleaks all-refs scan, TruffleHog verified-findings scan), `documentation-pages` run #36 (strict build, generated-site QA, Pages deployment), `beta-candidate` run #5 (full regression; `rc_readiness` verified both live gates against real GitHub Actions runs and reported `eligible_for_maintainer_release_decision`). The maintainer reviewed the green evidence runs and is proceeding to tag `v1.48.0-beta.1` on commit `bfd383c` per [PUBLIC-BETA-RUNBOOK.md](PUBLIC-BETA-RUNBOOK.md). The advisory legal consult remains a tracked, non-blocking follow-up.

## Release gate

Only when all required boxes are complete may the maintainer create and advertise a public licensed beta tag.

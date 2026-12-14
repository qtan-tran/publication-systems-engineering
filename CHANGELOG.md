# Changelog

## 1.48.0-alpha — Lean core and maintained six-profile surface (2026-11-21)

- **Breaking profile change:** retire `basic-book`, `poetry` and `scholarly-edition` presentation profiles; retain six profiles, all 14 semantic modules and the shared LuaLaTeX engine. The `verse-structure` module remains available.
- Default generated project uses `academic-monograph`. Removed profile IDs fail explicitly; no silent visual or semantic aliasing.
- Consolidate ten overlapping GitHub Actions workflows into four. Full release-evidence and beta-candidate checks require explicit maintainer invocation; routine PR CI uses lighter security, registry and TeX gates.
- Bring CLI, runtime registry, profile handbooks, Wiki tables, QA, demo inventory and tests into agreement; preserve historical document URLs with retirement notices.
- Preserve root `LICENSE` absence, release verification, security gates and external release blockers. No live CI or deployment pass is asserted.
- See `docs/architecture/CORE-SIMPLIFICATION-AUDIT-1.48.md` for the architecture decision and scope.
- **Documentation (added after the 1.48.0-alpha cut):** bilingual English/Vietnamese wiki (62 translated pages) via mkdocs-static-i18n, English URLs unchanged and Vietnamese served under `/vi/`; glossary examples generalized for the shared PSE core; architecture overview and presentation-system pages completed from stub to reviewed guides in both languages; mkdocs build errors surfaced as GitHub annotations in CI.
- **Licensing (added after the 1.48.0-alpha cut):** PSE adopts the Apache License 2.0 as the operative root `LICENSE` (Legal Architecture v2, superseding the staged three-tier model); the bilingual wiki moves to CC BY 4.0 and generated project boilerplate to MIT-0. Adds `NOTICE`, `TRADEMARKS.md`, `GOVERNANCE.md`, `REUSE.toml`, third-party notices and a support/sponsorship page replacing the commercial-inquiry workflow; attribution becomes an operational courtesy default rather than a licence condition. External contributions open under inbound = outbound Apache-2.0 with DCO sign-off enforced in CI. `rc_readiness` flips the legal gates (`license_compliance_review`, `operative_license`, `contributor_rights`, `project_contact`) to pass-with-evidence and verifies the live exact-candidate CI and documentation-render gates against real GitHub Actions runs; public beta tagging remains an explicit maintainer decision.
- **Release evidence (added after the 1.48.0-alpha cut):** the dispatched `release-evidence` workflow now also runs independent full-history credential scans (Gitleaks across all refs, TruffleHog verified-findings mode) alongside the built-in Git-history scanner; the maintainer procedure for tagging the public beta is documented in `docs/beta/PUBLIC-BETA-RUNBOOK.md`; the advisory legal-consult dossier (trademarks, EU Cyber Resilience Act) is prepared under `docs/legal/evidence/`. The dispatched `beta-candidate` workflow surfaces the `rc_readiness` decision as a run annotation and only passes when every gate passes, so a green run is itself the eligibility evidence.

## Historical development (unpublished)

PSE 1.48.0-alpha is the first publicly released version. Records of the earlier internal alpha milestones are not part of the published release history; the public history begins with 1.48.

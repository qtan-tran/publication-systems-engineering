# Pre-beta readiness

The current release establishes a **technical beta-candidate staging state** with **operative licensing instruments** (Apache-2.0 per [Legal Architecture v2](../licensing/LEGAL-ARCHITECTURE.md)). It authorizes use under the licence, but tagging a public beta remains a separate maintainer decision.

## External hard gates

1. **Live candidate CI — REMAINING GATE.** The candidate commit must pass the `release-evidence` workflow on Windows, macOS and Linux; `scripts/release/rc_readiness.py` verifies this against real GitHub Actions runs.
2. **Live documentation render — REMAINING GATE.** The candidate commit must pass the `documentation-pages` workflow (strict build, generated-site QA, Pages deployment); verified the same way.
3. **Maintainer tag decision.** When both live gates pass, `rc_readiness` reports `eligible_for_maintainer_release_decision`, and the maintainer records the tag decision against [PUBLIC-BETA-CHECKLIST.md](PUBLIC-BETA-CHECKLIST.md). The step-by-step procedure is [PUBLIC-BETA-RUNBOOK.md](PUBLIC-BETA-RUNBOOK.md).

The legal gates are cleared: the Apache-2.0 licence is operative, contributor rights use DCO (inbound = outbound), and project contact channels are published.

## Technical candidate state

The current public CLI/schema contracts are frozen for beta-candidate staging. Documentation, issue/PR templates, onboarding, support matrix, parser/source diagnostics, security, proofing, release provenance, and regression contracts are staged.

Use `PUBLIC-BETA-CHECKLIST.md` for the final decision.

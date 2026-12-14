# Public beta runbook

Maintainer procedure for tagging the first public licensed beta, per [PRE-BETA-READINESS.md](PRE-BETA-READINESS.md) and [PUBLIC-BETA-CHECKLIST.md](PUBLIC-BETA-CHECKLIST.md). The decision itself is the maintainer's; this runbook only records the steps and evidence.

## Preconditions

1. `main` is green: the latest `qa-regression` and `documentation-pages` push runs on the exact candidate SHA completed successfully.
2. The licensing instruments are operative (Apache-2.0 root `LICENSE`, `NOTICE`, `TRADEMARKS.md`, `GOVERNANCE.md`, `REUSE.toml`), and the legal gates of the checklist are ticked.
3. Repository settings referenced by the published docs are enabled: GitHub Discussions (referenced by [SUPPORT-AND-SPONSORSHIP.md](../licensing/SUPPORT-AND-SPONSORSHIP.md)) and Private Vulnerability Reporting (referenced by `SECURITY.md`).
4. The advisory legal consult (trademarks, EU CRA) may still be pending; it is non-blocking per the maintainer decision. Its confirmation, when available, is filed under [docs/legal/evidence/](../legal/evidence/README.md).

## Steps

1. **Freeze the candidate.** Record the exact `main` SHA (`git rev-parse HEAD`). Do not push new commits between evidence collection and tagging; if anything changes, start again from step 2.
2. **Dispatch `release-evidence`.** In the Actions tab, run the `release-evidence` workflow on `main`. This produces exact-commit cross-platform evidence and runs the full-history credential scan three ways: the built-in Git-history scanner (`scripts/release/full_history_scan.py` via candidate evidence), Gitleaks across all refs, and TruffleHog (verified findings only).
3. **Check `documentation-pages`.** If the push run for the same SHA is already green, skip this step. Otherwise dispatch `documentation-pages` on `main` and wait for a successful build, generated-site QA and Pages deployment.
4. **Dispatch `beta-candidate`.** Run the `beta-candidate` workflow on `main` and wait for completion. This is the full regression suite, including `scripts/release/rc_readiness.py`.
5. **Verify the readiness decision.** The `beta-candidate` run surfaces the `rc_readiness` decision as an annotation on the run summary page, and the run only stays green when the decision is `eligible_for_maintainer_release_decision`; a red run shows the blocked live gates in the annotation. The full log remains in the `linux-release-gates` job, step `python tests/regression/rc_readiness.py`, and the report in the uploaded `pse-beta-candidate-reports` artifact.
6. **Record maintainer approval.** Tick the remaining boxes of [PUBLIC-BETA-CHECKLIST.md](PUBLIC-BETA-CHECKLIST.md) and record the approval in the release discussion or issue referencing the three successful runs.
7. **Tag.** From a clean checkout of the candidate SHA:

   ```sh
   git tag -a v1.48.0-beta.1 <candidate-sha> -m "PSE 1.48.0 public beta (Apache-2.0)"
   git push origin v1.48.0-beta.1
   ```

8. **Post-tag.** Confirm the tag renders on the releases page, verify the live documentation still resolves (English and Vietnamese), add a CHANGELOG entry for the beta cut, and announce.

## Failure handling

- A red run is evidence against the candidate: fix forward on `main`, then restart from step 2 with the new SHA. Never retag a SHA that already has a failed public run.
- If a history scan reports a finding, treat it as a security incident first (revoke, then decide whether history must be rewritten per the maintainer decision on Git history); only afterwards restart from step 2.

# CI and maintainer workflow

PSE uses **four** GitHub Actions workflows. The daily edit loop is not a release ceremony.

| Workflow | Trigger | Purpose |
| --- | --- | --- |
| `qa-regression` | Pull requests and main | Source/security/installed-contract checks; fast PDF smoke on PRs and full profile visual tests on main |
| `documentation-pages` | Documentation changes or manual | Strict MkDocs build, site QA, Pages deployment evidence |
| `beta-candidate` | Manual dispatch | Explicit candidate preflight; does **not** by itself tag a public beta |
| `release-evidence` | Manual dispatch | Exact-commit evidence on Windows, macOS and Linux |

**Editor:** `pse build .` → `pse check .` → visually review. **Maintainer:** run the full release workflows only for an actual candidate commit. This reduces repeated installs and lengthy TeX jobs while preserving release assurance when needed.

PSE is released under the Apache License 2.0. A green workflow is never sufficient to claim accessible-PDF certification or official publication readiness; tagging a public beta remains an explicit maintainer decision.

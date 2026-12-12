# Contributing

Publication Systems Engineering is **maintainer-led and contribution-friendly**. Contributions are accepted under the **Apache-2.0** licence: **inbound = outbound**, so your contributions are licensed to the project under the same licence as the codebase.

## Contribution policy (DCO)

Every commit must carry a Developer Certificate of Origin sign-off:

```text
Signed-off-by: Your Name <your.email@example.com>
```

Add it automatically with `git commit -s`. The sign-off certifies that you have the right to submit the work under Apache-2.0. CI enforces the trailer on pull-request commits via `tests/regression/dco_contract.py`. There is no CLA.

## What you can contribute

- synthetic bug reproductions;
- documentation corrections;
- narrowly scoped architecture proposals;
- code contributions that follow the engineering rules below;
- security reports through the channel described in `SECURITY.md`.

Do not submit confidential manuscripts, recipient proofs, proprietary downstream architecture, credentials, or contract material.

## Engineering rules

1. `main` must remain buildable.
2. Core changes require a dedicated branch and review.
3. One change should have one clear purpose.
4. Generated build/release artifacts must not be committed unless explicitly approved as fixtures/baselines.
5. Public API, schema, directory-contract, or lifecycle changes require documentation and migration notes.
6. Core/profile/module changes require regression coverage appropriate to their layer.
7. Profiles must not duplicate security, QA, runtime, proof, or release logic.
8. Semantic modules must not name arbitrary executable QA hooks.
9. No confidential downstream material may enter the public repository.
10. Do not add publisher-imitation profiles or design references.

See `docs/architecture/COMPATIBILITY-MIGRATION-POLICY.md` and `docs/profiles/PROFILE-AUTHORING-GUIDE.md`.

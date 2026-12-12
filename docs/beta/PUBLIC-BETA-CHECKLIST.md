> Technical note: PSE 1.48 has six supported profiles. The licensing instruments are operative (Apache-2.0); live exact-commit CI remains the open external gate.

# Public Beta Checklist

A candidate may be technically ready while live release evidence is still outstanding.

## Technical gates

- [ ] repository beta-candidate regression passes;
- [ ] RC-readiness report passes its internally checkable gates and still reports external gates truthfully;
- [ ] stabilization surface remains frozen at the six supported profiles / 14 semantic modules unless a documented corrective migration is required;
- [ ] exact candidate commit is recorded by `scripts/release/candidate_evidence.py` from a clean, non-shallow checkout;
- [ ] full-history credential/key scan passes on that exact candidate commit;
- [ ] `pse doctor --deep` passes in candidate environment;
- [ ] Windows CI passes on candidate commit;
- [ ] macOS CI passes on candidate commit;
- [ ] Linux CI passes on candidate commit;
- [ ] installed-wheel registry/discovery passes;
- [ ] security regression passes;
- [ ] release/tamper regression passes;
- [ ] README EN/VI version/status synchronized;
- [ ] public API/schema matrix matches runtime;
- [ ] repository contains no confidential downstream material.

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

## Release gate

Only when all required boxes are complete may the maintainer create and advertise a public licensed beta tag.

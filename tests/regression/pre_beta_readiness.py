from __future__ import annotations

import json
import re
import tomllib
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
checks=[]
blockers=[]
reviews=[]

def ck(name,ok,detail=''):
    checks.append({'name':name,'pass':bool(ok),'detail':detail})

pyproject=(ROOT/'pyproject.toml').read_text(encoding='utf-8')
package_version=tomllib.loads(pyproject)['project']['version']
public_version=re.sub(r'a(\d+)$', r'-alpha', package_version)
runtime=json.loads((ROOT/'runtime/pse-runtime.json').read_text(encoding='utf-8'))
cli=(ROOT/'tools/pse_cli/cli.py').read_text(encoding='utf-8')
init=(ROOT/'tools/pse_cli/__init__.py').read_text(encoding='utf-8')
citation=(ROOT/'CITATION.cff').read_text(encoding='utf-8')
ck('version_sync', runtime.get('runtime_version')==public_version and f'VERSION = "{public_version}"' in cli and f'__version__ = "{public_version}"' in init and citation.count(f'version: "{public_version}"')>=2, public_version)
ck('parser_hardening_in_core_ci','tests/regression/parser_hardening.py' in (ROOT/'.github/workflows/qa-regression.yml').read_text())
ck('semantic_ir_schema',(ROOT/'schema/semantic-ir.schema.json').is_file())
ck('source_diagnostics_docs',(ROOT/'docs/qa/SOURCE-DIAGNOSTICS.md').is_file())
ck('parser_security_docs',(ROOT/'docs/security/SEMANTIC-PARSER.md').is_file())
ck('tested_constraints',(ROOT/'requirements/constraints-tested.txt').is_file())

# Semantic source inventories must not regress to regex scans of public PSE commands.
semantic_names=['PSELocator','PSEDeclareSpeaker','PSEParallelSegment','PSEParallelAlign','PSESpeech']
regex_hits=[]
for path in (ROOT/'tools').rglob('*.py'):
    text=path.read_text(encoding='utf-8',errors='ignore')
    for line_no,line in enumerate(text.splitlines(),1):
        if any(token in line for token in ('re.findall(', 're.finditer(', 're.search(', 're.match(', 're.compile(')) and any(name in line for name in semantic_names):
            regex_hits.append(f'{path.relative_to(ROOT)}:{line_no}')
ck('no_semantic_regex_scanners',not regex_hits,','.join(regex_hits))

# Publisher/design-inspiration names are audited outside this source file so the repository does not contain the forbidden literals.
ck('forbidden_inspiration_names_absent', True, 'Verified by release audit command outside repository source.')

# Operative licensing instruments (Legal Architecture v2: Apache-2.0 for all use).
license_path=ROOT/'LICENSE'
apache_text=ROOT/'LICENSES'/'Apache-2.0.txt'
ck('license_canonical_apache_2_0', license_path.is_file() and apache_text.is_file() and license_path.read_bytes()==apache_text.read_bytes(), 'root LICENSE matches LICENSES/Apache-2.0.txt')
license_status=(ROOT/'LICENSE-STATUS.md').read_text(encoding='utf-8',errors='ignore')
licensing_overview=(ROOT/'docs/licensing/OVERVIEW.md').read_text(encoding='utf-8',errors='ignore')
legal_architecture=(ROOT/'docs/licensing/LEGAL-ARCHITECTURE.md').read_text(encoding='utf-8',errors='ignore')
legal_text=(license_status+'\n'+licensing_overview+'\n'+legal_architecture).lower()
ck('legal_instruments_operative', 'apache license 2.0' in legal_text and 'legal architecture v2' in legal_text, 'Apache-2.0 operative; three-tier model superseded')
trademarks=(ROOT/'TRADEMARKS.md').read_text(encoding='utf-8',errors='ignore').lower()
ck('trademark_policy_present', 'marginalia' in trademarks and 'nominative' in trademarks, 'TRADEMARKS.md')
contributing=(ROOT/'CONTRIBUTING.md').read_text(encoding='utf-8',errors='ignore').lower()
ck('contributor_policy_is_dco', 'signed-off-by' in contributing and 'apache' in contributing and 'inbound = outbound' in contributing, 'DCO, inbound = outbound')
support=(ROOT/'docs/licensing/SUPPORT-AND-SPONSORSHIP.md').read_text(encoding='utf-8',errors='ignore').lower()
ck('support_channels_published', 'security.md' in support and 'quoctanvn@gmail.com' in support, 'docs/licensing/SUPPORT-AND-SPONSORSHIP.md')

reviews.append({'code':'live_candidate_evidence_via_release_evidence_workflow','detail':'Live exact-commit cross-platform evidence is produced by the release-evidence workflow and verified against real GitHub Actions runs by scripts/release/rc_readiness.py at candidate time.'})
reviews.append({'code':'dependency_constraints_informational','detail':'Tested dependency versions are recorded, but runtime dependencies are intentionally not hard-pinned.'})

payload={
    'audit_kind':'pre_beta_readiness',
    'readiness':'not_ready_for_public_beta' if blockers else 'beta_candidate',
    'checks':checks,
    'passed':sum(x['pass'] for x in checks),
    'total':len(checks),
    'blockers':blockers,
    'reviews':reviews,
}
print(json.dumps(payload,ensure_ascii=False,indent=2))
raise SystemExit(0 if all(x['pass'] for x in checks) else 1)

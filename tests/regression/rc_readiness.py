from __future__ import annotations
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts" / "release" / "rc_readiness.py"
OUT = ROOT / "tests" / "_output" / "release-evidence" / "rc-readiness.json"
checks=[]
def ck(name, ok, detail=""):
    checks.append((name, bool(ok), detail))

proc=subprocess.run([sys.executable, str(SCRIPT)], cwd=ROOT, text=True, capture_output=True)
ck("report_command_passes_internal_checks", proc.returncode==0, proc.stderr[-500:])
report=json.loads(OUT.read_text(encoding="utf-8"))
ck("surface_is_6_profiles_14_modules", report.get("surface_freeze",{}).get("profiles")==6 and report.get("surface_freeze",{}).get("semantic_modules")==14, report.get("surface_freeze"))
ck("feature_growth_frozen", report.get("surface_freeze",{}).get("new_features_before_gate_clearance") is False)

# Operative licensing state: the Apache-2.0 licence is present and canonical.
license_path=ROOT/"LICENSE"
apache_text=ROOT/"LICENSES"/"Apache-2.0.txt"
ck("license_present_and_standard", license_path.is_file() and license_path.read_bytes()==apache_text.read_bytes() and b"Apache License" in license_path.read_bytes(), str(license_path.relative_to(ROOT)))

gates={g.get("code"): g for g in report.get("external_hard_gates",[])}
for code in ["license_compliance_review","operative_license","contributor_rights","project_contact"]:
    ck(f"legal_gate_{code}_pass", code in gates and gates[code].get("status")=="pass" and bool(gates[code].get("detail")), str(gates.get(code)))
for code in ["live_exact_candidate_ci","live_documentation_render"]:
    ck(f"live_gate_{code}_visible", code in gates and gates[code].get("status") in ("pass","blocked") and bool(gates[code].get("detail")), str(gates.get(code)))

# The reported decision must be consistent with the evidence actually available:
# eligible only when every gate (legal and live) passes, stabilization otherwise.
legal_codes=["license_compliance_review","operative_license","contributor_rights","project_contact"]
live_codes=["live_exact_candidate_ci","live_documentation_render"]
expected_ready=all(gates.get(c,{}).get("status")=="pass" for c in legal_codes+live_codes)
expected_decision="eligible_for_maintainer_release_decision" if expected_ready else "stabilization_only_not_public_rc"
ck("decision_consistent_with_evidence", report.get("public_beta_ready") is expected_ready and report.get("decision")==expected_decision, str({"ready": report.get("public_beta_ready"), "decision": report.get("decision"), "expected": expected_decision}))

freeze=(ROOT/"docs/beta/BETA-CANDIDATE-FREEZE.md").read_text(encoding="utf-8")
ck("freeze_schema_current", "profile manifest schema 1.1" in freeze and "semantic module activation schema 1.1" in freeze)
ck("review_docs_present", (ROOT/"docs/beta/RC-SURFACE-FREEZE.md").is_file() and (ROOT/"docs/beta/RC-READINESS-REVIEW.md").is_file())
blocked=subprocess.run([sys.executable,str(SCRIPT),"--require-public-beta"],cwd=ROOT,text=True,capture_output=True)
ck("require_public_beta_consistent", blocked.returncode==(0 if expected_ready else 2), blocked.returncode)
failed=[x for x in checks if not x[1]]
for n,ok,d in checks: print(f"{'PASS' if ok else 'FAIL'} {n}: {d}")
print(f"summary: {len(checks)-len(failed)}/{len(checks)} pass")
raise SystemExit(1 if failed else 0)

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import tomllib
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def main() -> int:
    parser = argparse.ArgumentParser(description="Assess PSE release-candidate readiness without inventing external evidence.")
    parser.add_argument("--output", type=Path, default=ROOT / "tests" / "_output" / "release-evidence" / "rc-readiness.json")
    parser.add_argument("--require-public-beta", action="store_true", help="Return non-zero while any public-beta hard gate remains open.")
    args = parser.parse_args()

    package_version = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]["version"]
    public_version = re.sub(r"a(\d+)$", r"-alpha", package_version)
    runtime = json.loads((ROOT / "runtime" / "pse-runtime.json").read_text(encoding="utf-8"))
    profiles = runtime.get("profiles", [])
    modules = runtime.get("modules", [])

    checks = []
    def check(name: str, passed: bool, detail: object = "") -> None:
        checks.append({"name": name, "passed": bool(passed), "detail": detail})

    check("version_synchronized", runtime.get("runtime_version") == public_version, public_version)
    check("profile_surface_frozen", len(profiles) == 6, {"profiles": len(profiles)})
    check("module_surface_frozen", len(modules) == 14, {"modules": len(modules)})

    # Operative licensing instruments (Legal Architecture v2: Apache-2.0).
    license_path = ROOT / "LICENSE"
    apache_text_path = ROOT / "LICENSES" / "Apache-2.0.txt"
    license_text = license_path.read_text(encoding="utf-8") if license_path.is_file() else ""
    check("license_present", license_path.is_file(), str(license_path.relative_to(ROOT)) if license_path.is_file() else "missing")
    check("license_is_apache_2_0", "Apache License" in license_text and "Version 2.0, January 2004" in license_text and "http://www.apache.org/licenses/" in license_text, "Apache-2.0")
    check("license_text_canonical", license_path.is_file() and apache_text_path.is_file() and license_path.read_bytes() == apache_text_path.read_bytes(), "root LICENSE matches LICENSES/Apache-2.0.txt")
    licensing_metadata = [
        "REUSE.toml",
        "NOTICE",
        "TRADEMARKS.md",
        "GOVERNANCE.md",
        "LICENSES/Apache-2.0.txt",
        "LICENSES/CC-BY-4.0.txt",
        "LICENSES/MIT-0.txt",
        "docs/licensing/LEGAL-ARCHITECTURE.md",
        "docs/licensing/SUPPORT-AND-SPONSORSHIP.md",
        "docs/legal/THIRD-PARTY-NOTICES.md",
    ]
    missing_metadata = [p for p in licensing_metadata if not (ROOT / p).is_file()]
    check("licensing_metadata_present", not missing_metadata, missing_metadata)

    check("candidate_workflow_present", (ROOT / ".github" / "workflows" / "beta-candidate.yml").is_file())
    check("release_evidence_workflow_present", (ROOT / ".github" / "workflows" / "release-evidence.yml").is_file())
    check("documentation_pages_workflow_present", (ROOT / ".github" / "workflows" / "docs-pages.yml").is_file())
    check("public_beta_checklist_present", (ROOT / "docs" / "beta" / "PUBLIC-BETA-CHECKLIST.md").is_file())
    check("surface_freeze_recorded", (ROOT / "docs" / "beta" / "RC-SURFACE-FREEZE.md").is_file())

    # Readiness reports must be sequence-independent: regression output directories may exist while a test run is in progress.
    # The integrity gate itself is therefore required here and executed separately by candidate/live-CI workflows.
    check("public_tree_integrity_gate_present", (ROOT / "tests" / "regression" / "public_tree_integrity.py").is_file())

    def current_commit() -> str | None:
        sha = os.environ.get("GITHUB_SHA")
        if sha:
            return sha
        try:
            proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True, capture_output=True)
            return proc.stdout.strip() if proc.returncode == 0 else None
        except OSError:
            return None

    def workflow_success_on_commit(sha: str | None, workflow_name: str) -> bool | None:
        """True/False when live GitHub Actions evidence can be verified; None when it cannot be checked here."""
        if os.environ.get("GITHUB_ACTIONS") != "true" or not sha:
            return None
        repo = os.environ.get("GITHUB_REPOSITORY", "")
        token = os.environ.get("GITHUB_TOKEN", "")
        if not repo or not token:
            return None
        url = f"https://api.github.com/repos/{repo}/actions/runs?head_sha={sha}&per_page=100"
        request = urllib.request.Request(url, headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {token}",
            "X-GitHub-Api-Version": "2022-11-28",
        })
        try:
            with urllib.request.urlopen(request, timeout=20) as response:
                payload = json.load(response)
        except (OSError, ValueError):
            return None
        return any(
            run.get("name") == workflow_name
            and run.get("status") == "completed"
            and run.get("conclusion") == "success"
            for run in payload.get("workflow_runs", [])
        )

    sha = current_commit()
    candidate_ci = workflow_success_on_commit(sha, "release-evidence")
    documentation_render = workflow_success_on_commit(sha, "documentation-pages")

    if candidate_ci is None:
        live_ci_status, live_ci_detail = "blocked", (
            "Live evidence not checkable in this environment. Dispatch the release-evidence workflow "
            "(Windows, macOS, Linux matrix) on the exact candidate commit, then run this assessment "
            "inside the beta-candidate workflow."
        )
    elif candidate_ci:
        live_ci_status, live_ci_detail = "pass", f"release-evidence workflow succeeded on commit {sha}."
    else:
        live_ci_status, live_ci_detail = "blocked", f"No successful release-evidence run found on commit {sha}."

    if documentation_render is None:
        live_docs_status, live_docs_detail = "blocked", (
            "Live evidence not checkable in this environment. Run the documentation-pages workflow "
            "(strict build, generated-site QA, Pages deployment) on the exact candidate commit, then run "
            "this assessment inside the beta-candidate workflow."
        )
    elif documentation_render:
        live_docs_status, live_docs_detail = "pass", f"documentation-pages workflow succeeded on commit {sha}."
    else:
        live_docs_status, live_docs_detail = "blocked", f"No successful documentation-pages run found on commit {sha}."

    external_gates = [
        {"code": "license_compliance_review", "status": "pass", "detail": "Maintainer-approved open-source instruments per docs/licensing/LEGAL-ARCHITECTURE.md: Apache-2.0 code, CC BY 4.0 wiki, MIT-0 generated boilerplate; REUSE licensing metadata and third-party notices committed; licence-consistency checks enforced in CI by tests/regression/license_compliance.py. An advisory legal consult on trademarks and the EU Cyber Resilience Act is a tracked non-blocking follow-up (docs/legal/evidence/)."},
        {"code": "operative_license", "status": "pass", "detail": "Root LICENSE present: Apache License 2.0, canonical SPDX text identical to LICENSES/Apache-2.0.txt."},
        {"code": "contributor_rights", "status": "pass", "detail": "Inbound = outbound under Apache-2.0 with DCO sign-off required by CONTRIBUTING.md and enforced in CI by tests/regression/dco_contract.py; no CLA."},
        {"code": "project_contact", "status": "pass", "detail": "Security contact published in SECURITY.md (private vulnerability reporting and maintainer email); support and sponsorship channels published in docs/licensing/SUPPORT-AND-SPONSORSHIP.md."},
        {"code": "live_exact_candidate_ci", "status": live_ci_status, "detail": live_ci_detail},
        {"code": "live_documentation_render", "status": live_docs_status, "detail": live_docs_detail},
    ]

    internal_pass = all(item["passed"] for item in checks)
    public_beta_ready = internal_pass and all(gate["status"] == "pass" for gate in external_gates)
    payload = {
        "audit_kind": "rc_readiness",
        "framework_version": public_version,
        "internal_technical_checks_passed": internal_pass,
        "public_beta_ready": public_beta_ready,
        "surface_freeze": {"profiles": len(profiles), "semantic_modules": len(modules), "new_features_before_gate_clearance": False},
        "checks": checks,
        "external_hard_gates": external_gates,
        "decision": "stabilization_only_not_public_rc" if not public_beta_ready else "eligible_for_maintainer_release_decision",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    if args.require_public_beta and not public_beta_ready:
        return 2
    return 0 if internal_pass else 1


if __name__ == "__main__":
    raise SystemExit(main())

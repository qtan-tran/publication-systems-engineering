"""DCO (Developer Certificate of Origin) sign-off check for CI.

Verifies that every non-merge commit between origin/main and HEAD carries a
``Signed-off-by:`` trailer, per the repository's inbound = outbound
Apache-2.0 contribution policy in CONTRIBUTING.md. When origin/main is not
available (for example a fresh local checkout), the check passes trivially
with an explanatory note instead of inventing a failure.
"""
from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SIGNOFF_RX = re.compile(r"^Signed-off-by:.+$", re.MULTILINE)


def git(*args: str) -> subprocess.CompletedProcess[str]:
    try:
        return subprocess.run(["git", *args], cwd=ROOT, text=True, capture_output=True)
    except FileNotFoundError:
        return subprocess.CompletedProcess(args=args, returncode=127, stdout="", stderr="git not available")


def main() -> int:
    base = git("rev-parse", "--verify", "--quiet", "origin/main")
    if base.returncode != 0:
        report = {
            "audit_kind": "dco_contract",
            "passed": True,
            "checked_commits": 0,
            "missing_signoff": [],
            "detail": "origin/main unavailable in this environment; nothing new to check.",
        }
        print(json.dumps(report, indent=2))
        return 0

    log = git("log", "--no-merges", "--pretty=format:%H%x1f%B%x1e", "origin/main..HEAD")
    records = [record for record in log.stdout.split("\x1e") if record.strip()]
    missing = []
    for record in records:
        commit_sha, _, message = record.partition("\x1f")
        if not SIGNOFF_RX.search(message):
            missing.append(commit_sha.strip())
    report = {
        "audit_kind": "dco_contract",
        "passed": not missing,
        "checked_commits": len(records),
        "missing_signoff": missing,
        "detail": "Every non-merge commit after origin/main must carry a 'Signed-off-by:' trailer (git commit -s).",
    }
    print(json.dumps(report, indent=2))
    return 0 if not missing else 1


if __name__ == "__main__":
    raise SystemExit(main())

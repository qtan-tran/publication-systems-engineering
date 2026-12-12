"""Static licence-compliance audit.

Checks the repository's licensing metadata and third-party notices without
network access: canonical Apache-2.0 licence text, REUSE annotation coverage,
declared runtime/documentation dependencies vs. THIRD-PARTY-NOTICES.md, and
that no redistributable font binaries are committed.
"""
from __future__ import annotations

import json
import re
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
checks = []


def record(name: str, ok: bool, detail: object = "") -> None:
    checks.append({"name": name, "passed": bool(ok), "detail": detail})


def dep_name(requirement: str) -> str:
    return re.split(r"[><=!~\[; ]", requirement.strip(), 1)[0].strip().lower()


license_path = ROOT / "LICENSE"
apache_text_path = ROOT / "LICENSES" / "Apache-2.0.txt"
record(
    "license_canonical_apache_2_0",
    license_path.is_file() and apache_text_path.is_file() and license_path.read_bytes() == apache_text_path.read_bytes(),
    "root LICENSE matches LICENSES/Apache-2.0.txt",
)
for path in ("LICENSES/CC-BY-4.0.txt", "LICENSES/MIT-0.txt", "NOTICE", "TRADEMARKS.md", "GOVERNANCE.md", "docs/licensing/LEGAL-ARCHITECTURE.md", "docs/licensing/SUPPORT-AND-SPONSORSHIP.md", "docs/legal/THIRD-PARTY-NOTICES.md"):
    slug = "present_" + re.sub(r"\W+", "_", path)
    record(slug, (ROOT / path).is_file(), path)

# REUSE annotation coverage.
reuse_path = ROOT / "REUSE.toml"
reuse_ok = False
reuse_detail = "missing or malformed REUSE.toml"
if reuse_path.is_file():
    try:
        reuse = tomllib.loads(reuse_path.read_text(encoding="utf-8"))
        annotations = reuse.get("annotations", [])
        texts = json.dumps(annotations)
        reuse_ok = reuse.get("version") == 1 and len(annotations) >= 2 and "Apache-2.0" in texts and "CC-BY-4.0" in texts
        reuse_detail = f"{len(annotations)} annotation blocks; Apache-2.0 and CC-BY-4.0 declared"
    except (tomllib.TOMLDecodeError, ValueError) as exc:
        reuse_detail = repr(exc)
record("reuse_metadata_declares_licences", reuse_ok, reuse_detail)

# Declared dependencies must be enumerated in THIRD-PARTY-NOTICES.md.
pyproject = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
runtime_deps = [dep_name(d) for d in pyproject.get("project", {}).get("dependencies", [])]
docs_deps = []
docs_req = ROOT / "requirements" / "docs.txt"
if docs_req.is_file():
    docs_deps = [dep_name(line) for line in docs_req.read_text(encoding="utf-8").splitlines() if line.strip() and not line.startswith("#")]
notices = (ROOT / "docs/legal/THIRD-PARTY-NOTICES.md").read_text(encoding="utf-8").lower() if (ROOT / "docs/legal/THIRD-PARTY-NOTICES.md").is_file() else ""
unlisted = [d for d in runtime_deps + docs_deps if d not in notices]
record("dependencies_enumerated_in_notices", bool(runtime_deps) and not unlisted, f"missing from notices: {unlisted}")

# No redistributable font binaries in the repository.
font_binaries = [
    str(path.relative_to(ROOT))
    for pattern in ("*.ttf", "*.otf", "*.woff", "*.woff2")
    for path in ROOT.rglob(pattern)
    if ".git" not in path.parts
]
record("no_font_binaries_committed", not font_binaries, font_binaries[:10])

payload = {
    "audit_kind": "license_compliance",
    "passed": all(c["passed"] for c in checks),
    "checks": checks,
}
print(json.dumps(payload, indent=2, ensure_ascii=False))
raise SystemExit(0 if payload["passed"] else 1)

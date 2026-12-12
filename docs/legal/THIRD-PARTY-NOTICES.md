# Third-party notices

PSE is distributed under Apache-2.0 (see [`LICENSE`](../../LICENSE)). Third-party components remain governed by their own licences; PSE does not relicense them or reduce any rights granted upstream.

## Runtime dependencies (installed by `pyproject.toml`)

| Component | License (SPDX) | Notice |
| --- | --- | --- |
| PyYAML | MIT | Copyright (c) Kirill Simonov / PyYAML contributors. The YAML parser and emitter used for configuration and metadata. |
| pypdf | BSD-3-Clause | Copyright (c) Mathieu Fenniak and pypdf contributors. Used for the limited PDF inspection baseline. |
| Pillow | HPND (CMU portions) | Copyright (c) Secret Labs AB, Fredrik Lundh and Pillow contributors. Used for image handling. |

Tested versions are recorded in `requirements/constraints-tested.txt`.

## Documentation tooling (used to build the public wiki, not distributed with PSE)

| Component | License (SPDX) |
| --- | --- |
| mkdocs | BSD-2-Clause |
| mkdocs-material | MIT |
| mkdocs-static-i18n | MIT |

## Fonts

PSE commits no font files. Fonts used for builds (for example SIL Gentium Plus, licensed under the SIL Open Font License 1.1) are provided by the TeX distribution or the operating system and remain governed by their own licences.

## Verification

`tests/regression/license_compliance.py` checks that every declared runtime and documentation dependency above is enumerated here and that no redistributable font binaries are committed to the repository.

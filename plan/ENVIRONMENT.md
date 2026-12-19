# Environment (pinned; setup verified in the planning sandbox on 2026-09-21)

## Platform
- Linux x86_64 (planning sandbox: kernel 6.18, 2 vCPU Intel Xeon @ 2.80 GHz). Any Linux x86_64 with ≥ 2 cores and ≥ 8 GB RAM is acceptable.
- Python **3.11** (verified 3.11.15) is the reproduction environment (exact pins in requirements.lock). The package's runtime dependencies are ranged (pyproject.toml, R-006) and may be tried on 3.12+ (S-016 step 1c, informational); results for publication are produced on 3.11 only.
- BLAS/LAPACK: **scipy-openblas 0.3.31** as bundled in the numpy/scipy wheels below (verified via `numpy.show_config()`).
- Threads: every run sets `OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS`, `MKL_NUM_THREADS` explicitly (default `1`; reproducibility test T-051 also uses `2`).

## Python packages
Direct pins: `requirements.lock` (sha256 `e62da500a7c5b8601585b4d6462693a207ef6c25ba4ff1b289eec895ddbf33b9`):
numpy 2.4.4, scipy 1.17.1, mpmath 1.3.0, sympy 1.14.0, matplotlib 3.10.9, pandas 3.0.2, pytest 9.0.3, pip-audit 2.10.1, python-flint 0.9.0.
(pytest was moved from 8.3.3 to 9.0.3 during planning because `pip-audit` reported PYSEC-2026-1845; D-011.)
Full transitive freeze: `requirements.full.lock` (45 lines, sha256 `a3a7311c21ed81a50fdca5d8a77120eb9282eec85534cd26bf074f004e7f30a4`). The provenance "environment lockfile hash" (D-008) is the SHA-256 of `requirements.full.lock`.
(2026-12-19: python-flint 0.9.0 added to both lock files for the exact-arithmetic certificates of issues #16, #19, #20; previous hashes were `1c3345d4…175f` and `c80431ba…bfdc28f6ba410adf8488bcb16e0dfbb` (44 lines). Results generated before this date record the previous full-lock hash, which is correct provenance for them. See DEVIATIONS.md PIN-FLINT-D1.)

## TeX
- TeX Live 2023 (Debian): `pdflatex`, `latexmk`, `bibtex`, `pdffonts` (poppler-utils) present.
- `chktex`: install with `sudo apt-get install -y chktex` (verified).
- `biber` and `revtex` are **absent** → bibtex + `article` class (A-014, A-015).

## Setup commands (literal; verified)
```bash
export GIT_AUTH_HEADER="Authorization: Basic $(printf 'x-access-token:%s' "$GITHUB_TOKEN_QG" | base64 -w0)"
git --config-env=http.https://github.com/.extraheader=GIT_AUTH_HEADER -c credential.helper= clone https://github.com/qualitycoding/qg.git qg
cd qg   # works whether the repo is public or private; token never in a process argv (D-024)
git checkout gen-20260921T161309Z-tv-spectral-gap-remediation
git checkout -b impl-tv-remediation
python3.11 -m venv .venv && source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.lock
python -m pip install -e .            # installs src/tvtorus (pyproject.toml on this branch)
sudo apt-get install -y chktex        # if not present
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
sha256sum -c tests/FROZEN_MANIFEST.sha256
python -m pytest -q -m "not slow and not network"   # red phase: 129 failed, 1 passed (T-061) — tests/red_phase_report.txt
```
Verification record (planning sandbox, 2026-09-21): fresh venv from `requirements.lock` installed and imported all packages; `pip-audit -r requirements.lock` → "No known vulnerabilities found"; `pip install -e .` succeeded; red-phase run recorded in tests/red_phase_report.txt; `apt-get install -y chktex` succeeded.

## Legacy inputs
```bash
git clone https://codeberg.org/ghsc-research/hamil-3-qg-pos-cosmo.git legacy
git -C legacy checkout 3d5890d0be619a4ccccbb0b7a00733a7fdd3cf28
```
`legacy/` is git-ignored in this repo and never modified. Offline alternative (unpacked archive, after S-015): `git clone legacy.bundle legacy && git -C legacy checkout 3d5890d0be619a4ccccbb0b7a00733a7fdd3cf28`.

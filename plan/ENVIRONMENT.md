# Environment (pinned; setup verified in the planning sandbox on 2026-09-21)

## Platform
- Linux x86_64 (planning sandbox: kernel 6.18, 2 vCPU Intel Xeon @ 2.80 GHz). Any Linux x86_64 with ≥ 2 cores and ≥ 8 GB RAM is acceptable.
- Python **3.11** (verified 3.11.15). Do not use 3.12+ without logging a deviation.
- BLAS/LAPACK: **scipy-openblas 0.3.31** as bundled in the numpy/scipy wheels below (verified via `numpy.show_config()`).
- Threads: every run sets `OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS`, `MKL_NUM_THREADS` explicitly (default `1`; reproducibility test T-051 also uses `2`).

## Python packages
Direct pins: `requirements.lock` (sha256 `5e3164f21d4d4aaaec9fddff4639267f5275347d2a18ce586e0dc683f3415d19`):
numpy 2.4.4, scipy 1.17.1, mpmath 1.3.0, sympy 1.14.0, matplotlib 3.10.9, pandas 3.0.2, pytest 8.3.3, pip-audit 2.10.1.
Full transitive freeze: `requirements.full.lock` (44 lines). The provenance "environment lockfile hash" (D-008) is the SHA-256 of `requirements.full.lock`.

## TeX
- TeX Live 2023 (Debian): `pdflatex`, `latexmk`, `bibtex`, `pdffonts` (poppler-utils) present.
- `chktex`: install with `sudo apt-get install -y chktex` (verified).
- `biber` and `revtex` are **absent** → bibtex + `article` class (A-014, A-015).

## Setup commands (literal; verified)
```bash
git clone https://github.com/qualitycoding/qg.git && cd qg
git checkout gen-20260921T161309Z-tv-spectral-gap-remediation
git checkout -b impl-tv-remediation
python3.11 -m venv .venv && source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.lock
python -m pip install -e .            # installs src/tvtorus (pyproject.toml on this branch)
sudo apt-get install -y chktex        # if not present
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
sha256sum -c tests/FROZEN_MANIFEST.sha256
python -m pytest -q -m "not slow"     # red phase: every test fails with NotImplementedError / AssertionError
```
Verification record (planning sandbox): fresh venv from `requirements.lock` installed and imported all packages; `pip-audit --version` = 2.10.1; `pip install -e .` and the red-phase run are recorded in `.checkpoints/state.json` (phase 2B.5).

## Legacy inputs
```bash
git clone https://codeberg.org/ghsc-research/hamil-3-qg-pos-cosmo.git legacy
git -C legacy checkout 3d5890d0be619a4ccccbb0b7a00733a7fdd3cf28
```
`legacy/` is git-ignored in this repo and never modified.

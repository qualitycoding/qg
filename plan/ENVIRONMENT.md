# Environment (1.4) and command/pin verification (1.3.6)

Every pin below was checked to exist on 2026-11-08 (column "Existence check"); every literal command was run
in the planning sandbox (Ubuntu 24.04.5 LTS, x86-64, 4 cores, 15 GB) unless marked "doc-verified".

## Pins

| Item | Pin | Existence check | Verified by |
|---|---|---|---|
| Python (production) | CPython 3.11.18 (`/usr/bin/python3.11` locally; CI: setup-python `3.11.18`) | `/usr/bin/python3.11 --version` → 3.11.18; actions/python-versions manifest lists 3.11.18 for linux x64 24.04 | `research/spikes/sp06_locked_env/env_check.out` |
| Python packages | `requirements.full.lock` after S-000 action 1b: sha256 `5f03d3e1b3f80a8394cf978b74239eca03c1d9adcc2ff105b687b08845a7177c` (numpy 2.4.4, scipy 1.17.1 with scipy-openblas, mpmath 1.3.0, matplotlib 3.10.9, pytest 9.0.3, pillow 13.0.0, certifi 2026.10.18, filelock 4.2.1, msgpack 1.2.3, pip-audit as locked; the pre-upgrade lock was `c80431ba…dfbb`; verified by spike SP-08) | installed from PyPI by `make venv` | `sp06_locked_env/make_venv.log` (exit 0, 27 s) |
| Lock fingerprint | `env_lock_sha256` = sha256 of `requirements.full.lock` (`5f03d3e1…` after S-000 a1b); `env_matches_lock` = True in `.venv` | `tvtorus.provenance._env_lock_info()` | `sp06_locked_env/env_check.out` |
| Threads | `OMP_NUM_THREADS=1`, `OPENBLAS_NUM_THREADS=1` for every production run | recorded in provenance `hardware` | T-132 |
| TeX | TeX Live 2023 (Debian `texlive-base 2023.20240207-1`), pdfTeX 1.40.25, latexmk 4.83, ChkTeX 1.7.8, pdffonts (poppler) 24.02.0 | `apt-get install` succeeded; versions printed | round-1 log |
| Legacy code | `legacy.bundle` → `3d5890d0be619a4ccccbb0b7a00733a7fdd3cf28` | `git bundle list-heads legacy.bundle` | T-115, T-221 |
| CI runner | `ubuntu-24.04` | protocol 3.9.2 list (verified 2026-11 by the protocol owner); re-check at S-113 with the first run's "Set up job" image line | doc-verified |
| actions/checkout | `3d3c42e5aac5ba805825da76410c181273ba90b1` (tag v7.0.1) | `git ls-remote --tags https://github.com/actions/checkout` | round-4 shell log (this file) |
| actions/setup-python | `6d4fd22b20465ccc0f7354476588e8df7c9ca0e0` (tag v7.1.0) | `git ls-remote --tags https://github.com/actions/setup-python` | as above |
| actions/upload-artifact | `cf430e030ddbb5b0abf93d22962f4752f3646cd9` (tag v7.0.2) | `git ls-remote --tags https://github.com/actions/upload-artifact` | as above |

## Setup commands (implementer, S-000)

```bash
# (S-000 action 1 has already created and checked out impl-v1tn-20261108T210247Z)
make venv                                   # CPython 3.11 venv + requirements.full.lock + editable tvtorus
.venv/bin/python -c "from tvtorus.provenance import _env_lock_info as f; print(f())"   # must print (..., True)
git clone -q legacy.bundle legacy && git -C legacy checkout -q 3d5890d   # 'make legacy' after S-101
sudo apt-get install -y latexmk texlive-latex-recommended texlive-latex-extra texlive-fonts-recommended texlive-science chktex poppler-utils   # if absent
sha256sum -c tests/FROZEN_MANIFEST.sha256   # every line OK
```
Thread settings: after S-101 the Makefile exports `OMP_NUM_THREADS=1` and `OPENBLAS_NUM_THREADS=1` for every
target; any command run outside `make` is prefixed with `env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1`
(an `export` in one shell call does not persist to the next).
Verified in planning: `make venv` (exit 0), the `_env_lock_info` line (True), the clone and checkout, the
apt line (run as root in the planning sandbox; if the implementer is not root and `sudo` is unavailable, the
TeX steps run in CI only and this is logged in `DEVIATIONS.md`), `sha256sum -c` (after the freeze commit).

## Credentials and permissions
- Git pushes and GitHub reads use the session's attached GitHub access for `qualitycoding/qg` (attached with
  the session's repository tool, access `push`); no personal token is used and `tools/git_askpass.sh`
  (earlier run) is not used. The same applies to `qualitycoding/Lessons` and `qualitycoding/knowledge` at
  S-KNOW (attach with push access first; if attaching fails, use the bundle fallback).
- GitHub tool names used by steps: `mcp__github__actions_list` (workflow runs for a branch),
  `mcp__github__actions_get` (run details), `mcp__github__get_job_logs` (job logs, for the image version line),
  `mcp__github__get_file_contents`; owner `qualitycoding`, repo `qg`.
- Zenodo token: never used by the implementer (D-115: the human deposits).
- Default branch of `qualitycoding/qg`: `gen-20260921T161309Z-tv-spectral-gap-remediation` (repository HEAD on
  2026-11-08).

## Commands used by plan steps

| Command | Verified |
|---|---|
| `.venv/bin/python -m pytest -q -m "not network and not release"` | spike (planning ran the same selection without `release`; marker added D-122) |
| `.venv/bin/python -m pytest -q <file>::<test>` | spike (red phase) |
| `.venv/bin/python -m tvtorus run --config configs/<name>.json --out results/<name>.json` | spike for existing tasks (earlier run); new tasks implemented at S-105/S-106 (first action: run with the committed config) |
| `.venv/bin/python scripts/make_figures.py`, `scripts/make_values.py`, `scripts/make_values.py --stdout` | spike (T-160 ran make_figures; T-088 runs `--stdout`) |
| `cd manuscript && latexmk -pdf -halt-on-error -interaction=nonstopmode -outdir=build main.tex` | spike (baseline suite T-080) |
| `python tools/compare_results.py <committed_dir> <recomputed_dir> [--ignore-key K]` | existing tool (directories; floats within 1e-9); `--ignore-key` added in S-107 with test T-138; S-107's done-when runs it on two copies of `results/` (no difference) |
| `python tools/gap_counts.py --json`, `python tools/check_statements_dag.py`, `python tools/check_source_register.py` | spike (planning) |
| `python tools/checkpoint.py <phase> <subphase> '<json>'` | spike (planning) |

## Not used

`scripts/zenodo_publish.py` (D-115) unless the human asks at G-002; `tools/freeze.sh` (planner only;
Immutability Rule).

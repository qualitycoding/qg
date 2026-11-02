# qg: corrected Turaev-Viro spectral-gap computation (`tvtorus`)

This repository corrects the Zenodo record
[10.5281/zenodo.20395773](https://doi.org/10.5281/zenodo.20395773), "Spectral gap of the Hamiltonian constraint
in 2+1D quantum gravity with positive cosmological constant". The original code was at
`codeberg.org/ghsc-research/hamil-3-qg-pos-cosmo`, commit `3d5890d`.

**The original headline, a gap growing as the cosmological constant to the power 0.895, is withdrawn.** The
original code does not build a projector: its operator has no zero modes and has a negative eigenvalue at
every computed `k = 3,...,12`. The corrected work builds the Turaev-Viro projector Hamiltonian on triangulated
tori and finds, numerically, that its spectrum is exactly `{0, 1}` at every computed `k` (gap exactly 1), with
ground-space dimension `(k+1)^2`.

## Where the work is

This default branch (`gen-20260921T161309Z-tv-spectral-gap-remediation`) holds the **plan** and only
stubs of the code: every function in `src/tvtorus/` raises `NotImplemented`. It is the starting point that the
implementing agent worked from.

| Branch | Contents |
|---|---|
| `impl-tv-remediation` | The implementation: the working `tvtorus` package, committed results for seven configurations, figures, the manuscript sources and built PDF, the legacy-reproduction bundle, and a full README with reproduction steps |
| `prl-review` | `impl-tv-remediation` plus `review/`: a referee-style report and the check scripts behind it. It is an AI-generated review, not peer review. Its conclusion is that the physics of the correction is right but that it is not suitable as a Letter |

Start with the README on `impl-tv-remediation`.

## Status

- The plan has 19 steps, 58 frozen tests and 3 human gates. Work reached step S-017 and the
  headline-results gate (G-001). One frozen test (T-036) was found to be wrong, and was rewritten under an explicit
  human ruling at that gate.
- The release step (S-018) is **not done**: nothing has been published, and the changelog marks version 0.1.0 as
  unreleased pending approval at gate G-002.

## Reproduce (from `impl-tv-remediation`)

Validated on Linux x86-64 with Python 3.11 and the pinned wheels in `requirements.lock`:

```bash
git clone https://github.com/qualitycoding/qg.git && cd qg
git checkout impl-tv-remediation
make venv && source .venv/bin/activate
make all       # results (already committed) -> figures -> values -> manuscript PDF -> tests
```

## What is on this branch

`plan/` (steps, decisions, gates), `math/` (notation, statements, proofs, exploration), `research/`,
`premortem/`, `tests/` (frozen suite with `tests/FROZEN_MANIFEST.sha256`), `configs/`, `figures/SPEC.md`,
`manuscript/` outline and checklist, and `HANDOFF.md`.

## Licences

Code: MIT (`LICENSE`). Manuscript text and figures: CC BY 4.0 (`LICENSE-text` on the implementation branch).

# tvtorus — corrected Turaev–Viro spectral-gap computation

This repository corrects two Zenodo records: the v1 paper (10.5281/zenodo.20395773) and its Edge-Flip technical note (10.5281/zenodo.20524252).

This repository is a correction to Zenodo record [`10.5281/zenodo.20395773`](https://doi.org/10.5281/zenodo.20395773),
"Spectral gap of the Hamiltonian constraint in 2+1D quantum gravity with positive cosmological
constant" (legacy code: `codeberg.org/ghsc-research/hamil-3-qg-pos-cosmo` @ `3d5890d`).

## Correction notice

The v1 headline claim — a spectral gap growing as a fractional power of the cosmological constant
(gap ∝ Λ^0.895) — is **withdrawn**. The v1 code does not build a projector: the operator it
diagonalises has no zero modes and a negative eigenvalue at every computed `k = 3,…,12`. This
repository instead builds the actual Turaev–Viro projector Hamiltonian on triangulated tori and
shows numerically that its spectrum is exactly `{0, 1}` (gap exactly `1`, not merely close to it)
at every computed `k`, with ground-space dimension `(k+1)²`. Full details, the root-cause erratum,
and every caveat on scope are in `manuscript/main.pdf` (built from `manuscript/main.tex`). The technical note's Edge-Flip operator is treated in Erratum paragraphs E5-E6 (a sum of three non-commuting
involutions whose kernel is not the Turaev–Viro space). This is
a correction to a physics claim, not a rebuttal of the legacy code as engineering: the erratum
section explains precisely what the v1 operator actually computes.

## What's here

- `src/tvtorus/` — the verified package (quantum-group data, lattice/torus geometry, cylinder and
  vertex projectors, spectrum utilities, the legacy-reproduction module, and a provenance-tracked
  CLI).
- `tests/` — the frozen test suite (`tests/FROZEN_MANIFEST.sha256` hash-locks it; verify with
  `sha256sum -c tests/FROZEN_MANIFEST.sha256`).
- `configs/`, `results/` — the exact configuration and output (with provenance: git commit, package
  versions, timestamps) for every computation cited in the manuscript.
- `figures/`, `scripts/make_figures.py`, `scripts/make_values.py` — figures and every numeric value
  quoted in the manuscript, generated programmatically from `results/*.json` (never hand-typed).
- `manuscript/` — the correction note's LaTeX sources and the built PDF (`manuscript/main.pdf`).
- `math/` — the written proofs behind every `proved`/`cited` statement in the manuscript, and the
  evidence-class log (`math/EVIDENCE_LOG.md`) recording exactly what class (proved / cited /
  numerically-supported / heuristic) each mathematical statement carries.
- `legacy.bundle` — a complete `git bundle` snapshot of the original (withdrawn) v1 repository at
  the pinned commit used throughout this note, so the erratum's claims about v1's behaviour can be
  independently verified without depending on the legacy host staying up.
- `review/` — an AI-generated, PRL-style referee report (`review/PRL_REVIEW.md`) with the independent check
  scripts and outputs behind it (`review/checks/`). It is not peer review. Its conclusion is that the physics of
  the correction is right but that the note is not suitable as a Letter.
- `plan/`, `research/`, `premortem/`, `DEVIATIONS.md`, `.checkpoints/` — the process record: the
  step-by-step plan this correction was built under, its decisions, literature research, risk
  register, and every deviation from plan with its rationale. Kept for transparency and
  reproducibility auditing, not required reading to use the code.

## Requirements

`make venv` (CPython 3.11 and the locked packages), `make legacy` (the legacy code at its pinned commit), TeX Live with `latexmk` and `chktex`, and `poppler-utils`.

## Reproduction

Validated platform: **Linux x86_64, Python 3.11**, using the OpenBLAS-linked wheels pinned in
`requirements.lock` / `requirements.full.lock` (exact reproduction pins; `pyproject.toml`'s own
dependency ranges are for general use on newer Python, tried informationally in verification but
not used to produce the published numbers).

```bash
# unpack the deposited reproducibility archive (tvtorus-repro-v0.2.0.zip), then:
cd tvtorus-repro-v0.2.0   # the directory the archive was unpacked into
make venv   # creates .venv/ in the repo and installs the exact pinned dependencies
source .venv/bin/activate
make all    # results (skips configs already computed) -> figures -> values -> PDF -> tests
```

`make all` runs, in order: `results` (re-runs any `configs/*.json` whose `results/*.json` is
missing — all seven are already committed, so a fresh clone's `results` step is a no-op
verification, not a recomputation), `figures`, `values`, `pdf` (builds
`manuscript/build/main.pdf` from the LaTeX sources), and `test` (the full non-network test suite,
including the frozen suite, the figure/manuscript checks, and the slow production-scale tests).

Individual targets: `make results`, `make figures`, `make values`, `make pdf`, `make test` (fast +
slow + figures + manuscript, no network), `make test-all` (adds the two tests that need internet:
DOI resolution and `pip-audit`).

`.venv/` is the only thing `make venv` creates outside version control; nothing else needs a
network connection once the pinned wheels are installed (all computation and the LaTeX build are
fully offline).

## Licences

Code is MIT (`LICENSE`). The manuscript text and figures are CC BY 4.0 (`LICENSE-text`).

## Citing this work

See `CITATION.cff`.

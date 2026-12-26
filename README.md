# tvtorus — corrected Turaev–Viro spectral-gap computation

This repository is a correction to Zenodo record [`10.5281/zenodo.20395773`](https://doi.org/10.5281/zenodo.20395773),
"Spectral gap of the Hamiltonian constraint in 2+1D quantum gravity with positive cosmological
constant" (legacy code: `codeberg.org/ghsc-research/hamil-3-qg-pos-cosmo` @ `3d5890d`).

## Correction notice

The v1 headline claim — a spectral gap growing as a fractional power of the cosmological constant
(gap ∝ Λ^0.895) — is **withdrawn**. The v1 code does not build a projector: the operator it
diagonalises has no zero modes and a negative eigenvalue at every computed `k = 3,…,12`. This
repository instead builds the actual Turaev–Viro projector Hamiltonian on triangulated tori and
gives a proof that on the minimal torus its spectrum is `{0, 1}` (gap exactly `1`) for every `k ≥ 2`, with
ground-space dimension `(k+1)²`; computations for `k = 2,…,12` agree. The proofs have been reviewed by AI
tools only. Full details, the root-cause erratum,
and every caveat on scope are in the built PDF (`make all` produces `manuscript/build/main.pdf` from `manuscript/main.tex`). This is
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
- `manuscript/` — the correction note's LaTeX sources (build the PDF with `make all`; it is not committed, only built).
- `Math/` — the written proofs behind every `proved`/`cited` statement in the manuscript, and the
  evidence-class log (`Math/EVIDENCE_LOG.md`) recording exactly what class (proved / cited /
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

## Reproduction

Validated platform: **Linux x86_64, Python 3.11**, using the OpenBLAS-linked wheels pinned in
`requirements.lock` / `requirements.full.lock` (exact reproduction pins; `pyproject.toml`'s own
dependency ranges are for general use on newer Python, tried informationally in verification but
not used to produce the published numbers).

```bash
git clone https://github.com/qualitycoding/qg.git
cd qg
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

# QG Lean Formalization

[![Lean Build](https://github.com/qualitycoding/qg/actions/workflows/lean.yml/badge.svg)](https://github.com/qualitycoding/qg/actions/workflows/lean.yml)

Formal verification of the mathematical content of the Turaev-Viro projector
Hamiltonian erratum, in Lean 4 against Mathlib 4.15.0 (pinned by
`lake-manifest.json`). The formalisation covers:

- `Math/Proofs/Lemma1IdempotentGap.lean` — Lemma 1: the spectral gap of an
  idempotent projector is exactly 1, with multiplicities
  (`dim ker(1-P) = rank P`, `dim ker P = N - rank P`). The spectral inclusion
  uses only idempotence, not symmetry.
- `Math/Proofs/Lemma2Commuting.lean` — Lemma 2: for pairwise commuting
  idempotents (no symmetry assumed), the sum `H = sum_v (I - P_v)` has
  spectrum in `{0,...,V}`, kernel `im (prod P_v)`, and integer gap bounded by
  `V`.
- `Math/Proofs/Lemma3LegacyScalingIdentity.lean` — Lemma 3: the weighted
  least-squares slope identity relating the scaling exponents.
- `Math/Proofs/CountingMin.lean` — the counting core for the minimal torus:
  `#{(x,y,z) in N^3 | x+y+z <= k} = C(k+3,3)`.
- `Math/Proofs/VerlindeCounting.lean` — the general counting formula
  (manuscript Proposition prop:counting) from abstract fusion-rule and
  S-matrix hypotheses: for any connected trivalent multigraph with at least
  one vertex (the dual of a torus triangulation), the Verlinde-inserted
  labelling sum collapses to `sum_m S_{0m}^{-F}` with `F` the number of
  vertices (triangles).
- `Math/Proofs/SU2k.lean` — the concrete SU(2)_k modular data: the S-matrix
  `S_{ij} = sqrt(2/(k+2)) sin(pi (i+1)(j+1)/(k+2))`, row orthogonality (via
  the Dirichlet kernel), the fusion rules, and the Verlinde formula (via the
  Clebsch-Gordan telescoping identity and the affine reflection at level k).
  Instantiated as `su2kFusionData`, this gives the concrete collapse
  `sum_j S_{0j}^{-F}` for SU(2)_k via `counting_formula_su2k`. The fusion
  multiplicities `N` are defined by admissibility, and the Verlinde formula
  is proved for them.
- `Math/Proofs/MinimalTorusCount.lean` — the minimal-torus count, two ways:
  the admissible SU(2)_k label triples are in bijection with
  `{(x,y,z) in N^3 | x+y+z <= k}`, so there are `C(k+3,3)` of them; and
  `sum_j S_{0j}^{-2} = C(k+3,3)` (the `F = 2` evaluation), proved from the
  Verlinde formula and S-matrix orthogonality.
- `Math/Proofs/TorusTriangulation.lean` — the link between triangulations and
  the counting formula. A connected closed oriented triangulation is modelled
  as a combinatorial map (triangles, side-gluing involution `sigma`, face
  rotation `rho`, connectedness). Proved: its dual graph is a connected
  trivalent multigraph (`toGraph`); the number of edge labellings admissible
  at every triangle is `sum_j S_{0j}^{-F}` (`count_eq_sum`, inserting the
  Verlinde formula at each triangle); the explicit `T_min` (`Tmin`) has one
  vertex, three edges and two triangles (`Tmin_isTorus`), and its admissible
  edge labellings are exactly the admissible triples, so `N_{T_min} =
  C(k+3,3)` (`Tmin_count`). The map model is a definition; that it describes
  the triangulations of the manuscript is not proved.
- `Math/Proofs/LatticeTriangulation.lean` — the lattice triangulations
  `T_{1x1}`, `T_{2x2}` and `T_{3x2}` derived from their geometry: the plane
  is triangulated by counter-clockwise triangles, the torus is the quotient
  by translations, and two sides are glued exactly when their oriented
  segments are reverses of each other. Proved: this gluing is a
  fixed-point-free involution and every oriented segment bounds exactly one
  triangle; the surface is connected; the vertex and edge identifiers of
  `torus_lattice` in `src/tvtorus/lattice.py` are the geometric lattice
  points and undirected segments; `V - E + F = 0` with
  `(V,E,F) = (4,12,8)` and `(6,18,12)`; the admissible edge-labelling count
  equals `pyCount`, the count as `admissible_basis` defines it; at `k = 3`
  the counts are `5600` and `288000`, from `sum_j S_{0j}^{-F}` with the
  pentagon values of `S_{0j}`; and `T_{1x1}` has `C(k+3,3)` labellings.
- `Math/Proofs/LatticeTables.lean` — generated by
  `tools/gen_lattice_tables.py` from `torus_lattice`: the literal vertex, edge
  and triangle tables of `T_{1x1}`, `T_{2x2}`, `T_{3x2}`, with theorems that
  they equal the tables derived from the geometry. `tests/test_lean_lattice_tables.py`
  fails if the file is out of date with the Python, and the `Lean Build`
  workflow runs `python tools/gen_lattice_tables.py --check`.

Build: `lake build` (Lean toolchain `leanprover/lean4:v4.15.0`, Mathlib
pinned to the same version).

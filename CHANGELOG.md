# Changelog

All notable changes to this repository are documented here. Versions refer to the corrected
Zenodo record (10.5281/zenodo.20395773); this repository did not exist as public software prior
to v0.1.0.

## [0.2.0] — unreleased (pending G-002)

### Withdrawn (from the technical note, Zenodo 10.5281/zenodo.20524252)

- The claimed zero-mode count `2(k+1)` as a general formula: it holds only at `k = 14` and `k = 16` among
  `k <= 20` (Erratum E5).
- Its Table 1 (rows `k = 3, 4, 6, 12` are not reproduced by its published script; only `k = 16` is), its fitted
  exponent and the derived `gamma`, which is an algebraic image of the exponent (Erratum E6).
- The identification of its operator, a sum of three non-commuting involutions, with a constraint operator.

### Added

- `tvtorus.edgeflip`, CLI tasks `edgeflip` and `legacy_edgeflip`, results `results/edgeflip_k1_20.json` and
  `results/legacy_edgeflip.json`, figures F-003 and F-004, Erratum paragraphs E5-E7 and Supplemental Material.
- Every earlier result regenerated in the locked environment (unchanged within 1e-9); the staircase rows now
  evaluate every entry (`assume_symmetric: false`).

### Rulings applied

- G-001 Q3: X-001 is stated as a **Conjecture** (as in the earlier ruling); the manuscript text, this file and
  `math/EVIDENCE_LOG.md` agree.
- G-001 Q4: M-004 keeps the "consistent with" wording (no theorem locator could be read).
- G-001 Q5: the gauge comparison beyond `k = 1` is reported as not computed within budget.

## [0.1.0] — unreleased (pending G-002 human approval, S-018)

### Withdrawn (from v1)

- The headline claim that the spectral gap of the Hamiltonian constraint grows as a fractional
  power of the cosmological constant (gap ∝ Λ^0.895).
- The claim that the v1 operator `H_leg` is a projector, or has zero modes: it is neither, for
  every computed `k = 3,…,12` (Erratum E1).
- The claim that the ground-space dimension is `k + 1`: this is the Reshetikhin–Turaev
  (Chern–Simons) count for a single chiral half of the theory, not the doubled Turaev–Viro state
  space (Erratum E2).

### Added

- `tvtorus`: a verified Python package computing quantum-group `SU(2)_k` data, torus/lattice
  geometry, Turaev–Viro cylinder and vertex projectors, and their Hamiltonian spectra, with a
  provenance-tracked CLI (`python -m tvtorus run ...`).
- The corrected result: on the minimal one-vertex torus triangulation, `H_min = I - P_{T_min}`
  has spectrum exactly `{0, 1}` (gap exactly `1`) at each computed `k = 2,…,12`, with ground-space
  dimension `(k+1)^2`, consistent with the Turaev–Viro state-space dimension `TV = |RT|^2`.
  Extended to refined lattice triangulations (`H_loc`, Conjecture 1, six computed cases).
- Frozen, hash-locked test suite (`tests/`, `tests/FROZEN_MANIFEST.sha256`).
- Production results with full provenance for every cited computation (`configs/`, `results/`).
- Figures and manuscript-quoted values generated programmatically from results, never hand-typed
  (`scripts/make_figures.py`, `scripts/make_values.py`).
- Written mathematical proofs and an evidence-class log for every statement in the manuscript
  (`math/`).
- Correction manuscript (`manuscript/`), reviewed for evidence-class accuracy against
  `math/EVIDENCE_LOG.md` and `math/STATEMENTS.md` (`manuscript/REVIEW-wording.md`).
- `legacy.bundle`: a complete git-bundle snapshot of the original v1 repository at the pinned
  commit (`3d5890d0be619a4ccccbb0b7a00733a7fdd3cf28`) used throughout this correction.
- Full process record for transparency: `plan/`, `research/`, `premortem/`, `DEVIATIONS.md`.

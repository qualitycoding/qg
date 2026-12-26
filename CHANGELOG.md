# Changelog

All notable changes to this repository are documented here. Versions refer to the corrected
Zenodo record (10.5281/zenodo.20395773); this repository did not exist as public software prior
to v0.1.0.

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
- Manuscript: Theorem 1 (minimal torus, every k ≥ 1 and gap 1 for every k ≥ 2) and Theorem 2 (other torus triangulations); X-001 restated as a conjecture; wording rules amended (D-032).
- python-flint 0.9.0 pinned in the lock files for the exact-arithmetic certificates (PIN-FLINT-D1).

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

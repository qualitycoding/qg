# Referee report: "Correction to 'Spectral gap of the Hamiltonian constraint in 2+1D quantum gravity with positive cosmological constant': Turaev–Viro projector Hamiltonians on the torus have integer spectra"

Reviewed as if for *Physical Review Letters*. Branch reviewed: `impl-tv-remediation` at `f49d81d`.
Review branch: `prl-review`. Review date: 2026-11-01.

This is an AI-generated review (Claude Code). It is not peer review. Every numerical statement below comes
from scripts committed in `review/checks/`, run on this branch. Their outputs are in `review/checks/*.out`.

---

## 1. Recommendation

**Not suitable for PRL in its present form, and not a Letter in any form. The physics of the correction is right.**

- **No new physics.** The note says itself that it claims no novelty. Its central results are:
  - a two-line linear-algebra lemma: a symmetric idempotent has spectrum {0,1};
  - a numerical check that a known operator is idempotent with the rank a known theorem predicts;
  - a forensic analysis of an unrefereed Zenodo deposit.

  None of these meets PRL's criteria of importance and broad interest.
- **No route via a PRL Comment.** PRL publishes Comments only on papers it has published. v1 was a Zenodo
  record "submitted to PRL" (v1 README) and was never published there.
- **Format is far from PRL's.** It uses `article` class, not REVTeX 4.2. The abstract is about 1,390
  characters against PRL's 600. The proofs and operator definitions sit in an external archive rather than
  in Supplemental Material.

**Where it should go instead.** The appropriate route is the one the project already plans: Zenodo v2 of the
original record, plus an arXiv note. If a journal is wanted, a Comment/Reply or reproducibility format fits.
Examples are a Comment in the journal that eventually publishes v1, or *SciPost Physics Codebases* for the
software.

**What it gets right.** The correction itself is sound and important for the record:
- the v1 operator is not a projector;
- the v1 exponent γ = 0.895 is an algebraic image of the fitted β;
- the correctly built minimal-torus operator has kernel dimension (k+1)².

I reproduced each of these independently (§2). The required corrections in §3 are what stand between the
manuscript and a correct, citable correction note, at whatever venue.

---

## 2. What I verified independently

All checks were run in a fresh environment: Python 3.13, numpy 2.5.4, scipy 1.18.1. This is not the
Python 3.11 lock, so it doubles as a portability check.

| # | Check | Result |
|---|---|---|
| V1 | Frozen manifest `sha256sum -c tests/FROZEN_MANIFEST.sha256` | all OK |
| V2 | Fast suite `-m "not slow and not network"` | 125 passed, 5 failed. All 5 are environmental: `./legacy` not yet cloned (T-046, passes once cloned from `legacy.bundle`), and no LaTeX toolchain in the sandbox (T-080/081/082/086 need `latexmk`/`chktex`/built PDF). |
| V3 | Slow suite `-m "slow and not network"` | 10 passed in 14 min (`review/checks/slow_suite.out`) |
| V4 | T_min projector: vectorised path vs the *independent* general double-loop path (`_cylinder_general` applied to T_min), k = 2, 3, 4 | max abs difference 1.1e-16, 2.2e-16, 3.3e-16. Two code paths with different loop structure agree, a stronger check than either alone. |
| V5 | float64 vs 50-digit 6j symbols at k = 12 (1,845 random non-zero admissible symbols) | max abs error 7.5e-16 |
| V6 | General cylinder projector with *every* entry evaluated (no mirroring) on T_{2×1}, k = 1, 2 | sym_err 0 and 8.3e-17; idem_err 3.3e-16 and 1.3e-15; rank 4 and 9; equal to the mirrored production matrix to 8e-17. The symmetry the paper could not independently confirm (caveat (i)) holds where tested. |
| V7 | dim ker H_loc counted two ways: eigenvalues of H_loc below 1e-8 vs singular values of ∏P_v above 0.5 (referee-sim R2.9, "answered, not fixed") | agree on (k,Lx,Ly) = (1,2,2), (2,2,2), (1,3,2): 4, 9, 4. H_loc eigenvalues are within 1.7e-14 of integers; pairwise commutators ≤ 2.2e-16. Separately, in all 24 committed records across the four result files, the stored `ker_dim` equals the multiplicity of the zero level in the stored `levels` (`review/checks/check2.out`). |
| V8 | Legacy reproduction | `spectra_data.csv` is exactly 2.0000000 × Table I. Legacy H at k = 3, 4 has lowest eigenvalues −2.443 and −3.616 and no zero modes. E_{k+1} = 0.3985 (k=3) and −0.4738 (k=4) vs published 0.4073 and 0.3412. Re-fit gives β = 0.7902, γ = 0.8951 ± 0.0094, γ(k→k+2) = 1.028. All as stated in E1–E3. |
| V9 | Legacy history (E2 claim "six commits, none touch the figure scripts after adding them") | confirmed from `legacy.bundle` |
| V10 | `make_values.py` determinism | regenerating all of `manuscript/generated/` from committed results reproduces every file byte-for-byte, apart from the two formatting fixes made on this branch |
| V11 | Re-run of production configs `minimal_k2_12` and `explore_x001` at HEAD | see §6 |

---

## 3. Required corrections

### 3.1 Paper

**P1 [Major] Title overclaims.** The title says "Turaev–Viro projector Hamiltonians on the torus have integer
spectra". That is a general claim, and in that generality it is the trivial Lemma 2. The paper's own caveat
(ii) says the nonzero spectrum is normalisation-dependent and not an observable. The simulated review raised
this (R1.14), and it was answered but not fixed. The title should state what is shown. For example:
"Correction to '…': the published operator is not a projector, and the torus ground space has dimension (k+1)²".

**P2 [Major] Cite the theorem for dim 𝓗_TV(T²) = (k+1)².** `math/EVIDENCE_LOG.md` (M-004) keeps this at
"numerically-supported". Its reasons are that BK10 is a preprint and that "TV = RT(Z(C)) is an open
conjecture". That second point is out of date: TV_C = RT_{Z(C)} for spherical fusion categories is a theorem.
- Turaev and Virelizier prove it (arXiv:1006.3501 and their monograph *Monoidal Categories and Topological
  Field Theory*, Birkhäuser 2017).
- Balsam proves it independently (arXiv:1010.1222).
- For modular C, Z(C) ≅ C ⊠ C̄ (Müger 2003), so dim 𝓗_TV(T²) = (k+1)² for SU(2)_k with all spins.

*These references are given from the reviewer's knowledge and could not be opened from this sandbox, because
arXiv/Zenodo egress is blocked. Pin exact theorem numbers before citing, per the project's own Rule 7.*

Once cited, the rank (k+1)² becomes a check of a theorem rather than the main evidence. That also strengthens
the argument that P_T is the TV projector.

**P3 [Major] The identification of the computed P_T with the TV cylinder still rests on one k = 1 check
(R1.1, partially fixed).**
- The matrix elements of P_T and P_v are not written anywhere in the paper.
- The only gauge comparison between the positive-weight staircase and the TV-phase tents is on T_{2×2} at
  k = 1. SU(2)_1 is abelian, so only signs are tested there.

Required: give the explicit matrix-element formulas (Supplemental Material). Then do one of these:
- (a) prove the positive-weight and TV-phase normalisations are related by a diagonal ±1 gauge for all k
  (Frobenius–Schur signs);
- (b) extend the numerical gauge comparison to k ≥ 2. T_{2×2}, k = 2 (N = 528) needs a faster staircase
  implementation. The current `_cylinder_general` loops over 3^16 interior labellings per entry.

V4 and V6 strengthen confidence in the implementation, but they are not a substitute for this.

**P4 [Major] The status of the lattice pattern contradicts the recorded human gate ruling.**
- At G-001 the human ruled that X-001 be stated as a *Conjecture* (`GATE-G-001.md` Q2, `math/EVIDENCE_LOG.md`).
- After the AI-simulated review (R1.4) the manuscript changed it to an *Observation*.
- The table caption still said "Conjecture~\ref{conj:x001}", which would print as "Conjecture 2" for an
  environment numbered "Observation 2". Fixed on this branch.
- `CHANGELOG.md` still says "Conjecture 1".

The manuscript wording now departs from a human gate decision on the strength of a simulated review. That
needs an explicit human ruling, recorded in `DEVIATIONS.md`, and then `CHANGELOG.md` and `EVIDENCE_LOG.md`
must be made consistent with it.

**P5 [Major] An uncited, unverified reference is in the running text.** "Vidal et al., 'Partition function of
the Levin–Wen model' (Phys. Rev. B 105, L041110 (2022); arXiv:2108.13425)" is typed inline and is not in
`refs.bib`. To my knowledge this paper is single-authored (J. Vidal), so "et al." would be wrong. Verify it,
then move it to `refs.bib`. It is the key reference for the claim that the H_loc multiplicities follow from
known Levin–Wen spectra, so it must be correct.

**P6 [Major] Self-containment.** The proofs of Proposition 1 and Lemma 2, and all operator definitions, are
in an external archive (`math/proofs/*.md`). The simulated review raised this (R1.12, Ed.4), and it was
answered but not fixed. Any journal version needs them in an appendix or Supplemental Material.

**P7 [Major] Which v1 PDF is being corrected must be pinned.**
- Every Table I/II/III value used in the erratum comes from `tests/fixtures/legacy_published.json`. That file
  was transcribed from the legacy repository's `paper.pdf`: 10 pages, created 2026-05-27, sha256 `d14e3e68…`.
- The human has since supplied a 9-page print created 2026-05-26 (sha256 `d93dc9b5…`; see
  `research/original_v1_materials/README.md`). It is pixel-identical on pages 1–6, which hold all the tables.
- Which file Zenodo actually serves is unconfirmed, because zenodo.org is unreachable from the sandbox.
  `research/SOURCES.md` matches only the file size.

Before publication, record the Zenodo file's checksum, and quote the record's files by checksum in the erratum.

**P8 [Minor] E4's description of `6j_table_k4.json` was vague. Fixed on this branch.** The old text said
"entries inconsistent with tetrahedral symmetry … not exhaustively quantified". The file has only four
entries, and three of them are not correct q-6j values at k = 4 (the fourth has the wrong sign):
- {0 0 0; 1 1 1} is listed as 0.5, but the correct value is 1/√d₁ = 1/√2.
- {1 1 1; 1 1 1} is listed as 0.5, but the correct value is exactly 0. The Racah sum is [4]!(1 − [5]), and
  [5] = 1 at k = 4.
- One entry contains the inadmissible triple (½,½,½).
- One lists four triads that come from no single six-label tetrahedron.

  **Correction (post-merge verification):** this last bullet is wrong. The four triads (0,½,½), (0,½,½), (½,0,½),
  (½,½,0) are exactly those of {0 ½ ½; 0 ½ ½}. Its q-Racah value at k = 4 is −1/√3 (checked at 50 digits with
  mpmath; the repository's own `SU2k(4).sixj(0,1,1,0,1,1)` agrees), and the file lists +1/√3, so only the sign is wrong.
  The manuscript's E4 paragraph now says so; only three of the four entries are wrong in magnitude or admissibility.

Both values are checked at 50 digits in `tests/test_prl_review.py`. The quoted file values enter through new
`\valLegacySixjFile{A,B}` macros, generated from `results/legacy.json`, so T-085 (no hand-typed numbers)
still passes.

**P9 [Minor] `refs.bib` header contradicts the entries.** The comment says KR89 has no confirmed DOI, but the
entry carries `doi = {10.1142/9789812798329_0012}`. Either confirm the DOI and fix the comment, or drop it.

**P10 [Minor] Caveat (i) on symmetry can now be strengthened.** It currently says sym_err = 0 for the
staircase rows "is not an independent confirmation". This branch adds `assume_symmetric=False` (C2).
Regenerate `results/lattice_staircase.json` with it, and replace the sentence with the measured independent
sym_err. V6 shows ≤ 1e-16 on T_{2×1}. T_{2×2}, k = 1 still has to be run.

**P11 [Minor] The Data Availability section still has placeholders.** `\valZenodoConceptDOI` and
`\valZenodoDOI` expand to "to be filled in…" text, and the GitHub URL points to tag `v0.1.0`, which does not
exist yet. This is expected before G-002, but it is a hard blocker for publication.

### 3.2 Code

**C1 [Major, bug] `vertex_projectors` silently returned non-projectors. Fixed on this branch.**
- The problem: on any triangulation with a repeated vertex in a triangle, `_vertex_star` dropped that
  triangle without warning. This includes `torus_lattice(Lx, 1)`, `torus_lattice(1, Ly)` and T_min.
- The effect: on T_{2×1} at k = 1 the "projectors" had idem_err 1.0, and at k = 2 it was 1.21
  (`review/checks/check1.out` §3).
- The code comment claimed this "never occurs on genuine lattices", which is false for L = 1.
- Published results are unaffected, because every tents run has Lx, Ly ≥ 2. But it is a public API that
  returns wrong physics without an error.

The fix:
- `_vertex_star` now raises `ValueError`.
- The CLI rejects `construction: "tents"` with Lx or Ly < 2 at config-validation time (exit code 2).
- Regression tests are in `tests/test_prl_review.py`.

**C2 [Minor] The general staircase path enforced symmetry by mirroring.** `_cylinder_general` computed only
j ≥ i, so sym_err was 0 by construction. This is the same practice the erratum criticises in v1 (E1).
`assume_symmetric` is now a parameter. The default is unchanged, so published numbers are unchanged. False
evaluates every entry. A regression test checks that both agree on T_{2×1}, k = 1, 2.

**C3 [Minor] `ker_dim` is not measured from H.**
- `results/*.json` records `ker_dim` as `rank(P)`, counting eigenvalues of P above 0.5, or `rank(∏P_v)` for
  tents. It is not counted from H's spectrum.
- V7 shows the two counts agree on three re-computed cases. In all 24 committed records, `ker_dim` also equals
  the multiplicity of the zero level in the stored spectrum, so the published tables are consistent. Still,
  record the H-based count explicitly in production output, so the check doesn't depend on reading two
  fields side by side.

**C4 [Minor] Inconsistent number formatting. Fixed on this branch.** `table_legacy.tex` printed
"$10^{-3}$" for 1.05 × 10⁻³ at k = 12. The simulated review's R2.13 fix covered the macro, not the table.

### 3.3 Data and provenance

**D1 [Major] No committed result was produced in the locked environment, and two came from dirty trees.**
- All seven `results/*.json` have `env_matches_lock: false`. PLAN.md S-009 step 5b requires
  `pip freeze … | diff - requirements.full.lock` to be empty, so that `env_matches_lock` is true. The README
  describes the locks as "exact reproduction pins".
- `results/explore_x001.json` (commit `4d62cf3-dirty`) and `results/lattice_tents_optional.json`
  (`d4f24e2-dirty`) were produced with uncommitted changes in `src/` or `configs/`.

The explore file is the sole source for Observation 2 and Table 5. Before release, either:
- regenerate all results from a clean checkout in the locked Python 3.11 environment (`make venv && make results`
  after deleting `results/`); or
- disclose the mismatch in the paper and in `DEVIATIONS.md`.

§6 reports whether a re-run at HEAD in a non-locked environment reproduces the values.

**D2 [Minor] The test suite depends on unstated setup.** It needs `./legacy`, cloned from `legacy.bundle` at
`3d5890d`, plus `latexmk` and `chktex`. A fresh clone running `pytest` gets five failures without them. Add
`legacy` to `make venv` (or a `make legacy` target), and state the LaTeX requirement in the README.

---

## 4. Recommended (non-blocking)

- **R1.** Figure 1(b) puts the legacy minimum eigenvalue (down to −55) on the same axes as H_min's zeros. Use
  separate panels or a symlog axis (simulated review R2.14).
- **R2.** `spectrum.levels` clusters by chaining (each eigenvalue within `tol` of the previous one), so a
  slowly drifting run of eigenvalues could merge into one cluster. That is harmless at the errors seen here
  (≤ 1e-14), but cluster against the cluster's first element or mean instead.
- **R3.** `vertex_projectors` uses an absolute 1e-12 threshold on imaginary parts. Make it relative to the
  entry magnitude for larger k.
- **R4.** The heuristic anyon-counting remark under Observation 2 is the most physically interesting content.
  Either verify it against the Levin–Wen spectrum literature (P5) or shorten it.
- **R5.** Define idem_err, sym_err and comm_err (entrywise max-abs, absolute) in the text (R2.8).

---

## 5. Changes made on branch `prl-review`

| File | Change | Finding |
|---|---|---|
| `src/tvtorus/projectors.py` | `_vertex_star` raises on repeated-vertex triangles; `assume_symmetric` option on the general cylinder path and on `cylinder_projector` (default unchanged) | C1, C2 |
| `src/tvtorus/cli.py` | config validation: tents need Lx, Ly ≥ 2 | C1 |
| `scripts/make_values.py` | legacy table always shows a mantissa; new `\valLegacySixjFile{A,B}` macros from `results/legacy.json` | C4, P8 |
| `manuscript/main.tex` | Table 5 caption: Conjecture → Observation; E4 now states exactly what is wrong with v1's 6j table | P4, P8 |
| `manuscript/generated/{values,table_legacy}.tex` | regenerated by `scripts/make_values.py` | C4, P8 |
| `tests/test_prl_review.py` | new, non-frozen regression tests (8 tests) | C1, C2, V4, P8 |
| `review/` | this report, and the check scripts with their outputs | — |

Unchanged: frozen tests and their manifest, `results/`, figures, and every published number. The PDF was not
rebuilt, because there is no LaTeX toolchain in this sandbox. Run `make pdf` before relying on the edited text.

**Decisions left to the human:**
- P1: venue and title.
- P4: Conjecture vs Observation, against the G-001 ruling.
- P7: which v1 PDF is authoritative.
- D1: regenerate results in the locked environment, or disclose.

---

## 6. Re-run results

**Minimal torus (`configs/minimal_k2_12.json`) at HEAD, Python 3.13 / numpy 2.5.4 (non-locked):** reproduces every
committed record for k = 2..12. N, ker_dim, and level multiplicities are identical; levels differ by at most 2.7e-16
(`review/checks/rerun_minimal.out`). The headline Table 2 is therefore reproducible outside the locked environment.

**Six-case exploration (`configs/explore_x001.json`) at HEAD, same non-locked environment:** reproduces all six
committed records exactly, including (2,3,2) at N = 8256. N, ker_dim, gap and level multiplicities are identical,
and the maximum level difference is 0 (`review/checks/rerun_explore.out`).

**Effect on D1:** the committed explore file came from a dirty tree, but its numbers are reproduced from clean
committed code at HEAD. D1 therefore reduces to a provenance-record problem (dirty flag, `env_matches_lock: false`),
not a correctness problem for Observation 2 or Tables 2 and 5. Regenerating in the locked environment is still
required, so that the provenance fields are true as published.

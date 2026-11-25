# Gap register: v1 paper, technical note, referee report

Every shortcoming of the two inputs (A-102, A-103), with exactly one coverage verdict against the
repository at the generation branch's base `cd9d7af`:

- `covered`: the existing code and correction note already resolve it; the evidence is named.
- `partly covered`: something exists but the paper or code does not yet state or test it fully.
- `not covered`: nothing in the repository addresses it.

"Resolution" names the plan step and evidence that closes the gap (`plan/PLAN.md`, `plan/TRACEABILITY.md`).
Erratum labels E1–E4 are the existing note's; E5–E7 are new in this run (`manuscript/OUTLINE.md`).

## A. v1 paper (Zenodo 10.5281/zenodo.20395773, `paper.pdf` md5 `fb567c89…` = `legacy.bundle` sha256 `d14e3e68…`, C-104)

| ID | v1 location | Shortcoming | Verdict | Evidence / resolution |
|---|---|---|---|---|
| G-V01 | Abstract, §IV.A | Ground state "(k+1)-fold degenerate"; correct TV torus dimension is (k+1)². | covered | Main Result, M-007, T-030..; `results/minimal_k2_12.json`. |
| G-V02 | §II.B | P_v asserted "by construction … a Hermitian projector"; the coded operator is not idempotent and H_leg has negative eigenvalues. | covered | E1, M-006, `tests/test_legacy.py`. |
| G-V03 | Table I | Values not produced by the released code at any commit. | covered | E2, C-131. |
| G-V04 | §II.C, §IV.C, Fig. 5 | γ = (1+β)/2 is an algebraic image of β; convention-dependent. | covered | E3, M-009. |
| G-V05 | §IV.C | Offset "statistically consistent with zero"; a fit with offset gives A = −0.21 ± 0.04 ≠ 0. | covered | E3 (three-parameter fit macro values). |
| G-V06 | Table II | Basis dimensions 1152 and 39304 impossible (correct 5600, 288000). | covered | E4, M-003. |
| G-V07 | §IV.B | Continuum "Δ∞(k=3) ≈ 0.388 … approaches a non-zero constant, confirming triangulation independence": a three-parameter model through three points is an exact interpolation (zero residual degrees of freedom); with V = vertices or edges (as Table II labels) the model has no solution with α > 0; with V = basis dimension it returns 0.3879 using the *correct* dimensions and 0.3898 using v1's printed ones; with V = linear size (1, 2, 3) it returns 0.385 (R5). Each reading is an exact interpolation; none is evidence of a continuum limit. | not covered | SP-04 (C-135). New statement M-017, new erratum E7, test T-110..T-112. |
| G-V08 | §III.D | Verification claims "exactly 4 eigenvalues < 1e-14 (k+1)" and "Tr(P_v) = k+1 to machine precision" at k = 3 are false for both the legacy operator (no zero modes, E1; Tr(P_leg) = −3.1495 at k = 3, not 4) and the correct projector (rank (k+1)² = 16). | partly covered | E1 covers the operator; the false verification claims are not named. E7 sentence + T-113. |
| G-V09 | §III.E | Conditioning argument presumes "a sum of commuting projectors with eigenvalues in [0, V]"; false for H_leg (negative eigenvalues). | not covered | E7 sentence citing M-006 values; T-114. |
| G-V10 | §V, Table III, Fig. 4 | "Breathing mode", "topological condensate", "equilibrium curvature" read from eigenvectors of a non-PSD, non-degenerate H_leg averaged over five vectors; Hellinger/KL numbers asserted but never reported; criterion 3 ("width scales with L ~ 1/√Λ") shows no computation. | partly covered | E2 covers the averaging; the interpretive claims and the unreported Hellinger/KL values are not named. E7 sentence; no new computation (nothing to reproduce). |
| G-V11 | §III.A | "Lookup table … exploiting the 144 symmetries (Regge and tetrahedral)": no such table or symmetry code exists in any commit (C-140); the only table file is the erroneous `6j_table_k4.json`. | partly covered | E4 covers the table's entries; the absent symmetry code is not named. E7 sentence. |
| G-V12 | §III.B–C | Refined-lattice matrices "constructed … from Pachner move state-sums" with ARPACK: no runnable lattice code in any commit; `sparse_csr_matrix_builder.py` (5 of 6 commits) claims to build the 2×2 matrix but cannot run (undefined names); no ARPACK call anywhere (C-141). | partly covered | E2 says an unreleased formulation exists; E7 names the lattice gap explicitly. |
| G-V13 | §II.A, §III.A | Half-power quantum integers in `generate_6j_symbols.py`. | covered | E4, K-20261009T194004Z-legacy-6j-half-power-bug. |
| G-V14 | §VI–VII | "Robust curvature-induced gap", "protected by local quantum symmetry", "massless as Λ → 0": rest on G-V02..G-V07. | covered | Conclusions; E1–E3. Re-checked wording only. |
| G-V15 | References | No citation for the Λ(k) relation (Mizoguchi–Tada) or the TV–RT relation. | covered | refs.bib MT92; P2 adds TV–RT reference (G-R02). |

## B. Technical note (Zenodo 10.5281/zenodo.20524252, `note 1.pdf` sha256 `79eb752a…`)

| ID | Note location | Shortcoming | Verdict | Evidence / resolution |
|---|---|---|---|---|
| G-T01 | Title, abstract, §I | Calls H_TN = 3I − F_a − F_b − F_c a "Hamiltonian" of 2+1D gravity and a "discretization" of the constraint. Each F_x is a real symmetric **involution** (F² = I, eigenvalues ±1), not a projector; H_TN = 2(Q_a + Q_b + Q_c) with Q_x = (I − F_x)/2 non-commuting projectors; the F_x do not commute pairwise; F_a and F_b commute with the TV projector P_min as built and F_c does only after a sign change D_c (a convention the note leaves unstated, M-019); and in either convention not all zero modes lie in the TV state space (in the D_c convention dim(ker H_TN ∩ im P_min) = 3, 1, 4, 1, 4 at k = 2..6, M-015). H_TN is not a TV/Levin–Wen constraint operator: its kernel is neither contained in nor equal to the TV space. | not covered | SP-02, SP-03 (C-112..C-117, C-120). New M-010..M-015; E5; tests T-200..T-213. |
| G-T02 | Abstract, §II | "Exactly 34 zero-modes (2(k+1)), confirming the parity-doubled torus vacuum": dim ker H_TN for k = 1..20 is 1, 4, 2, 8, 3, 12, 4, 16, 5, 23, 6, 24, 8, 30, 8, 34 (k = 16), 9, 39, 11, 40; it equals 2(k+1) only at k = 14 and k = 16 among k ≤ 20 (so the note's formula is a coincidence of two levels, not a law); the TV torus dimension is (k+1)² = 289 at k = 16. No "parity doubling" is defined or shown. | not covered | SP-02, SP-03 (C-116, C-121). M-014 (numerically-supported, list), E5, F-004, T-210. |
| G-T03 | Table 1 | Rows k = 3, 4, 6, 12 are not reproduced by the published script: zero modes 2, 8, 12, 24 (note: 8, 10, 14, 26) and gaps 0.381966, 0.090687, 0.051184, 0.016762 (note: 0.252313, 0.165412, 0.086431, 0.024561). Only k = 16 reproduces; R5 tried ten alternative constructions with nine gap and threshold readings each and none reproduces any other row. Every printed zero-mode count equals 2(k+1) exactly, which suggests the column was filled in from the formula. No code or output for k < 16 exists at any commit (C-110). | not covered | SP-01, SP-02 (C-110, C-111). E6, table T-ef, tests T-220..T-222. |
| G-T04 | §IV, code | The two k = 16 outputs disagree (gap 0 vs 0.0101); the scripts define the gap differently (eigenvalue index k+1 vs first eigenvalue > 1e-5); `calc-eig-k-16.py` is not runnable on its own (uses `evals`, `k_val` from an interactive session); the construction script prints "Expected torus degeneracy: 17". | partly covered | E4 (last paragraph) records the inconsistency but calls the script post-publication and outside v1; it does not know the note exists. E6 rewrites it as a note claim; T-223. |
| G-T05 | §III | "β = 1.88 ± 0.06 (R² = 0.999)": OLS on the note's own Table 1 gives β = 1.873 ± 0.119, R² = 0.988 (the printed '± 0.06' equals the standard error of γ, 0.0595, and the printed γ '± 0.03' is that halved again: an apparently mislabelled error bar); on the reproduced gaps, β = 1.96 ± 0.27, R² = 0.947. | not covered | SP-04 (C-125, C-126). E6, T-224. |
| G-T06 | Abstract, §III | "γ ≈ 1.44" from Δ_phys = √Λ·Δ_num, Λ ∝ k⁻²: the same identity as v1's (M-009) — γ is (1+β)/2 by construction and convention-dependent. | partly covered | M-009 proves the identity; the paper does not apply it to the note. E6 applies it; T-225. |
| G-T07 | §I | "Model reconciliation": attributes the exponent difference (0.90 vs 1.44) to "stiffness" of global versus local constraints. Neither operator is a TV constraint (E1, E5); the comparison has no object. | not covered | E5/E6 text; no computation. |
| G-T08 | Abstract, §I | "Gap collapse as Λ → 0", "existence of the gap is robust": the reproduced gaps alternate with parity of k (odd k: 0.382, 0.198, 0.121, 0.081, 0.058, 0.044, 0.034; even k: 0.202, 0.091, 0.051, 0.033, 0.023, 0.017, 0.013, …), so a single power law over k = 3, 4, 6, 12, 16 mixes two branches; a finite matrix with a nonzero second eigenvalue always has a "gap", so "robust existence" is not a finding. | not covered | SP-02, SP-03 (C-119). F-003 (gap vs k, both parities), E6, T-226. |
| G-T09 | §II | "3-fold degenerate excited triplet reflecting S3 symmetry": true at k = 16 but the first excited level is 2-fold at every odd k ≤ 15 and 3-fold at even k (C-118). S3 covariance of H_TN holds (permutation commutator ≤ 1e-15). | not covered | SP-02 (C-118). E5 sentence; T-212. |
| G-T10 | §II | "Ground state at ≈ 1e-15 ensures the operator is exactly positive semi-definite": a numerical floor cannot ensure PSD; PSD holds exactly because H_TN = 2ΣQ_x with Q_x projectors (M-012). | not covered | M-012 (proved). E5 sentence. |
| G-T11 | Title, §I | "High-precision": only the 6j values are computed at 100 digits; the matrix is cast to float64 and diagonalised in double precision. | not covered | C-128. E6 sentence. |
| G-T12 | §I | "Refining both models toward N_lat → ∞": the Edge-Flip construction is defined only on the one-vertex torus (theta graph); no refinement is specified. | not covered | C-161. E5 sentence. |
| G-T13 | §IV | Data availability lists four files; three of the five table rows have no code or output. | not covered | As G-T03. |
| G-T15 | code | `get_6j` in `calc-for-k-16.py` omits the integer-sum check of each triad and returns nonzero values on inadmissible tuples; harmless for H_TN (never evaluated there) but wrong as a 6j routine (C-162). | not covered | E6 footnote; T-228. |
| G-T14 | Basis | N = C(k+3, 3) basis dimensions (20, 35, 84, 455, 969) are correct. | covered (no gap) | M-003, T-020.. . Stated in E6 for balance. |

## C. Referee report `review/PRL_REVIEW.md` §3 (A-106)

| ID | Item | Verdict at `cd9d7af` | Resolution |
|---|---|---|---|
| G-R01 | P1 title overclaims | not covered (title unchanged) | New title covering both records (OUTLINE §0). |
| G-R02 | P2 cite TV = RT(Z(C)) for dim (k+1)² | not covered | Pin locators (Turaev–Virelizier; Balsam; Müger) at S-103 (D-105; arXiv reachable since 2026-11-20 but Tier 2 only, D-129); M-004 upgrade rule. |
| G-R03 | P3 matrix elements and gauge argument | not covered | Supplemental Material §S1 (formulae); option (b) k = 2 gauge check on T_{2×2} as bounded step with decision rule (D-112). |
| G-R04 | P4 X-001 status vs human ruling | partly covered (caption fixed; CHANGELOG and the ruling still open) | Human ruling at G-001 of this run (question Q3). |
| G-R05 | P5 Vidal reference unverified (verifiable since 2026-11-20: single author, C-165, D-129) | not covered | Verify via Zenodo-reachable channels or human at gate; else remove the sentence (D-113). |
| G-R06 | P6 self-containment | not covered | Supplemental Material §S2 proofs (Prop. 1, Lemmas 1–2, new M-012, M-017). |
| G-R07 | P7 pin the v1 PDF | open at `cd9d7af`; **closed by this run's research**: Zenodo's `paper.pdf` md5 `fb567c89fa133406d9a2ffccd43ea31c` equals the legacy bundle's file; tarball md5 `7d5fc30d…` equals the supplied tarball (C-104, C-105). | Quote both checksums in the paper (E-intro). |
| G-R08 | P8 E4 wording of `6j_table_k4.json` | covered (fixed on prl-review) | — |
| G-R09 | P9 refs.bib KR89 comment | not covered | S-103 action 5: check DOI or drop. |
| G-R10 | P10 caveat (i) symmetry | not covered | Regenerate `lattice_staircase.json` with `assume_symmetric=False` (bounded), update caveat. |
| G-R11 | P11 placeholders in Data Availability | not covered (expected before G-002) | Filled at G-002 from reserved DOI. |
| G-R12 | C1 vertex_projectors bug | covered (fixed + tests) | — |
| G-R13 | C2 mirroring | covered (parameter added) | Used by G-R10. |
| G-R14 | C3 ker_dim from H | not covered | Production records add `ker_dim_from_H`; test. |
| G-R15 | C4 number formatting | covered | — |
| G-R16 | D1 results not in locked env / dirty trees | not covered | Regenerate all results in the locked Python 3.11 env from a clean tree (S-108), provenance test T-132. |
| G-R17 | D2 unstated test setup | not covered | `make legacy` target; README requirements. |

## Counts

Generated by `python tools/gap_counts.py` (added in Phase 2) from this file; not typed.

# R5 — adversarial review of the load-bearing claims

Reviewer: R5 (did not write any claim). Branch `gen-20261108T210247Z-v1-tn-gap-correction`, working tree as found
(uncommitted planner edits present; nothing committed by R5). Claim IDs use the renumbered `C-1xx` scheme
(`research/claims.json`, claim texts unchanged). Legacy code: `git clone legacy.bundle /tmp/r5legacy` → `3d5890d`.
All R5 code and outputs: `research/spikes/sp05_r5_checks/`.

R5 builds used:
- **Build R** (`structure.py`, `variants.py`): own Racah formula in mpmath (40 digits), labels n = 2j, **no**
  `if z > k: break`, no tvtorus, no legacy code. It is a third implementation next to legacy (SP-01) and tvtorus (SP-02/03).
- **Build T** (`tvtorus_checks.py`): the SP-02/SP-03 tvtorus float64 build, extended to k = 14..20.
- 50-digit eigenvalues: `mpmath.eigsy` at dps 50 on Build R entries computed at 60 digits (k = 3, 4, 6).

## Summary

| Claim | Verdict | One-line reason |
|---|---|---|
| C-101 | survives | md5 `36c9a78f…`, size 462134, sha256 `79eb752a…`, p.1 header (title, DOI, June 2026) verified from the file; record metadata (date, version, concept DOI, relation) not checkable offline, not contradicted. |
| C-102 | survives (caveat) | Licence evidence is the record metadata only; the PDF itself shows just "© 2026 G. H. S. C. Research" (no licence text). Keep the metadata citation as the sole basis. |
| C-103 | survives (wording) | `3d5890d`, 2026-06-01 18:11 +0200 confirmed; the commit **subject** is `Upload files to "/"`, the quoted text is the commit **body**. Live-Codeberg identity not checkable offline. |
| C-104 | survives | Bundle `paper.pdf` md5 `fb567c89fa133406d9a2ffccd43ea31c`, sha256 `d14e3e68…`, 3424777 bytes. |
| C-110 | survives | `git ls-tree` over all 6 commits: only `3d5890d` adds edge-flip files; no k = 3/4/6/12 code or output anywhere. |
| C-111 | survives | Reproduced by a third implementation; 10 alternative constructions × 9 gap/threshold definitions — none gives any of the note's k = 3, 4, 6, 12 rows. Note's zero-mode column is exactly 2(k+1) in every row. |
| C-112 | survives | Lines 77–108 build exactly this; N = C(k+3,3) confirmed; `z > k` break is harmless (Build R without it agrees). |
| C-113 | **weakened** | Build T (the cited SP-02 build) gives ‖F²−I‖_max = 1.2e-14, 1.5e-14, 2.0e-14 at k = 18, 19, 20 (> 1e-14); cited SP-02 run covers only k ≤ 13. |
| C-114 | survives (citation) | min pairwise commutator 1.159 at k = 20 (≥ 1.1), 0 at k = 1; but the cited SP-02 log stops at k = 13 — cite R5 `structure.out` / `tvtorus_checks_a.out` for k = 14..20. |
| C-115 | survives | Spot check k = 2, 3, 4, 6: ‖[F,P]‖_max = 5.6e-16, 0.435, 0.354, 0.345 (matches SP-02). |
| C-116 | **falsified** | At k = 14, dim ker H_TN = 30 = 2(k+1) (SP-03's own output, Build R, SVD and eig counts agree, separation 9.4e13). "2(k+1) at k = 16 and at no other k ≤ 20" is false. The list itself is correct. |
| C-117 | **weakened** | Kernel is not contained in im P_min (true), but a nonzero part of it is: dim(ker H_TN ∩ im P_min) = 3, 1, 4, 1, 3, 3 at k = 2, 3, 4, 5, 6, 8. "its zero modes are not TV torus states" must become "not all of its zero modes are TV states". |
| C-118 | **weakened** | Multiplicity pattern confirmed k = 1..20; S3 commutator in Build T is 1.8e-15 at k = 20 (> 1e-15); cited SP-02 covers k ≤ 13 only. Say "to ≤ 2e-15". |
| C-119 | survives | Odd-k gap exceeds both even neighbours for every odd k = 3..19 (Build R and SP-03 identical gaps). |
| C-120 | survives | Algebra checked: Q² = (I − 2F + F²)/4 = Q; H = Σ(I−F) = 2ΣQ; min eig ≥ −1.6e-14, max ≤ 6 numerically for k ≤ 20. |
| C-121 | **weakened** | SP-03's own output gives separation 9.0e12 at k = 20 (< 1e13); Build R gives 7.2e13. Say "≥ 9e12". 50-digit counts confirmed independently for k = 3, 4, 6. |
| C-125 | survives (+ finding) | β = 1.8731 ± 0.1190, R² = 0.9880 recomputed two ways. Reading found: the note's "± 0.06" equals the **γ** standard error (0.0595), i.e. likely a mislabelled SE; R² = 0.999 is not reproduced by any reading tried. |
| C-126 | survives | β = 1.9636 ± 0.2678, R² = 0.9471. |
| C-127 | survives | Direct γ fit = (1+β)/2 to 2.2e-16 (TN table) and exactly (reproduced gaps). |
| C-129 | survives (incomplete) | Confirmed; `calc-eig-k-16.py` also uses `np` without importing numpy, and its comment says "> 1e-7" while the code uses 1e-5. |
| C-130 | survives | E1 text says exactly this; R5 recomputation: H_leg has min eig < 0 and no |E| < 1e-8 for k = 3..12, mirrored and raw. |
| C-131 | survives | E2 text confirmed; `spectra_data.csv` gap_num / Table I = 2.0000 for all ten rows. |
| C-132 | survives | Recomputed: γ = 0.8951 ± 0.0094 = (1+0.7902)/2; A = −0.2149 ± 0.0370; k→k+2 moves γ to 1.028 (14 SE). |
| C-133 | survives | E4 covers Table II dims, half-power q-integers, `6j_table_k4.json` (main.tex l.379–392). |
| C-134 | survives | main.tex l.175–177 states it; `results/minimal_k2_12.json` rank/ker = (k+1)², gap 1 − O(1e-15); R5 TV-projector traces 9, 16, 25, 49 at k = 2, 3, 4, 6 agree. |
| C-135 | survives (+ caveat) | Recomputed: vertices/edges/triangles → only α = −0.127 (D∞ = 0.466); basis dim correct → α = 0.155, D∞ = 0.3879; printed → α = 0.255, D∞ = 0.3898. But V = linear size (1, 2, 3) gives α = 1.03, D∞ = 0.3852 — another reading also lands near 0.388. `continuum.py` was absent when R5 started (added later, untracked); R5 `stats.py` reproduces it independently. |
| C-136 | survives (strengthen) | H_leg: no |E| < 1e-14 or < 1e-8 at k = 3; TV trace 16. Also Tr(P_leg) at k = 3 = −3.1495 ≠ 4, so v1's trace claim is false for its **own** operator too — the claim should cite that, not only the TV trace. |
| C-137 | survives | H_leg min eig −2.44 (k = 3) to −54.9 (k = 12): not PSD, so not a sum of commuting projectors. |
| C-141 | **weakened** | `sparse_csr_matrix_builder.py` (in 5 of 6 commits) *purports* to build the 2×2 refined matrix (`build_refined_hamiltonian(k, geometry='2x2')`), but is non-runnable (undefined `Quantum6jCalculator`, `generate_constrained_basis`, `vertices`, `basis_map`, `apply_vertex_projector`, `np`). Correct wording: "no runnable code"; no ARPACK call anywhere is true. |
| C-142 | **weakened** | Lists omit P7 (open at `cd9d7af`, closed in this run by C-104) and the non-caption part of P4 (open, human ruling). Statuses that are listed check out. |
| C-143 | survives | Citation (Turaev–Virelizier arXiv:1006.3501; Progress in Math. 322, 2017) consistent with the literature; already flagged single-source / theorem unpinned. |
| C-150 | survives | Standard Zenodo versioning behaviour; distinct concept DOIs consistent with the stored README. |
| C-151 | **weakened** | Zenodo (InvenioRDM) lets an owner share a record with "can edit"/"can manage" access, and such users can also edit and create new versions. Say "only the owner or an account the owner has granted edit/manage access". (Domain knowledge, not checkable offline.) |

Falsified: **C-116**. Weakened: **C-113, C-117, C-118, C-121, C-141, C-142, C-151**. Others survive, some with the
wording or citation notes above. Downstream text that repeats C-116 must change too: `research/GAP_REGISTER.md` G-T02
("it equals 2(k+1) at k = 16 only among k ≤ 20") and `research/rounds/round-2.md` l.10 ("2(k+1) only at k = 16").

---

## Per-claim detail

### C-101 — TN record metadata and file identity
Attack: hash and size mismatch; header mismatch.
```
md5sum "note 1.pdf"   -> 36c9a78f0a0d41fdb1b528a88517cbbd ; sha256 79eb752a835a71a9…c1c2 ; stat size 462134
```
p.1 render (`pdftoppm -r 150`): "Technical Note: High-Precision Spectral Analysis of the Local Edge-Flip Hamiltonian at
k = 16", "G. H. S. C. Research", "Addendum to Parent Paper (Zenodo DOI: 10.5281/zenodo.20395773) | June 2026",
"10.5281/zenodo.20524252". Publication date, version, concept DOI and `isSupplementTo` come only from the API fetch
(round-1), which R5 could not repeat offline. **Survives.**

### C-102 — CC BY 4.0
The PDF carries only "© 2026 G. H. S. C. Research" (p.2 footer); no licence text. The licence rests entirely on
`metadata.license.id`. CC BY 4.0 does permit unmodified redistribution with attribution. **Survives**, with the caveat that
the stored README should keep quoting the metadata as the only licence source.

### C-103 — legacy HEAD
```
git log --format='%h %ad | %s%n%b' --date=iso  ->
3d5890d 2026-06-01 18:11:43 +0200 | Upload files to "/"
Add additional code and results for k=16
git bundle list-heads legacy.bundle -> 3d5890d0be619a4ccccbb0b7a00733a7fdd3cf28 HEAD
```
The quoted message is the commit body; the subject is the Codeberg web-upload default. **Survives** (wording note).

### C-104 — v1 paper identity
`md5sum /tmp/r5legacy/paper.pdf` → `fb567c89fa133406d9a2ffccd43ea31c`; sha256 `d14e3e687fb0…e5743`; 3424777 bytes. The
Zenodo-side checksum is from the round-1 API fetch. **Survives.**

### C-110 — no Edge-Flip code for k < 16
`for c in $(git rev-list --all); do git ls-tree -r --name-only $c; done` — `calc-for-k-16.py`, `calc-eig-k-16.py`,
`k-16-cal-results.txt`, `eig-k-16.txt` appear only in `3d5890d`. `git grep -iE "flip|k_val|…"` over all commits: hits
only in those two scripts (and `k_values` in `figure_5_final_scaling.py`, the v1 vertex model). **Survives.**

### C-111 — Table 1 rows k = 3, 4, 6, 12 not reproduced
1. **Is the SP-01 patch faithful?** `re.subn(r"^k_val = 16$", …)` replaces the only functional definition; `theta`, the
   basis, the admissibility tests and `q_fact` length (2k+5) all key off `k_val`. The remaining "N=969"/"17" are print
   strings. Spins are `i/2.0` floats; halves are exact in binary, so `basis_map` lookups and `(a+b+c) % 1 == 0` are exact;
   odd k is handled (k = 3: N = 20 = C(6,3)). The `if z > k_val: break` only skips terms with z ≥ k+1, whose numerator
   contains [k+2] = 0; Build R has no break and agrees.
2. **Third implementation (Build R)**: zero modes (< 1e-7) 2, 8, 12, 24; gaps 0.381966, 0.090687, 0.051184, 0.016762
   (`variants.out`, row "legacy"), identical to SP-01 and SP-02.
3. **50 digits** (`structure.out`): k = 3: ker 2 (max |E| 9e-51), gap 0.381966011250105151795413165634 = (3−√5)/2
   to 30 digits, mult 2; k = 4: ker 8, gap 0.0906870888235905353902008679795, mult 3; k = 6: ker 12, gap
   0.0511836052332544343680093506746, mult 3. Smallest nonzero |E| equals the gap in each case: no hidden near-zero modes.
4. **Alternative readings** (`variants.py`, `variants.out`; each variant evaluated with thresholds 1e-12, 1e-7, 1e-5,
   1e-3, 1e-2, gap = ev[k+1] − ev[0] (the construction script), gap = ev[2(k+1)] − ev[0] (index at the "expected"
   doubled count, the k = 16 reading of `calc-eig-k-16.py`), second distinct level, gap/k, (ev[k+1]−ev[0])/k):

   | Reading | k = 3 (TN 8, 0.252313) | k = 4 (TN 10, 0.165412) | k = 6 (TN 14, 0.086431) |
   |---|---|---|---|
   | legacy | 2, 0.381966 | 8, 0.090687 | 12, 0.051184 |
   | any threshold 1e-12…1e-2 | unchanged | unchanged | unchanged |
   | ev[k+1]−ev0 (script line 121) | 0.763932 | 0 | 0 |
   | (ev[k+1]−ev0)/k ("Physical Gap (1/k)") | 0.254644 | 0 | 0 |
   | ev[2(k+1)]−ev0 | 5.618034 | 0.090687 | 0.051184 |
   | second level | 0.763932 | 0.267949 | 0.152241 |
   | q fixed at level 16, basis at k | 2, 0.652704 | 2, 0.407143 | 3, 0.254104 |
   | no √(d d′) weight | 1, 0.803102 | 4, 1.000000 | 4, 1.232675 |
   | weight d_a′ (non-symmetric) | 2, 0.402781 | 8, 0.152071 | 15, 0.208220 |
   | weight d_a d_a′ | 7, 7.266931 | 22, 6.324555 | 41, 4.288246 |
   | integer spins only | 2, 0.381966 (N = 5) | 8, 1.0 (N = 11) | 12, 0.585786 (N = 24) |
   | H = 3I + ΣF | 6, 0.381966 | 0 zero modes | 0 zero modes |
   | θ = π/(k+1) | singular (entries ~1e26+) | — | — |
   | θ = π/k, θ = 2π/(k+2) | complex √ (undefined) | — | — |

   Closest near-miss: the construction script's own "Physical Gap (1/k scaling)" at k = 3 is 0.2546 vs the note's 0.2523
   (1% off), and that reading gives 0 at k = 4, 6, 12. No reading reproduces any row; none gives zero-mode counts
   8, 10, 14, 26. Those counts are exactly 2(k+1) in every row of Table 1 (8, 10, 14, 26, 34), consistent with the
   column being filled from the formula rather than from a spectrum. Only k = 16 (34, 0.010145) reproduces.
   No other version of the script exists at any commit (C-110). **Survives.**

### C-112 — the operator definition
`calc-for-k-16.py` l.82–108: `H[i,i] += 3`; for each edge, `H[i,j] -= sqrt(d[2a] d[2a′]) * get_6j(b,c,a,b,c,a′)`
(cyclically). `get_6j` is the Racah formula with Δ-coefficients (Racah–Wigner normalisation) at θ = π/(k+2).
N = 20, 35, 84, 455, 969 = C(k+3,3) (Build R). Cited line range "75–110" brackets this. **Survives.**

### C-113 — involutions, not projectors
`structure.out` (Build R): ‖F²−I‖_max ≤ 2.2e-16 and min_x ‖F_x²−F_x‖_max = 2.00 for all k = 1..20.
`tvtorus_checks_a.out` (Build T, the SP-02 build): 
```
k:        14       15       16       17       18       19       20
inv_err 5.11e-15 5.34e-15 7.99e-15 8.90e-15 1.20e-14 1.53e-14 2.00e-14
```
The cited source (SP-02 `run.out`) stops at k = 13. **Weakened**: "F_x² = I to ≤ 2e-14 in float64 (≤ 3e-16 when entries
are computed at 40 digits) for k = 1..20"; cite R5 outputs for k = 14..20.

### C-114 — non-commuting flips
Build R min pairwise ‖[F_x,F_y]‖_max: 1.414 (k=2) … 1.159 (k=20); 0 at k = 1. Build T k = 14..20: 1.176 … 1.159.
All three pairs are equal by S3 symmetry. **Survives**; cite R5 outputs for k > 13.

### C-115 — [F, P_min] ≠ 0 for k ≥ 3
`tvtorus_checks_b.out`: max ‖[F_x,P]‖_max = 0 (k=1), 5.55e-16 (k=2), 4.35e-1 (3), 3.54e-1 (4), 3.45e-1 (6). P is
symmetric (≤ 1.7e-16) and idempotent (≤ 1.6e-15). Matches SP-02. **Survives.**

### C-116 — kernel dimensions — FALSIFIED (second half)
`structure.out` (Build R; eig count and SVD count agree):
```
k     1 2 3 4  5 6  7 8  9 10 11 12 13 14 15 16 17 18 19 20
ker   1 4 2 8  3 12 4 16 5 23 6  24 8  30 8  34 9  39 11 40
2k+2  4 6 8 10 12 14 16 18 20 22 24 26 28 30 32 34 36 38 40 42
```
k = 14: ker = 30 = 2(14+1), separation 9.36e13 (Build R), 3.8e13 (SP-03). SP-03's own `run.out` already prints
`14 680 30 30 None sep=3.8e+13`. The list is right; "equals 2(k+1) at k = 16 and at no other k ≤ 20" is false
(k = 14 and k = 16). **Falsified.** Correct statement: "equals 2(k+1) only at k = 14 and k = 16 among k ≤ 20".

### C-117 — ker H_TN vs im P_min
`intersection.py` / `.out`: singular values of (I−P)K, K an orthonormal kernel basis:
```
k=2 ker 4 : 6e-16 8e-16 1e-15 | 1.000                     -> dim(ker ∩ im P) = 3
k=3 ker 2 : 5e-16 | 0.727                                  -> 1
k=4 ker 8 : 4 × ~1e-15 | 0.707 1 1 1                       -> 4
k=5 ker 3 : 1e-15 | 0.700 0.863                            -> 1
k=6 ker 12: 3 × ~2e-15 | 0.293 … 1                         -> 3
k=8 ker 16: 3 × ~2.5e-15 | 0.323 … 1                       -> 3
```
"Not contained" is true (largest residual ≥ 0.72), but at every k tested some zero modes **are** TV states. (SP-02's
field `dim_kernel_cap_TVimage` is rank(PK), which is not the intersection dimension.) **Weakened**: "ker H_TN is not
contained in im P_min for 2 ≤ k ≤ 13; only a subspace of it (dimension 3, 1, 4, 1, 3, 3 at k = 2, 3, 4, 5, 6, 8) lies in
the TV state space."

### C-118 — multiplicity and S3
Multiplicity (Build R and SP-03): 3 at k = 1 and every even k, 2 at every odd k ≥ 3, k ≤ 20. S3 commutator: Build R
≤ 8.9e-16 (k ≤ 20); Build T 8.9e-16 for k = 14..19, **1.8e-15 at k = 20**. **Weakened**: "to ≤ 2e-15".

### C-119 — parity alternation
Gaps (Build R = SP-03): odd k 0.381966, 0.198062, 0.120615, 0.081014, 0.058116, 0.043705, 0.034054, 0.027277, 0.022338;
even neighbours all smaller (e.g. k = 19: 0.022338 > 0.008219, 0.006793). **Survives.**

### C-120 — PSD structure
Proof: F = Fᵀ, F² = I ⇒ Q = (I−F)/2 has Q² = (I − 2F + I)/4 = Q, Qᵀ = Q; 3I − ΣF = Σ(I−F) = 2ΣQ ⪰ 0 and ⪯ 6I; Hx = 0 ⇔
Σ‖Q_x x‖² = 0 ⇔ F_x x = x ∀x. Numerically min eig ≥ −1.6e-14, max eig ≤ 6.000000 for k ≤ 20 (`structure.out`).
`math/proofs/M-012.md` exists. **Survives.**

### C-121 — threshold robustness
SP-03 separation (smallest nonzero sv / largest "zero" sv): 6.3e13 (k=10), 1.4e13 (k=18), **9.0e12 (k=20)**; k = 1 has no
nonzero zero sv (ratio meaningless). Build R: minimum 7.18e13 (k = 20). 50-digit counts: SP-03 k ≤ 8; R5 independently
k = 3, 4, 6 (2, 8, 12). **Weakened**: "≥ 9e12 (cited float64 build)".

### C-125 — OLS on the note's Table 1
`stats.py`: closed-form OLS and `scipy.stats.linregress` agree: β = 1.8731 ± 0.1190, R² = 0.9880. Alternative readings:

| Reading | β ± SE | R² |
|---|---|---|
| natural log or log10 | 1.873 ± 0.119 | 0.9880 |
| drop k = 16 | 1.689 ± 0.054 | 0.9979 |
| drop k = 12 | 1.946 ± 0.119 | 0.9926 |
| log(k+2) | 2.439 ± 0.105 | 0.9944 |
| NLS on linear scale | 1.600 ± 0.074 | 0.9976 (linear) |
| γ = (1+β)/2 | 1.4366 ± **0.0595** | — |

The note's "± 0.06" equals the SE of γ (0.0595), not of β, and its "γ = 1.44 ± 0.03" is that value halved again: a
plausible mislabelling. No reading gives both β ≈ 1.88 and R² = 0.999. **Survives**; recommend adding the SE observation.

### C-126 — OLS on reproduced gaps
β = 1.9636 ± 0.2678, R² = 0.9471 (both methods). **Survives.**

### C-127 — γ identity
Direct γ fit 1.436566163492767 vs (1+β)/2 1.436566163492767, |diff| 2.2e-16; reproduced data diff 0. **Survives.**

### C-129 — the k = 16 output files
`k-16-cal-results.txt`: "Numerical Spectral Gap: 0.0000000000" = `evals[k_val+1] - evals[0]` (l.121);
`eig-k-16.txt`: first index with eval > 1e-5 is 34, gap 0.0101453192. `calc-eig-k-16.py` uses `evals`, `k_val` and
also `np` without defining or importing them; its comment says "greater than 1e-7" but the code uses 1e-5.
**Survives** (add `np` for completeness).

### C-130 — E1
main.tex l.296–325 states non-idempotence, negative eigenvalues and no zero modes for k = 3..12. `v1_checks.out`:
min Re E from −2.44 (k = 3) to −54.87 (k = 12); no |E| < 1e-8 for any k, mirrored or raw. **Survives.**

### C-131 — E2
main.tex l.330–343. `v1_checks.py`: `spectra_data.csv` gap_num / v1 Table I = 0.81458980 / 0.40729490 = 2.0000 … for
all ten rows. **Survives.**

### C-132 — E3
`e3_checks.out` from v1 Table I: β = 0.7902 ± 0.0189, γ = 0.8951 ± 0.0094 = (1+β)/2; A + Bk^−b: A = −0.2149 ± 0.0370;
k → k+2 (Δ_phys = Δ/(k+2), Λ = (k+2)⁻²): γ = 1.0278, a shift of 14.0 SE (31.6 SE if only Λ changes). Matches
`values.tex` (`\valGammaKplusTwo` 1.028, `\valLegacyThreeParamA` −0.2149). **Survives.**

### C-133 — E4
main.tex l.379–392 covers the Table II dimensions, `q_int` at π/(2k+4), and the four entries of `6j_table_k4.json`.
**Survives.**

### C-134 — Main Result
main.tex l.175–177; `results/minimal_k2_12.json` k = 2..12: rank = ker_dim = (k+1)², gap 1 − O(3e-15).
Independent: TV-projector traces 9, 16, 25, 49 at k = 2, 3, 4, 6 (`tvtorus_checks_b.out`). **Survives.**

### C-135 — v1 continuum interpolation
`stats.py` (sign-change scan over α ∈ ±[1e-4, 10] plus brentq; the spurious α ≈ 0 roots are the 0/0 degeneracy):

| Reading of V | α | D∞ |
|---|---|---|
| vertices (1, 4, 6) | −0.127 only | 0.466 |
| edges (3, 12, 18) / triangles (2, 8, 12) | −0.127 only | 0.466 |
| √vertices | −0.255 only | 0.466 |
| Lx+Ly (2, 4, 5) | −0.037 only | 0.841 |
| basis dim, correct (20, 5600, 288000) | 0.155 | 0.3879 |
| basis dim, printed (20, 1152, 39304) | 0.255 | 0.3898 |
| log(basis dim), correct | 0.114 | 0.3075 |
| linear size max(Lx, Ly) (1, 2, 3) | 1.031 | **0.3852** |

Three points, three parameters: zero residual dof under every reading. The claim's statements are each correct, but
a reading not mentioned (V = linear size) also gives α > 0 and D∞ ≈ 0.385, so the paper must not imply that only the
basis-dimension reading recovers ≈ 0.388. Also, SP-04's `continuum.py` was missing when R5 started (`run.py` hard-codes NaN and says "see continuum.py
output"); it has since appeared untracked. R5's `stats.py` reproduces the numbers independently. **Survives** with that
caveat.

### C-136 — v1 §III.D at k = 3
v1 p.4 (rendered): "Exactly 4 eigenvalues with magnitude < 10⁻¹⁴ (matches k+1)"; "Tr(P_v) = k+1 satisfied to machine
precision". `v1_checks.out` k = 3: H_leg has 0 eigenvalues with |E| < 1e-14 and 0 with |E| < 1e-8 (min |E| 0.039);
**Tr(P_leg) = −3.1495** (raw and mirrored); TV projector trace 16. The claim's argument uses the TV trace, but v1's
statement is about its own P_v; the stronger refutation is that P_leg's own trace is −3.15. **Survives**; add Tr(P_leg).

### C-137 — v1 §III.E premise
v1 p.4: "a sum of commuting projectors, with eigenvalues strictly bounded by [0, V]". H_leg min eigenvalue −2.44 (k = 3)
… −54.87 (k = 12). **Survives.**

### C-141 — no lattice / ARPACK code
`git grep -iE "arpack|eigsh|scipy.sparse.linalg"` over all commits: no hit. But `sparse_csr_matrix_builder.py` (every
commit except fceb833) defines `build_refined_hamiltonian(k, geometry='2x2')` with comment "For 2x2: E=12,
V=4" and builds a CSR matrix; it cannot run (undefined `Quantum6jCalculator`, `generate_constrained_basis`, `vertices`,
`basis_map`, `apply_vertex_projector`, `np`). **Weakened**: "No commit contains runnable code that builds the 2×2 or 3×2
matrices (only a non-runnable stub, `sparse_csr_matrix_builder.py`), and none calls ARPACK."

### C-142 — referee items status
`review/PRL_REVIEW.md` §5 confirms P8, C1, C2, C4 and the P4 caption fixed; P1 title unchanged, Vidal sentence still at
main.tex l.240 (P5), `\valZenodoConceptDOI` placeholder (P11), `assume_symmetric=True` default (P10) all still open.
The claim omits P7 (open at `cd9d7af`, closed in this run by C-104) and P4 beyond the caption (open, a human ruling).
**Weakened**: add both.

### C-143 — TV = RT(Z(C))
Consistent with the standard literature (Turaev–Virelizier arXiv:1006.3501; their 2017 monograph, Progress in
Mathematics 322; also Balsam–Kirillov). Already marked single-source with theorem number unpinned. **Survives.**

### C-150 — Zenodo versioning
Consistent with Zenodo's documented behaviour and with the stored README (concept DOI 20524251 for 20524252).
**Survives.**

### C-151 — who can create a new version
Since Zenodo moved to InvenioRDM, an owner can share a record with "can edit" or "can manage" access, and those users
can edit the record and create new versions. "Only the owner" is too strong. **Weakened** (domain knowledge, not
verifiable offline): "only the owner, or an account the owner has given edit/manage access".

## Files (research/spikes/sp05_r5_checks/)
- `variants.py` → `variants.out`, `variants.json`: Build R + 10 alternative constructions × gap/threshold readings (C-111).
- `structure.py` → `structure.out`, `structure.json`: Build R k = 1..20 structure, kernel, SVD separation, gap; 50-digit
  eigenvalues k = 3, 4, 6 (C-113, C-114, C-116, C-118..C-121).
- `tvtorus_checks.py` → `tvtorus_checks_a.out` (Build T k = 14..20), `tvtorus_checks_b.out` ([F,P], kernel vs im P).
- `intersection.py` → `intersection.out`: dim(ker H_TN ∩ im P_min) (C-117).
- `stats.py` → `stats.out`: OLS and alternative readings (C-125..C-127), continuum readings (C-135).
- `e3_checks.py` → `e3_checks.out` (C-132); `v1_checks.py` → `v1_checks.out` (C-130, C-131, C-136, C-137).

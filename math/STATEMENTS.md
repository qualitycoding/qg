# Mathematical statements (M-###)

Notation: math/NOTATION.md. Evidence classes per Rule 7. "Current" = at plan freeze.

| ID | Statement (with hypotheses) | Current | Target | Depends on | Manuscript wording |
|---|---|---|---|---|---|
| M-001 | Let P ∈ ℝ^{N×N} with P = Pᵀ and P² = P, rank r with 0 < r < N. Then spec(P) ⊂ {0,1}; H = I − P is positive semidefinite with eigenvalue 0 of multiplicity r and eigenvalue 1 of multiplicity N − r; in particular gap(H) = 1 exactly. | proved | proved | — | Lemma 1 |
| M-002 | Let P_1,…,P_V be pairwise commuting real symmetric idempotents on ℝ^N and H = Σ_v (I − P_v). Then spec(H) ⊂ {0,1,…,V}, ker H = im(∏_v P_v), and if H has at least two distinct eigenvalues then gap(H) ∈ {1,…,V}; if moreover ker H ≠ 0, gap(H) equals the spacing between the two lowest levels. | proved | proved | M-001 | Lemma 2 |
| M-003 | (Counting, SU(2)_k.) For SU(2)_k, let Γ be a finite connected graph, all of whose F vertices are trivalent (loops and multi-edges allowed), and call an edge-labelling by L_k admissible if the three labels at every vertex form an admissible triple. Then #admissible labellings = Σ_{j∈L_k} S_{0j}^{−F}. For the dual graph of a torus triangulation T (so the count is N_T = dim 𝓗_T): T_min (F=2) gives C(k+3,3) = (k+1)(k+2)(k+3)/6; T_{2×2} at k=3 gives 5600; T_{3×2} at k=3 gives 288000. | proved | proved | C-009 (Verlinde formula for SU(2)_k, cited Ver88) | Proposition 1 |
| M-004 | dim 𝓗_TV(T²) = (k+1)² for SU(2)_k with label set L_k (all spins). | numerically-supported (k=2..4, C-001/C-011) | cited (TV92/Rob95/BK10 locators pinned in S-002) | C-001 | Cited fact with reference; numerical confirmation reported as Observation |
| M-005 | P_T (staircase) is a real symmetric idempotent of rank (k+1)² within τ_num for T_min (k=2..12), T_{2×1} (k=1,2) and T_{2×2} (k=1); ∏_v P_v (TV-normalised tents) is a real symmetric idempotent of rank (k+1)² within τ_num for T_{2×2} (k=1,2,3) and T_{3×3} (k=1); on T_{2×2} (k=1) the two agree up to a diagonal ±1 gauge. (Optional extensions T_{2×2} k=4, T_{3×2} k=3 per D-006.) | numerically-supported (T_min k=2..12 via spike S-07; lattices subset, C-011, C-025) | numerically-supported (full set, S-006/S-008/S-009) | M-004, D-003, D-004 | Observation 1 (numerical, with error bounds) |
| M-006 | For k = 3,…,12, P_leg is not idempotent (‖P_leg² − P_leg‖_max ≥ 1) and H_leg has at least one negative eigenvalue and no eigenvalue in [−1e-8, 1e-8]. | numerically-supported (C-006) | numerically-supported | — | Erratum statement E1 (numerical) |
| M-007 | For k = 2,…,12: spec(H_min) = {0 (mult (k+1)²), 1 (mult C(k+3,3) − (k+1)²)} within τ_num; hence, for each k = 2,…,12, the minimal-torus gap is exactly 1 (the same value for every computed k). | numerically-supported (k=2..12 via spike S-07 + M-001) | numerically-supported (k=2..12, production runs S-009), with M-001 giving exactness once P is a projector | M-001, M-003, M-005 | Main Result (numerical + Lemma 1) |
| M-008 | The q-6j symbols defined in NOTATION satisfy: tetrahedral symmetry; orthogonality Σ_x d_x d_f {a b x; c d f}{a b x; c d g} = δ_fg for admissible data; {a b c; 0 c b} = (−1)^{a+b+c}/√(d_b d_c); D² = (k+2)/(2 sin²(π/(k+2))). | numerically-supported (C-004, C-022, C-023) | cited (KR89/CFS95 locators, S-002) + numerically-supported | C-004 | Cited facts (Methods) |
| M-009 | (Legacy scaling identity.) If Δ_phys(k) := Δ_num(k)/k and Λ(k) := k⁻², then for positive data with k_i not all equal, both fits over the same points with the same weights (e.g. both unweighted), with intercept, one log base per fit, the least-squares slope γ of log Δ_phys vs log Λ equals (1 + β)/2, where −β is the least-squares slope of log Δ_num vs log k over the same points. Hence γ carries no information beyond β and the chosen definitions. | proved | proved | — | Erratum statement E3 |
| M-010 | (Operator identification.) For k ∈ {3,4,6,12,16}, the matrix H assembled by legacy `calc-for-k-16.py` (run with `k_val = k`, basis order as in the script) equals 3I − F_a − F_b − F_c built from `tvtorus.qgroup.SU2k(k)` (NOTATION) up to basis permutation, with max entrywise difference ≤ 1e-12. | numerically-supported (spectra agree ≤ 2e-14, SP-02) | numerically-supported (entrywise, T-203) | C-112 | Methods sentence (E5): "the note's code builds H_TN = …" |
| M-011 | For every k ≥ 1 and x ∈ {a,b,c}, F_x is a real symmetric matrix with F_x² = I (an orthogonal involution); its eigenvalues are ±1, and F_x is not idempotent unless F_x = I. | numerically-supported (k = 1..20, error ≤ 1e-14, SP-02) + written proof `math/proofs/M-011.md` relying on q-6j orthogonality and tetrahedral symmetry (M-008) | proved if M-008 reaches `cited` (D-111); otherwise numerically-supported for k = 1..20 with the proof given as a remark | M-008 | Lemma 3 (if proved) or Observation 3 (k = 1..20) |
| M-012 | Let F_1, F_2, F_3 be real symmetric involutions on ℝ^N and H = 3I − F_1 − F_2 − F_3. Then Q_i = (I − F_i)/2 are orthogonal projectors, H = 2(Q_1+Q_2+Q_3), H is positive semidefinite with spec(H) ⊂ [0, 6], and ker H = ∩_i ker Q_i = {v : F_i v = v for i = 1,2,3}. | proved (`math/proofs/M-012.md`, review pending) | proved | — | Lemma 4 |
| M-013 | (Non-commutation.) For 2 ≤ k ≤ 20 the F_x do not pairwise commute (max entry of [F_x,F_y] ≥ 1); for 3 ≤ k ≤ 13 no F_x commutes with P_min (max entry of [F_x,P_min] ≥ 0.2); at k = 1 all commute, at k = 2 the F_x commute with P_min. | numerically-supported (SP-02 to k = 13 for P_min) | numerically-supported (k = 1..20 for [F_x,F_y]; k = 1..13 for P_min; production T-201, T-202) | M-005 | Observation 4 |
| M-014 | (Kernel dimension.) z(k) for k = 1..20 is 1, 4, 2, 8, 3, 12, 4, 16, 5, 23, 6, 24, 8, 30, 8, 34, 9, 39, 11, 40. In particular z(k) = 2(k+1) for k ∈ {14, 16} and for no other k ≤ 20, and z(16) = 34 ≠ (k+1)² = 289. | numerically-supported (SP-03; separation ≥ 9e12; 50-digit agreement k ≤ 8; R5 independent rebuild) | numerically-supported (production T-210, values generated, not frozen; D-110) | M-012 | Observation 5 + Table (E5) |
| M-015 | (Zero modes are not TV states.) For 2 ≤ k ≤ 13, ker H_TN ⊄ im P_min; part of the kernel lies in im P_min (dim(ker H_TN ∩ im P_min) = 3, 1, 4, 1, 3 at k = 2..6, R5), so the statement is that not all zero modes are TV states. | numerically-supported (SP-02: max ‖P_min K − K‖ ≥ 0.25) | numerically-supported (T-211, with dim(ker H_TN ∩ im P_min) recorded) | M-005, M-014 | Observation 6 (E5) |
| M-016 | (Interpretation.) An F-move relates the labelling bases of two different triangulations; using it as an operator on one label space presupposes an identification of the two triangulations that the note does not specify, and the resulting H_TN is not a constraint operator of the TV model. | heuristic (C-122, C-123) | heuristic | M-011, M-013, M-015 | Remark (E5) |
| M-017 | (v1 continuum interpolation.) Let D_1 > D_2 > D_3 > 0 be given at V = (1, 4, 6) and consider D(V) = D_∞ + c V^{−α}. For α > 0 the ratio r(α) = (1 − 4^{−α})/(1 − 6^{−α}) is strictly increasing with r(0+) = ln 4/ln 6 and r(∞) = 1, so a solution with α > 0 exists iff (D_1 − D_2)/(D_1 − D_3) ∈ (ln 4/ln 6, 1), and then it is unique and fits the three points exactly (zero residual degrees of freedom). For v1's Table II values (0.4073, 0.3960, 0.3923) the ratio is 0.7533 < ln 4/ln 6 = 0.7737, so no solution with α > 0 exists for V = vertices (or edges, which are in the same ratios). | proved (`math/proofs/M-017.md`, review pending) + numerically-supported (SP-04) | proved | — | Lemma 5 (E7) |
| M-018 | (Gap structure.) gap_TN(k) for k = 1..20 has multiplicity 3 for even k and for k = 1, and 2 for odd k ≥ 3; for odd k with 3 ≤ k ≤ 19, gap_TN(k) > max(gap_TN(k−1), gap_TN(k+1)). | numerically-supported (SP-03) | numerically-supported (T-212, T-226) | M-012 | Observation 7 (E6) |

Conjectures (exploration, see math/EXPLORATION.md): X-001.

## Dependency graph (acyclic; checked)
```
M-002 → M-001
M-005 → M-004
M-007 → M-001, M-003, M-005
M-003, M-004, M-006, M-008, M-009: no M-dependencies
M-011 → M-008
M-013 → M-005
M-014 → M-012
M-015 → M-005, M-014
M-016 → M-011, M-013, M-015
M-018 → M-012
M-010, M-012, M-017: no M-dependencies
```
Topological order: M-001, M-003, M-004, M-006, M-008, M-009, M-010, M-012, M-017, M-002, M-005, M-007, M-011, M-013, M-014, M-018, M-015, M-016. No cycles (checked by `tools/check_statements_dag.py`, this run).

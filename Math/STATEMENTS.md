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
| M-010 | For every integer k ≥ 2: spec(I − P_{T_min}) = {0 (mult (k+1)²), 1 (mult C(k+3,3) − (k+1)²)}, P_{T_min} being the exact staircase operator of D-003 at level k; hence the minimal-torus gap is exactly 1. | — (added 2026-12-26, after the plan freeze) | proved | M-001, M-003 | none yet |
| M-011 | Let k ≥ 1 and let N be a finite Δ-complex whose realisation \|N\| is PL homeomorphic to the torus T². Then the exact Turaev–Viro cylinder operator A_N = Z(C) of SU(2)_k, C any Δ-complex structure on N×[0,1] with both ends identified with N by the identity, does not depend on C and is a real symmetric idempotent of rank (k+1)². Here Z(C)(x) = Σ ∏_{boundary vertices} D⁻¹ ∏_{interior vertices} D⁻² ∏_{boundary edges} v ∏_{interior edges} v² ∏_{tetrahedra} τ, the sum over the labels n = 0,…,k (n = 2j) of the interior edges, admissible on every triangle, x a labelling of the boundary edges; d_n = [n+1], v_n = iⁿ√d_n, D² = Σ_n d_n², τ = i^{−(sum of the six labels)} {6j}, the q-6j symbol of NOTATION. (This is not the D-003 formula P_T; nothing is claimed about P_T here.) | — (added 2026-12-26, after the plan freeze) | proved | — | none yet |

Conjectures (exploration, see math/EXPLORATION.md): X-001.

## Dependency graph (acyclic; checked)
```
M-002 → M-001
M-005 → M-004
M-007 → M-001, M-003, M-005
M-010 → M-001, M-003
M-003, M-004, M-006, M-008, M-009, M-011: no M-dependencies
```
Topological order: M-001, M-003, M-004, M-006, M-008, M-009, M-011, M-002, M-005, M-007, M-010. No cycles.

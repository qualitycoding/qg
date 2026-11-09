# Notation and conventions (binding for all artifacts)

| Symbol | Meaning / convention |
|---|---|
| k | Level, integer k ≥ 1. |
| q | q = e^{iπ/(k+2)}. |
| [n] | Quantum integer [n] = (qⁿ − q⁻ⁿ)/(q − q⁻¹) = sin(nπ/(k+2)) / sin(π/(k+2)). **Never** half powers of this q. [k+2] = 0. |
| [n]! | [1][2]…[n], [0]! = 1. |
| L_k | Label set {0, 1/2, 1, …, k/2} (all spins, half-integers included). |
| (a,b,c) admissible | \|a−b\| ≤ c ≤ a+b, a+b+c ∈ ℤ, a+b+c ≤ k. |
| d_j | Quantum dimension d_j = [2j+1] > 0. |
| w_j | TV edge weight, w_j² = (−1)^{2j} d_j; w_j = √((−1)^{2j} d_j) ∈ ℝ₊ ∪ iℝ₊ (principal branch). |
| D | Total quantum dimension, D² = Σ_{j∈L_k} d_j² = (k+2)/(2 sin²(π/(k+2))). |
| S_{ab} | Modular S-matrix of SU(2)_k for **spins** a, b ∈ L_k: S_{ab} = √(2/(k+2)) sin((2a+1)(2b+1)π/(k+2)); in code (twice-spin labels n_a = 2a) this is √(2/(k+2)) sin((n_a+1)(n_b+1)π/(k+2)). Real, symmetric, orthogonal. |
| Δ(a,b,c) | √([a+b−c]! [a−b+c]! [−a+b+c]! / [a+b+c+1]!). |
| {j1 j2 j3; j4 j5 j6} | Racah–Wigner q-6j symbol (q-Racah formula; triads (j1,j2,j3),(j1,j5,j6),(j4,j2,j6),(j4,j5,j3)); tetrahedrally symmetric; zero unless all four triads admissible. |
| Tet [0,1,2,3] | Tetrahedron with ordered vertices; its 6j is {e01 e12 e02; e23 e03 e13}. TV tetrahedron factor: i^{−2Σe}·{…}. |
| T_min | One-vertex torus Δ-complex: triangles U (01=a, 12=b, 02=c) and L (01=b, 12=a, 02=c). F = 2 triangles, E = 3 edges, V = 1 vertex. |
| T_{Lx×Ly} | Torus lattice with vertices (x,y) mod (Lx,Ly); edges h:(x,y)→(x+1,y), v:(x,y)→(x,y+1), d:(x,y)→(x+1,y+1); triangles [(x,y),(x+1,y),(x+1,y+1)] and [(x,y),(x,y+1),(x+1,y+1)]. F = 2LxLy, E = 3LxLy, V = LxLy. |
| 𝓗_T | Span of admissible labellings of triangulation T (all triangles admissible); orthonormal basis |ℓ⟩; N_T = dim 𝓗_T. |
| P_T | TV cylinder projector: amplitude of the staircase triangulation of T×[0,1] (D-003). |
| 𝓗_TV(T²) | TV state space of the torus, realised on any triangulation T as im P_T ⊂ 𝓗_T; its dimension is independent of T. |
| v, v′ | In T×[0,1]: v is a vertex of the bottom copy T×{0}, v′ the corresponding vertex of the top copy T×{1}. |
| P_v | Local TV vertex projector at vertex v (tent amplitude, D-004). |
| H_min | I − P_{T_min} on 𝓗_{T_min}. |
| H_loc | Σ_v (I − P_v) on 𝓗_T. |
| P_leg, H_leg | Legacy operator: (P_leg)_{αβ} = √(d_a d_b d_c d_{a'} d_{b'} d_{c'})/D · {a b c; a' b' c'} with upper-triangle symmetrisation as in legacy figure_4_breathing_mode.py; H_leg = I − P_leg. |
| Θ | Theta graph: two trivalent vertices joined by three edges; the dual graph of T_min. Its admissible labellings (a,b,c) are the basis of 𝓗_{T_min}. (This run, A-127.) |
| F_a, F_b, F_c | Technical note's single-edge "flip" operators on 𝓗_{T_min}: (F_a)_{(a,b,c),(a',b,c)} = √(d_a d_{a'}) {b c a; b c a'}, zero unless both triples are admissible; F_b, F_c likewise with the kept pair (a,c), (a,b) in that order (legacy `calc-for-k-16.py`, C-112). |
| H_TN | Technical note's operator H_TN = 3I − F_a − F_b − F_c on 𝓗_{T_min}. Called "Edge-Flip Hamiltonian" in the note; this project never calls it a Hamiltonian constraint. |
| Q_x | Q_x = (I − F_x)/2, x ∈ {a,b,c}. |
| P_min | P_{T_min}, the TV cylinder projector on 𝓗_{T_min} (= P_T for T = T_min). |
| D_c | Diagonal sign matrix on 𝓗_{T_min}: (D_c)_{(a,b,c),(a,b,c)} = (−1)^{⌊c⌋} for the spin c of edge c (twice-spin n_c: (−1)^{⌊n_c/2⌋}). "D_c convention": F_x ↦ D_c F_x D_c. (Run v1tn, R-120.) |
| z(k) | dim ker H_TN at level k, counted as the number of singular values of [I−F_a; I−F_b; I−F_c] below τ_ker = 1e-8, accepted only if the smallest singular value above τ_ker exceeds the largest below it by a factor ≥ 1e6 (D-110). |
| gap_TN(k) | Smallest eigenvalue of H_TN greater than τ_deg (H_TN ≥ 0, M-012), with its multiplicity counted within 1e-9. |
| gap(H) | Smallest eigenvalue of H strictly greater than λ_min(H) + τ_deg, with τ_deg = 1e-8. |
| τ_num | Numerical tolerance for identities in binary64: 1e-10 absolute on matrix entries unless a test states otherwise. |

Units: no physical units are used. Λ is never assigned a numerical value; any Λ–k relation appears only as a heuristic remark (C-016).

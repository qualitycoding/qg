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
| P_T | TV cylinder operator: amplitude of the staircase triangulation of T×[0,1] (D-003). Called a projector only for the triangulations used here, T_min and T_{Lx×Ly}; it is **not** a projector on every triangulated torus (counterexample: T_min with one triangle split 1→3, `results/ambient_general_T.json`). |
| 𝓗_TV(T²) | TV state space of the torus: the image in 𝓗_T of the TV cylinder operator of T×[0,1]; its dimension is independent of T. For T = T_min and T = T_{Lx×Ly} it is realised here as im P_T ⊂ 𝓗_T; this realisation does not extend to an arbitrary triangulation T (see P_T). |
| v, v′ | In T×[0,1]: v is a vertex of the bottom copy T×{0}, v′ the corresponding vertex of the top copy T×{1}. |
| P_v | Local TV vertex projector at vertex v (tent amplitude, D-004). |
| H_min | I − P_{T_min} on 𝓗_{T_min}. |
| H_loc | Σ_v (I − P_v) on 𝓗_T. |
| P_leg, H_leg | Legacy operator: (P_leg)_{αβ} = √(d_a d_b d_c d_{a'} d_{b'} d_{c'})/D · {a b c; a' b' c'} with upper-triangle symmetrisation as in legacy figure_4_breathing_mode.py; H_leg = I − P_leg. |
| gap(H) | Smallest eigenvalue of H strictly greater than λ_min(H) + τ_deg, with τ_deg = 1e-8. |
| τ_num | Numerical tolerance for identities in binary64: 1e-10 absolute on matrix entries unless a test states otherwise. |

Units: no physical units are used. Λ is never assigned a numerical value; any Λ–k relation appears only as a heuristic remark (C-016).

import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Basic

open Finset BigOperators

/-- Abstract Verlinde counting (manuscript Proposition prop:counting / math/proofs/M-003.md).

The general counting formula N_T = sum_m S_{0m}^{-F} is proved in M-003 from five
hypotheses on the SU(2)_k fusion rules and modular S-matrix: (H1) fusion
multiplicities are {0,1}-valued with N_{ab}^c = 1 iff (a,b,c) is admissible;
(H2) total symmetry; (H3) the Verlinde formula N_{abc} = sum_m S_{am}S_{bm}S_{cm}/S_{0m};
(H4) S real, symmetric, orthogonal with S_{0m} > 0; (H5) the dual graph is connected
and trivalent. This file packages those hypotheses as a Lean structure and proves
the algebraic heart of the argument: the edge factorisation/collapse step, which
converts the vertex-inserted sum over labellings into a product of Kronecker deltas
over edges. The full graph assembly (connectedness forcing a single m, products over
edge orbits) is TODO. -/

namespace VerlindeCounting

/-- The abstract data of a self-dual, Verlinde-diagonalisable fusion ring with a
real orthogonal S-matrix (hypotheses H1-H4 of M-003). -/
structure FusionData where
  /-- Label set (finite). -/
  Label : Type
  /-- Finiteness of the label set. -/
  instFintype : Fintype Label
  /-- The vacuum label. -/
  vac : Label
  /-- Modular S-matrix (real, symmetric, orthogonal). -/
  S : Label → Label → ℝ
  /-- Fusion multiplicities (totally symmetric, {0,1}-valued). -/
  N : Label → Label → Label → ℝ
  /-- S is symmetric. -/
  S_symm : ∀ a b, S a b = S b a
  /-- Orthogonality: rows of S are orthonormal. -/
  S_ortho : ∀ m n, ∑ a, S a m * S a n = if m = n then 1 else 0
  /-- The vacuum row is nonvanishing (S_{0m} > 0 in the application). -/
  S_vac_ne : ∀ m, S vac m ≠ 0
  /-- Verlinde formula (H3). -/
  verlinde : ∀ a b c, N a b c = ∑ m, S a m * S b m * S c m / S vac m
  /-- Fusion multiplicities are {0,1}-valued (H1). -/
  N_bool : ∀ a b c, N a b c = 0 ∨ N a b c = 1
  /-- Total symmetry of N (H2). -/
  N_symm : ∀ a b c, N a b c = N b a c

attribute [instance] FusionData.instFintype

variable (D : FusionData)

open FusionData

/-- The edge collapse: summing a fusion label over an edge with endpoint colours
m, n gives the Kronecker delta. This is the per-edge content of the M-003
factorisation `prod_e sum_a S_{a m_v} S_{a m_w} = prod_e delta_{m_v m_w}`. -/
theorem edge_collapse (m n : D.Label) :
    ∑ a, S D a m * S D a n = if m = n then 1 else 0 :=
  S_ortho D m n

/-- The vacuum-row normalisation forced by orthogonality: sum_m S_{0m}^2 = 1
(the m = n = vac case of orthogonality). -/
theorem vacuum_row_norm : ∑ m, S D (vac D) m * S D (vac D) m = 1 := by
  rw [S_ortho]
  exact if_pos rfl

/-- The theta-graph collapse (F = 2 case of the M-003 argument). With independent
Verlinde summation variables m, m' at the two vertices, expanding the product of
admissibility factors and summing over the three edge labels x, y, z factorises the
sum into a product of three edge-collapse factors; orthogonality then forces m = m',
leaving sum_m S_{0m}^{-2}. This is the full algebraic content of the F = 2 case;
the general F case assembles the same collapse over all edges of a connected
trivalent multigraph. -/
theorem theta_collapse :
    (∑ m, ∑ m', (∑ x, S D x m * S D x m') * (∑ y, S D y m * S D y m')
      * (∑ z, S D z m * S D z m') / (S D (vac D) m * S D (vac D) m'))
    = ∑ m, 1 / (S D (vac D) m)^2 := by
  have key : ∀ m m' : D.Label,
      (∑ x, S D x m * S D x m') * (∑ y, S D y m * S D y m')
        * (∑ z, S D z m * S D z m') / (S D (vac D) m * S D (vac D) m')
      = (if m = m' then 1 else 0) / (S D (vac D) m * S D (vac D) m') := by
    intro m m'
    rw [edge_collapse D m m', edge_collapse D m m', edge_collapse D m m']
    by_cases h : m = m' <;> simp [h]
  rw [Finset.sum_congr rfl fun m _ => Finset.sum_congr rfl fun m' _ => key m m']
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun m _ => ?_
  -- inner sum over m' of the delta ratio: only m' = m contributes
  rw [Finset.sum_ite_eq Finset.univ m (fun m' => 1 / (S D (vac D) m * S D (vac D) m'))]
  by_cases hm : m ∈ (Finset.univ : Finset D.Label)
  · rw [if_pos hm]
    field_simp
  · rw [if_neg hm]
    exact absurd (Finset.mem_univ m) hm


/-- A connected trivalent multigraph in half-edge (dart) form: the model for the
dual graph of a torus triangulation (M-003, H5). Darts `D` are paired into edges
by a fixed-point-free involution `tau`; `endpt` assigns each dart to its vertex. -/
structure TrivalentMultigraph where
  /-- Vertices (finite). -/
  Vert : Type
  /-- Darts / half-edges (finite). -/
  Dart : Type
  instVertFintype : Fintype Vert
  instDartFintype : Fintype Dart
  /-- Edge pairing: a fixed-point-free involution on darts. -/
  tau : Dart → Dart
  tau_involutive : Function.Involutive tau
  tau_no_fixed : ∀ d, tau d ≠ d
  /-- Vertex incidence. -/
  endpt : Dart → Vert
  /-- Trivalence: exactly three darts at each vertex. -/
  trivalent : ∀ v, Fintype.card {d : Dart // endpt d = v} = 3
  /-- Connectedness: the quotient by the edge pairing is a connected graph; here
      formulated as: the only labellings of vertices by a two-element type that
      are constant on edge-pair endpoints are the constant labellings. (This is
      the form used in the counting argument, where the "colours" are the
      Kronecker deltas forced by edge collapse.) -/
  connected : ∀ c : Vert → Bool,
    (∀ d, c (endpt d) = c (endpt (tau d))) → ∀ v w, c v = c w

attribute [instance] TrivalentMultigraph.instVertFintype TrivalentMultigraph.instDartFintype

open TrivalentMultigraph

variable (G : TrivalentMultigraph)

/-- Sum over all dart labellings of a product of per-dart factors factorises into
a product of per-dart sums (the engine of the M-003 factorisation over edges,
before the tau-invariance restriction on labellings). -/
theorem dart_factorisation (g : G.Dart → D.Label → ℝ) :
    ∑ ℓ : G.Dart → D.Label, ∏ d, g d (ℓ d) = ∏ d, ∑ a, g d a := by
  rw [← Finset.prod_univ_sum]

/-- Grouping the dart product by vertex: the product over all darts of per-dart
factors equals the product over vertices of the products over the darts at that
vertex. This is the regrouping `prod_v prod_{d at v}` used when inserting the
Verlinde formula at each vertex. -/
theorem dart_prod_by_vertex (f : G.Dart → ℝ) :
    ∏ d, f d = ∏ v, ∏ d ∈ (Finset.univ : Finset G.Dart).filter (fun d => endpt G d = v), f d := by
  rw [← Finset.prod_fiberwise_eq_prod_filter (s := Finset.univ) (t := Finset.univ)
    (g := fun d => endpt G d) (f := f)]
  simp

end VerlindeCounting

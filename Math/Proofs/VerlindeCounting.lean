import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring
import Mathlib.Data.Fintype.Basic

open Finset BigOperators
open scoped Classical

/- Abstract Verlinde counting (manuscript Proposition prop:counting / Math/Proofs/M-003.md).

The general counting formula N_T = sum_m S_{0m}^{-F} is proved in M-003 from five
hypotheses on the SU(2)_k fusion rules and modular S-matrix: (H1) fusion
multiplicities are {0,1}-valued with N_{ab}^c = 1 iff (a,b,c) is admissible;
(H2) total symmetry; (H3) the Verlinde formula N_{abc} = sum_m S_{am}S_{bm}S_{cm}/S_{0m};
(H4) S real, symmetric, orthogonal with S_{0m} > 0; (H5) the dual graph is connected
and trivalent. This file packages those hypotheses as Lean structures and proves
the algebraic content of the argument: the edge collapse (orthogonality), the
dart/involution model of the dual graph, orbit regrouping, the F = 2 (theta)
case, and the general collapse `counting_formula` (tau-invariant labelling factorisation
+ connectedness collapse) for any connected trivalent multigraph with at least one vertex.
That the Verlinde-inserted sum equals the number of admissible edge labellings of a
triangulation, and that the dual graph of a triangulation is connected and trivalent, are
proved in `Math/Proofs/TorusTriangulation.lean`. -/

namespace VerlindeCounting

/-- The abstract data of a self-dual, Verlinde-diagonalisable fusion ring with a
real orthogonal S-matrix (hypotheses H1-H4 of M-003). -/
structure FusionData where
  /-- Label set (finite). -/
  Label : Type
  /-- Finiteness of the label set. -/
  [instFintype : Fintype Label]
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
  have h := S_ortho D (vac D) (vac D)
  simp only [if_true] at h
  rw [← h]
  exact Finset.sum_congr rfl fun m _ => by rw [S_symm D (vac D) m]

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
    rw [edge_collapse D m m']
    by_cases h : m = m' <;> simp [h]
  rw [Finset.sum_congr rfl fun m _ => Finset.sum_congr rfl fun m' _ => key m m']
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun m _ => ?_
  simp [ite_div, Finset.sum_ite_eq, sq]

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
  /-- Connectedness: any 2-colouring of vertices that is constant across each edge
      (equal colours at the two endpoints of every dart-pair) is globally constant.
      This is the form used in the counting argument, where the "colours" are the
      Kronecker deltas forced by edge collapse. -/
  connected : ∀ c : Vert → Bool,
    (∀ d, c (endpt d) = c (endpt (tau d))) → ∀ v w, c v = c w
  /-- Nonemptiness: a connected graph has at least one vertex (the dual graph of a torus
      triangulation has one vertex per triangle). The `connected` field alone holds
      vacuously for the empty graph, for which the counting formula is false. -/
  vert_nonempty : Nonempty Vert

attribute [instance] TrivalentMultigraph.instVertFintype TrivalentMultigraph.instDartFintype
  TrivalentMultigraph.vert_nonempty

open TrivalentMultigraph

variable (G : TrivalentMultigraph)

/-- Sum over all dart labellings of a product of per-dart factors factorises into
a product of per-dart sums (the engine of the M-003 factorisation over edges,
before the tau-invariance restriction on labellings). -/
theorem dart_factorisation (g : G.Dart → D.Label → ℝ) :
    ∑ ℓ : G.Dart → D.Label, ∏ d, g d (ℓ d) = ∏ d, ∑ a, g d a := by
  exact (Fintype.prod_sum g).symm

/-- Grouping the dart product by vertex: the product over all darts of per-dart
factors equals the product over vertices of the products over the darts at that
vertex. This is the regrouping `prod_v prod_{d at v}` used when inserting the
Verlinde formula at each vertex. -/
theorem dart_prod_by_vertex (f : G.Dart → ℝ) :
    ∏ d, f d = ∏ v, ∏ d ∈ (Finset.univ : Finset G.Dart).filter (fun d => endpt G d = v), f d := by
  exact (Finset.prod_fiberwise_of_maps_to (s := Finset.univ) (t := Finset.univ)
    (g := fun d => endpt G d) (fun _ _ => Finset.mem_univ _) f).symm

/-- The edge-pairing setoid: darts are related iff they are equal or paired by tau. -/
instance dartSetoid (G : TrivalentMultigraph) : Setoid G.Dart where
  r a b := b = a ∨ b = G.tau a
  iseqv := {
    refl := fun a => Or.inl rfl
    symm := fun {a b} h => by
      rcases h with rfl | h
      · exact Or.inl rfl
      · refine Or.inr ?_
        rw [h]
        exact (tau_involutive G a).symm
    trans := fun {a b c} h1 h2 => by
      rcases h1 with rfl | h1 <;> rcases h2 with rfl | h2
      · exact Or.inl rfl
      · exact Or.inr h2
      · exact Or.inr h1
      · refine Or.inl ?_
        exact h2.trans ((congrArg G.tau h1).trans (tau_involutive G a))
  }

/-- The quotient of darts by the edge pairing: the edge set of the multigraph. -/
def Edge (G : TrivalentMultigraph) : Type := Quotient (dartSetoid G)

noncomputable instance : Fintype (Edge G) := by
  classical exact Quotient.fintype _

/-- Regrouping a product over darts as a product over edge-orbits: each orbit is
the fibre of the quotient map. This is the orbit form of the factorisation
`prod_d F d = prod_{e} prod_{d in e} F d` used in the M-003 edge collapse. -/
theorem orbit_prod_regroup (f : G.Dart → ℝ) :
    ∏ d, f d = ∏ e : Edge G, ∏ d ∈ (Finset.univ : Finset G.Dart).filter
      (fun d => Quotient.mk' d = e), f d := by
  exact (Finset.prod_fiberwise_of_maps_to (s := Finset.univ) (t := Finset.univ)
    (g := fun d => Quotient.mk' d) (fun _ _ => Finset.mem_univ _) f).symm

/-- An edge orbit is the pair {d, tau d}: the quotient fibre of d is exactly the
two darts paired by tau (fixed-point-freeness gives the cardinality). -/
theorem orbit_eq_pair (d : G.Dart) :
    (Finset.univ : Finset G.Dart).filter (fun d' => Quotient.mk' d' = Quotient.mk' d)
    = {d, G.tau d} := by
  ext d'
  simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_insert, Finset.mem_singleton]
  constructor
  · intro h
    have hrel : (dartSetoid G).r d' d := Quotient.exact h
    rcases hrel with h' | h'
    · exact Or.inl h'.symm
    · refine Or.inr ?_
      rw [h']
      exact (tau_involutive G d').symm
  · intro h
    rcases h with rfl | rfl
    · rfl
    · exact Quotient.sound (Or.inr ((tau_involutive G d).symm))

/-- The per-edge content of the counting formula: a 2-element orbit contributes
the product of its two factors. -/
theorem orbit_pair_prod (g : G.Dart → ℝ) (d : G.Dart) :
    ∏ d' ∈ ({d, G.tau d} : Finset G.Dart), g d' = g d * g (G.tau d) := by
  rw [Finset.prod_pair (tau_no_fixed G d).symm]


/-- The factorisation engine, edge-indexed: a sum over edge labellings of a
product of per-edge factors factorises into a product of per-edge sums. Same
proof as `dart_factorisation` (Finset.prod_univ_sum works for any finite index). -/
theorem edge_factorisation (g : Edge G → D.Label → ℝ) :
    ∑ ℓ : Edge G → D.Label, ∏ e, g e (ℓ e) = ∏ e, ∑ a, g e a := by
  exact (Fintype.prod_sum g).symm

/-- The per-edge factor in the counting formula: the product over the darts of
the edge e of `S a (m_{endpt d})`, i.e. the two S-matrix entries at the two
endpoint vertex colours. Well-defined independent of the orbit representative. -/
noncomputable def edgeFactor (m : G.Vert → D.Label) (e : Edge G) (a : D.Label) : ℝ :=
  ∏ d ∈ (Finset.univ : Finset G.Dart).filter (fun d => Quotient.mk' d = e),
    S D a (m (endpt G d))

/-- Regrouping a product over vertex fibres as a product over edge orbits: the
two fibrations of the dart set (by endpoint, by edge pairing) give the same
product. This is the structural step converting the vertex-inserted form of the
count into the edge-factorised form. -/
theorem vertex_orbit_regroup (h : G.Dart → ℝ) :
    ∏ v, ∏ d ∈ (Finset.univ : Finset G.Dart).filter (fun d => endpt G d = v), h d
    = ∏ e : Edge G, ∏ d ∈ (Finset.univ : Finset G.Dart).filter
        (fun d => Quotient.mk' d = e), h d := by
  rw [← orbit_prod_regroup G h, dart_prod_by_vertex G h]

/-- The counting sum in edge-factorised form: summing the vertex-inserted
admissibility product over all edge labellings factorises into a product over
edges of the per-edge label sums. This is the M-003 factorisation
`sum_{labellings} prod_v ... = prod_e sum_a S_{a m_u} S_{a m_w}` with endpoint
colours m_u, m_w. -/
theorem counting_as_edge_sum (m : G.Vert → D.Label) :
    (∑ ℓ : Edge G → D.Label,
      ∏ v, ∏ d ∈ (Finset.univ : Finset G.Dart).filter (fun d => endpt G d = v),
        S D (ℓ (Quotient.mk' d)) (m (endpt G d)))
    = ∏ e, ∑ a, edgeFactor D G m e a := by
  rw [Finset.sum_congr rfl fun ℓ _ => vertex_orbit_regroup G
    (fun d => S D (ℓ (Quotient.mk' d)) (m (endpt G d)))]
  rw [Finset.sum_congr rfl fun ℓ _ => Finset.prod_congr rfl fun e _ =>
    Finset.prod_congr rfl fun d hd => by
      simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hd
      rw [hd] ]
  exact edge_factorisation D G (fun e a => edgeFactor D G m e a)


/-- Per-edge collapse: the label sum over an edge of the per-edge S-product is
the Kronecker delta of the two endpoint vertex colours. Stated by induction on
the edge as a quotient: for the edge containing dart d, the sum is
`if m (endpt d) = m (endpt (tau d)) then 1 else 0`. The condition is independent
of the representative d (choosing tau d swaps the two endpoints). -/
theorem edgeFactor_sum_collapse (m : G.Vert → D.Label) (d : G.Dart) :
    (∑ a, edgeFactor D G m (Quotient.mk' d) a)
    = if m (endpt G d) = m (endpt G (G.tau d)) then 1 else 0 := by
  calc (∑ a, edgeFactor D G m (Quotient.mk' d) a)
      = ∑ a, ∏ d' ∈ ({d, G.tau d} : Finset G.Dart), S D a (m (endpt G d')) := by
        refine Finset.sum_congr rfl fun a _ => ?_
        rw [edgeFactor, orbit_eq_pair G d]
    _ = ∑ a, S D a (m (endpt G d)) * S D a (m (endpt G (G.tau d))) := by
        refine Finset.sum_congr rfl fun a _ =>
          orbit_pair_prod G (fun d' => S D a (m (endpt G d'))) d
    _ = if m (endpt G d) = m (endpt G (G.tau d)) then 1 else 0 :=
        edge_collapse D (m (endpt G d)) (m (endpt G (G.tau d)))

/-- Constant vertex colourings are exactly the constant functions. -/
private def IsConstantColouring (m : G.Vert → D.Label) : Prop :=
  ∃ c : D.Label, m = Function.const G.Vert c

/-- A colouring that is not constant has some edge whose endpoints it
distinguishes (contrapositive of connectedness, via the Boolean colouring
`fun x => if m x = m v then true else false`). -/
private theorem exists_edge_ne_of_not_constant {m : G.Vert → D.Label}
    (hnc : ¬ IsConstantColouring D G m) :
    ∃ d : G.Dart, m (endpt G d) ≠ m (endpt G (G.tau d)) := by
  classical
  have hvv : ∃ v w : G.Vert, m v ≠ m w := by
    by_contra hall
    push_neg at hall
    exact hnc ⟨m (Classical.arbitrary G.Vert), funext fun v => hall v (Classical.arbitrary G.Vert)⟩
  obtain ⟨v, w, hvw⟩ := hvv
  by_contra hall
  push_neg at hall
  have hc := G.connected (fun x => if m x = m v then true else false) (fun d => by
    simp only [hall d]) v w
  rw [if_pos rfl, if_neg hvw.symm] at hc
  exact Bool.noConfusion hc

/-- The per-edge delta product vanishes on non-constant colourings. -/
private theorem edgeDelta_prod_zero_of_not_constant {m : G.Vert → D.Label}
    (hnc : ¬ IsConstantColouring D G m) :
    (∏ e, ∑ a, edgeFactor D G m e a) = 0 := by
  obtain ⟨d, hd⟩ := exists_edge_ne_of_not_constant D G hnc
  exact Finset.prod_eq_zero (Finset.mem_univ (Quotient.mk' d))
    (by rw [edgeFactor_sum_collapse D G m d, if_neg hd])

/-- The per-edge delta product is 1 on constant colourings. -/
private theorem edgeDelta_prod_one_of_constant {m : G.Vert → D.Label}
    (hc : IsConstantColouring D G m) :
    (∏ e, ∑ a, edgeFactor D G m e a) = 1 := by
  obtain ⟨c, rfl⟩ := hc
  refine Finset.prod_eq_one fun e _ => ?_
  obtain ⟨d, rfl⟩ := Quotient.exists_rep e
  exact (edgeFactor_sum_collapse D G (Function.const G.Vert c) d).trans (if_pos rfl)

/-- The vacuum-row product over vertices for a constant colouring. -/
private theorem vacProd_const (c : D.Label) :
    (∏ v, (S D (vac D) (Function.const G.Vert c v))⁻¹)
    = (S D (vac D) c)⁻¹ ^ Fintype.card G.Vert := by
  simp only [Function.const_apply]
  rw [Finset.prod_const, Finset.card_univ]

/-- The general Verlinde counting formula (abstract form of manuscript
Proposition prop:counting): summing the vertex-inserted, edge-factorised count
over all vertex colourings collapses, by edge orthogonality and connectedness,
to the sum over constant colourings of `(S_{0c}^{-1})^{#Vert}`. -/
theorem counting_formula :
    (∑ m : G.Vert → D.Label,
      (∏ v, (S D (vac D) (m v))⁻¹) * (∏ e, ∑ a, edgeFactor D G m e a))
    = ∑ c : D.Label, (S D (vac D) c)⁻¹ ^ Fintype.card G.Vert := by
  classical
  rw [← Finset.sum_filter_add_sum_filter_not (s := Finset.univ)
    (p := IsConstantColouring D G) (f := fun m =>
      (∏ v, (S D (vac D) (m v))⁻¹) * (∏ e, ∑ a, edgeFactor D G m e a))]
  have hzero : ∑ m ∈ Finset.univ.filter (¬ IsConstantColouring D G ·),
      (∏ v, (S D (vac D) (m v))⁻¹) * (∏ e, ∑ a, edgeFactor D G m e a) = 0 := by
    refine Finset.sum_eq_zero fun m hm => ?_
    simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hm
    rw [edgeDelta_prod_zero_of_not_constant D G hm, mul_zero]
  rw [hzero, add_zero]
  have himg : (Finset.univ.filter (IsConstantColouring D G) :
      Finset (G.Vert → D.Label))
    = Finset.univ.image (Function.const G.Vert) := by
    ext m
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_image,
      Finset.mem_univ]
    constructor
    · rintro ⟨c, rfl⟩
      exact ⟨c, rfl⟩
    · rintro ⟨c, rfl⟩
      exact ⟨c, rfl⟩
  rw [himg, Finset.sum_image (fun c _ d _ h => by
    have h' := congrFun h (Classical.arbitrary G.Vert)
    simpa using h')]
  refine Finset.sum_congr rfl fun c _ => ?_
  rw [edgeDelta_prod_one_of_constant D G ⟨c, rfl⟩, mul_one, vacProd_const D G c]

end VerlindeCounting

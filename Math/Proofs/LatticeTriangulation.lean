import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Math.Proofs.TorusTriangulation

open Finset BigOperators
open scoped Classical

/- The lattice triangulations `T_{Lx × Ly}` of manuscript Proposition prop:counting, derived from
their geometry as combinatorial maps (`Math/Proofs/TorusTriangulation.lean`).

Geometry. The plane `ℤ²` is triangulated by an upper triangle `(x,y), (x+1,y), (x+1,y+1)` and a
lower triangle `(x,y), (x+1,y+1), (x,y+1)` (both counter-clockwise) at each lattice point, and the
torus `T_{Lx × Ly}` is the quotient by `Lx ℤ × Ly ℤ`. A side of a triangle is an oriented segment
(`OSeg`: base vertex in `ℤ/Lx × ℤ/Ly` and an integer step, so that the two directions of an edge stay
distinct for small `Lx`, `Ly`). `bdry_chain` proves that every triangle boundary is closed. The
gluing `latSigma` is defined by the geometry alone: side `d` is glued to the side whose segment is
the reverse of that of `d`. The vertices are the lattice points at the start of sides and the edges
are the undirected segments.

For `T_{1×1}` (`T11`), `T_{2×2}` (`T22`) and `T_{3×2}` (`T32`) this file proves, by `decide` on the
finite tables and general lemmas about quotients:
* every oriented segment bounds exactly one triangle, so the gluing is the geometric one
  (`*_geometric`), and it is a fixed-point-free involution; the surface is connected;
* the identifiers of the tables transcribed from `src/tvtorus/lattice.py` (`sideEdge`, `sideTail`)
  are the geometric edges and vertices (`*_ids_geometric`), and the edges and vertices of the maps
  number `3 Lx Ly` and `Lx Ly`, so `V - E + F = 0`: the surface is a torus;
* the number of admissible edge labellings equals `pyCount`, the count as `tvtorus` defines it;
* the tables of `torus_lattice` itself (`Math/Proofs/LatticeTables.lean`, generated from the Python
  by `tools/gen_lattice_tables.py` and checked by `tests/test_lean_lattice_tables.py`) equal the
  tables derived from the geometry, and their edge slots are `pyTri`;
* by `TorusTriangulation.count_eq_sum` and the pentagon values of `S_{0j}` at `k = 3`, this
  count is `5600` for `T_{2×2}` and `288000` for `T_{3×2}`; and `T11` has `C(k+3, 3)` labellings.

The geometric input is the list of counter-clockwise boundaries in `bdry`; that the combinatorial
map built from it is the torus (rather than another surface with the same counts) is not derived
from topology here, but the Euler characteristic and the gluing are computed, not assumed. -/

namespace LatticeTriangulation

open TorusTriangulation

/-! ### Generic lemmas -/

/-- Connectedness from a rank certificate: every triangle other than triangle `0` is glued to a
triangle of smaller rank (for example, its distance from triangle `0`). -/
theorem connected_of_parent {F : ℕ} (hF : 0 < F) (σ : Dart F → Dart F) (rk : Fin F → ℕ)
    (hparent : ∀ t : Fin F, t.val = 0 ∨ ∃ i, rk (σ (t, i)).1 < rk t) :
    ∀ c : Dart F → Bool, (∀ d, c (rho d) = c d) → (∀ d, c (rho (σ d)) = c d) →
      ∀ d e, c d = c e := by
  intro c hρ hφ
  have hr : ∀ t i, c (t, i) = c (t, 0) := by
    intro t i
    fin_cases i
    · rfl
    · exact hρ (t, 0)
    · exact (hρ (t, 1)).trans (hρ (t, 0))
  have key : ∀ n : ℕ, ∀ t : Fin F, rk t = n → c (t, 0) = c (⟨0, hF⟩, 0) := by
    intro n
    induction n using Nat.strong_induction_on with
    | _ n ih =>
      intro t ht
      rcases hparent t with h0 | ⟨i, hlt⟩
      · have : t = ⟨0, hF⟩ := Fin.ext h0
        rw [this]
      · rcases hσ : σ (t, i) with ⟨t', j⟩
        rw [hσ] at hlt
        have h1 := hφ (t, i)
        rw [hσ] at h1
        have hc : c (t, 0) = c (t', 0) :=
          calc c (t, 0) = c (t, i) := (hr t i).symm
            _ = c (rho (t', j)) := h1.symm
            _ = c (t', 0) := hr t' (j + 1)
        rw [hc]
        exact ih (rk t') (by simp only at hlt; omega) t' rfl
  intro d e
  rw [hr d.1 d.2, hr e.1 e.2, key _ d.1 rfl, key _ e.1 rfl]

/-- Edges of a triangulation from an edge-identifier function. -/
noncomputable def edgeEquiv (T : ClosedTriangulation) {N : ℕ} (eF : Dart T.F → Fin N)
    (hinv : ∀ d, eF (T.sigma d) = eF d)
    (hsep : ∀ d e, eF d = eF e → e = d ∨ e = T.sigma d)
    (hsurj : ∀ j, ∃ d, eF d = j) :
    VerlindeCounting.Edge (toGraph T) ≃ Fin N where
  toFun := Quotient.lift eF (by
    intro a b h
    rcases h with rfl | rfl
    · rfl
    · exact (hinv a).symm)
  invFun j := edgeOf T (hsurj j).choose
  left_inv := by
    intro e
    induction e using Quotient.inductionOn with
    | _ d =>
      have hc := (hsurj (eF d)).choose_spec
      exact Quotient.sound (hsep _ _ hc)
  right_inv := fun j => (hsurj j).choose_spec

/-- Vertices of a triangulation from a vertex-identifier function. -/
noncomputable def vertexEquiv (T : ClosedTriangulation) {V : ℕ} (vt : Dart T.F → Fin V)
    (hinv : ∀ d, vt (rho (T.sigma d)) = vt d)
    (hsurj : ∀ j, ∃ d, vt d = j)
    (hreach : ∀ d e, vt d = vt e → ∃ n, (fun x => rho (T.sigma x))^[n] d = e) :
    Quotient (vertexSetoid T) ≃ Fin V where
  toFun := Quotient.lift vt (by
    intro a b h
    change Relation.EqvGen _ a b at h
    induction h with
    | rel x y hxy => rw [hxy]; exact (hinv x).symm
    | refl x => rfl
    | symm x y _ ih => exact ih.symm
    | trans x y z _ _ ih1 ih2 => exact ih1.trans ih2)
  invFun j := Quotient.mk _ (hsurj j).choose
  left_inv := by
    intro x
    induction x using Quotient.inductionOn with
    | _ d =>
      obtain ⟨n, hn⟩ := hreach d _ (hsurj (vt d)).choose_spec.symm
      apply Quotient.sound
      have hrel : ∀ (m : ℕ) (a : Dart T.F), Relation.EqvGen (fun a b => b = rho (T.sigma a))
          a ((fun x => rho (T.sigma x))^[m] a) := by
        intro m
        induction m with
        | zero => intro a; exact Relation.EqvGen.refl _
        | succ m ih =>
          intro a
          rw [Function.iterate_succ_apply]
          have h1 : Relation.EqvGen (fun a b => b = rho (T.sigma a)) a (rho (T.sigma a)) :=
            Relation.EqvGen.rel _ _ rfl
          exact h1.trans _ _ _ (ih _)
      have h := hrel n d
      rw [hn] at h
      exact h.symm
  right_inv := fun j => (hsurj j).choose_spec

theorem numEdges_eq (T : ClosedTriangulation) {N : ℕ} (eF : Dart T.F → Fin N)
    (hinv : ∀ d, eF (T.sigma d) = eF d)
    (hsep : ∀ d e, eF d = eF e → e = d ∨ e = T.sigma d)
    (hsurj : ∀ j, ∃ d, eF d = j) : numEdges T = N := by
  unfold numEdges
  exact (Fintype.card_congr (edgeEquiv T eF hinv hsep hsurj)).trans (Fintype.card_fin N)

theorem numVertices_eq (T : ClosedTriangulation) {V : ℕ} (vt : Dart T.F → Fin V)
    (hinv : ∀ d, vt (rho (T.sigma d)) = vt d)
    (hsurj : ∀ j, ∃ d, vt d = j)
    (hreach : ∀ d e, vt d = vt e → ∃ n, (fun x => rho (T.sigma x))^[n] d = e) :
    numVertices T = V := by
  unfold numVertices
  exact (Fintype.card_congr (vertexEquiv T vt hinv hsurj hreach)).trans (Fintype.card_fin V)

/-- The count of admissible edge labellings, with labellings indexed by an edge equivalence. -/
theorem countAdmissible_eq (T : ClosedTriangulation) (k : ℕ) {N : ℕ}
    (e : VerlindeCounting.Edge (toGraph T) ≃ Fin N) :
    countAdmissible T k
      = (Finset.univ.filter (fun ℓ : Fin N → Fin (k + 1) => ∀ t : Fin T.F,
          SU2k.Admissible k (ℓ (e (edgeOf T (t, 0)))) (ℓ (e (edgeOf T (t, 1))))
            (ℓ (e (edgeOf T (t, 2)))))).card := by
  unfold countAdmissible
  refine Finset.card_nbij' (fun ℓ => ℓ ∘ e.symm) (fun ℓ' => ℓ' ∘ e) ?_ ?_ ?_ ?_
  · intro ℓ hℓ
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, IsAdmissible] at hℓ ⊢
    intro t
    simpa using hℓ t
  · intro ℓ hℓ
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, IsAdmissible] at hℓ ⊢
    intro t
    simpa using hℓ t
  · intro ℓ _
    funext x
    simp
  · intro ℓ _
    funext x
    simp

/-- Admissibility is symmetric under reversing the order of the three labels. -/
theorem adm_rev (k : ℕ) (a b c : Fin (k + 1)) :
    SU2k.Admissible k a b c ↔ SU2k.Admissible k c b a := by
  unfold SU2k.Admissible
  omega

/-! ### The lattice tables -/

/-- Edge identifier (as in `torus_lattice`). -/
def eid (Lx Ly x y kind : ℕ) : ℕ := 3 * ((x % Lx) * Ly + (y % Ly)) + kind

/-- Vertex identifier (as in `torus_lattice`). -/
def vid (Lx Ly x y : ℕ) : ℕ := (x % Lx) * Ly + (y % Ly)

/-- The edge identifier of side `i` of triangle `t`, in the counter-clockwise order of sides. -/
def sideEdge (Lx Ly t i : ℕ) : ℕ :=
  if t % 2 = 0 then
    (if i = 0 then eid Lx Ly (t / 2 / Ly) (t / 2 % Ly) 0
     else if i = 1 then eid Lx Ly (t / 2 / Ly + 1) (t / 2 % Ly) 1
     else eid Lx Ly (t / 2 / Ly) (t / 2 % Ly) 2)
  else
    (if i = 0 then eid Lx Ly (t / 2 / Ly) (t / 2 % Ly) 2
     else if i = 1 then eid Lx Ly (t / 2 / Ly) (t / 2 % Ly + 1) 0
     else eid Lx Ly (t / 2 / Ly) (t / 2 % Ly) 1)

/-- The vertex at the start of side `i` of triangle `t`. -/
def sideTail (Lx Ly t i : ℕ) : ℕ :=
  if t % 2 = 0 then
    (if i = 0 then vid Lx Ly (t / 2 / Ly) (t / 2 % Ly)
     else if i = 1 then vid Lx Ly (t / 2 / Ly + 1) (t / 2 % Ly)
     else vid Lx Ly (t / 2 / Ly + 1) (t / 2 % Ly + 1))
  else
    (if i = 0 then vid Lx Ly (t / 2 / Ly) (t / 2 % Ly)
     else if i = 1 then vid Lx Ly (t / 2 / Ly + 1) (t / 2 % Ly + 1)
     else vid Lx Ly (t / 2 / Ly) (t / 2 % Ly + 1))

/-- The edge identifiers of triangle `t` in the slot order `(e_pq, e_qr, e_pr)` of
`torus_lattice` in `src/tvtorus/lattice.py`. -/
def pyTri (Lx Ly t : ℕ) : ℕ × ℕ × ℕ :=
  if t % 2 = 0 then
    (eid Lx Ly (t / 2 / Ly) (t / 2 % Ly) 0, eid Lx Ly (t / 2 / Ly + 1) (t / 2 % Ly) 1,
      eid Lx Ly (t / 2 / Ly) (t / 2 % Ly) 2)
  else
    (eid Lx Ly (t / 2 / Ly) (t / 2 % Ly) 1, eid Lx Ly (t / 2 / Ly) (t / 2 % Ly + 1) 0,
      eid Lx Ly (t / 2 / Ly) (t / 2 % Ly) 2)

/-! ### The geometry: the triangulated plane modulo translations

The lattice triangulation of `ℤ²` has, for each lattice point `(x, y)`, an upper triangle with
corners `(x,y), (x+1,y), (x+1,y+1)` and a lower triangle with corners `(x,y), (x+1,y+1), (x,y+1)`,
both listed counter-clockwise. The torus `T_{Lx × Ly}` is the quotient by translations by
`Lx ℤ × Ly ℤ`. An oriented segment of the torus is a base vertex in `ℤ/Lx × ℤ/Ly` together with an
integer step: the step is kept in `ℤ²`, so for small `Lx`, `Ly` the two directions of an edge are
still different segments. The side `i` of a triangle is its `i`-th counter-clockwise boundary
segment, and two sides are glued exactly when their segments are reverses of each other. -/

/-- An oriented lattice segment on the torus: base vertex and integer step. -/
structure OSeg (Lx Ly : ℕ) where
  base : ZMod Lx × ZMod Ly
  step : ℤ × ℤ
  deriving DecidableEq

/-- Translate a vertex of the torus by an integer step. -/
def shift {Lx Ly : ℕ} (p : ZMod Lx × ZMod Ly) (s : ℤ × ℤ) : ZMod Lx × ZMod Ly :=
  (p.1 + (s.1 : ZMod Lx), p.2 + (s.2 : ZMod Ly))

/-- The reversed segment. -/
def OSeg.rev {Lx Ly : ℕ} (e : OSeg Lx Ly) : OSeg Lx Ly :=
  ⟨shift e.base e.step, (-e.step.1, -e.step.2)⟩

/-- The lattice point of the cell of triangle `t` (triangle `t = 2 (x Ly + y) + u`). -/
def cell (Lx Ly t : ℕ) : ZMod Lx × ZMod Ly :=
  (((t / 2 / Ly : ℕ) : ZMod Lx), ((t / 2 % Ly : ℕ) : ZMod Ly))

/-- Side `i` of triangle `t` as an oriented segment, counter-clockwise. -/
def bdry (Lx Ly t i : ℕ) : OSeg Lx Ly :=
  if t % 2 = 0 then
    (if i = 0 then ⟨cell Lx Ly t, (1, 0)⟩
     else if i = 1 then ⟨shift (cell Lx Ly t) (1, 0), (0, 1)⟩
     else ⟨shift (cell Lx Ly t) (1, 1), (-1, -1)⟩)
  else
    (if i = 0 then ⟨cell Lx Ly t, (1, 1)⟩
     else if i = 1 then ⟨shift (cell Lx Ly t) (1, 1), (-1, 0)⟩
     else ⟨shift (cell Lx Ly t) (0, 1), (0, -1)⟩)

theorem shift_shift_neg {Lx Ly : ℕ} (p : ZMod Lx × ZMod Ly) (s : ℤ × ℤ) :
    shift (shift p s) (-s.1, -s.2) = p := by
  simp [shift]

theorem OSeg.rev_rev {Lx Ly : ℕ} (e : OSeg Lx Ly) : e.rev.rev = e := by
  obtain ⟨b, s⟩ := e
  simp only [OSeg.rev]
  have := shift_shift_neg b s
  simp [this]

/-- The boundary of every triangle is closed: side `i` ends where side `i + 1` starts. -/
theorem bdry_chain (Lx Ly t i : ℕ) (hi : i < 3) :
    shift (bdry Lx Ly t i).base (bdry Lx Ly t i).step = (bdry Lx Ly t ((i + 1) % 3)).base := by
  have : i = 0 ∨ i = 1 ∨ i = 2 := by omega
  rcases this with rfl | rfl | rfl <;> by_cases h : t % 2 = 0 <;>
    simp [bdry, shift, h, Prod.ext_iff]

/-- The code of a torus vertex as a vertex identifier (`x Ly + y`, as in `torus_lattice`). -/
def vertexCode (Lx Ly : ℕ) (p : ZMod Lx × ZMod Ly) : ℕ := p.1.val * Ly + p.2.val

/-- The undirected segment of an oriented segment: the one whose step is positive. -/
def canon {Lx Ly : ℕ} (e : OSeg Lx Ly) : OSeg Lx Ly :=
  if 0 < e.step.1 + e.step.2 then e else e.rev

/-- The kind of an edge: horizontal `0`, vertical `1`, diagonal `2`. -/
def kind (s : ℤ × ℤ) : ℕ := if s = (1, 0) then 0 else if s = (0, 1) then 1 else 2

/-- The edge identifier of an oriented segment: `3 (x Ly + y) + kind` of its undirected segment,
as in `torus_lattice`. -/
def edgeCode {Lx Ly : ℕ} (e : OSeg Lx Ly) : ℕ :=
  3 * ((canon e).base.1.val * Ly + (canon e).base.2.val) + kind (canon e).step

/-- All darts in index order. -/
def allDarts (F : ℕ) : List (Dart F) :=
  (List.finRange F).flatMap fun t => (List.finRange 3).map fun i => (t, i)

/-- Triangle `t` of the geometric triangulation as `(p, q, r, e_pq, e_qr, e_pr)`, the slot layout of
`torus_lattice` in `src/tvtorus/lattice.py`. Upper triangles list their sides in the slot order;
lower triangles are clockwise in the coordinates, so slots `q` and `r` are the corners at the start
of sides `2` and `1`, and the edge slots are sides `2`, `1`, `0`. -/
def geomTri (Lx Ly t : ℕ) : ℕ × ℕ × ℕ × ℕ × ℕ × ℕ :=
  let tl := fun i => vertexCode Lx Ly (bdry Lx Ly t i).base
  let ed := fun i => edgeCode (bdry Lx Ly t i)
  if t % 2 = 0 then (tl 0, tl 1, tl 2, ed 0, ed 1, ed 2)
  else (tl 0, tl 2, tl 1, ed 2, ed 1, ed 0)

/-- All triangles of the geometric triangulation, in index order. -/
def geomTris (Lx Ly : ℕ) : List (ℕ × ℕ × ℕ × ℕ × ℕ × ℕ) :=
  (List.range (2 * Lx * Ly)).map (geomTri Lx Ly)

/-- Edge `j` of the geometric triangulation as `(id, tail, head)`: the undirected segment of any
side carrying that edge code. -/
def geomEdge (Lx Ly j : ℕ) : ℕ × ℕ × ℕ :=
  match (allDarts (2 * Lx * Ly)).find? (fun d => edgeCode (bdry Lx Ly d.1 d.2) == j) with
  | some d =>
    let c := canon (bdry Lx Ly d.1 d.2)
    (j, vertexCode Lx Ly c.base, vertexCode Lx Ly (shift c.base c.step))
  | none => (j, 0, 0)

/-- All edges of the geometric triangulation, in identifier order. -/
def geomEdges (Lx Ly : ℕ) : List (ℕ × ℕ × ℕ) :=
  (List.range (3 * Lx * Ly)).map (geomEdge Lx Ly)

/-- The gluing, derived from the geometry: the dart whose boundary segment is the reverse of the
boundary segment of `d`. -/
def latSigma (Lx Ly : ℕ) (d : Dart (2 * Lx * Ly)) : Dart (2 * Lx * Ly) :=
  ((allDarts _).find? fun e => decide (bdry Lx Ly e.1 e.2 = (bdry Lx Ly d.1 d.2).rev)).getD d

/-- The lattice triangulation as a combinatorial map, given the finite checks. -/
@[reducible] def mkLattice (Lx Ly : ℕ) (hpos : 0 < 2 * Lx * Ly)
    (hinv : ∀ d, latSigma Lx Ly (latSigma Lx Ly d) = d)
    (hfix : ∀ d, latSigma Lx Ly d ≠ d)
    (rk : Fin (2 * Lx * Ly) → ℕ)
    (hparent : ∀ t : Fin (2 * Lx * Ly), t.val = 0 ∨ ∃ i, rk (latSigma Lx Ly (t, i)).1 < rk t) :
    ClosedTriangulation where
  F := 2 * Lx * Ly
  F_pos := hpos
  sigma := latSigma Lx Ly
  sigma_invol := hinv
  sigma_no_fixed := hfix
  connected := connected_of_parent hpos _ rk hparent

/-- The edge-labelling count as defined by `tvtorus` (`admissible_basis`). -/
def pyCount (Lx Ly N : ℕ) [NeZero N] (k : ℕ) : ℕ :=
  (Finset.univ.filter (fun ℓ : Fin N → Fin (k + 1) => ∀ t : Fin (2 * Lx * Ly),
    SU2k.Admissible k (ℓ ((pyTri Lx Ly t).1 : Fin N)) (ℓ ((pyTri Lx Ly t).2.1 : Fin N))
      (ℓ ((pyTri Lx Ly t).2.2 : Fin N)))).card

/-- If every triangle's Python slot order is its side order or the reverse, the two counts
agree. -/
theorem countAdmissible_eq_pyCount (Lx Ly N : ℕ) [NeZero N] (hpos : 0 < 2 * Lx * Ly)
    (hinv : ∀ d, latSigma Lx Ly (latSigma Lx Ly d) = d)
    (hfix : ∀ d, latSigma Lx Ly d ≠ d)
    (rk : Fin (2 * Lx * Ly) → ℕ)
    (hparent : ∀ t : Fin (2 * Lx * Ly), t.val = 0 ∨ ∃ i, rk (latSigma Lx Ly (t, i)).1 < rk t)
    (k : ℕ)
    (e : VerlindeCounting.Edge (toGraph (mkLattice Lx Ly hpos hinv hfix rk hparent)) ≃ Fin N)
    (he : ∀ d : Dart (2 * Lx * Ly),
      e (edgeOf (mkLattice Lx Ly hpos hinv hfix rk hparent) d)
        = ((sideEdge Lx Ly (d.1 : ℕ) (d.2 : ℕ) : ℕ) : Fin N))
    (hpy : ∀ t : Fin (2 * Lx * Ly),
      pyTri Lx Ly t = (sideEdge Lx Ly t 0, sideEdge Lx Ly t 1, sideEdge Lx Ly t 2) ∨
      pyTri Lx Ly t = (sideEdge Lx Ly t 2, sideEdge Lx Ly t 1, sideEdge Lx Ly t 0)) :
    countAdmissible (mkLattice Lx Ly hpos hinv hfix rk hparent) k = pyCount Lx Ly N k := by
  rw [countAdmissible_eq _ k e]
  unfold pyCount
  congr 1
  ext ℓ
  simp only [Finset.mem_filter, Finset.mem_univ, true_and]
  refine forall_congr' fun t => ?_
  rw [he, he, he]
  rcases hpy t with h | h
  · rw [h]
    exact Iff.rfl
  · rw [h]
    exact adm_rev k _ _ _

/-- Edges, vertices and labelling count of a lattice triangulation, from the finite checks. -/
theorem lattice_main (Lx Ly N V : ℕ) [NeZero N] [NeZero V] (hpos : 0 < 2 * Lx * Ly)
    (hinv : ∀ d, latSigma Lx Ly (latSigma Lx Ly d) = d)
    (hfix : ∀ d, latSigma Lx Ly d ≠ d)
    (rk : Fin (2 * Lx * Ly) → ℕ)
    (hparent : ∀ t : Fin (2 * Lx * Ly), t.val = 0 ∨ ∃ i, rk (latSigma Lx Ly (t, i)).1 < rk t)
    (hEinv : ∀ d : Dart (2 * Lx * Ly),
      ((sideEdge Lx Ly (latSigma Lx Ly d).1 (latSigma Lx Ly d).2 : ℕ) : Fin N)
        = ((sideEdge Lx Ly d.1 d.2 : ℕ) : Fin N))
    (hEsep : ∀ d e : Dart (2 * Lx * Ly),
      ((sideEdge Lx Ly d.1 d.2 : ℕ) : Fin N) = ((sideEdge Lx Ly e.1 e.2 : ℕ) : Fin N) →
        e = d ∨ e = latSigma Lx Ly d)
    (hEsurj : ∀ j : Fin N, ∃ d : Dart (2 * Lx * Ly),
      ((sideEdge Lx Ly d.1 d.2 : ℕ) : Fin N) = j)
    (hVinv : ∀ d : Dart (2 * Lx * Ly),
      ((sideTail Lx Ly (rho (latSigma Lx Ly d)).1 (rho (latSigma Lx Ly d)).2 : ℕ) : Fin V)
        = ((sideTail Lx Ly d.1 d.2 : ℕ) : Fin V))
    (hVsurj : ∀ j : Fin V, ∃ d : Dart (2 * Lx * Ly),
      ((sideTail Lx Ly d.1 d.2 : ℕ) : Fin V) = j)
    (hVreach : ∀ d e : Dart (2 * Lx * Ly),
      ((sideTail Lx Ly d.1 d.2 : ℕ) : Fin V) = ((sideTail Lx Ly e.1 e.2 : ℕ) : Fin V) →
        ∃ n, (fun x => rho (latSigma Lx Ly x))^[n] d = e)
    (hpy : ∀ t : Fin (2 * Lx * Ly),
      pyTri Lx Ly t = (sideEdge Lx Ly t 0, sideEdge Lx Ly t 1, sideEdge Lx Ly t 2) ∨
      pyTri Lx Ly t = (sideEdge Lx Ly t 2, sideEdge Lx Ly t 1, sideEdge Lx Ly t 0)) :
    numEdges (mkLattice Lx Ly hpos hinv hfix rk hparent) = N ∧
    numVertices (mkLattice Lx Ly hpos hinv hfix rk hparent) = V ∧
    ∀ k, countAdmissible (mkLattice Lx Ly hpos hinv hfix rk hparent) k = pyCount Lx Ly N k := by
  refine ⟨numEdges_eq _ (fun d => ((sideEdge Lx Ly d.1 d.2 : ℕ) : Fin N)) hEinv hEsep hEsurj,
    numVertices_eq _ (fun d => ((sideTail Lx Ly d.1 d.2 : ℕ) : Fin V)) hVinv hVsurj hVreach,
    fun k => ?_⟩
  exact countAdmissible_eq_pyCount Lx Ly N hpos hinv hfix rk hparent k
    (edgeEquiv _ (fun d => ((sideEdge Lx Ly d.1 d.2 : ℕ) : Fin N)) hEinv hEsep hEsurj)
    (fun d => rfl) hpy

/-! ### The values at `k = 3` -/

section Values

open Real

theorem sq_sqrt5 : (√5 : ℝ) ^ 2 = 5 := Real.sq_sqrt (by norm_num)

theorem sin_sq_pi_div_five : sin (π / 5) ^ 2 = (5 - √5) / 8 := by
  have h := sin_sq_add_cos_sq (π / 5)
  rw [cos_pi_div_five] at h
  linear_combination h - (1 / 16) * sq_sqrt5

theorem sin_sq_two_pi_div_five : sin (2 * π / 5) ^ 2 = (5 + √5) / 8 := by
  have h : sin (2 * π / 5) = 2 * sin (π / 5) * cos (π / 5) := by
    rw [← sin_two_mul]; ring_nf
  rw [h, mul_pow, mul_pow, sin_sq_pi_div_five, cos_pi_div_five]
  linear_combination ((3 - √5) / 32) * sq_sqrt5

theorem S3_sq (c : Fin 4) :
    SU2k.S 3 0 c ^ 2 = 2 / 5 * sin (π * ((c : ℕ) + 1) / 5) ^ 2 := by
  unfold SU2k.S
  rw [mul_pow, Real.sq_sqrt (by norm_num)]
  norm_num

theorem sin_sq_arg (c : Fin 4) :
    sin (π * ((c : ℕ) + 1) / 5) ^ 2 = if c = 0 ∨ c = 3 then (5 - √5) / 8 else (5 + √5) / 8 := by
  fin_cases c
  · simp only [Fin.zero_eta, Fin.val_zero, Nat.cast_zero, zero_add, mul_one, true_or, if_true]
    exact sin_sq_pi_div_five
  · show sin (π * (((1 : ℕ) : ℝ) + 1) / 5) ^ 2
      = if (1 : Fin 4) = 0 ∨ (1 : Fin 4) = 3 then _ else _
    rw [if_neg (by decide)]
    have e : π * (((1 : ℕ) : ℝ) + 1) / 5 = 2 * π / 5 := by push_cast; ring
    rw [e]
    exact sin_sq_two_pi_div_five
  · show sin (π * (((2 : ℕ) : ℝ) + 1) / 5) ^ 2
      = if (2 : Fin 4) = 0 ∨ (2 : Fin 4) = 3 then _ else _
    rw [if_neg (by decide)]
    have e : π * (((2 : ℕ) : ℝ) + 1) / 5 = π - 2 * π / 5 := by push_cast; ring
    rw [e, sin_pi_sub]
    exact sin_sq_two_pi_div_five
  · show sin (π * (((3 : ℕ) : ℝ) + 1) / 5) ^ 2
      = if (3 : Fin 4) = 0 ∨ (3 : Fin 4) = 3 then _ else _
    rw [if_pos (by decide)]
    have e : π * (((3 : ℕ) : ℝ) + 1) / 5 = π - π / 5 := by push_cast; ring
    rw [e, sin_pi_sub]
    exact sin_sq_pi_div_five

theorem S3_inv_sq (c : Fin 4) :
    (SU2k.S 3 0 c ^ 2)⁻¹ = if c = 0 ∨ c = 3 then 5 + √5 else 5 - √5 := by
  have h5' : √5 < 5 := by nlinarith [sq_sqrt5, Real.sqrt_nonneg 5]
  have hp : 5 - √5 ≠ 0 := by linarith
  have hq : 5 + √5 ≠ 0 := by positivity
  rw [S3_sq, sin_sq_arg]
  split_ifs
  · have e : 2 / 5 * ((5 - √5) / 8) = (5 - √5) / 20 := by ring
    rw [e, inv_div, div_eq_iff hp]
    linear_combination sq_sqrt5
  · have e : 2 / 5 * ((5 + √5) / 8) = (5 + √5) / 20 := by ring
    rw [e, inv_div, div_eq_iff hq]
    linear_combination sq_sqrt5

/-- `∑_j S_{0j}^{-2m}` at `k = 3`. -/
theorem sum_S3_inv_pow (m : ℕ) :
    ∑ c : Fin 4, (SU2k.S 3 0 c)⁻¹ ^ (2 * m)
      = 2 * (5 + √5) ^ m + 2 * (5 - √5) ^ m := by
  have h : ∀ c : Fin 4, (SU2k.S 3 0 c)⁻¹ ^ (2 * m)
      = if c = 0 ∨ c = 3 then (5 + √5) ^ m else (5 - √5) ^ m := by
    intro c
    rw [pow_mul, inv_pow, S3_inv_sq]
    split_ifs <;> rfl
  simp only [h, Fin.sum_univ_four]
  simp
  ring

theorem five_four : 2 * (5 + √5) ^ 4 + 2 * (5 - √5) ^ 4 = (5600 : ℝ) := by
  have h2 : (5 + √5) ^ 2 = 30 + 10 * √5 := by linear_combination sq_sqrt5
  have h2' : (5 - √5) ^ 2 = 30 - 10 * √5 := by linear_combination sq_sqrt5
  have a : (5 + √5) ^ 4 = 1400 + 600 * √5 := by
    rw [show (4 : ℕ) = 2 * 2 from rfl, pow_mul, h2]; linear_combination 100 * sq_sqrt5
  have b : (5 - √5) ^ 4 = 1400 - 600 * √5 := by
    rw [show (4 : ℕ) = 2 * 2 from rfl, pow_mul, h2']; linear_combination 100 * sq_sqrt5
  rw [a, b]; ring

theorem five_six : 2 * (5 + √5) ^ 6 + 2 * (5 - √5) ^ 6 = (288000 : ℝ) := by
  have h2 : (5 + √5) ^ 2 = 30 + 10 * √5 := by linear_combination sq_sqrt5
  have h2' : (5 - √5) ^ 2 = 30 - 10 * √5 := by linear_combination sq_sqrt5
  have a : (5 + √5) ^ 6 = 72000 + 32000 * √5 := by
    rw [show (6 : ℕ) = 2 * 3 from rfl, pow_mul, h2]
    have h3 : √5 ^ 3 = 5 * √5 := by linear_combination √5 * sq_sqrt5
    linear_combination (9000 + 1000 * √5) * sq_sqrt5
  have b : (5 - √5) ^ 6 = 72000 - 32000 * √5 := by
    rw [show (6 : ℕ) = 2 * 3 from rfl, pow_mul, h2']
    linear_combination (9000 - 1000 * √5) * sq_sqrt5
  rw [a, b]; ring

end Values


/-! ### `T_{2×2}` -/

set_option maxRecDepth 100000

theorem T22_hinv : ∀ d, latSigma 2 2 (latSigma 2 2 d) = d := by decide
theorem T22_hfix : ∀ d, latSigma 2 2 d ≠ d := by decide

/-- Distance of each triangle from triangle `0` in the adjacency graph (a connectivity
certificate). -/
def T22_rk (t : Fin (2 * 2 * 2)) : ℕ := ([0, 1, 2, 3, 4, 5, 6, 7] : List ℕ).getD t 0

theorem T22_hparent : ∀ t : Fin (2 * 2 * 2),
    t.val = 0 ∨ ∃ i, T22_rk (latSigma 2 2 (t, i)).1 < T22_rk t := by decide

/-- The lattice triangulation `T_{2×2}`. -/
abbrev T22 : ClosedTriangulation :=
  mkLattice 2 2 (by norm_num) T22_hinv T22_hfix T22_rk T22_hparent

/-- Every oriented segment of the torus bounds exactly one triangle, and `σ` glues each side to
the side bounding the reversed segment: `σ` is the geometric gluing and nothing else. -/
theorem T22_geometric :
    (∀ d : Dart (2 * 2 * 2), bdry 2 2 (latSigma 2 2 d).1 (latSigma 2 2 d).2
        = (bdry 2 2 d.1 d.2).rev) ∧
    (∀ d e : Dart (2 * 2 * 2), bdry 2 2 d.1 d.2 = bdry 2 2 e.1 e.2 → d = e) := by
  constructor <;> decide

/-- The vertex identifiers of the tables are the lattice points at the start of each side, and the
edge identifiers are the undirected segments: both are derived from the geometry. -/
theorem T22_ids_geometric :
    (∀ d : Dart (2 * 2 * 2),
      sideTail 2 2 d.1 d.2 = vertexCode 2 2 (bdry 2 2 d.1 d.2).base) ∧
    (∀ d : Dart (2 * 2 * 2),
      sideEdge 2 2 d.1 d.2 = edgeCode (bdry 2 2 d.1 d.2)) := by
  constructor <;> decide

theorem T22_main :
    numEdges T22 = 12 ∧ numVertices T22 = 4 ∧
      ∀ k, countAdmissible T22 k = pyCount 2 2 12 k :=
  lattice_main 2 2 12 4 (by norm_num) T22_hinv T22_hfix T22_rk T22_hparent
    (by decide) (by decide) (by decide) (by decide) (by decide)
    (by
      have h : ∀ d e : Dart (2 * 2 * 2),
          ((sideTail 2 2 d.1 d.2 : ℕ) : Fin 4) = ((sideTail 2 2 e.1 e.2 : ℕ) : Fin 4) →
            ∃ n, n < 24 ∧ (fun x => rho (latSigma 2 2 x))^[n] d = e := by decide
      exact fun d e hde => let ⟨n, _, hn⟩ := h d e hde; ⟨n, hn⟩)
    (by decide)

/-- Euler characteristic `0`: `T22` is a torus (`V = 4`, `E = 12`, `F = 8`). -/
theorem T22_isTorus : IsTorus T22 := by
  obtain ⟨he, hv, _⟩ := T22_main
  unfold IsTorus
  rw [hv, he]
  show ((4 : ℕ) : ℤ) - ((12 : ℕ) : ℤ) + ((2 * 2 * 2 : ℕ) : ℤ) = 0
  norm_num

/-- **`N_{T_{2×2}} = 5600` at `k = 3`**, as `tvtorus` counts edge labellings. -/
theorem T22_count : pyCount 2 2 12 3 = 5600 := by
  have h1 := (T22_main).2.2 3
  have h2 := count_eq_sum T22 3
  have h3 : ((countAdmissible T22 3 : ℕ) : ℝ) = 5600 := by
    rw [h2]
    show ∑ c : Fin 4, (SU2k.S 3 0 c)⁻¹ ^ (2 * 4) = _
    rw [sum_S3_inv_pow]
    exact five_four
  have h4 : countAdmissible T22 3 = 5600 := by exact_mod_cast h3
  rw [← h1]
  exact h4

/-! ### `T_{3×2}` -/

set_option maxRecDepth 100000

theorem T32_hinv : ∀ d, latSigma 3 2 (latSigma 3 2 d) = d := by decide
theorem T32_hfix : ∀ d, latSigma 3 2 d ≠ d := by decide

/-- Distance of each triangle from triangle `0` in the adjacency graph (a connectivity
certificate). -/
def T32_rk (t : Fin (2 * 3 * 2)) : ℕ := ([0, 1, 2, 1, 2, 1, 2, 3, 2, 3, 2, 3] : List ℕ).getD t 0

theorem T32_hparent : ∀ t : Fin (2 * 3 * 2),
    t.val = 0 ∨ ∃ i, T32_rk (latSigma 3 2 (t, i)).1 < T32_rk t := by decide

/-- The lattice triangulation `T_{3×2}`. -/
abbrev T32 : ClosedTriangulation :=
  mkLattice 3 2 (by norm_num) T32_hinv T32_hfix T32_rk T32_hparent

/-- Every oriented segment of the torus bounds exactly one triangle, and `σ` glues each side to
the side bounding the reversed segment: `σ` is the geometric gluing and nothing else. -/
theorem T32_geometric :
    (∀ d : Dart (2 * 3 * 2), bdry 3 2 (latSigma 3 2 d).1 (latSigma 3 2 d).2
        = (bdry 3 2 d.1 d.2).rev) ∧
    (∀ d e : Dart (2 * 3 * 2), bdry 3 2 d.1 d.2 = bdry 3 2 e.1 e.2 → d = e) := by
  constructor <;> decide

/-- The vertex identifiers of the tables are the lattice points at the start of each side, and the
edge identifiers are the undirected segments: both are derived from the geometry. -/
theorem T32_ids_geometric :
    (∀ d : Dart (2 * 3 * 2),
      sideTail 3 2 d.1 d.2 = vertexCode 3 2 (bdry 3 2 d.1 d.2).base) ∧
    (∀ d : Dart (2 * 3 * 2),
      sideEdge 3 2 d.1 d.2 = edgeCode (bdry 3 2 d.1 d.2)) := by
  constructor <;> decide

theorem T32_main :
    numEdges T32 = 18 ∧ numVertices T32 = 6 ∧
      ∀ k, countAdmissible T32 k = pyCount 3 2 18 k :=
  lattice_main 3 2 18 6 (by norm_num) T32_hinv T32_hfix T32_rk T32_hparent
    (by decide) (by decide) (by decide) (by decide) (by decide)
    (by
      have h : ∀ d e : Dart (2 * 3 * 2),
          ((sideTail 3 2 d.1 d.2 : ℕ) : Fin 6) = ((sideTail 3 2 e.1 e.2 : ℕ) : Fin 6) →
            ∃ n, n < 36 ∧ (fun x => rho (latSigma 3 2 x))^[n] d = e := by decide
      exact fun d e hde => let ⟨n, _, hn⟩ := h d e hde; ⟨n, hn⟩)
    (by decide)

/-- Euler characteristic `0`: `T32` is a torus (`V = 6`, `E = 18`, `F = 12`). -/
theorem T32_isTorus : IsTorus T32 := by
  obtain ⟨he, hv, _⟩ := T32_main
  unfold IsTorus
  rw [hv, he]
  show ((6 : ℕ) : ℤ) - ((18 : ℕ) : ℤ) + ((2 * 3 * 2 : ℕ) : ℤ) = 0
  norm_num

/-- **`N_{T_{3×2}} = 288000` at `k = 3`**, as `tvtorus` counts edge labellings. -/
theorem T32_count : pyCount 3 2 18 3 = 288000 := by
  have h1 := (T32_main).2.2 3
  have h2 := count_eq_sum T32 3
  have h3 : ((countAdmissible T32 3 : ℕ) : ℝ) = 288000 := by
    rw [h2]
    show ∑ c : Fin 4, (SU2k.S 3 0 c)⁻¹ ^ (2 * 6) = _
    rw [sum_S3_inv_pow]
    exact five_six
  have h4 : countAdmissible T32 3 = 288000 := by exact_mod_cast h3
  rw [← h1]
  exact h4

/-! ### `T_{1×1}`: the minimal torus -/

theorem T11_hinv : ∀ d, latSigma 1 1 (latSigma 1 1 d) = d := by decide
theorem T11_hfix : ∀ d, latSigma 1 1 d ≠ d := by decide

/-- Distance of each triangle from triangle `0`. -/
def T11_rk (t : Fin (2 * 1 * 1)) : ℕ := ([0, 1] : List ℕ).getD t 0

theorem T11_hparent : ∀ t : Fin (2 * 1 * 1),
    t.val = 0 ∨ ∃ i, T11_rk (latSigma 1 1 (t, i)).1 < T11_rk t := by decide

/-- The one-vertex lattice triangulation `T_{1×1}`. -/
abbrev T11 : ClosedTriangulation :=
  mkLattice 1 1 (by norm_num) T11_hinv T11_hfix T11_rk T11_hparent

/-- Every oriented segment of the torus bounds exactly one triangle, and `σ` glues each side to
the side bounding the reversed segment: `σ` is the geometric gluing and nothing else. -/
theorem T11_geometric :
    (∀ d : Dart (2 * 1 * 1), bdry 1 1 (latSigma 1 1 d).1 (latSigma 1 1 d).2
        = (bdry 1 1 d.1 d.2).rev) ∧
    (∀ d e : Dart (2 * 1 * 1), bdry 1 1 d.1 d.2 = bdry 1 1 e.1 e.2 → d = e) := by
  constructor <;> decide

/-- The vertex identifiers of the tables are the lattice points at the start of each side, and the
edge identifiers are the undirected segments: both are derived from the geometry. -/
theorem T11_ids_geometric :
    (∀ d : Dart (2 * 1 * 1),
      sideTail 1 1 d.1 d.2 = vertexCode 1 1 (bdry 1 1 d.1 d.2).base) ∧
    (∀ d : Dart (2 * 1 * 1),
      sideEdge 1 1 d.1 d.2 = edgeCode (bdry 1 1 d.1 d.2)) := by
  constructor <;> decide

theorem T11_main :
    numEdges T11 = 3 ∧ numVertices T11 = 1 ∧
      ∀ k, countAdmissible T11 k = pyCount 1 1 3 k :=
  lattice_main 1 1 3 1 (by norm_num) T11_hinv T11_hfix T11_rk T11_hparent
    (by decide) (by decide) (by decide) (by decide) (by decide)
    (by
      have h : ∀ d e : Dart (2 * 1 * 1),
          ((sideTail 1 1 d.1 d.2 : ℕ) : Fin 1) = ((sideTail 1 1 e.1 e.2 : ℕ) : Fin 1) →
            ∃ n, n < 6 ∧ (fun x => rho (latSigma 1 1 x))^[n] d = e := by decide
      exact fun d e hde => let ⟨n, _, hn⟩ := h d e hde; ⟨n, hn⟩)
    (by decide)

/-- `T_{1×1}` is a torus: one vertex, three edges, two triangles. -/
theorem T11_isTorus : IsTorus T11 := by
  obtain ⟨he, hv, _⟩ := T11_main
  unfold IsTorus
  rw [hv, he]
  show ((1 : ℕ) : ℤ) - ((3 : ℕ) : ℤ) + ((2 * 1 * 1 : ℕ) : ℤ) = 0
  norm_num

/-- The derived minimal torus has `C(k+3, 3)` admissible labellings, from the general formula. -/
theorem T11_count (k : ℕ) : countAdmissible T11 k = Nat.choose (k + 3) 3 := by
  have h2 := count_eq_sum T11 k
  have h3 : ((countAdmissible T11 k : ℕ) : ℝ) = (Nat.choose (k + 3) 3 : ℝ) := by
    rw [h2]
    show ∑ c : Fin (k + 1), (SU2k.S k 0 c)⁻¹ ^ 2 = _
    exact MinimalTorusCount.sum_S_inv_sq k
  exact_mod_cast h3

end LatticeTriangulation

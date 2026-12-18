import Mathlib.Algebra.BigOperators.Ring
import Math.Proofs.CountingMin
import Math.Proofs.SU2k

open Finset BigOperators

/- The minimal-torus count, two ways (manuscript Proposition prop:counting, T_min case).

`T_min` is the one-vertex torus triangulation: two triangles, three edges, each triangle
bounded by all three edges. A labelling `(a, b, c)` of its edges by `SU(2)_k` labels (here
doubled spins in `Fin (k+1)`) is admissible when both triangles are, and both triangles see
the same triple `(a, b, c)`, so the number of admissible labellings is the number of
admissible triples, or equivalently `∑ a b c, N a b c * N a b c`.

This file proves:
* `card_admissible_triples`: the admissible triples are in bijection with the triples of
  naturals `(x, y, z)` with `x + y + z ≤ k`, via `(x, y, z) = (j₁ + j₂ - j₃, j₁ - j₂ + j₃,
  -j₁ + j₂ + j₃)` (`j = label / 2`), so there are `C(k+3, 3)` of them (using
  `CountingMin.card_triplesLE`).
* `N_sq_sum_eq_inv_sq`: `∑ a b c, N a b c ^ 2 = ∑ m, S_{0m}^{-2}`, by inserting the
  Verlinde formula at both vertices and collapsing with `S`-orthogonality
  (`VerlindeCounting.theta_collapse`).
* `sum_S_inv_sq`: hence `∑ m, S_{0m}^{-2} = C(k+3, 3)`, the `F = 2` evaluation.

That the edge labellings of the explicit triangulation `T_min` are exactly the triples
`(a, b, c)` with both triangles admissible is proved in `Math/Proofs/TorusTriangulation.lean`
(`Tmin_count`), which defines `T_min` as a combinatorial map. -/

namespace MinimalTorusCount

variable (k : ℕ)

/-- Admissible label triples are in bijection with `{(x, y, z) ∈ ℕ³ | x + y + z ≤ k}`, so
there are `C(k+3, 3)` of them. -/
theorem card_admissible_triples :
    (Finset.univ.filter (fun t : Fin (k + 1) × Fin (k + 1) × Fin (k + 1) =>
      SU2k.Admissible k t.1 t.2.1 t.2.2)).card = Nat.choose (k + 3) 3 := by
  rw [← CountingMin.card_triplesLE k]
  have hmem : ∀ t : ℕ × ℕ × ℕ, t ∈ CountingMin.triplesLE k → t.1 + t.2.1 + t.2.2 ≤ k := by
    intro t ht
    simp only [CountingMin.triplesLE, Finset.mem_filter] at ht
    exact ht.2
  refine Finset.card_bij'
    (fun t _ => (((t.1 : ℕ) + t.2.1 - t.2.2) / 2, ((t.1 : ℕ) + t.2.2 - t.2.1) / 2,
      ((t.2.1 : ℕ) + t.2.2 - t.1) / 2))
    (fun t ht => (⟨t.1 + t.2.1, by have := hmem t ht; omega⟩,
      ⟨t.1 + t.2.2, by have := hmem t ht; omega⟩,
      ⟨t.2.1 + t.2.2, by have := hmem t ht; omega⟩)) ?_ ?_ ?_ ?_
  · intro t ht
    obtain ⟨-, hA⟩ := Finset.mem_filter.1 ht
    unfold SU2k.Admissible at hA
    obtain ⟨h1, h2, h3, h4, h5⟩ := hA
    have e1 := t.1.isLt
    have e2 := t.2.1.isLt
    have e3 := t.2.2.isLt
    simp only [CountingMin.triplesLE, Finset.mem_filter, Finset.mem_product, Finset.mem_range]
    omega
  · intro t ht
    have := hmem t ht
    simp only [Finset.mem_filter, Finset.mem_univ, true_and]
    unfold SU2k.Admissible
    dsimp only
    omega
  · intro t ht
    obtain ⟨-, hA⟩ := Finset.mem_filter.1 ht
    unfold SU2k.Admissible at hA
    obtain ⟨h1, h2, h3, h4, h5⟩ := hA
    refine Prod.ext (Fin.ext ?_) (Prod.ext (Fin.ext ?_) (Fin.ext ?_)) <;> dsimp only <;> omega
  · intro t ht
    have := hmem t ht
    refine Prod.ext ?_ (Prod.ext ?_ ?_) <;> dsimp only <;> omega

/-- Both triangles of `T_min` see the same triple, so the number of admissible labellings of
`T_min` is `∑ a b c, N a b c * N a b c`; this equals the number of admissible triples. -/
theorem N_sq_sum_eq_card :
    (∑ a : Fin (k + 1), ∑ b : Fin (k + 1), ∑ c : Fin (k + 1), SU2k.N k a b c * SU2k.N k a b c)
      = (Nat.choose (k + 3) 3 : ℝ) := by
  classical
  have h : ∀ a b c : Fin (k + 1), SU2k.N k a b c * SU2k.N k a b c
      = if SU2k.Admissible k a b c then (1 : ℝ) else 0 := by
    intro a b c
    unfold SU2k.N
    split_ifs <;> simp
  simp only [h]
  have hflat : (∑ a : Fin (k + 1), ∑ b : Fin (k + 1), ∑ c : Fin (k + 1),
        (if SU2k.Admissible k a b c then (1 : ℝ) else 0))
      = ∑ t : Fin (k + 1) × Fin (k + 1) × Fin (k + 1),
        (if SU2k.Admissible k t.1 t.2.1 t.2.2 then (1 : ℝ) else 0) := by
    simp only [Fintype.sum_prod_type]
  rw [hflat, Finset.sum_boole, card_admissible_triples]

/-- Reordering a five-fold sum: the three outer sums move inside the two inner ones. -/
private theorem sum_reorder {α β γ δ ε : Type*} [Fintype α] [Fintype β] [Fintype γ]
    [Fintype δ] [Fintype ε] (f : α → β → γ → δ → ε → ℝ) :
    (∑ a, ∑ b, ∑ c, ∑ m, ∑ m', f a b c m m') = ∑ m, ∑ m', ∑ c, ∑ b, ∑ a, f a b c m m' := by
  calc (∑ a, ∑ b, ∑ c, ∑ m, ∑ m', f a b c m m')
      = ∑ a, ∑ b, ∑ m, ∑ m', ∑ c, f a b c m m' := by
        refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ => ?_
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun m _ => ?_
        rw [Finset.sum_comm]
    _ = ∑ a, ∑ m, ∑ m', ∑ b, ∑ c, f a b c m m' := by
        refine Finset.sum_congr rfl fun a _ => ?_
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun m _ => ?_
        rw [Finset.sum_comm]
    _ = ∑ m, ∑ m', ∑ a, ∑ b, ∑ c, f a b c m m' := by
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun m _ => ?_
        rw [Finset.sum_comm]
    _ = ∑ m, ∑ m', ∑ c, ∑ b, ∑ a, f a b c m m' := by
        refine Finset.sum_congr rfl fun m _ => Finset.sum_congr rfl fun m' _ => ?_
        calc (∑ a, ∑ b, ∑ c, f a b c m m') = ∑ a, ∑ c, ∑ b, f a b c m m' :=
              Finset.sum_congr rfl fun a _ => Finset.sum_comm
          _ = ∑ c, ∑ a, ∑ b, f a b c m m' := Finset.sum_comm
          _ = ∑ c, ∑ b, ∑ a, f a b c m m' :=
              Finset.sum_congr rfl fun c _ => Finset.sum_comm

/-- The `F = 2` collapse: the number of admissible labellings of `T_min`, written as
`∑ a b c, N a b c ^ 2` with the Verlinde formula inserted at both vertices, equals
`∑ m, S_{0m}^{-2}`. -/
theorem N_sq_sum_eq_inv_sq :
    (∑ a : Fin (k + 1), ∑ b : Fin (k + 1), ∑ c : Fin (k + 1), SU2k.N k a b c * SU2k.N k a b c)
      = ∑ m : Fin (k + 1), (SU2k.S k 0 m)⁻¹ ^ 2 := by
  have hne : ∀ m : Fin (k + 1), SU2k.S k 0 m ≠ 0 := fun m => by
    rw [SU2k.S_symm k 0 m]
    exact SU2k.S_vac_ne k m
  have step : ∀ a b c : Fin (k + 1), SU2k.N k a b c * SU2k.N k a b c
      = ∑ m, ∑ m', (SU2k.S k a m * SU2k.S k a m') * (SU2k.S k b m * SU2k.S k b m')
          * (SU2k.S k c m * SU2k.S k c m') / (SU2k.S k 0 m * SU2k.S k 0 m') := by
    intro a b c
    rw [SU2k.verlinde_all k a b c, Finset.sum_mul_sum]
    refine Finset.sum_congr rfl fun m _ => Finset.sum_congr rfl fun m' _ => ?_
    have := hne m
    have := hne m'
    field_simp
    ring
  simp only [step]
  rw [sum_reorder]
  have hcollapse := VerlindeCounting.theta_collapse (SU2k.su2kFusionData k)
  have hinner : ∀ m m' : Fin (k + 1),
      (∑ c, ∑ b, ∑ a, (SU2k.S k a m * SU2k.S k a m') * (SU2k.S k b m * SU2k.S k b m')
          * (SU2k.S k c m * SU2k.S k c m') / (SU2k.S k 0 m * SU2k.S k 0 m'))
      = (∑ x, SU2k.S k x m * SU2k.S k x m') * (∑ y, SU2k.S k y m * SU2k.S k y m')
          * (∑ z, SU2k.S k z m * SU2k.S k z m') / (SU2k.S k 0 m * SU2k.S k 0 m') := by
    intro m m'
    simp only [Finset.sum_mul, Finset.mul_sum, Finset.sum_div]
  rw [Finset.sum_congr rfl fun m _ => Finset.sum_congr rfl fun m' _ => hinner m m']
  refine hcollapse.trans (Finset.sum_congr rfl fun m _ => ?_)
  rw [one_div, inv_pow]
  rfl

/-- The `F = 2` evaluation: `∑_j S_{0j}^{-2} = C(k+3, 3)`, the number of admissible
labellings of `T_min`. -/
theorem sum_S_inv_sq :
    (∑ m : Fin (k + 1), (SU2k.S k 0 m)⁻¹ ^ 2) = (Nat.choose (k + 3) 3 : ℝ) := by
  rw [← N_sq_sum_eq_inv_sq, N_sq_sum_eq_card]

end MinimalTorusCount

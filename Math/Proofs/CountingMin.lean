import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Data.Finset.NatAntidiagonal
import Mathlib.Algebra.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Intervals

open Finset Nat

/- Counting for the minimal torus (manuscript Proposition prop:counting, T_min case).

The number of admissible SU(2)_k labellings of the one-vertex torus triangulation
T_min (two triangles, three edges) is N_{T_min} = C(k+3,3). Via the change of
variables (x,y,z) = (j_1 + j_2 - j_3, j_1 - j_2 + j_3, -j_1 + j_2 + j_3) of
Math/Proofs/M-003.md, admissible label triples (j_1,j_2,j_3) are in bijection with
ordered triples of naturals (x,y,z) with x + y + z ≤ k (inverse j_1 = (x+y)/2,
j_2 = (x+z)/2, j_3 = (y+z)/2; x+y ≤ x+y+z ≤ k keeps the labels in L_k, and
j_1 + j_2 + j_3 = x + y + z ≤ k is the level truncation). This file proves the
counting core #{(x,y,z) ∈ ℕ³ | x+y+z ≤ k} = C(k+3,3). The bijection with admissible
SU(2)_k triples and the evaluation Σ_j S_{0j}^{-2} = C(k+3,3) are in
`Math/Proofs/MinimalTorusCount.lean`; the general collapse is in
`Math/Proofs/VerlindeCounting.lean`. -/

namespace CountingMin

/-- Ordered triples of naturals with sum at most k. -/
def triplesLE (k : ℕ) : Finset (ℕ × ℕ × ℕ) :=
  (Finset.range (k + 1) ×ˢ Finset.range (k + 1) ×ˢ Finset.range (k + 1)).filter
    (fun t => t.1 + t.2.1 + t.2.2 ≤ k)

/-- Ordered triples of naturals with sum exactly n. -/
def triplesEQ (n : ℕ) : Finset (ℕ × ℕ × ℕ) :=
  (Finset.range (n + 1) ×ˢ Finset.range (n + 1) ×ˢ Finset.range (n + 1)).filter
    (fun t => t.1 + t.2.1 + t.2.2 = n)

/-- Sum of (i + 1) over `range (n + 1)` is `C (n + 2) 2`. -/
private theorem sum_range_succ_eq_choose_two (n : ℕ) :
    (∑ i ∈ Finset.range (n + 1), (i + 1)) = Nat.choose (n + 2) 2 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [Finset.sum_range_succ, ih]
    have h : (n + 3).choose 2 = (n + 2) + (n + 2).choose 2 := by
      have h' := Nat.choose_succ_succ' (n + 2) 1
      simpa [Nat.choose_one_right] using h'
    have e : n + 1 + 2 = n + 3 := rfl
    rw [e]
    omega

/-- Reversed sum: ∑ x ∈ range (n+1), (n - x + 1) = ∑ i ∈ range (n+1), (i + 1). -/
private theorem sum_range_sub_add_one (n : ℕ) :
    (∑ x ∈ Finset.range (n + 1), (n - x + 1)) = ∑ i ∈ Finset.range (n + 1), (i + 1) := by
  have h := Finset.sum_range_reflect (fun j => j + 1) (n + 1)
  simpa [Nat.add_sub_cancel, Nat.sub_right_comm, Nat.add_sub_add_right] using h

/-- The fiber of `triplesEQ n` over a first component `x` is the antidiagonal of `n - x`. -/
private theorem fiber_eq_antidiagonal (n x : ℕ) (hx : x ≤ n) :
    ((Finset.range (n + 1) ×ˢ (Finset.range (n + 1) ×ˢ Finset.range (n + 1))).filter
      (fun t => t.1 + t.2.1 + t.2.2 = n ∧ t.1 = x))
    = {x} ×ˢ Finset.antidiagonal (n - x) := by
  ext ⟨a, b, c⟩
  simp only [Finset.mem_filter, Finset.mem_product, Finset.mem_range, Finset.mem_singleton,
    Finset.mem_antidiagonal, Finset.mem_product, Prod.mk.injEq]
  constructor
  · rintro ⟨⟨_, _, _⟩, hsum, hax⟩
    have hb : b ≤ n - x := by omega
    have hc : c ≤ n - x := by omega
    exact ⟨hax, by omega⟩
  · rintro ⟨hax, h⟩
    have hb : b ≤ n := by omega
    have hc : c ≤ n := by omega
    exact ⟨⟨by omega, by omega, by omega⟩, by omega, hax⟩

/-- Number of ordered triples with sum exactly n is C(n+2,2). -/
private theorem card_triplesEQ (n : ℕ) :
    (triplesEQ n).card = Nat.choose (n + 2) 2 := by
  classical
  unfold triplesEQ
  rw [Finset.card_eq_sum_card_fiberwise (f := Prod.fst) (t := Finset.range (n + 1))
      (fun t ht => by
        simp only [Finset.mem_filter, Finset.mem_product, Finset.mem_range] at ht
        exact Finset.mem_range.2 (by omega))]
  rw [Finset.sum_congr rfl (fun x hx => by
    have hxf : x ≤ n := Nat.lt_succ_iff.1 (Finset.mem_range.1 hx)
    rw [Finset.filter_filter, fiber_eq_antidiagonal n x hxf, Finset.card_product,
      Finset.card_singleton, Finset.Nat.card_antidiagonal, one_mul])]
  rw [sum_range_sub_add_one, sum_range_succ_eq_choose_two]

/-- Redundancy of the range bound: in a triple summing to at most k, every component
is at most k, so widening the range leaves the filtered set unchanged. -/
private theorem filter_le_congr (k : ℕ) :
    ((Finset.range (k + 2) ×ˢ Finset.range (k + 2) ×ˢ Finset.range (k + 2)).filter
      (fun t => t.1 + t.2.1 + t.2.2 ≤ k))
    = ((Finset.range (k + 1) ×ˢ Finset.range (k + 1) ×ˢ Finset.range (k + 1)).filter
      (fun t => t.1 + t.2.1 + t.2.2 ≤ k)) := by
  ext ⟨a, b, c⟩
  simp only [Finset.mem_filter, Finset.mem_product, Finset.mem_range]
  constructor
  · rintro ⟨⟨ha, hb, hc⟩, hsum⟩
    exact ⟨⟨by omega, by omega, by omega⟩, hsum⟩
  · rintro ⟨⟨ha, hb, hc⟩, hsum⟩
    exact ⟨⟨by omega, by omega, by omega⟩, hsum⟩

/-- The `≤ k` part of `triplesLE (k+1)` is `triplesLE k`: the range bound is redundant. -/
private theorem triplesLE_succ_eq_union (k : ℕ) :
    triplesLE (k + 1) = triplesLE k ∪ triplesEQ (k + 1) := by
  classical
  unfold triplesLE triplesEQ
  rw [← filter_le_congr k, ← Finset.filter_or]
  refine Finset.filter_congr fun t _ => ?_
  constructor
  · intro h
    rcases eq_or_lt_of_le h with heq | hlt
    · exact Or.inr heq
    · exact Or.inl (Nat.lt_succ_iff.1 hlt)
  · intro h
    rcases h with h | h
    · exact Nat.le.step h
    · rw [h]

/-- The two parts of `triplesLE (k+1)` are disjoint. -/
private theorem triplesLE_disjoint (k : ℕ) : Disjoint (triplesLE k) (triplesEQ (k + 1)) := by
  rw [Finset.disjoint_left]
  rintro ⟨a, b, c⟩ h1 h2
  simp only [triplesLE, triplesEQ, Finset.mem_filter, Finset.mem_product, Finset.mem_range] at h1 h2
  omega

/-- Counting core: #{(x,y,z) ∈ ℕ³ | x+y+z ≤ k} = C(k+3,3). -/
theorem card_triplesLE (k : ℕ) :
    (triplesLE k).card = Nat.choose (k + 3) 3 := by
  induction k with
  | zero => rfl
  | succ k ih =>
    rw [triplesLE_succ_eq_union, Finset.card_union_of_disjoint (triplesLE_disjoint k),
      ih, card_triplesEQ]
    have h := Nat.choose_succ_succ' (k + 3) 2
    have e1 : k + 1 + 2 = k + 3 := rfl
    have e2 : k + 1 + 3 = k + 3 + 1 := rfl
    rw [e1, e2]
    simp only [show (2 : ℕ) + 1 = 3 from rfl] at h
    omega

end CountingMin

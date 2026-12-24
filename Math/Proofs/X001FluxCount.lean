import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Algebra.BigOperators.Fin
import Math.Proofs.SU2k

open Finset BigOperators

/- The single-flux count behind the heuristic for conjecture X-001 (Math/Proofs/X-001.md, section 3, Step 4).

For SU(2)_k with doubled-spin labels `Fin (k+1)`, a vertex violation carrying the pure flux `(a, a)` has a state
space of dimension `V_a = sum_b N_{ab}^b`, and the number of single-violation states per vertex is
`sum_{a != 0} V_a^2`.  This file proves, for every `k`,

    sum_{a != 0} (sum_b N_{ab}^b)^2 = C(k+1, 3),

from the rule `SU2k.Admissible` (the repository's own definition of the fusion rules, which
`SU2kFusionRules.lean` proves equal to the truncated Clebsch-Gordan rule),
by first showing `V_a = k + 1 - a` for `a` even and `V_a = 0` for `a` odd. -/

namespace SU2k

/-- Number of `b` such that `(a, b, b)` is admissible, i.e. `V_a = sum_b N_{ab}^b`. -/
def fluxDim (k : ℕ) (a : Fin (k + 1)) : ℕ :=
  (Finset.univ.filter (fun b : Fin (k + 1) => Admissible k a b b)).card

/-- The fusion multiplicity sum equals the count. -/
theorem sum_N_diag_eq (k : ℕ) (a : Fin (k + 1)) :
    (∑ b : Fin (k + 1), N k a b b) = (fluxDim k a : ℝ) := by
  unfold fluxDim N
  rw [Finset.sum_boole]

/-- Closed form of the single-flux dimension: `V_a = k + 1 - a` for even `a`, and `0` for odd `a`. -/
theorem fluxDim_eq (k : ℕ) (a : Fin (k + 1)) :
    fluxDim k a = if a.val % 2 = 0 then k + 1 - a.val else 0 := by
  unfold fluxDim
  have ha' := a.isLt
  by_cases ha : a.val % 2 = 0
  · rw [if_pos ha]
    have hinj := Finset.card_image_of_injective
      (Finset.univ.filter (fun b : Fin (k + 1) => Admissible k a b b)) (Fin.val_injective)
    rw [← hinj]
    have h : (Finset.univ.filter (fun b : Fin (k + 1) => Admissible k a b b)).image Fin.val
        = Finset.Icc ((a.val + 1) / 2) (k - a.val / 2) := by
      ext x
      simp only [Finset.mem_image, Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_Icc,
        Admissible]
      constructor
      · rintro ⟨b, hb, hbx⟩
        have hbl := b.isLt
        omega
      · intro hx
        have hx2 : x < k + 1 := by omega
        have hx3 : (⟨x, hx2⟩ : Fin (k + 1)).val = x := rfl
        refine ⟨⟨x, hx2⟩, ?_, hx3⟩
        omega
    rw [h, Nat.card_Icc]
    omega
  · rw [if_neg ha]
    have hempty : Finset.univ.filter (fun b : Fin (k + 1) => Admissible k a b b) = ∅ := by
      rw [Finset.filter_eq_empty_iff]
      intro b _ hb
      unfold Admissible at hb
      omega
    simp [hempty]

/-- The summand of the single-flux count, as a function of the doubled spin `n`. -/
def fluxTerm (k n : ℕ) : ℕ :=
  if 0 < n ∧ n % 2 = 0 then (k + 1 - n) ^ 2 else 0

/-- Two-step recursion for the (natural-number) sum of the flux terms. -/
theorem sum_fluxTerm_succ_succ (k : ℕ) :
    ∑ n ∈ Finset.range (k + 2 + 1), fluxTerm (k + 2) n
      = ∑ n ∈ Finset.range (k + 1), fluxTerm k n + (k + 1) ^ 2 := by
  rw [Finset.sum_range_succ' _ (k + 2), Finset.sum_range_succ' _ (k + 1)]
  have h0 : fluxTerm (k + 2) 0 = 0 := by simp [fluxTerm]
  have h1 : fluxTerm (k + 2) 1 = 0 := by simp [fluxTerm]
  have h2 : ∀ n : ℕ, fluxTerm (k + 2) (n + 1 + 1)
      = fluxTerm k n + (if n = 0 then (k + 1) ^ 2 else 0) := by
    intro n
    unfold fluxTerm
    have e : k + 2 + 1 - (n + 1 + 1) = k + 1 - n := by omega
    rw [e]
    by_cases hn : n = 0
    · subst hn
      simp
    · have hn' : 0 < n := Nat.pos_of_ne_zero hn
      by_cases hp : n % 2 = 0
      · rw [if_pos (show 0 < n + 1 + 1 ∧ (n + 1 + 1) % 2 = 0 by omega),
          if_pos (show 0 < n ∧ n % 2 = 0 by omega), if_neg hn]
        try simp
      · rw [if_neg (show ¬ (0 < n + 1 + 1 ∧ (n + 1 + 1) % 2 = 0) by omega),
          if_neg (show ¬ (0 < n ∧ n % 2 = 0) by omega), if_neg hn]
  simp only [h2, Finset.sum_add_distrib]
  simp [h0, h1]

/-- Choose identity: `C(k+3, 3) = C(k+1, 3) + (k+1)^2`. -/
theorem choose_three_step (k : ℕ) :
    (k + 3).choose 3 = (k + 1).choose 3 + (k + 1) ^ 2 := by
  have e1 : (k + 3).choose 3 = (k + 2).choose 2 + (k + 2).choose 3 :=
    Nat.choose_succ_succ (k + 2) 2
  have e2 : (k + 2).choose 3 = (k + 1).choose 2 + (k + 1).choose 3 :=
    Nat.choose_succ_succ (k + 1) 2
  have e3 : (k + 2).choose 2 = (k + 1).choose 1 + (k + 1).choose 2 :=
    Nat.choose_succ_succ (k + 1) 1
  have e4 : (k + 1).choose 1 = k + 1 := Nat.choose_one_right _
  have e5 : (k + 1) * k.choose 1 = (k + 1).choose 2 * 2 := Nat.succ_mul_choose_eq k 1
  have e6 : k.choose 1 = k := Nat.choose_one_right _
  rw [e6] at e5
  nlinarith [e1, e2, e3, e4, e5]

/-- The sum of the flux terms is `C(k+1, 3)`. -/
theorem sum_fluxTerm (k : ℕ) :
    ∑ n ∈ Finset.range (k + 1), fluxTerm k n = (k + 1).choose 3 := by
  induction k using Nat.strong_induction_on with
  | _ k ih =>
    match k, ih with
    | 0, _ => first | decide | simp [fluxTerm, Finset.sum_range_succ, Nat.choose]
    | 1, _ => first | decide | simp [fluxTerm, Finset.sum_range_succ, Nat.choose]
    | k + 2, ih =>
      rw [sum_fluxTerm_succ_succ, ih k (by omega)]
      exact (choose_three_step k).symm

/-- Natural-number form of the summand. -/
theorem ite_fluxDim_eq (k : ℕ) (a : Fin (k + 1)) :
    (if a = 0 then 0 else (fluxDim k a) ^ 2) = fluxTerm k a.val := by
  rw [fluxDim_eq]
  unfold fluxTerm
  by_cases h0 : a = 0
  · have hv : a.val = 0 := by simp [h0]
    rw [if_pos h0, if_neg (show ¬ (0 < a.val ∧ a.val % 2 = 0) by omega)]
  · have hv : 0 < a.val := by
      apply Nat.pos_of_ne_zero
      intro h
      exact h0 (Fin.ext (by simpa using h))
    rw [if_neg h0]
    by_cases h2 : a.val % 2 = 0
    · rw [if_pos h2, if_pos (show 0 < a.val ∧ a.val % 2 = 0 from ⟨hv, h2⟩)]
    · rw [if_neg h2, if_neg (show ¬ (0 < a.val ∧ a.val % 2 = 0) by omega)]
      try simp

/-- **Single-flux count.** For every `k`,
`sum_{a != 0} (sum_b N_{ab}^b)^2 = C(k+1, 3)` for the SU(2)_k fusion rules. -/
theorem single_flux_count (k : ℕ) :
    (∑ a : Fin (k + 1), if a = 0 then (0 : ℝ) else (∑ b : Fin (k + 1), N k a b b) ^ 2)
      = ((k + 1).choose 3 : ℝ) := by
  have hterm : ∀ a : Fin (k + 1),
      (if a = 0 then (0 : ℝ) else (∑ b : Fin (k + 1), N k a b b) ^ 2)
        = ((fluxTerm k a.val : ℕ) : ℝ) := by
    intro a
    rw [← ite_fluxDim_eq]
    by_cases h0 : a = 0
    · simp [h0]
    · rw [if_neg h0, if_neg h0, sum_N_diag_eq]
      push_cast
      rfl
  simp only [hterm]
  rw [← Nat.cast_sum]
  have hsum := Fin.sum_univ_eq_sum_range (fun n => fluxTerm k n) (k + 1)
  rw [hsum, sum_fluxTerm]

end SU2k

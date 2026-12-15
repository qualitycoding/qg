import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Algebra.Spectrum
import Mathlib.Data.Matrix.Basic
import Mathlib.LinearAlgebra.Matrix.Symmetric
import Mathlib.Data.Fintype.Basic

open Matrix BigOperators

/-- Lemma 2 (manuscript `lem:commuting`, proof in `math/proofs/M-002.md`).

STATUS: WORK IN PROGRESS — contains `sorry`. Do not merge.

Let P_1,...,P_V be pairwise-commuting idempotents on R^N and H = sum_v (I - P_v).
Then:
(a) spec(H) subset {0,...,V} — the spectrum is integral;
(b) ker H = im (prod_v P_v) (stated pointwise);
(c) any two distinct eigenvalues of H differ by a positive integer at most V.

Proof sketch: (a) annihilating polynomial p(t) = prod_{j=0}^{V} (t - j) with
explicit inverse of H - x.1 for x not in {0,...,V}; (b) Boolean spectral terms
Q f = prod_v (if f v then P_v else 1 - P_v) (pairwise orthogonal idempotents
summing to 1). -/

namespace Lemma2Commuting

variable {N V : ℕ}

/-- The Boolean-spectral terms of the family P. -/
private def Q (P : Fin V → Matrix (Fin N) (Fin N) ℝ) (f : Fin V → Bool) :
    Matrix (Fin N) (Fin N) ℝ :=
  ∏ v, if f v then P v else (1 - P v)

/-- c * prod f = prod (c * f) when c commutes with every factor. -/
private theorem mul_prod_of_commute {ι : Type*} [Fintype ι]
    (c : Matrix (Fin N) (Fin N) ℝ) (f : ι → Matrix (Fin N) (Fin N) ℝ)
    (h : ∀ i, Commute c (f i)) :
    c * ∏ i, f i = ∏ i, c * f i := by
  classical
  induction Finset.univ using Finset.induction_on with
  | empty => simp
  | insert a s ha ih =>
    rw [Finset.prod_insert ha, Finset.prod_insert ha, mul_assoc,
      (h a).eq, ← mul_assoc, ih (fun i _ => h i)]

/-- Each Q f is idempotent. -/
private theorem Q_mul_self (P : Fin V → Matrix (Fin N) (Fin N) ℝ)
    (h_idem : ∀ v, P v * P v = P v) (h_comm : ∀ v w, Commute (P v) (P w))
    (f : Fin V → Bool) : Q P f * Q P f = Q P f := by
  classical
  unfold Q
  rw [Finset.prod_mul_distrib]
  refine Finset.prod_congr rfl fun v _ => ?_
  by_cases hf : f v <;> simp [hf]
  · exact h_idem v
  · noncomm_ring [h_idem v]

/-- Q f * Q g = 0 for f ≠ g. -/
private theorem Q_mul_of_ne (P : Fin V → Matrix (Fin N) (Fin N) ℝ)
    (h_idem : ∀ v, P v * P v = P v) (h_comm : ∀ v w, Commute (P v) (P w))
    {f g : Fin V → Bool} (hfg : f ≠ g) : Q P f * Q P g = 0 := by
  classical
  have h_exists : ∃ v, f v ≠ g v := by
    by_contra! hall
    exact hfg (funext hall)
  obtain ⟨v, hv⟩ := h_exists
  unfold Q
  rw [Finset.prod_mul_distrib]
  refine Finset.prod_eq_zero (Finset.mem_univ v) ?_
  cases hf : f v <;> cases hg : g v <;> simp [hf, hg] at hv ⊢
  · noncomm_ring [h_idem v]
  · noncomm_ring [h_idem v]

/-- Orthogonality: Q f * Q g = if f = g then Q f else 0. -/
private theorem Q_mul_Q (P : Fin V → Matrix (Fin N) (Fin N) ℝ)
    (h_idem : ∀ v, P v * P v = P v) (h_comm : ∀ v w, Commute (P v) (P w))
    (f g : Fin V → Bool) : Q P f * Q P g = if f = g then Q P f else 0 := by
  by_cases hfg : f = g
  · rw [hfg, if_pos rfl, Q_mul_self P h_idem h_comm]
  · rw [if_neg hfg, Q_mul_of_ne P h_idem h_comm hfg]

/-- The Boolean partition of unity: sum_f Q f = 1. -/
private theorem Q_sum (P : Fin V → Matrix (Fin N) (Fin N) ℝ)
    (h_idem : ∀ v, P v * P v = P v) (h_comm : ∀ v w, Commute (P v) (P w)) :
    ∑ f : Fin V → Bool, Q P f = 1 := by
  classical
  unfold Q
  rw [Finset.sum_comm, ← Finset.prod_univ_sum]
  refine Finset.prod_congr rfl fun v _ => ?_
  rw [Fintype.sum_bool]
  noncomm_ring

/-- (1 - P v) * Q f = if f v then 0 else Q f. -/
private theorem one_sub_P_mul_Q (P : Fin V → Matrix (Fin N) (Fin N) ℝ)
    (h_idem : ∀ v, P v * P v = P v) (h_comm : ∀ v w, Commute (P v) (P w))
    (v : Fin V) (f : Fin V → Bool) :
    (1 - P v) * Q P f = if f v then 0 else Q P f := by
  classical
  unfold Q
  rw [Finset.mul_prod_erase _ _ (Finset.mem_univ v)]
  by_cases hf : f v <;> simp [hf]
  · rw [mul_assoc, show (1 - P v) * P v = 0 by noncomm_ring [h_idem v], zero_mul]
  · rw [mul_assoc, show (1 - P v) * (1 - P v) = 1 - P v by noncomm_ring [h_idem v]]

/-- prod_v P v = Q (fun _ => true). -/
private theorem prod_P_eq_Q_true (P : Fin V → Matrix (Fin N) (Fin N) ℝ) :
    (∏ v, P v) = Q P (fun _ => true) := by
  classical
  unfold Q
  refine Finset.prod_congr rfl fun v _ => ?_
  simp

/-- The annihilating polynomial p(t) = prod_{j=0}^{V} (t - j). -/
private noncomputable def annPoly (V : ℕ) : Polynomial ℝ :=
  ∏ j ∈ Finset.range (V + 1), (Polynomial.X - Polynomial.C (j : ℝ))

/-- p(H) = 0 (induction on V, splitting off the last projector). -/
private theorem annPoly_aeval_eq_zero (P : Fin V → Matrix (Fin N) (Fin N) ℝ)
    (h_idem : ∀ v, P v * P v = P v) (h_comm : ∀ v w, Commute (P v) (P w)) :
    Polynomial.aeval (∑ v, (1 - P v)) (annPoly V) = 0 := by
  sorry

/-- Main statement, part (a): the spectrum of H is integral. -/
theorem lemma2_spectrum (P : Fin V → Matrix (Fin N) (Fin N) ℝ)
    (h_idem : ∀ v, P v * P v = P v) (h_comm : ∀ v w, Commute (P v) (P w))
    (H : Matrix (Fin N) (Fin N) ℝ) (hH : H = ∑ v, (1 - P v)) :
    ∀ x ∈ spectrum ℝ H, ∃ j : Fin (V + 1), x = (j : ℝ) := by
  sorry

/-- Main statement, part (b): ker H = im (prod P), pointwise. -/
theorem lemma2_kernel (P : Fin V → Matrix (Fin N) (Fin N) ℝ)
    (h_idem : ∀ v, P v * P v = P v) (h_comm : ∀ v w, Commute (P v) (P w))
    (H : Matrix (Fin N) (Fin N) ℝ) (hH : H = ∑ v, (1 - P v)) (x : Fin N → ℝ) :
    H.mulVec x = 0 ↔ ∃ y : Fin N → ℝ, x = (∏ v, P v).mulVec y := by
  sorry

end Lemma2Commuting

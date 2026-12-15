import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Algebra.Spectrum
import Mathlib.Data.Matrix.Basic
import Mathlib.LinearAlgebra.Matrix.Symmetric
import Mathlib.Data.Fintype.Basic

open Matrix BigOperators

/-- Lemma 2 (manuscript `lem:commuting`, proof in `math/proofs/M-002.md`).

Let P_1,...,P_V be pairwise-commuting idempotents on R^N and H = sum_v (I - P_v).
Then:
(a) spec(H) subset {0,...,V} — the spectrum is integral;
(b) ker H = im (prod_v P_v) (stated pointwise);
(c) any two distinct eigenvalues of H differ by a positive integer at most V.

The proof avoids simultaneous diagonalisation. For (a) we show the polynomial
p(t) = prod_{j=0}^{V} (t - j) annihilates H (via the Boolean spectral terms),
then for x not in {0,...,V} exhibit an explicit inverse of H - x.1 by the
factor theorem — the same argument as `spectrum_subset_zero_one_of_idem`
(the V = 1 case). For (b) we use the Boolean spectral terms
Q f = prod_v (if f v then P_v else 1 - P_v), pairwise orthogonal idempotents
summing to the identity. -/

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
  have key : (∑ f : Fin V → Bool, ∏ v, (if f v then P v else (1 - P v)))
      = ∏ v, ∑ b : Bool, (if b then P v else (1 - P v)) := by
    rw [← Fintype.piFinset_univ, ← Finset.prod_univ_sum, Finset.sum_univ_pi]
  rw [key]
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

/-- The number of v with f v = false. -/
private noncomputable def falseCount (f : Fin V → Bool) : ℕ :=
  Fintype.card {v : Fin V // f v = false}

/-- H * Q f = falseCount f • Q f, where H = sum_v (1 - P v). -/
private theorem H_mul_Q (P : Fin V → Matrix (Fin N) (Fin N) ℝ)
    (h_idem : ∀ v, P v * P v = P v) (h_comm : ∀ v w, Commute (P v) (P w))
    (f : Fin V → Bool) :
    (∑ v, (1 - P v)) * Q P f = (falseCount f : ℝ) • Q P f := by
  classical
  calc (∑ v, (1 - P v)) * Q P f
      = ∑ v, (1 - P v) * Q P f := by rw [Finset.sum_mul]
    _ = ∑ v, (if f v then 0 else Q P f) := by
        refine Finset.sum_congr rfl fun v _ => one_sub_P_mul_Q P h_idem h_comm v f
    _ = (falseCount f : ℝ) • Q P f := by
        have : ∑ v, (if f v then (0 : Matrix (Fin N) (Fin N) ℝ) else Q P f)
            = ∑ v ∈ Finset.univ.filter (fun v => f v = false), Q P f := by
          rw [Finset.sum_filter' _ (fun v => f v = false)]
          refine Finset.sum_congr rfl fun v _ => ?_
          by_cases hv : f v = false <;> simp [hv]
        rw [this, Finset.sum_const, nsmul_eq_smul_cast ℝ, falseCount]
        congr 1
        rw [← Fintype.card_subtype (fun v => f v = false)]

/-- The annihilating polynomial p_V(t) = prod_{j=0}^{V} (t - j). -/
private noncomputable def annPoly (V : ℕ) : Polynomial ℝ :=
  ∏ j ∈ Finset.range (V + 1), (Polynomial.X - Polynomial.C (j : ℝ))

/-- p evaluates to a nonzero scalar at any x not in {0,...,V}. -/
private lemma annPoly_eval_ne_zero {x : ℝ} (hx : ∀ j : Fin (V + 1), x ≠ (j : ℝ)) :
    (annPoly V).eval x ≠ 0 := by
  classical
  unfold annPoly
  rw [Polynomial.eval_prod]
  refine Finset.prod_ne_zero_iff.2 fun j hj => ?_
  rw [Polynomial.eval_sub, Polynomial.eval_X, Polynomial.eval_C, sub_ne_zero]
  exact hx ⟨j, Finset.mem_range.1 hj⟩

/-- p(H) = 0: the annihilating polynomial kills H. -/
private theorem annPoly_aeval_eq_zero (P : Fin V → Matrix (Fin N) (Fin N) ℝ)
    (h_idem : ∀ v, P v * P v = P v) (h_comm : ∀ v w, Commute (P v) (P w)) :
    Polynomial.aeval (∑ v, (1 - P v)) (annPoly V) = 0 := by
  classical
  set H := ∑ v, (1 - P v) with hH_def
  unfold annPoly
  rw [Polynomial.aeval_def, Polynomial.eval₂_prod]
  rw [← Q_sum P h_idem h_comm, Finset.mul_sum]
  refine Finset.sum_eq_zero fun f _ => ?_
  -- factor-wise: (H - j•1) * Q f = (falseCount f - j) • Q f
  have hstep : ∀ j ∈ Finset.range (V + 1),
      (H - (j : ℝ) • 1) * Q P f = ((falseCount f : ℝ) - j) • Q P f := by
    intro j _
    rw [sub_mul, H_mul_Q P h_idem h_comm, one_mul, sub_smul, one_smul]
  -- pull the product inside, using that Q f commutes with every factor
  have hcomm : ∀ j ∈ Finset.range (V + 1), Commute (Q P f) (H - (j : ℝ) • 1) := by
    intro j _
    apply Commute.sub_right _ (Commute.refl _)
    apply Commute.sum_right
    intro v _
    -- Q f commutes with (1 - P v): Q f is a product of factors each commuting with P v
    apply Commute.prod_right
    intro w _
    by_cases hw : f w
    · simp [hw]; exact h_comm w v
    · simp [hw]
      exact ((h_comm w v).sub_right (Commute.refl _))
  rw [Commute.prod_left hcomm |>.eq, mul_prod_of_commute _ _ hcomm]
  rw [Finset.prod_congr rfl hstep]
  -- now: prod j of ((c - j) • Q f) = (prod j of (c - j)) • Q f = 0
  have hidem : Q P f * Q P f = Q P f := Q_mul_self P h_idem h_comm f
  have hprod : (∏ j ∈ Finset.range (V + 1), ((falseCount f : ℝ) - j) • Q P f)
      = (∏ j ∈ Finset.range (V + 1), ((falseCount f : ℝ) - j)) • Q P f := by
    induction Finset.range (V + 1) using Finset.induction_on with
    | empty => simp
    | insert a s ha ih =>
      rw [Finset.prod_insert ha, Finset.prod_insert ha, ih]
      rw [show ((falseCount f : ℝ) - a) • Q P f * ((∏ j ∈ s, ((falseCount f : ℝ) - j)) • Q P f)
          = (((falseCount f : ℝ) - a) * ∏ j ∈ s, ((falseCount f : ℝ) - j)) • (Q P f * Q P f) by
        rw [Algebra.smul_mul_assoc, Algebra.mul_smul_comm, Algebra.smul_mul_assoc, smul_smul]]
      rw [hidem]
  rw [hprod]
  rw [show (∏ j ∈ Finset.range (V + 1), ((falseCount f : ℝ) - j)) = 0 from
    Finset.prod_eq_zero (Finset.mem_range.2 (Nat.lt_succ_of_le (Nat.le_of_lt_succ
      (Fintype.card_subtype_lt _)))) (sub_self _)]
  rw [zero_smul]

/-- Main statement, part (a): the spectrum of H is integral. -/
theorem lemma2_spectrum (P : Fin V → Matrix (Fin N) (Fin N) ℝ)
    (h_idem : ∀ v, P v * P v = P v) (h_comm : ∀ v w, Commute (P v) (P w))
    (H : Matrix (Fin N) (Fin N) ℝ) (hH : H = ∑ v, (1 - P v)) :
    ∀ x ∈ spectrum ℝ H, ∃ j : Fin (V + 1), x = (j : ℝ) := by
  classical
  intro x hx
  by_contra! h
  -- p(x) ≠ 0
  have hp_eval : (annPoly V).eval x ≠ 0 := annPoly_eval_ne_zero h
  -- explicit inverse of H - x•1 from the factor theorem
  have hunit : IsUnit (H - x • 1) := by
    obtain ⟨q, hq⟩ := Polynomial.X_sub_C_dvd_sub_C_eval x (annPoly V)
    -- aeval H (annPoly V - C (eval x)) = -eval x • 1
    have h1 : Polynomial.aeval H (annPoly V - Polynomial.C ((annPoly V).eval x)) = (-(annPoly V).eval x) • 1 := by
      rw [map_sub, annPoly_aeval_eq_zero P h_idem h_comm (by rw [hH]), zero_sub,
        Polynomial.aeval_C, Algebra.algebraMap_eq_smul_one]
    have h2 : Polynomial.aeval H (annPoly V - Polynomial.C ((annPoly V).eval x))
        = (H - x • 1) * Polynomial.aeval H q := by
      rw [hq, map_mul, Polynomial.aeval_sub, Polynomial.aeval_X, Polynomial.aeval_C,
        Algebra.algebraMap_eq_smul_one]
    rw [h1] at h2
    -- (H - x•1) * (aeval H q) = -p(x) • 1, and both factors commute
    have hcomm : Commute (H - x • 1) (Polynomial.aeval H q) := by
      apply Commute.mul_left
      · -- H commutes with aeval H q
        rw [← Polynomial.aeval_X (R := ℝ) (A := Matrix (Fin N) (Fin N) ℝ) H]
        apply Commute.aeval (Commute.refl H)
      · -- x•1 commutes with everything
        apply Commute.smul_left
        exact Commute.one_right _
    refine ⟨{ val := H - x • 1
              inv := (-(annPoly V).eval x)⁻¹ • Polynomial.aeval H q
              val_inv := ?_
              inv_val := ?_ }, rfl⟩
    · rw [Algebra.smul_mul_assoc, h2, smul_smul, neg_mul_comm, inv_mul_cancel₀ hp_eval, one_smul]
    · rw [Algebra.mul_smul_comm, h2, smul_smul, mul_neg, mul_inv_cancel₀ hp_eval, one_smul]
  -- contradiction with x ∈ spectrum H
  rw [spectrum.mem_iff, hH] at hx
  rw [Algebra.algebraMap_eq_smul_one, ← neg_sub, IsUnit.neg_iff] at hx
  exact hx hunit

/-- Main statement, part (b): ker H = im (prod P), pointwise. -/
theorem lemma2_kernel (P : Fin V → Matrix (Fin N) (Fin N) ℝ)
    (h_idem : ∀ v, P v * P v = P v) (h_comm : ∀ v w, Commute (P v) (P w))
    (H : Matrix (Fin N) (Fin N) ℝ) (hH : H = ∑ v, (1 - P v)) (x : Fin N → ℝ) :
    H.mulVec x = 0 ↔ ∃ y : Fin N → ℝ, x = (∏ v, P v).mulVec y := by
  classical
  constructor
  · -- forward: H x = 0 → x = (prod P) x
    intro hx
    have hdecomp : x = ∑ f : Fin V → Bool, (Q P f).mulVec x := by
      rw [← Matrix.mulVec_one x, ← Q_sum P h_idem h_comm, Matrix.mulVec_sum]
    rw [hdecomp]
    -- each term with falseCount f ≠ 0 vanishes
    have hterm : ∀ f : Fin V → Bool, falseCount f ≠ 0 → (Q P f).mulVec x = 0 := by
      intro f hf
      -- H * (Q f x) = falseCount f • (Q f x), and H (Q f x) is part of H x = 0
      have hHq : H * Q P f = (falseCount f : ℝ) • Q P f := by rw [hH]; exact H_mul_Q P h_idem h_comm f
      have : H.mulVec ((Q P f).mulVec x) = (falseCount f : ℝ) • (Q P f).mulVec x := by
        rw [← Matrix.mulVec_mulVec, hHq, Matrix.smul_mulVec_assoc]
      -- H (Q f x) = Q f (H x) since Q f commutes with H
      have hcomm : Commute (Q P f) H := by
        rw [hH]
        apply Commute.sum_right
        intro v _
        apply Commute.prod_right
        intro w _
        by_cases hw : f w
        · simp [hw]; exact (h_comm w v).symm
        · simp [hw]
          exact ((h_comm w v).sub_right (Commute.refl _)).symm
      have hHQ : H.mulVec ((Q P f).mulVec x) = (Q P f).mulVec (H.mulVec x) := by
        rw [← Matrix.mulVec_mulVec, hcomm.eq, Matrix.mulVec_mulVec]
      rw [hx, Matrix.mulVec_zero] at hHQ
      rw [hHQ] at this
      have hf' : (falseCount f : ℝ) ≠ 0 := Nat.cast_ne_zero.2 hf
      exact smul_eq_zero.1 this |>.resolve_left hf'
    -- so only the f ≡ true term survives, and that term is (prod P) x
    rw [Finset.sum_eq_single (fun _ => true)]
    · rw [prod_P_eq_Q_true]
    · intro f _ hf_ne
      exact hterm f (by
        by_contra hfc
        apply hf_ne
        funext v
        by_contra hv
        -- f v ≠ true means f v = false, giving a nonempty subtype
        have : Nonempty {w : Fin V // f w = false} := ⟨⟨v, by cases hfv : f v <;> simp_all⟩⟩
        exact hfc (Fintype.card_ne_zero.2 this))
    · intro hcontra
      exact absurd rfl hcontra
  · -- backward: x = (prod P) y → H x = 0
    rintro ⟨y, rfl⟩
    have hzero : H * (∏ v, P v) = 0 := by
      rw [hH, Finset.sum_mul]
      refine Finset.sum_eq_zero fun v _ => ?_
      -- (1 - P v) * prod P = 0
      rw [mul_prod_of_commute _ _ (fun w => by
        by_cases hw : w = v
        · subst hw; exact ((h_comm v v).sub_right (Commute.refl _)).symm
        · exact ((h_comm w v).sub_right (Commute.refl _)).symm)]
      rw [Finset.mul_prod_erase _ _ (Finset.mem_univ v), mul_assoc,
        show (1 - P v) * P v = 0 by noncomm_ring [h_idem v], zero_mul]
    rw [Matrix.mulVec_mulVec, hzero, Matrix.zero_mulVec]

/-- Part (c): any two distinct eigenvalues differ by a positive integer ≤ V. -/
theorem lemma2_gap (P : Fin V → Matrix (Fin N) (Fin N) ℝ)
    (h_idem : ∀ v, P v * P v = P v) (h_comm : ∀ v w, Commute (P v) (P w))
    (H : Matrix (Fin N) (Fin N) ℝ) (hH : H = ∑ v, (1 - P v))
    {x y : ℝ} (hx : x ∈ spectrum ℝ H) (hy : y ∈ spectrum ℝ H) (hxy : x < y) :
    ∃ d : ℕ, 0 < d ∧ d ≤ V ∧ x + (d : ℝ) = y := by
  classical
  obtain ⟨i, hi⟩ := lemma2_spectrum P h_idem h_comm H hH x hx
  obtain ⟨j, hj⟩ := lemma2_spectrum P h_idem h_comm H hH y hy
  refine ⟨j - i, by omega, by omega, ?_⟩
  rw [hi, hj]
  push_cast
  omega

end Lemma2Commuting

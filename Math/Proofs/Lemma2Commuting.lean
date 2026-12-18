import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Algebra.Spectrum
import Mathlib.Data.Matrix.Basic
import Mathlib.LinearAlgebra.Matrix.Symmetric
import Mathlib.Data.Fintype.Basic
import Mathlib.Data.Finset.NoncommProd
import Mathlib.Tactic.LinearCombination
import Mathlib.Algebra.Polynomial.Div
import Mathlib.Tactic.NoncommRing
import Mathlib.RingTheory.Adjoin.Basic
import Mathlib.Algebra.BigOperators.Ring
import Mathlib.Algebra.Polynomial.AlgebraMap

open Matrix BigOperators

/- Lemma 2 (manuscript `lem:commuting`, proof in `Math/Proofs/M-002.md`).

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
summing to the identity.

The products over `v` are products of pairwise commuting matrices. In the statement of (b)
the product of the `P v` is `Finset.noncommProd`, which is well defined exactly because the
family commutes. In the proofs, the commuting family generates a commutative subalgebra
(`bridge`), where the products are ordinary `Finset.prod`s, and the results are mapped back. -/

namespace Lemma2Commuting

variable {N V : ℕ}

/-! ### The Boolean-spectral terms, in a commutative ring

The pairwise-commuting idempotents `P v` generate a commutative subalgebra of the
matrix algebra (see `bridge`). Inside a commutative ring the products below are
ordinary `Finset.prod`s, and all the algebra is carried out there. -/

section Generic

variable {R : Type*} [CommRing R] [Algebra ℝ R]

/-- The Boolean-spectral terms of the family `p`. -/
private def Q (p : Fin V → R) (f : Fin V → Bool) : R :=
  ∏ v, if f v then p v else (1 - p v)

/-- Each Q f is idempotent. -/
private theorem Q_mul_self (p : Fin V → R) (h_idem : ∀ v, p v * p v = p v)
    (f : Fin V → Bool) : Q p f * Q p f = Q p f := by
  classical
  unfold Q
  rw [← Finset.prod_mul_distrib]
  refine Finset.prod_congr rfl fun v _ => ?_
  by_cases hf : f v
  · simp only [hf, ↓reduceIte]
    exact h_idem v
  · simp only [hf, Bool.false_eq_true, ↓reduceIte]
    linear_combination h_idem v

/-- Q f * Q g = 0 for f ≠ g. -/
private theorem Q_mul_of_ne (p : Fin V → R) (h_idem : ∀ v, p v * p v = p v)
    {f g : Fin V → Bool} (hfg : f ≠ g) : Q p f * Q p g = 0 := by
  classical
  obtain ⟨v, hv⟩ : ∃ v, f v ≠ g v := by
    by_contra! hall
    exact hfg (funext hall)
  unfold Q
  rw [← Finset.prod_mul_distrib]
  refine Finset.prod_eq_zero (Finset.mem_univ v) ?_
  cases hf : f v <;> cases hg : g v
  · exact absurd (hf.trans hg.symm) hv
  · simp only [hf, hg, Bool.false_eq_true, ↓reduceIte]
    linear_combination -(h_idem v)
  · simp only [hf, hg, Bool.false_eq_true, ↓reduceIte]
    linear_combination -(h_idem v)
  · exact absurd (hf.trans hg.symm) hv

/-- Orthogonality: Q f * Q g = if f = g then Q f else 0. -/
private theorem Q_mul_Q (p : Fin V → R) (h_idem : ∀ v, p v * p v = p v)
    (f g : Fin V → Bool) : Q p f * Q p g = if f = g then Q p f else 0 := by
  by_cases hfg : f = g
  · rw [hfg, if_pos rfl, Q_mul_self p h_idem]
  · rw [if_neg hfg, Q_mul_of_ne p h_idem hfg]

/-- The Boolean partition of unity: sum_f Q f = 1. -/
private theorem Q_sum (p : Fin V → R) : ∑ f : Fin V → Bool, Q p f = 1 := by
  classical
  have key : (∑ f : Fin V → Bool, ∏ v, (if f v then p v else (1 - p v)))
      = ∏ v, ∑ b : Bool, (if b then p v else (1 - p v)) :=
    (Fintype.prod_sum fun v (b : Bool) => if b then p v else (1 - p v)).symm
  unfold Q
  rw [key]
  refine Finset.prod_eq_one fun v _ => ?_
  rw [Fintype.sum_bool]
  simp

/-- (1 - p v) * Q f = if f v then 0 else Q f. -/
private theorem one_sub_P_mul_Q (p : Fin V → R) (h_idem : ∀ v, p v * p v = p v)
    (v : Fin V) (f : Fin V → Bool) :
    (1 - p v) * Q p f = if f v then 0 else Q p f := by
  classical
  unfold Q
  rw [← Finset.mul_prod_erase Finset.univ (fun w => if f w then p w else (1 - p w))
    (Finset.mem_univ v)]
  by_cases hf : f v
  · simp only [hf, ↓reduceIte]
    rw [← mul_assoc, show (1 - p v) * p v = 0 by linear_combination -(h_idem v), zero_mul]
  · simp only [hf, Bool.false_eq_true, ↓reduceIte]
    rw [← mul_assoc, show (1 - p v) * (1 - p v) = 1 - p v by linear_combination h_idem v]

/-- The number of v with f v = false. -/
private noncomputable def falseCount (f : Fin V → Bool) : ℕ :=
  Fintype.card {v : Fin V // f v = false}

/-- H * Q f = falseCount f • Q f, where H = sum_v (1 - p v). -/
private theorem H_mul_Q (p : Fin V → R) (h_idem : ∀ v, p v * p v = p v)
    (f : Fin V → Bool) :
    (∑ v, (1 - p v)) * Q p f = (falseCount f : ℝ) • Q p f := by
  classical
  calc (∑ v, (1 - p v)) * Q p f
      = ∑ v, (1 - p v) * Q p f := by rw [Finset.sum_mul]
    _ = ∑ v, (if f v then 0 else Q p f) := by
        refine Finset.sum_congr rfl fun v _ => one_sub_P_mul_Q p h_idem v f
    _ = (falseCount f : ℝ) • Q p f := by
        have : ∑ v, (if f v then (0 : R) else Q p f)
            = ∑ v ∈ Finset.univ.filter (fun v => f v = false), Q p f := by
          rw [Finset.sum_filter]
          refine Finset.sum_congr rfl fun v _ => ?_
          by_cases hv : f v = false <;> simp [hv]
        rw [this, Finset.sum_const, ← Nat.cast_smul_eq_nsmul ℝ, falseCount]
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
private theorem annPoly_aeval_eq_zero (p : Fin V → R) (h_idem : ∀ v, p v * p v = p v) :
    Polynomial.aeval (∑ v, (1 - p v)) (annPoly V) = 0 := by
  classical
  set H : R := ∑ v, (1 - p v) with hH_def
  have hstep : ∀ (f : Fin V → Bool) (j : ℕ),
      (H - algebraMap ℝ R (j : ℝ)) * Q p f = ((falseCount f : ℝ) - j) • Q p f := by
    intro f j
    rw [sub_mul, H_mul_Q p h_idem, Algebra.algebraMap_eq_smul_one, smul_mul_assoc, one_mul,
      sub_smul]
  have hprod : ∀ (f : Fin V → Bool) (n : ℕ),
      (∏ j ∈ Finset.range n, (H - algebraMap ℝ R (j : ℝ))) * Q p f
      = (∏ j ∈ Finset.range n, ((falseCount f : ℝ) - j)) • Q p f := by
    intro f n
    induction n with
    | zero => simp
    | succ n ih =>
      rw [Finset.prod_range_succ, Finset.prod_range_succ, mul_assoc, hstep f n, mul_smul_comm,
        ih, smul_smul, mul_comm]
  have hzero : ∀ f : Fin V → Bool,
      (∏ j ∈ Finset.range (V + 1), (H - algebraMap ℝ R (j : ℝ))) * Q p f = 0 := by
    intro f
    rw [hprod f (V + 1)]
    have hmem : falseCount f ∈ Finset.range (V + 1) := by
      refine Finset.mem_range.2 (Nat.lt_succ_of_le ?_)
      unfold falseCount
      calc Fintype.card {v : Fin V // f v = false} ≤ Fintype.card (Fin V) :=
            Fintype.card_subtype_le _
        _ = V := Fintype.card_fin V
    rw [Finset.prod_eq_zero hmem (sub_self _), zero_smul]
  have hmap : Polynomial.aeval H (annPoly V)
      = ∏ j ∈ Finset.range (V + 1), (H - algebraMap ℝ R (j : ℝ)) := by
    simp only [annPoly, map_prod, map_sub, Polynomial.aeval_X, Polynomial.aeval_C]
  rw [hmap]
  calc (∏ j ∈ Finset.range (V + 1), (H - algebraMap ℝ R (j : ℝ)))
      = (∏ j ∈ Finset.range (V + 1), (H - algebraMap ℝ R (j : ℝ))) * ∑ f, Q p f := by
        rw [Q_sum, mul_one]
    _ = 0 := by
        rw [Finset.mul_sum]
        exact Finset.sum_eq_zero fun f _ => hzero f

end Generic

/-! ### The bridge: pairwise commuting matrices live in a commutative subalgebra -/

/-- A pairwise commuting family of matrices lifts to a family in a commutative `ℝ`-algebra
`C` with an algebra map `φ : C →ₐ[ℝ] Matrix`. Idempotence lifts too, because `φ` is injective. -/
private theorem bridge (P : Fin V → Matrix (Fin N) (Fin N) ℝ)
    (h_idem : ∀ v, P v * P v = P v) (h_comm : ∀ v w, Commute (P v) (P w)) :
    ∃ (C : Type) (_ : CommRing C) (_ : Algebra ℝ C) (φ : C →ₐ[ℝ] Matrix (Fin N) (Fin N) ℝ)
      (p : Fin V → C), (∀ v, φ (p v) = P v) ∧ (∀ v, p v * p v = p v) := by
  have hc : ∀ a ∈ Set.range P, ∀ b ∈ Set.range P, a * b = b * a := by
    rintro _ ⟨v, rfl⟩ _ ⟨w, rfl⟩
    exact (h_comm v w).eq
  letI : CommRing (Algebra.adjoin ℝ (Set.range P)) := Algebra.adjoinCommRingOfComm ℝ hc
  exact ⟨Algebra.adjoin ℝ (Set.range P), inferInstance, inferInstance,
    (Algebra.adjoin ℝ (Set.range P)).val,
    fun v => ⟨P v, Algebra.subset_adjoin ⟨v, rfl⟩⟩, fun v => rfl,
    fun v => Subtype.ext (h_idem v)⟩

/-- The `noncommProd` of the family is the image of the ordinary product. -/
private theorem map_prod_eq_noncommProd {C : Type} [CommRing C] [Algebra ℝ C]
    (φ : C →ₐ[ℝ] Matrix (Fin N) (Fin N) ℝ) (p : Fin V → C)
    (P : Fin V → Matrix (Fin N) (Fin N) ℝ) (hφ : ∀ v, φ (p v) = P v)
    (s : Finset (Fin V)) (hc : (s : Set (Fin V)).Pairwise (Commute on P)) :
    φ (∏ v ∈ s, p v) = s.noncommProd P hc := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert a s ha ih =>
    rw [Finset.prod_insert ha, _root_.map_mul, hφ a, Finset.noncommProd_insert_of_not_mem _ _ _ _ ha,
      ih]

/-- p(H) = 0 for matrices. -/
private theorem annPoly_aeval_matrix (P : Fin V → Matrix (Fin N) (Fin N) ℝ)
    (h_idem : ∀ v, P v * P v = P v) (h_comm : ∀ v w, Commute (P v) (P w)) :
    Polynomial.aeval (∑ v, (1 - P v)) (annPoly V) = 0 := by
  obtain ⟨C, _, _, φ, p, hφ, hp⟩ := bridge P h_idem h_comm
  have h := annPoly_aeval_eq_zero p hp
  have hH : (∑ v, (1 - P v)) = φ (∑ v, (1 - p v)) := by
    simp [map_sum, map_sub, hφ]
  rw [hH, Polynomial.aeval_algHom_apply, h, map_zero]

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
    obtain ⟨q, hq⟩ := Polynomial.X_sub_C_dvd_sub_C_eval (a := x) (p := annPoly V)
    set c : ℝ := (annPoly V).eval x with hc
    -- aeval H (annPoly V - C c) = -(c • 1)
    have h1 : Polynomial.aeval H (annPoly V - Polynomial.C c)
        = -(c • (1 : Matrix (Fin N) (Fin N) ℝ)) := by
      rw [_root_.map_sub, hH, annPoly_aeval_matrix P h_idem h_comm, zero_sub,
        Polynomial.aeval_C, Algebra.algebraMap_eq_smul_one]
    have h2 : Polynomial.aeval H (annPoly V - Polynomial.C c)
        = (H - x • 1) * Polynomial.aeval H q := by
      rw [hq, _root_.map_mul, _root_.map_sub, Polynomial.aeval_X, Polynomial.aeval_C,
        Algebra.algebraMap_eq_smul_one]
    rw [h1] at h2
    -- (H - x•1) * (aeval H q) = -(c • 1), and both factors commute
    have hcomm : Commute (H - x • 1) (Polynomial.aeval H q) := by
      have h := (Commute.all (Polynomial.X - Polynomial.C x) q).map
        (Polynomial.aeval H : Polynomial ℝ →ₐ[ℝ] Matrix (Fin N) (Fin N) ℝ)
      simpa [Algebra.algebraMap_eq_smul_one] using h
    have hc0 : c ≠ 0 := hp_eval
    have hmul : (H - x • 1) * ((-c)⁻¹ • Polynomial.aeval H q) = 1 := by
      rw [Algebra.mul_smul_comm, ← h2, smul_neg, smul_smul, inv_neg, neg_mul,
        inv_mul_cancel₀ hc0, neg_smul, one_smul, neg_neg]
    refine ⟨{ val := H - x • 1
              inv := (-c)⁻¹ • Polynomial.aeval H q
              val_inv := hmul
              inv_val := ?_ }, rfl⟩
    rw [Algebra.smul_mul_assoc, ← hcomm.eq, ← Algebra.mul_smul_comm]
    exact hmul
  -- contradiction with x ∈ spectrum H
  rw [spectrum.mem_iff] at hx
  rw [Algebra.algebraMap_eq_smul_one, ← neg_sub, IsUnit.neg_iff] at hx
  exact hx hunit

/-- Main statement, part (b): ker H = im (prod P), pointwise. The product is the
`noncommProd` of the pairwise commuting family. -/
theorem lemma2_kernel (P : Fin V → Matrix (Fin N) (Fin N) ℝ)
    (h_idem : ∀ v, P v * P v = P v) (h_comm : ∀ v w, Commute (P v) (P w))
    (H : Matrix (Fin N) (Fin N) ℝ) (hH : H = ∑ v, (1 - P v)) (x : Fin N → ℝ) :
    H.mulVec x = 0 ↔ ∃ y : Fin N → ℝ,
      x = (Finset.univ.noncommProd P (fun v _ w _ _ => h_comm v w)).mulVec y := by
  classical
  obtain ⟨C, _, _, φ, p, hφ, hp⟩ := bridge P h_idem h_comm
  have hHφ : H = φ (∑ v, (1 - p v)) := by
    rw [hH]
    simp [map_sum, map_sub, hφ]
  have hprodφ : Finset.univ.noncommProd P (fun v _ w _ _ => h_comm v w)
      = φ (Q p (fun _ => true)) := by
    rw [← map_prod_eq_noncommProd φ p P hφ Finset.univ (fun v _ w _ _ => h_comm v w)]
    congr 1
  constructor
  · -- forward: H x = 0 → x = (prod P) x
    intro hx
    have hQsum : (∑ f : Fin V → Bool, φ (Q p f)) = 1 := by
      rw [← _root_.map_sum, Q_sum, _root_.map_one]
    have hdecomp : x = ∑ f : Fin V → Bool, (φ (Q p f)).mulVec x := by
      calc x = (1 : Matrix (Fin N) (Fin N) ℝ).mulVec x := (Matrix.one_mulVec x).symm
        _ = (∑ f : Fin V → Bool, φ (Q p f)).mulVec x := by rw [hQsum]
        _ = ∑ f : Fin V → Bool, (φ (Q p f)).mulVec x := by
          funext i
          simp [Matrix.mulVec, dotProduct, Matrix.sum_apply, Finset.sum_mul]
          rw [Finset.sum_comm]
    -- each term with falseCount f ≠ 0 vanishes
    have hterm : ∀ f : Fin V → Bool, falseCount f ≠ 0 → (φ (Q p f)).mulVec x = 0 := by
      intro f hf
      have hHq : H * φ (Q p f) = (falseCount f : ℝ) • φ (Q p f) := by
        rw [hHφ, ← _root_.map_mul, H_mul_Q p hp f, _root_.map_smul]
      have h1 : H.mulVec ((φ (Q p f)).mulVec x)
          = (falseCount f : ℝ) • (φ (Q p f)).mulVec x := by
        rw [Matrix.mulVec_mulVec, hHq, Matrix.smul_mulVec_assoc]
      have hcomm : Commute (φ (Q p f)) H := by
        rw [hHφ]
        exact (Commute.all (Q p f) (∑ v, (1 - p v))).map φ
      have hHQ : H.mulVec ((φ (Q p f)).mulVec x) = (φ (Q p f)).mulVec (H.mulVec x) := by
        rw [Matrix.mulVec_mulVec, ← hcomm.eq, Matrix.mulVec_mulVec]
      rw [hx, Matrix.mulVec_zero] at hHQ
      rw [hHQ] at h1
      have hf' : (falseCount f : ℝ) ≠ 0 := Nat.cast_ne_zero.2 hf
      exact (smul_eq_zero.1 h1.symm).resolve_left hf'
    refine ⟨x, ?_⟩
    rw [hprodφ]
    calc x = ∑ f : Fin V → Bool, (φ (Q p f)).mulVec x := hdecomp
      _ = (φ (Q p (fun _ => true))).mulVec x := by
        rw [Finset.sum_eq_single (fun _ => true)]
        · intro f _ hf_ne
          refine hterm f ?_
          intro hfc
          apply hf_ne
          funext v
          by_contra hv
          have : Nonempty {w : Fin V // f w = false} :=
            ⟨⟨v, by simpa using hv⟩⟩
          exact (Fintype.card_pos_iff.2 this).ne' hfc
        · intro hcontra
          exact absurd (Finset.mem_univ _) hcontra
  · -- backward: x = (prod P) y → H x = 0
    rintro ⟨y, rfl⟩
    have hzeroC : (∑ v, (1 - p v)) * Q p (fun _ => true) = 0 := by
      rw [H_mul_Q p hp]
      have : falseCount (fun _ : Fin V => true) = 0 := by
        unfold falseCount
        simp
      rw [this]
      simp
    have hzero : H * Finset.univ.noncommProd P (fun v _ w _ _ => h_comm v w) = 0 := by
      rw [hprodφ, hHφ, ← _root_.map_mul, hzeroC, _root_.map_zero]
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
  have hlt : (i : ℕ) < (j : ℕ) := by
    have h : ((i : ℕ) : ℝ) < ((j : ℕ) : ℝ) := by
      rw [← hi, ← hj]
      exact hxy
    exact_mod_cast h
  have hjV := j.isLt
  refine ⟨(j : ℕ) - (i : ℕ), by omega, by omega, ?_⟩
  rw [hi, hj, Nat.cast_sub hlt.le]
  ring

end Lemma2Commuting

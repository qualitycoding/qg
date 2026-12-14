import Mathlib.LinearAlgebra.Matrix.Spectrum
import Mathlib.LinearAlgebra.Matrix.PosDef
import Mathlib.LinearAlgebra.Matrix.Rank
import Mathlib.LinearAlgebra.Matrix.Basic

open Matrix LinearMap

variable {N : ℕ} (P : Matrix (Fin N) (Fin N) ℝ)

/-- Lemma 1: Idempotent gap.
Let `P` be an `N × N` real symmetric idempotent matrix with `0 < rank P < N`.
Then:
1. The spectrum of `P` is a subset of `{0, 1}`.
2. The spectrum of `H = 1 - P` is a subset of `{0, 1}`.
3. `0` is an eigenvalue of `H` (ground state exists, since `rank P < N`).
4. `1` is an eigenvalue of `H` (gap exists, since `rank P > 0`).
5. `H` is positive semi-definite.
Consequently, the spectral gap of `H` above its ground state is exactly 1.
-/
theorem lemma1_idempotent_gap
    (h_symm : P.IsSymm)
    (h_idem : P * P = P)
    (h_rank_pos : 0 < P.rank)
    (h_rank_lt : P.rank < N) :
    spectrum ℝ P ⊆ ({0, 1} : Set ℝ) ∧
    spectrum ℝ (1 - P) ⊆ ({0, 1} : Set ℝ) ∧
    (0 : ℝ) ∈ spectrum ℝ (1 - P) ∧
    (1 : ℝ) ∈ spectrum ℝ (1 - P) ∧
    (1 - P).IsPosSemidef := by

  -- =========================================================================
  -- Goal 1: The spectrum of P is a subset of {0, 1}
  -- Proof: If x is in the spectrum, P - x•I is not invertible. 
  -- But (P - x•I)(P - (1-x)•I) = P² - P - x(1-x)I = -x(1-x)I.
  -- If x ≠ 0 and x ≠ 1, then -x(1-x) is invertible, making P - x•I invertible, a contradiction.
  -- =========================================================================
  have h_spec_P : spectrum ℝ P ⊆ ({0, 1} : Set ℝ) := by
    intro x hx
    by_contra! h
    have h_ne_0 : x ≠ 0 := h.1
    have h_ne_1 : x ≠ 1 := h.2
    let f := P.toLin'
    have h_idem_f : f.comp f = f := by
      rw [← toLin'_mul, h_idem, toLin'_one]
    have h_f_inv : IsUnit (f - x • (1 : End ℝ (Fin N → ℝ))) := by
      use (1 / (x * (1 - x))) • (f - (1 - x) • (1 : End ℝ (Fin N → ℝ)))
      ext v
      simp [comp_apply, smul_apply, sub_apply, one_apply, id_apply, h_idem_f]
      ring_nf
      <;> field_simp [h_ne_0, h_ne_1]
      <;> ring_nf
    have h_not_inv : ¬ IsUnit (f - x • (1 : End ℝ (Fin N → ℝ))) := by
      simpa [spectrum, toLin'] using hx
    exact h_not_inv h_f_inv

  -- =========================================================================
  -- Goal 2: The spectrum of H = 1 - P is a subset of {0, 1}
  -- Proof: 1 - P is also symmetric and idempotent, so the exact same logic applies.
  -- =========================================================================
  have h_spec_H : spectrum ℝ (1 - P) ⊆ ({0, 1} : Set ℝ) := by
    intro x hx
    have h_idem_1_P : (1 - P) * (1 - P) = 1 - P := by
      rw [Matrix.mul_sub, Matrix.mul_sub, h_idem, Matrix.one_mul, Matrix.sub_mul, Matrix.one_mul]
      simp [Matrix.sub_sub]
    let g := (1 - P).toLin'
    have h_idem_g : g.comp g = g := by
      rw [← toLin'_mul, h_idem_1_P, toLin'_one]
    by_contra! h
    have h_ne_0 : x ≠ 0 := h.1
    have h_ne_1 : x ≠ 1 := h.2
    have h_g_inv : IsUnit (g - x • (1 : End ℝ (Fin N → ℝ))) := by
      use (1 / (x * (1 - x))) • (g - (1 - x) • (1 : End ℝ (Fin N → ℝ)))
      ext v
      simp [comp_apply, smul_apply, sub_apply, one_apply, id_apply, h_idem_g]
      ring_nf
      <;> field_simp [h_ne_0, h_ne_1]
      <;> ring_nf
    have h_not_inv : ¬ IsUnit (g - x • (1 : End ℝ (Fin N → ℝ))) := by
      simpa [spectrum, toLin'] using hx
    exact h_not_inv h_g_inv

  -- =========================================================================
  -- Goal 3: 0 ∈ spectrum ℝ (1 - P)  (i.e., 1 is an eigenvalue of P)
  -- Proof: rank P > 0 means P ≠ 0. Thus there is some vector v where P•v ≠ 0.
  -- Let u = P•v. Then P•u = P²•v = P•v = u. Since u ≠ 0, u is an eigenvector of P 
  -- with eigenvalue 1, making it an eigenvector of (1 - P) with eigenvalue 0.
  -- =========================================================================
  have h_zero_in_spec_H : (0 : ℝ) ∈ spectrum ℝ (1 - P) := by
    have h_P_ne_zero : P ≠ 0 := by
      intro h
      rw [h] at h_rank_pos
      norm_num at h_rank_pos
    have h_exists_nonzero : ∃ i j, P i j ≠ 0 := by
      simpa [Matrix.ext_iff] using h_P_ne_zero
    obtain ⟨i, j, h_ne_zero⟩ := h_exists_nonzero
    let v : Fin N → ℝ := fun k => if k = j then 1 else 0
    have h_Pv_ne_zero : P.mulVec v ≠ 0 := by
      intro h
      have h1 : (P.mulVec v) i = 0 := by rw [h]; simp
      have h2 : (P.mulVec v) i = P i j := by
        simp [Matrix.mulVec, v, Finset.sum_ite_eq', ite_eq_right_iff]
        <;> aesop
      rw [h2] at h1
      exact h_ne_zero h1
    let u := P.mulVec v
    have h_Pu_eq_u : P.mulVec u = u := by
      rw [← Matrix.mulVec_mulVec, h_idem]
    have h_u_ne_zero : u ≠ 0 := by
      intro h
      rw [h] at h_Pv_ne_zero
      exact h_Pv_ne_zero rfl
    have h_eigen_H : ∃ (w : Fin N → ℝ), w ≠ 0 ∧ (1 - P).mulVec w = (0 : ℝ) • w := by
      use u
      constructor
      · exact h_u_ne_zero
      · ext k
        simp [Matrix.mulVec, Matrix.sub_mulVec, h_Pu_eq_u]
        <;> ring_nf
    simpa [spectrum, toLin'] using h_eigen_H

  -- =========================================================================
  -- Goal 4: 1 ∈ spectrum ℝ (1 - P)  (i.e., 0 is an eigenvalue of P)
  -- Proof: rank P < N means P is not full rank, hence not invertible.
  -- Therefore, 0 is in the spectrum of P, meaning there is a non-zero u with P•u = 0.
  -- Then (1 - P)•u = u - 0 = u = 1•u, so 1 is an eigenvalue of (1 - P).
  -- =========================================================================
  have h_one_in_spec_H : (1 : ℝ) ∈ spectrum ℝ (1 - P) := by
    have h_P_not_inv : ¬ IsUnit P := by
      intro h
      have h_rank : P.rank = N := by
        rw [Matrix.isUnit_iff_rank_eq] at h
        exact h
      linarith
    have h0_in_spec_P : (0 : ℝ) ∈ spectrum ℝ P := by
      rw [mem_spectrum_zero_iff_not_isUnit]
      exact h_P_not_inv
    have h_exists_eigenvector_0 : ∃ (u : Fin N → ℝ), u ≠ 0 ∧ P.mulVec u = 0 := by
      have h_not_inj : ¬ Function.Injective P.toLin' := by
        intro h_inj
        have h_unit : IsUnit P.toLin' := by
          exact FiniteDimensional.injective_iff_isUnit.mp h_inj
        have h_unit_P : IsUnit P := by
          simpa [toLin'] using h_unit
        contradiction
      have h_ker : ∃ u, u ≠ 0 ∧ P.toLin' u = 0 := by
        simpa [Function.Injective] using h_not_inj
      obtain ⟨u, hu_ne_zero, hu_ker⟩ := h_ker
      use u
      constructor
      · exact hu_ne_zero
      · simpa [toLin'_apply] using hu_ker
    obtain ⟨u, hu_ne_zero, hu_ker⟩ := h_exists_eigenvector_0
    have h_eigen_H : ∃ (w : Fin N → ℝ), w ≠ 0 ∧ (1 - P).mulVec w = (1 : ℝ) • w := by
      use u
      constructor
      · exact hu_ne_zero
      · ext k
        simp [Matrix.mulVec, Matrix.sub_mulVec, hu_ker]
        <;> ring_nf
    simpa [spectrum, toLin'] using h_eigen_H

  -- =========================================================================
  -- Goal 5: H = 1 - P is positive semi-definite
  -- Proof: A real symmetric matrix is positive semi-definite iff all its 
  -- eigenvalues are ≥ 0. We know H is symmetric and its spectrum is in {0, 1}.
  -- =========================================================================
  have h_H_symm : (1 - P).IsSymm := by
    simp [Matrix.IsSymm, Matrix.sub_symm, h_symm, Matrix.one_symm]
  have h_H_pos_semidef : (1 - P).IsPosSemidef := by
    rw [Matrix.isPosSemidef_iff_forall_mem_spectrum_nonneg h_H_symm]
    intro x hx
    have h_x_in_01 : x ∈ ({0, 1} : Set ℝ) := h_spec_H hx
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at h_x_in_01
    rcases h_x_in_01 with (rfl | rfl) <;> norm_num

  -- Combine all proven parts into the final conjunction
  exact ⟨h_spec_P, h_spec_H, h_zero_in_spec_H, h_one_in_spec_H, h_H_pos_semidef⟩

import Mathlib.LinearAlgebra.Matrix.Spectrum
import Mathlib.LinearAlgebra.Matrix.Rank
import Mathlib.LinearAlgebra.Matrix.Basic

open Matrix

variable {N : ℕ} (P : Matrix (Fin N) (Fin N) ℝ)

/-- Lemma 1: Idempotent gap.
Let `P` be an `N × N` real symmetric idempotent matrix with `0 < rank P < N`.
Then:
1. The spectrum of `P` is a subset of `{0, 1}`.
2. The spectrum of `H = 1 - P` is a subset of `{0, 1}`.
3. `0` is an eigenvalue of `H` (ground state exists).
4. `1` is an eigenvalue of `H` (gap exists).
-/
theorem lemma1_idempotent_gap
    (h_symm : P.IsSymm)
    (h_idem : P * P = P)
    (h_rank_pos : 0 < P.rank)
    (h_rank_lt : P.rank < N) :
    spectrum ℝ P ⊆ ({0, 1} : Set ℝ) ∧
    spectrum ℝ (1 - P) ⊆ ({0, 1} : Set ℝ) ∧
    (0 : ℝ) ∈ spectrum ℝ (1 - P) ∧
    (1 : ℝ) ∈ spectrum ℝ (1 - P) := by

  -- Goal 1: The spectrum of P is a subset of {0, 1}
  have h_spec_P : spectrum ℝ P ⊆ ({0, 1} : Set ℝ) := by
    intro x hx
    by_contra! h
    have h_ne_0 : x ≠ 0 := h.1
    have h_ne_1 : x ≠ 1 := h.2
    let f := P.toLin'
    have h_idem_f : f.comp f = f := by rw [← toLin'_mul, h_idem, toLin'_one]
    have h_f_inv : IsUnit (f - x • (1 : End ℝ (Fin N → ℝ))) := by
      use (1 / (x * (1 - x))) • (f - (1 - x) • (1 : End ℝ (Fin N → ℝ)))
      ext v
      simp [comp_apply, smul_apply, sub_apply, one_apply, id_apply, h_idem_f]
      ring_nf <;> field_simp [h_ne_0, h_ne_1] <;> ring_nf
    have h_not_inv : ¬ IsUnit (f - x • (1 : End ℝ (Fin N → ℝ))) := by
      simpa [spectrum, toLin'] using hx
    exact h_not_inv h_f_inv

  -- Goal 2: The spectrum of H = 1 - P is a subset of {0, 1}
  have h_spec_H : spectrum ℝ (1 - P) ⊆ ({0, 1} : Set ℝ) := by
    intro x hx
    have h_idem_1_P : (1 - P) * (1 - P) = 1 - P := by
      rw [Matrix.mul_sub, Matrix.mul_sub, h_idem, Matrix.one_mul, Matrix.sub_mul, Matrix.one_mul]
      simp [Matrix.sub_sub]
    let g := (1 - P).toLin'
    have h_idem_g : g.comp g = g := by rw [← toLin'_mul, h_idem_1_P, toLin'_one]
    by_contra! h
    have h_ne_0 : x ≠ 0 := h.1
    have h_ne_1 : x ≠ 1 := h.2
    have h_g_inv : IsUnit (g - x • (1 : End ℝ (Fin N → ℝ))) := by
      use (1 / (x * (1 - x))) • (g - (1 - x) • (1 : End ℝ (Fin N → ℝ)))
      ext v
      simp [comp_apply, smul_apply, sub_apply, one_apply, id_apply, h_idem_g]
      ring_nf <;> field_simp [h_ne_0, h_ne_1] <;> ring_nf
    have h_not_inv : ¬ IsUnit (g - x • (1 : End ℝ (Fin N → ℝ))) := by
      simpa [spectrum, toLin'] using hx
    exact h_not_inv h_g_inv

  -- Goal 3: 0 ∈ spectrum ℝ (1 - P)
  have h_zero_in_spec_H : (0 : ℝ) ∈ spectrum ℝ (1 - P) := by
    have h_P_ne_zero : P ≠ 0 := by
      intro h; rw [h] at h_rank_pos; norm_num at h_rank_pos
    have h_exists_nonzero : ∃ i j, P i j ≠ 0 := by simpa [Matrix.ext_iff] using h_P_ne_zero
    obtain ⟨i, j, h_ne_zero⟩ := h_exists_nonzero
    let v : Fin N → ℝ := fun k => if k = j then 1 else 0
    have h_Pv_ne_zero : P.mulVec v ≠ 0 := by
      intro h
      have h1 : (P.mulVec v) i = 0 := by rw [h]; simp
      have h2 : (P.mulVec v) i = P i j := by
        simp [Matrix.mulVec, v, Finset.sum_ite_eq', ite_eq_right_iff] <;> aesop
      rw [h2] at h1; exact h_ne_zero h1
    let u := P.mulVec v
    have h_Pu_eq_u : P.mulVec u = u := by rw [← Matrix.mulVec_mulVec, h_idem]
    have h_u_ne_zero : u ≠ 0 := by intro h; rw [h] at h_Pv_ne_zero; exact h_Pv_ne_zero rfl
    have h_eigen_H : ∃ (w : Fin N → ℝ), w ≠ 0 ∧ (1 - P).mulVec w = (0 : ℝ) • w := by
      use u; constructor
      · exact h_u_ne_zero
      · ext k; simp [Matrix.mulVec, Matrix.sub_mulVec, h_Pu_eq_u] <;> ring_nf
    simpa [spectrum, toLin'] using h_eigen_H

  -- Goal 4: 1 ∈ spectrum ℝ (1 - P)
  have h_one_in_spec_H : (1 : ℝ) ∈ spectrum ℝ (1 - P) := by
    have h_P_ne_one : P ≠ 1 := by
      intro h
      rw [h] at h_rank_lt
      have : (1 : Matrix (Fin N) (Fin N) ℝ).rank = N := by simp [Matrix.rank_one]
      linarith
    have h_P_not_inv : ¬ IsUnit P := by
      intro h
      have h_P_eq_one : P = 1 := by
        calc
          P = P * 1 := by simp
          _ = P * (P * P⁻¹) := by rw [Matrix.mul_inv_of_isUnit h]
          _ = (P * P) * P⁻¹ := by rw [Matrix.mul_assoc]
          _ = P * P⁻¹ := by rw [h_idem]
          _ = 1 := by rw [Matrix.mul_inv_of_isUnit h]
      exact h_P_ne_one h_P_eq_one
    have h0_in_spec_P : (0 : ℝ) ∈ spectrum ℝ P := by
      rw [mem_spectrum_zero_iff_not_isUnit]; exact h_P_not_inv
    have h_exists_eigenvector_0 : ∃ (u : Fin N → ℝ), u ≠ 0 ∧ P.mulVec u = 0 := by
      have h_not_inj : ¬ Function.Injective P.toLin' := by
        intro h_inj
        have h_unit : IsUnit P.toLin' := by exact FiniteDimensional.injective_iff_isUnit.mp h_inj
        have h_unit_P : IsUnit P := by simpa [toLin'] using h_unit
        contradiction
      have h_ker : ∃ u, u ≠ 0 ∧ P.toLin' u = 0 := by simpa [Function.Injective] using h_not_inj
      obtain ⟨u, hu_ne_zero, hu_ker⟩ := h_ker
      use u; constructor
      · exact hu_ne_zero
      · simpa [toLin'_apply] using hu_ker
    obtain ⟨u, hu_ne_zero, hu_ker⟩ := h_exists_eigenvector_0
    have h_eigen_H : ∃ (w : Fin N → ℝ), w ≠ 0 ∧ (1 - P).mulVec w = (1 : ℝ) • w := by
      use u; constructor
      · exact hu_ne_zero
      · ext k; simp [Matrix.mulVec, Matrix.sub_mulVec, hu_ker] <;> ring_nf
    simpa [spectrum, toLin'] using h_eigen_H

  exact ⟨h_spec_P, h_spec_H, h_zero_in_spec_H, h_one_in_spec_H⟩

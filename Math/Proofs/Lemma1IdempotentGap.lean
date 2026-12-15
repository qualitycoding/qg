import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Algebra.Spectrum
import Mathlib.Data.Matrix.Rank
import Mathlib.Data.Matrix.Basic
import Mathlib.LinearAlgebra.Matrix.Symmetric

open Matrix

/-- Helper: If `M * v = c • v` for some `v ≠ 0`, then `c ∈ spectrum ℝ M`. -/
private lemma mem_spectrum_of_mulVec_eq {N : ℕ} (M : Matrix (Fin N) (Fin N) ℝ)
    {c : ℝ} {v : Fin N → ℝ} (hv : v ≠ 0) (hMv : M.mulVec v = c • v) :
    c ∈ spectrum ℝ M := by
  rw [spectrum.mem_iff]
  rintro ⟨u, hu⟩
  have h0 : (algebraMap ℝ (Matrix (Fin N) (Fin N) ℝ) c - M).mulVec v = 0 := by
    calc (algebraMap ℝ (Matrix (Fin N) (Fin N) ℝ) c - M).mulVec v
        = (c • (1 : Matrix (Fin N) (Fin N) ℝ) - M).mulVec v := by
            rw [Algebra.algebraMap_eq_smul_one]
      _ = (c • (1 : Matrix (Fin N) (Fin N) ℝ)).mulVec v - M.mulVec v := by
            rw [sub_mulVec]
      _ = c • ((1 : Matrix (Fin N) (Fin N) ℝ).mulVec v) - M.mulVec v := by
            rw [smul_mulVec_assoc]
      _ = c • v - c • v := by rw [one_mulVec, hMv]
      _ = 0 := sub_self _
  rw [← hu] at h0
  have hv0 : v = 0 := by
    calc v = (↑(u⁻¹ * u) : Matrix (Fin N) (Fin N) ℝ).mulVec v := by simp
      _ = ((↑u⁻¹ : Matrix (Fin N) (Fin N) ℝ) * (u : Matrix (Fin N) (Fin N) ℝ)).mulVec v := by
          rw [Units.val_mul]
      _ = (↑u⁻¹ : Matrix (Fin N) (Fin N) ℝ).mulVec ((u : Matrix (Fin N) (Fin N) ℝ).mulVec v) := by
          rw [mulVec_mulVec]
      _ = 0 := by rw [h0, mulVec_zero]
  exact hv hv0

/-- Helper: Any idempotent matrix `E` (`E * E = E`) has `spectrum ℝ E ⊆ {0, 1}`. -/
private lemma spectrum_subset_zero_one_of_idem {N : ℕ} (E : Matrix (Fin N) (Fin N) ℝ)
    (hE : E * E = E) :
    spectrum ℝ E ⊆ ({0, 1} : Set ℝ) := by
  intro x hx
  simp only [Set.mem_insert_iff, Set.mem_singleton_iff]
  by_contra! h
  obtain ⟨hx0, hx1⟩ := h
  rw [spectrum.mem_iff] at hx
  
  -- Algebraic identity: ((x-1)•1 + E) * (x•1 - E) = (x*(x-1))•1
  have h_alg :
      ((x - 1) • (1 : Matrix (Fin N) (Fin N) ℝ) + E) *
        (x • (1 : Matrix (Fin N) (Fin N) ℝ) - E) =
        (x * (x - 1)) • (1 : Matrix (Fin N) (Fin N) ℝ) := by
    rw [add_mul, mul_sub, mul_sub, smul_mul_assoc, one_mul, smul_mul_assoc, one_mul, mul_one, hE]
    ext i j
    simp [Matrix.sub_apply, Matrix.add_apply, Matrix.smul_apply, Matrix.one_apply]
    ring
    
  -- Since x ≠ 0 and x ≠ 1, the scalar x*(x-1) is non-zero, hence a unit in ℝ
  have h_c_ne_zero : x * (x - 1) ≠ 0 := mul_ne_zero hx0 (sub_ne_zero.mpr hx1)
  
  -- Map this unit through the algebraMap to show the RHS is a unit in the matrix algebra
  have h_c_unit : IsUnit ((x * (x - 1)) • (1 : Matrix (Fin N) (Fin N) ℝ)) := by
    rw [← Algebra.algebraMap_eq_smul_one]
    apply IsUnit.map (algebraMap ℝ (Matrix (Fin N) (Fin N) ℝ))
    exact isUnit_iff_ne_zero.mpr h_c_ne_zero
    
  -- Therefore, the right factor (x•1 - E) must also be a unit
  have h_right_unit : IsUnit (x • (1 : Matrix (Fin N) (Fin N) ℝ) - E) := by
    rw [← h_alg]
    exact h_c_unit
    
  -- Rewrite back to algebraMap to match the goal
  have h_right_unit' : IsUnit (algebraMap ℝ (Matrix (Fin N) (Fin N) ℝ) x - E) := by
    rw [Algebra.algebraMap_eq_smul_one] at h_right_unit
    exact h_right_unit
    
  exact hx h_right_unit'

/-- Lemma 1: Idempotent gap.
Let `P` be an `N × N` real symmetric idempotent matrix with `0 < rank P < N`.
Then:
1. The spectrum of `P` is a subset of `{0, 1}`.
2. The spectrum of `H = 1 - P` is a subset of `{0, 1}`.
3. `0` is an eigenvalue of `H` (ground state exists).
4. `1` is an eigenvalue of `H` (gap exists).
-/
theorem lemma1_idempotent_gap {N : ℕ} (P : Matrix (Fin N) (Fin N) ℝ)
    (_h_symm : P.IsSymm)
    (h_idem : P * P = P)
    (h_rank_pos : 0 < P.rank)
    (h_rank_lt : P.rank < N) :
    spectrum ℝ P ⊆ ({0, 1} : Set ℝ) ∧
    spectrum ℝ (1 - P) ⊆ ({0, 1} : Set ℝ) ∧
    (0 : ℝ) ∈ spectrum ℝ (1 - P) ∧
    (1 : ℝ) ∈ spectrum ℝ (1 - P) := by
  -- 1. spectrum ℝ P ⊆ {0, 1}
  have h_spec_P : spectrum ℝ P ⊆ ({0, 1} : Set ℝ) :=
    spectrum_subset_zero_one_of_idem P h_idem

  -- 2. spectrum ℝ (1 - P) ⊆ {0, 1}
  have h_idem_H : (1 - P) * (1 - P) = 1 - P := by
    calc (1 - P) * (1 - P) = 1 - P - P + P * P := by noncomm_ring
      _ = 1 - P := by rw [h_idem]; abel
  have h_spec_H : spectrum ℝ (1 - P) ⊆ ({0, 1} : Set ℝ) :=
    spectrum_subset_zero_one_of_idem (1 - P) h_idem_H

  -- 3. 0 ∈ spectrum ℝ (1 - P): pick a nonzero column of P as eigenvector
  have h_zero_in_spec_H : (0 : ℝ) ∈ spectrum ℝ (1 - P) := by
    have hP0 : P ≠ 0 := by
      rintro rfl
      simp at h_rank_pos
    obtain ⟨i, j, hij⟩ : ∃ i j, P i j ≠ 0 := by
      by_contra! h
      exact hP0 (Matrix.ext fun i j => h i j)
    let e : Fin N → ℝ := Pi.single j 1
    let u := P.mulVec e
    have hu_ne : u ≠ 0 := by
      intro hu
      have hi : u i = 0 := congr_fun hu i
      simp [u, e, mulVec_single] at hi
      exact hij hi
    have hHu : (1 - P).mulVec u = (0 : ℝ) • u := by
      rw [sub_mulVec, one_mulVec, zero_smul, sub_eq_zero]
      dsimp [u]
      rw [mulVec_mulVec, h_idem]
    exact mem_spectrum_of_mulVec_eq (1 - P) hu_ne hHu

  -- 4. 1 ∈ spectrum ℝ (1 - P): P cannot be injective since rank P < N
  have h_one_in_spec_H : (1 : ℝ) ∈ spectrum ℝ (1 - P) := by
    have h_not_inj : ¬ Function.Injective P.mulVecLin := by
      intro hinj
      have h_eq : P.rank = N := by
        rw [Matrix.rank, LinearMap.finrank_range_of_inj hinj, Module.finrank_pi, Fintype.card_fin]
      linarith
    rw [← LinearMap.ker_eq_bot, ← ne_eq, Submodule.ne_bot_iff] at h_not_inj
    obtain ⟨u, hu_ker, hu_ne⟩ := h_not_inj
    rw [LinearMap.mem_ker, mulVecLin_apply] at hu_ker
    have hHu : (1 - P).mulVec u = (1 : ℝ) • u := by
      rw [sub_mulVec, one_mulVec, one_smul, hu_ker, sub_zero]
    exact mem_spectrum_of_mulVec_eq (1 - P) hu_ne hHu

  exact ⟨h_spec_P, h_spec_H, h_zero_in_spec_H, h_one_in_spec_H⟩
import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Analysis.SpecialFunctions.Log.Basic

open Finset Real

/-- Lemma 3: Legacy scaling identity.
Given sequences `k` and `Δ` of positive reals with positive weights `w`,
if `m₁` is the weighted least-squares slope of `log Δ` against `log k`
(i.e., `m₁ = -β` in the paper's notation), then the slope `γ` of
`log (Δ / k)` against `log (k⁻²)` is exactly `(1 + β) / 2 = (1 - m₁) / 2`.
-/
theorem lemma3_legacy_scaling_identity {n : ℕ} (k Δ w : Fin n → ℝ)
    (h_k_pos : ∀ i, 0 < k i) (h_Δ_pos : ∀ i, 0 < Δ i) (h_w_pos : ∀ i, 0 < w i)
    (h_var_pos : 0 < ∑ i, w i * (log (k i) - (∑ j, w j * log (k j)) / (∑ j, w j)) ^ 2) :
    let u := fun i => log (k i)
    let z := fun i => log (Δ i)
    let W := ∑ i, w i
    let mean_u := (∑ i, w i * u i) / W
    let mean_z := (∑ i, w i * z i) / W
    let var_u := ∑ i, w i * (u i - mean_u) ^ 2
    let cov_uz := ∑ i, w i * (u i - mean_u) * (z i - mean_z)
    let m₁ := cov_uz / var_u

    let x := fun i => log ((k i)⁻¹ ^ 2)
    let y := fun i => log (Δ i / k i)
    let mean_x := (∑ i, w i * x i) / W
    let mean_y := (∑ i, w i * y i) / W
    let var_x := ∑ i, w i * (x i - mean_x) ^ 2
    let cov_xy := ∑ i, w i * (x i - mean_x) * (y i - mean_y)
    let γ := cov_xy / var_x

    γ = (1 - m₁) / 2 := by
  intro u z W mean_u mean_z var_u cov_uz m₁ x y mean_x mean_y var_x cov_xy γ

  -- Key log identities: x i = -2 * u i and y i = z i - u i
  have hx : ∀ i, x i = -2 * u i := by
    intro i
    dsimp [x, u]
    rw [log_pow, log_inv]
    ring

  have hy : ∀ i, y i = z i - u i := by
    intro i
    dsimp [y, z, u]
    exact log_div (ne_of_gt (h_Δ_pos i)) (ne_of_gt (h_k_pos i))

  -- Weighted means transform affinely
  have h_mean_x : mean_x = -2 * mean_u := by
    dsimp [mean_x, mean_u]
    have hsum : ∑ i, w i * x i = -2 * ∑ i, w i * u i := by
      calc ∑ i, w i * x i
          = ∑ i, (-2) * (w i * u i) := by
              refine Finset.sum_congr rfl fun i _ => ?_
              rw [hx i]; ring
        _ = -2 * ∑ i, w i * u i := by rw [← Finset.mul_sum]
    rw [hsum]
    ring

  have h_mean_y : mean_y = mean_z - mean_u := by
    dsimp [mean_y, mean_z, mean_u]
    have hsum : ∑ i, w i * y i = (∑ i, w i * z i) - ∑ i, w i * u i := by
      calc ∑ i, w i * y i
          = ∑ i, (w i * z i - w i * u i) := by
              refine Finset.sum_congr rfl fun i _ => ?_
              rw [hy i]; ring
        _ = (∑ i, w i * z i) - ∑ i, w i * u i := Finset.sum_sub_distrib
    rw [hsum]
    ring

  -- Variance scales quadratically: var_x = 4 * var_u
  have h_var_x : var_x = 4 * var_u := by
    dsimp [var_x, var_u]
    calc ∑ i, w i * (x i - mean_x) ^ 2
        = ∑ i, 4 * (w i * (u i - mean_u) ^ 2) := by
            refine Finset.sum_congr rfl fun i _ => ?_
            rw [hx i, h_mean_x]; ring
      _ = 4 * ∑ i, w i * (u i - mean_u) ^ 2 := by rw [← Finset.mul_sum]

  -- Covariance is bilinear: cov_xy = -2 * cov_uz + 2 * var_u
  have h_cov_xy : cov_xy = -2 * cov_uz + 2 * var_u := by
    dsimp [cov_xy, cov_uz, var_u]
    calc ∑ i, w i * (x i - mean_x) * (y i - mean_y)
        = ∑ i, ((-2) * (w i * (u i - mean_u) * (z i - mean_z)) +
                2 * (w i * (u i - mean_u) ^ 2)) := by
            refine Finset.sum_congr rfl fun i _ => ?_
            rw [hx i, hy i, h_mean_x, h_mean_y]; ring
      _ = (∑ i, (-2) * (w i * (u i - mean_u) * (z i - mean_z))) +
          (∑ i, 2 * (w i * (u i - mean_u) ^ 2)) := Finset.sum_add_distrib
      _ = -2 * (∑ i, w i * (u i - mean_u) * (z i - mean_z)) +
          2 * (∑ i, w i * (u i - mean_u) ^ 2) := by
            rw [← Finset.mul_sum, ← Finset.mul_sum]

  -- Conclude γ = (1 - m₁) / 2 using var_u ≠ 0
  have h_var_ne : var_u ≠ 0 := ne_of_gt h_var_pos
  dsimp [γ, m₁]
  rw [h_cov_xy, h_var_x]
  field_simp [h_var_ne]
  ring

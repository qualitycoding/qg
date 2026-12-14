import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Analysis.SpecialFunctions.Log.Basic

open Finset Real

variable {α : Type*} [DecidableEq α]

/-- Lemma 3: Legacy scaling identity.
Given sequences `k` and `Δ` of positive reals with positive weights `w`, 
if `m₁` is the weighted least-squares slope of `log Δ` against `log k` 
(i.e., `m₁ = -β` in the paper's notation), then the slope `γ` of 
`log (Δ / k)` against `log (k⁻²)` is exactly `(1 + β) / 2 = (1 - m₁) / 2`.

This is a pure algebraic identity following from the bilinearity of 
weighted covariance and the scaling properties of variance.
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
    let m₁ := cov_uz / var_u  -- slope of log Δ against log k (i.e., -β)
    
    let x := fun i => log ((k i)⁻¹ ^ 2)
    let y := fun i => log (Δ i / k i)
    let mean_x := (∑ i, w i * x i) / W
    let mean_y := (∑ i, w i * y i) / W
    let var_x := ∑ i, w i * (x i - mean_x) ^ 2
    let cov_xy := ∑ i, w i * (x i - mean_x) * (y i - mean_y)
    let γ := cov_xy / var_x
    
    γ = (1 - m₁) / 2 := by
  
  -- Unfold all definitions to work with the raw sums
  dsimp only [u, z, W, mean_u, mean_z, var_u, cov_uz, m₁, x, y, mean_x, mean_y, var_x, cov_xy, γ]
  
  -- Key simplification: log(k⁻²) = -2 log k and log(Δ/k) = log Δ - log k
  have h_x_eq : ∀ i, log ((k i)⁻¹ ^ 2) = -2 * log (k i) := by
    intro i
    rw [log_pow, log_inv]
    <;> ring_nf
    <;> exact h_k_pos i
  
  have h_y_eq : ∀ i, log (Δ i / k i) = log (Δ i) - log (k i) := by
    intro i
    rw [log_div (ne_of_gt (h_Δ_pos i)) (ne_of_gt (h_k_pos i))]
  
  -- Substitute these into the definitions
  have h_mean_x : (∑ i, w i * (-2 * log (k i))) / W = -2 * ((∑ i, w i * log (k i)) / W) := by
    rw [Finset.mul_sum, Finset.mul_sum]
    field_simp [h_w_pos]
    <;> ring_nf
  
  have h_mean_y : (∑ i, w i * (log (Δ i) - log (k i))) / W = 
                   (∑ i, w i * log (Δ i)) / W - (∑ i, w i * log (k i)) / W := by
    rw [Finset.mul_sum, Finset.mul_sub]
    field_simp [h_w_pos]
    <;> ring_nf
  
  -- Now we need to show that cov_xy = -2 cov_uz + 2 var_u and var_x = 4 var_u
  -- This follows from the bilinearity of covariance and scaling of variance
  
  -- For variance: Var(-2u) = 4 Var(u)
  have h_var_x : ∑ i, w i * (-2 * log (k i) - (-2 * ((∑ i, w i * log (k i)) / W))) ^ 2 = 
                 4 * (∑ i, w i * (log (k i) - ((∑ i, w i * log (k i)) / W)) ^ 2) := by
    calc
      _ = ∑ i, w i * ((-2) * (log (k i) - ((∑ i, w i * log (k i)) / W))) ^ 2 := by
        apply Finset.sum_congr rfl
        intro i _
        ring_nf
      _ = ∑ i, w i * (4 * (log (k i) - ((∑ i, w i * log (k i)) / W)) ^ 2) := by
        apply Finset.sum_congr rfl
        intro i _
        ring_nf
      _ = 4 * (∑ i, w i * (log (k i) - ((∑ i, w i * log (k i)) / W)) ^ 2) := by
        rw [← Finset.mul_sum]
  
  -- For covariance: Cov(-2u, z-u) = -2 Cov(u, z) + 2 Var(u)
  have h_cov_xy : ∑ i, w i * (-2 * log (k i) - (-2 * ((∑ i, w i * log (k i)) / W))) * 
                          (log (Δ i) - log (k i) - ((∑ i, w i * log (Δ i)) / W - (∑ i, w i * log (k i)) / W)) =
                  -2 * (∑ i, w i * (log (k i) - ((∑ i, w i * log (k i)) / W)) * 
                               (log (Δ i) - ((∑ i, w i * log (Δ i)) / W))) +
                  2 * (∑ i, w i * (log (k i) - ((∑ i, w i * log (k i)) / W)) ^ 2) := by
    calc
      _ = ∑ i, w i * ((-2) * (log (k i) - ((∑ i, w i * log (k i)) / W))) * 
                          ((log (Δ i) - ((∑ i, w i * log (Δ i)) / W)) - 
                           (log (k i) - ((∑ i, w i * log (k i)) / W))) := by
        apply Finset.sum_congr rfl
        intro i _
        ring_nf
      _ = ∑ i, w i * ((-2) * (log (k i) - ((∑ i, w i * log (k i)) / W)) * 
                              ((log (Δ i) - ((∑ i, w i * log (Δ i)) / W)) - 
                               (log (k i) - ((∑ i, w i * log (k i)) / W)))) := by
        apply Finset.sum_congr rfl
        intro i _
        ring_nf
      _ = ∑ i, w i * ((-2) * (log (k i) - ((∑ i, w i * log (k i)) / W)) * 
                              (log (Δ i) - ((∑ i, w i * log (Δ i)) / W)) +
                       (-2) * (log (k i) - ((∑ i, w i * log (k i)) / W)) * 
                              (-(log (k i) - ((∑ i, w i * log (k i)) / W)))) := by
        apply Finset.sum_congr rfl
        intro i _
        ring_nf
      _ = ∑ i, w i * ((-2) * (log (k i) - ((∑ i, w i * log (k i)) / W)) * 
                              (log (Δ i) - ((∑ i, w i * log (Δ i)) / W))) +
          ∑ i, w i * ((-2) * (log (k i) - ((∑ i, w i * log (k i)) / W)) * 
                              (-(log (k i) - ((∑ i, w i * log (k i)) / W)))) := by
        rw [Finset.sum_add_distrib]
      _ = (-2) * (∑ i, w i * (log (k i) - ((∑ i, w i * log (k i)) / W)) * 
                               (log (Δ i) - ((∑ i, w i * log (Δ i)) / W))) +
          (-2) * (∑ i, w i * (log (k i) - ((∑ i, w i * log (k i)) / W)) * 
                               (-(log (k i) - ((∑ i, w i * log (k i)) / W)))) := by
        rw [Finset.mul_sum, Finset.mul_sum]
      _ = (-2) * (∑ i, w i * (log (k i) - ((∑ i, w i * log (k i)) / W)) * 
                               (log (Δ i) - ((∑ i, w i * log (Δ i)) / W))) +
          2 * (∑ i, w i * (log (k i) - ((∑ i, w i * log (k i)) / W)) ^ 2) := by
        congr
        apply Finset.sum_congr rfl
        intro i _
        ring_nf
  
  -- Now substitute back into the definition of γ
  have h_γ_eq : γ = ((-2) * cov_uz + 2 * var_u) / (4 * var_u) := by
    dsimp only [γ, cov_xy, var_x]
    rw [h_cov_xy, h_var_x]
    <;> ring_nf
  
  -- Simplify the fraction
  have h_final : ((-2) * cov_uz + 2 * var_u) / (4 * var_u) = (1 - m₁) / 2 := by
    have h_var_u_ne_zero : var_u ≠ 0 := by
      intro h
      rw [h] at h_var_pos
      norm_num at h_var_pos
    field_simp [h_var_u_ne_zero]
    <;> ring_nf
    <;> field_simp [h_var_u_ne_zero]
    <;> ring_nf
  
  -- Chain everything together
  rw [h_γ_eq, h_final]

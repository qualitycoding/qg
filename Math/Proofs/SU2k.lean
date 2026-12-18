import Mathlib.Data.Real.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Data.Fintype.Basic
import Math.Proofs.VerlindeCounting

open Real Finset BigOperators

/- The SU(2)_k modular S-matrix (manuscript Proposition prop:counting /
Math/Proofs/M-003.md, hypothesis H4).

Labels are `Fin (k+1)`, corresponding to spins `j = i/2` for `i : Fin (k+1)`
(so `L_k = {0, 1/2, 1, ..., k/2}`). The S-matrix is

    S_{ij} = sqrt(2 / (k+2)) * sin(pi * (i+1) * (j+1) / (k+2)).

This file defines the matrix and proves the SU(2)_k FusionData hypotheses:
symmetry (S_symm), the nonvanishing vacuum row (S_vac_ne), S-matrix
orthogonality (S_ortho, via the Dirichlet kernel), the fusion rules (N, with
N_bool/N_symm), the Verlinde formula (verlinde_all, via the Clebsch-Gordan
telescoping and the affine reflection folding), and packages everything as
the concrete instance su2kFusionData, giving the concrete counting formula
counting_formula_su2k: N_T = sum_j S_{0j}^{-F} for any connected trivalent
multigraph (the dual of a torus triangulation). -/

namespace SU2k

variable (k : ℕ)

/-- The SU(2)_k S-matrix entry. -/
noncomputable def S (i j : Fin (k + 1)) : ℝ :=
  Real.sqrt (2 / (k + 2)) * Real.sin (Real.pi * (i + 1) * (j + 1) / (k + 2))

/-- S is symmetric: the sine argument is symmetric in the two labels. -/
theorem S_symm (i j : Fin (k + 1)) : S k i j = S k j i := by
  unfold S
  rw [show Real.pi * ((i : ℝ) + 1) * ((j : ℝ) + 1) = Real.pi * ((j : ℝ) + 1) * ((i : ℝ) + 1) by ring]

/-- Rewriting the S-matrix entry with the angle factored as `(i+1) * theta`. -/
theorem S_eq (i j : Fin (k + 1)) :
    S k i j = Real.sqrt (2 / (k + 2))
      * Real.sin (((i.val : ℝ) + 1) * (Real.pi * ((j.val : ℝ) + 1) / (k + 2))) := by
  unfold S
  rw [show Real.pi * ((i : ℝ) + 1) * ((j : ℝ) + 1) / (k + 2)
      = ((i.val : ℝ) + 1) * (Real.pi * ((j.val : ℝ) + 1) / (k + 2)) by ring]

/-- The vacuum row is positive: `S_{i0} = sqrt(2/(k+2)) * sin(pi*(i+1)/(k+2))`
and the sine argument lies in `(0, pi)` for `i : Fin (k+1)`. -/
theorem S_vac_pos (i : Fin (k + 1)) : 0 < S k i 0 := by
  have h1 : (0 : ℝ) < Real.pi * (i + 1) / (k + 2) := by
    have hpi : (0 : ℝ) < Real.pi := Real.pi_pos
    have hi : (0 : ℝ) < (i : ℝ) + 1 := by
      have : (0 : ℕ) < i + 1 := Nat.succ_pos i
      exact_mod_cast this
    positivity
  have h2 : Real.pi * (i + 1) / (k + 2) < Real.pi := by
    have hpi : (0 : ℝ) < Real.pi := Real.pi_pos
    have hik : ((i : ℝ) + 1) < (k + 2 : ℝ) := by
      have : (i : ℕ) + 1 < k + 2 := Nat.add_lt_add_right i.is_lt 1
      exact_mod_cast this
    rw [div_lt_iff₀ (by positivity)]
    exact (mul_lt_mul_left hpi).2 hik
  unfold S
  have h0 : ((((0 : Fin (k + 1)) : ℕ)) : ℝ) = 0 := by simp
  rw [h0, zero_add, mul_one]
  have hsin := Real.sin_pos_of_pos_of_lt_pi h1 h2
  have hsqrt : (0 : ℝ) < Real.sqrt (2 / (k + 2)) := Real.sqrt_pos.2 (by positivity)
  exact mul_pos hsqrt hsin

/-- The vacuum row is nonvanishing (FusionData hypothesis S_vac_ne). -/
theorem S_vac_ne (i : Fin (k + 1)) : S k i 0 ≠ 0 :=
  ne_of_gt (S_vac_pos k i)

/-- Product-to-sum identity: `sin x * sin y = (cos (x - y) - cos (x + y)) / 2`,
from the angle-addition formulas `cos_sub` and `cos_add`. -/
theorem sin_mul_sin (x y : ℝ) :
    Real.sin x * Real.sin y = (Real.cos (x - y) - Real.cos (x + y)) / 2 := by
  linear_combination (Real.cos_add x y - Real.cos_sub x y) / 2

/-- Reduction of a sum of sine products to a difference of cosine sums: the
first step of the discrete sine orthogonality argument. -/
theorem sum_sin_mul_sin_eq_cos_sums (A B : Fin (k + 1) → ℝ) :
    (∑ i, Real.sin (A i) * Real.sin (B i))
    = (∑ i, Real.cos (A i - B i)) / 2 - (∑ i, Real.cos (A i + B i)) / 2 := by
  rw [Finset.sum_div, Finset.sum_div, ← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [sin_mul_sin (A i) (B i)]
  ring

/-- Sine product-to-sum: `sin x - sin y = 2 * cos ((x + y) / 2) * sin ((x - y) / 2)`,
from the angle-addition formulas `sin_add` and `sin_sub`. -/
theorem sin_sub_sin (x y : ℝ) :
    Real.sin x - Real.sin y = 2 * Real.cos ((x + y) / 2) * Real.sin ((x - y) / 2) := by
  have e1 : (x + y) / 2 + (x - y) / 2 = x := by ring
  have e2 : (x + y) / 2 - (x - y) / 2 = y := by ring
  have h1 := Real.sin_add ((x + y) / 2) ((x - y) / 2)
  have h2 := Real.sin_sub ((x + y) / 2) ((x - y) / 2)
  rw [e1] at h1
  rw [e2] at h2
  linear_combination h1 - h2

/-- Telescoping sum: `sum_{i < n} (f (i+1) - f i) = f n - f 0` (by induction). -/
private theorem sum_range_sub_of_sub (f : ℕ → ℝ) (n : ℕ) :
    (∑ i ∈ Finset.range n, (f (i + 1) - f i)) = f n - f 0 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, ih]
    ring

/-- Telescoping sum of cosines (Dirichlet kernel): for `sin (θ/2) ≠ 0`,
`sum_{i < n} cos ((i+1)θ) = (sin ((n + 1/2)θ) - sin (θ/2)) / (2 sin (θ/2))`. -/
theorem cos_sum_telescope (θ : ℝ) (hθ : Real.sin (θ / 2) ≠ 0) (n : ℕ) :
    (∑ i ∈ Finset.range n, Real.cos ((i + 1) * θ))
    = (Real.sin ((n + 1/2 : ℝ) * θ) - Real.sin (θ / 2)) / (2 * Real.sin (θ / 2)) := by
  have key : ∀ i : ℕ,
      2 * Real.sin (θ / 2) * Real.cos ((i + 1) * θ)
      = Real.sin ((i + 3/2 : ℝ) * θ) - Real.sin ((i + 1/2 : ℝ) * θ) := by
    intro i
    rw [sin_sub_sin ((i + 3/2 : ℝ) * θ) ((i + 1/2 : ℝ) * θ)]
    have e1 : ((i + 3/2 : ℝ) * θ + (i + 1/2 : ℝ) * θ) / 2 = (i + 1) * θ := by ring
    have e2 : ((i + 3/2 : ℝ) * θ - (i + 1/2 : ℝ) * θ) / 2 = θ / 2 := by ring
    rw [e1, e2]
    ring
  have hmul : 2 * Real.sin (θ / 2) * (∑ i ∈ Finset.range n, Real.cos ((i + 1) * θ))
      = Real.sin ((n + 1/2 : ℝ) * θ) - Real.sin ((0 + 1/2 : ℝ) * θ) := by
    rw [Finset.mul_sum]
    have h := sum_range_sub_of_sub (fun i : ℕ => Real.sin ((i + 1/2 : ℝ) * θ)) n
    simp only [Nat.cast_add, Nat.cast_one, Nat.cast_zero] at h
    rw [← h]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [key i]
    have e : (i : ℝ) + 1 + 1/2 = i + 3/2 := by ring
    rw [e]
  have h0 : (0 + 1/2 : ℝ) * θ = θ / 2 := by ring
  rw [h0] at hmul
  rw [eq_div_iff (mul_ne_zero two_ne_zero hθ)]
  linear_combination hmul

/-- Evaluation of the Dirichlet sum at the SU(2)_k angle: for `1 ≤ ℓ ≤ 2k+2`,
`sum_{i} cos(pi*(i+1)*ℓ/(k+2)) = -((-1)^ℓ + 1) / 2`, i.e. -1 for even ℓ and 0
for odd ℓ. (The degenerate case ℓ = 0, where the sum is k+1, is handled
separately at the call site.) -/
theorem cos_sum_pi (ℓ : ℕ) (hℓ1 : 1 ≤ ℓ) (hℓ2 : ℓ ≤ 2 * k + 2) :
    (∑ i : Fin (k + 1), Real.cos (Real.pi * (i + 1) * ℓ / (k + 2)))
    = -(((-1 : ℝ) ^ ℓ + 1) / 2) := by
  have hθ : Real.sin (Real.pi * ℓ / (k + 2) / 2) ≠ 0 := by
    have h1 : (0 : ℝ) < Real.pi * ℓ / (k + 2) / 2 := by
      have hpi : (0 : ℝ) < Real.pi := Real.pi_pos
      have hℓ : (0 : ℝ) < (ℓ : ℝ) := by exact_mod_cast hℓ1
      positivity
    have h2 : Real.pi * ℓ / (k + 2) / 2 < Real.pi := by
      have hpi : (0 : ℝ) < Real.pi := Real.pi_pos
      have hℓ : (ℓ : ℝ) < 2 * (k + 2 : ℝ) := by
        have : ℓ < 2 * (k + 2) := by omega
        exact_mod_cast this
      rw [div_lt_iff₀ (by positivity), div_lt_iff₀ (by positivity)]
      nlinarith [hpi, hℓ]
    exact ne_of_gt (Real.sin_pos_of_pos_of_lt_pi h1 h2)
  rw [Fin.sum_univ_eq_sum_range (fun i : ℕ => Real.cos (Real.pi * (i + 1) * ℓ / (k + 2))) (k + 1)]
  rw [show (∑ i ∈ Finset.range (k + 1), Real.cos (Real.pi * (i + 1) * ℓ / (k + 2)))
      = ∑ i ∈ Finset.range (k + 1), Real.cos ((i + 1) * (Real.pi * ℓ / (k + 2))) from by
    refine Finset.sum_congr rfl fun i _ => ?_
    congr 1
    ring]
  rw [cos_sum_telescope (Real.pi * ℓ / (k + 2)) hθ (k + 1)]
  push_cast
  have hb : (k + 1 + 1/2 : ℝ) * (Real.pi * ℓ / (k + 2))
      = ℓ * Real.pi - Real.pi * ℓ / (k + 2) / 2 := by
    field_simp
    ring
  rw [hb, Real.sin_nat_mul_pi_sub, div_eq_iff (mul_ne_zero two_ne_zero hθ)]
  ring

/-- Diagonal case of the sine orthogonality: `sum_i sin^2(pi*(i+1)*(m+1)/(k+2))
= (k+2)/2`. -/
theorem sin_sq_sum_diagonal (m : Fin (k + 1)) :
    (∑ i : Fin (k + 1),
      Real.sin (Real.pi * (i + 1) * (m + 1) / (k + 2))
        * Real.sin (Real.pi * (i + 1) * (m + 1) / (k + 2)))
    = (k + 2 : ℝ) / 2 := by
  set A : Fin (k + 1) → ℝ := fun i => Real.pi * (i + 1) * (m + 1) / (k + 2) with hA
  rw [sum_sin_mul_sin_eq_cos_sums k A A]
  have hsub : (∑ i, Real.cos (A i - A i)) = (k + 1 : ℝ) := by
    have : (∑ i, Real.cos (A i - A i)) = ∑ i : Fin (k + 1), (1 : ℝ) := by
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [show A i - A i = 0 from sub_self _, Real.cos_zero]
    rw [this, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, mul_one]
    push_cast
    ring
  have hadd : (∑ i, Real.cos (A i + A i)) = -1 := by
    have h2 : (∑ i, Real.cos (A i + A i))
        = ∑ i : Fin (k + 1), Real.cos (Real.pi * (i + 1) * ((2 * (m.val + 1) : ℕ) : ℝ) / (k + 2)) := by
      refine Finset.sum_congr rfl fun i _ => ?_
      congr 1
      simp only [hA]
      push_cast
      ring
    rw [h2, cos_sum_pi k (2 * (m.val + 1)) (by omega) (by omega)]
    have hone : ((-1 : ℝ) ^ (2 * (m.val + 1))) = 1 := by
      rw [pow_mul, neg_one_sq, one_pow]
    rw [hone]
    norm_num
  rw [hsub, hadd]
  field_simp
  ring

/-- Off-diagonal case of the sine orthogonality: for `m ≠ n`, the sum is 0. -/
theorem sin_sum_orthogonality_off_diag {m n : Fin (k + 1)} (hmn : m ≠ n) :
    (∑ i : Fin (k + 1),
      Real.sin (Real.pi * (i + 1) * (m + 1) / (k + 2))
        * Real.sin (Real.pi * (i + 1) * (n + 1) / (k + 2)))
    = 0 := by
  set A : Fin (k + 1) → ℝ := fun i => Real.pi * (i + 1) * (m + 1) / (k + 2) with hA
  set B : Fin (k + 1) → ℝ := fun i => Real.pi * (i + 1) * (n + 1) / (k + 2) with hB
  rw [sum_sin_mul_sin_eq_cos_sums k A B]
  have h2n : ∀ t : ℕ, ((-1 : ℝ) ^ (2 * t)) = 1 := fun t => by
    rw [pow_mul, neg_one_sq, one_pow]
  have hpar : ((-1 : ℝ) ^ (m.val + n.val + 2)) = ((-1 : ℝ) ^ (m.val + n.val)) := by
    rw [show m.val + n.val + 2 = (m.val + n.val) + 2 from rfl, pow_add, neg_one_sq, mul_one]
  have hadd : (∑ i, Real.cos (A i + B i))
      = -(((-1 : ℝ) ^ (m.val + n.val) + 1) / 2) := by
    have h2 : (∑ i, Real.cos (A i + B i))
        = ∑ i : Fin (k + 1),
          Real.cos (Real.pi * (i + 1) * ((m.val + n.val + 2 : ℕ)) / (k + 2)) := by
      refine Finset.sum_congr rfl fun i _ => ?_
      congr 1
      simp only [hA, hB]
      push_cast
      ring
    rw [h2, cos_sum_pi k (m.val + n.val + 2) (by omega) (by omega)]
    rw [hpar]
  have hsub : (∑ i, Real.cos (A i - B i))
      = -(((-1 : ℝ) ^ (m.val + n.val) + 1) / 2) := by
    rcases Nat.lt_trichotomy m.val n.val with hlt | heq | hgt
    · have h2 : (∑ i, Real.cos (A i - B i))
          = ∑ i : Fin (k + 1),
            Real.cos (Real.pi * (i + 1) * ((n.val - m.val : ℕ)) / (k + 2)) := by
        refine Finset.sum_congr rfl fun i _ => ?_
        rw [show A i - B i = -(Real.pi * (i + 1) * ((n.val - m.val : ℕ)) / (k + 2)) from by
          simp only [hA, hB]
          have hnm : ((n.val - m.val : ℕ) : ℝ) = (n : ℝ) - (m : ℝ) := by
            exact Nat.cast_sub (Nat.le_of_lt hlt)
          rw [hnm]
          field_simp
          ring]
        exact Real.cos_neg _
      rw [h2, cos_sum_pi k (n.val - m.val) (by omega) (by omega)]
      have hpar2 : ((-1 : ℝ) ^ (n.val - m.val)) = ((-1 : ℝ) ^ (m.val + n.val)) := by
        rw [show m.val + n.val = (n.val - m.val) + 2 * m.val by omega, pow_add, h2n, mul_one]
      rw [hpar2]
    · exact absurd (Fin.ext heq) hmn
    · have h2 : (∑ i, Real.cos (A i - B i))
          = ∑ i : Fin (k + 1),
            Real.cos (Real.pi * (i + 1) * ((m.val - n.val : ℕ)) / (k + 2)) := by
        refine Finset.sum_congr rfl fun i _ => ?_
        congr 1
        simp only [hA, hB]
        have hmn' : ((m.val - n.val : ℕ) : ℝ) = (m : ℝ) - (n : ℝ) := by
          exact Nat.cast_sub (Nat.le_of_lt hgt)
        rw [hmn']
        field_simp
        ring
      rw [h2, cos_sum_pi k (m.val - n.val) (by omega) (by omega)]
      have hpar2 : ((-1 : ℝ) ^ (m.val - n.val)) = ((-1 : ℝ) ^ (m.val + n.val)) := by
        rw [show m.val + n.val = (m.val - n.val) + 2 * n.val by omega, pow_add, h2n, mul_one]
      rw [hpar2]
  rw [hsub, hadd, sub_self]

/-- Full sine-product orthogonality. -/
theorem sin_sum_orthogonality (m n : Fin (k + 1)) :
    (∑ i : Fin (k + 1),
      Real.sin (Real.pi * (i + 1) * (m + 1) / (k + 2))
        * Real.sin (Real.pi * (i + 1) * (n + 1) / (k + 2)))
    = if m = n then (k + 2 : ℝ) / 2 else 0 := by
  by_cases h : m = n
  · rw [if_pos h]
    cases h
    exact sin_sq_sum_diagonal k m
  · rw [if_neg h]
    exact sin_sum_orthogonality_off_diag k h

/-- Orthogonality of the SU(2)_k S-matrix rows (FusionData hypothesis S_ortho). -/
theorem S_ortho (m n : Fin (k + 1)) :
    (∑ a, S k a m * S k a n) = if m = n then 1 else 0 := by
  have hconst : Real.sqrt (2 / (k + 2)) * Real.sqrt (2 / (k + 2)) = (2 / (k + 2 : ℝ)) :=
    Real.mul_self_sqrt (by positivity)
  calc (∑ a, S k a m * S k a n)
      = ∑ a : Fin (k + 1), (2 / (k + 2 : ℝ)) * (Real.sin (Real.pi * (a + 1) * (m + 1) / (k + 2))
          * Real.sin (Real.pi * (a + 1) * (n + 1) / (k + 2))) := by
        refine Finset.sum_congr rfl fun a _ => ?_
        have e : Real.sqrt (2 / (k + 2)) * Real.sin (Real.pi * (a + 1) * (m + 1) / (k + 2))
            * (Real.sqrt (2 / (k + 2)) * Real.sin (Real.pi * (a + 1) * (n + 1) / (k + 2)))
            = (Real.sqrt (2 / (k + 2)) * Real.sqrt (2 / (k + 2)))
              * (Real.sin (Real.pi * (a + 1) * (m + 1) / (k + 2))
                * Real.sin (Real.pi * (a + 1) * (n + 1) / (k + 2))) := by ring
        unfold S
        rw [e, hconst]
    _ = (2 / (k + 2 : ℝ)) * (∑ a : Fin (k + 1), Real.sin (Real.pi * (a + 1) * (m + 1) / (k + 2))
          * Real.sin (Real.pi * (a + 1) * (n + 1) / (k + 2))) := by rw [Finset.mul_sum]
    _ = (2 / (k + 2 : ℝ)) * (if m = n then (k + 2 : ℝ) / 2 else 0) := by
        rw [sin_sum_orthogonality k m n]
    _ = if m = n then 1 else 0 := by
        by_cases h : m = n
        · rw [if_pos h, if_pos h]
          have hk : (k + 2 : ℝ) ≠ 0 := by positivity
          field_simp
        · rw [if_neg h, if_neg h, mul_zero]

/-- Orthogonality of the S-matrix columns, from `S_ortho` and the symmetry of `S`. -/
theorem S_ortho' (a b : Fin (k + 1)) :
    (∑ m, S k a m * S k b m) = if a = b then 1 else 0 := by
  rw [← S_ortho k a b]
  exact Finset.sum_congr rfl fun m _ => by rw [S_symm k a m, S_symm k b m]

/-- Admissibility of a label triple for SU(2)_k fusion (doubled spins). -/
def Admissible (a b c : Fin (k + 1)) : Prop :=
  (a.val + b.val + c.val) % 2 = 0 ∧
  a.val ≤ b.val + c.val ∧
  b.val ≤ a.val + c.val ∧
  c.val ≤ a.val + b.val ∧
  a.val + b.val + c.val ≤ 2 * k

instance : Decidable (Admissible k a b c) := by
  unfold Admissible; infer_instance

/-- The SU(2)_k fusion multiplicity. -/
def N (a b c : Fin (k + 1)) : ℝ :=
  if Admissible k a b c then 1 else 0

/-- N is {0,1}-valued (FusionData hypothesis N_bool). -/
theorem N_bool (a b c : Fin (k + 1)) : N k a b c = 0 ∨ N k a b c = 1 := by
  unfold N
  split_ifs <;> simp

/-- Admissibility is symmetric in the first two arguments. -/
private theorem admissible_swap (a b c : Fin (k + 1)) :
    Admissible k a b c ↔ Admissible k b a c := by
  unfold Admissible
  omega

/-- N is symmetric in its first two arguments (FusionData hypothesis N_symm). -/
theorem N_symm (a b c : Fin (k + 1)) : N k a b c = N k b a c := by
  unfold N
  rw [if_congr (admissible_swap k a b c) rfl rfl]

/-- Admissibility is totally symmetric (full hypothesis H2). -/
theorem admissible_permute (a b c : Fin (k + 1)) :
    Admissible k a b c ↔ Admissible k a c b := by
  unfold Admissible
  omega

/-- Admissibility in the vacuum sector: `(a, 0, 0)` is admissible iff `a = 0`. -/
private theorem admissible_vac_1 (a : Fin (k + 1)) :
    Admissible k a 0 0 ↔ a = 0 := by
  unfold Admissible
  have h0 : (0 : Fin (k + 1)).val = 0 := rfl
  constructor
  · intro h
    exact Fin.ext (by omega)
  · intro h
    subst h
    omega

/-- Admissibility with one vacuum label: `(a, b, 0)` is admissible iff `a = b`. -/
private theorem admissible_vac_2 (a b : Fin (k + 1)) :
    Admissible k a b 0 ↔ a = b := by
  unfold Admissible
  have h0 : (0 : Fin (k + 1)).val = 0 := rfl
  have hb := a.isLt
  constructor
  · intro h
    exact Fin.ext (by omega)
  · intro h
    subst h
    omega

/-- Verlinde formula in the vacuum sector, first form. -/
theorem verlinde_vacuum_1 (a : Fin (k + 1)) :
    N k a 0 0 = ∑ m, S k a m * S k 0 m * S k 0 m / S k 0 m := by
  rw [show (∑ m, S k a m * S k 0 m * S k 0 m / S k 0 m)
      = ∑ m, S k a m * S k 0 m from by
    refine Finset.sum_congr rfl fun m _ => ?_
    have hne : S k 0 m ≠ 0 := by rw [S_symm]; exact S_vac_ne k m
    field_simp]
  rw [S_ortho' k a 0]
  unfold N
  rw [if_congr (admissible_vac_1 k a) rfl rfl]

/-- Verlinde formula in the vacuum sector, second form. -/
theorem verlinde_vacuum_2 (a b : Fin (k + 1)) :
    N k a b 0 = ∑ m, S k a m * S k b m * S k 0 m / S k 0 m := by
  rw [show (∑ m, S k a m * S k b m * S k 0 m / S k 0 m)
      = ∑ m, S k a m * S k b m from by
    refine Finset.sum_congr rfl fun m _ => ?_
    have hne : S k 0 m ≠ 0 := by rw [S_symm]; exact S_vac_ne k m
    field_simp]
  rw [S_ortho' k a b]
  unfold N
  rw [if_congr (admissible_vac_2 k a b) rfl rfl]

/-- Untruncated Clebsch-Gordan telescoping. -/
theorem sin_mul_sin_sum_telescope (a b : ℕ) (θ : ℝ) :
    2 * Real.sin ((a + 1) * θ) * Real.sin ((b + 1) * θ)
    = ∑ j ∈ Finset.range (Nat.min a b + 1),
      2 * Real.sin θ * Real.sin ((a + b - 2 * j + 1) * θ) := by
  set m := Nat.min a b with hm
  have key : ∀ j : ℕ, 2 * Real.sin θ * Real.sin ((a + b - 2 * j + 1) * θ)
      = Real.cos ((a + b - 2 * j) * θ) - Real.cos ((a + b - 2 * j + 2) * θ) := by
    intro j
    have h := sin_mul_sin θ ((a + b - 2 * j + 1) * θ)
    have e1 : θ - ((a : ℝ) + b - 2 * j + 1) * θ = -(((a : ℝ) + b - 2 * j) * θ) := by ring
    have e2 : θ + ((a : ℝ) + b - 2 * j + 1) * θ = ((a : ℝ) + b - 2 * j + 2) * θ := by ring
    rw [e1, e2, Real.cos_neg] at h
    linarith
  rw [Finset.sum_congr rfl fun j _ => key j]
  have htele : (∑ i ∈ Finset.range (m + 1),
        (Real.cos (((a : ℝ) + b - 2 * i) * θ) - Real.cos (((a : ℝ) + b - 2 * i + 2) * θ)))
      = Real.cos (((a : ℝ) + b - 2 * m) * θ) - Real.cos (((a : ℝ) + b + 2) * θ) := by
    have hterm : ∀ i : ℕ,
        Real.cos (((a : ℝ) + b - 2 * i) * θ) - Real.cos (((a : ℝ) + b - 2 * i + 2) * θ)
        = Real.cos (((a : ℝ) + b + 2 - 2 * ((i + 1 : ℕ) : ℝ)) * θ)
          - Real.cos (((a : ℝ) + b + 2 - 2 * (i : ℝ)) * θ) := by
      intro i
      have e1 : (a : ℝ) + b + 2 - 2 * ((i + 1 : ℕ) : ℝ) = (a : ℝ) + b - 2 * i := by
        push_cast; ring
      have e2 : (a : ℝ) + b + 2 - 2 * (i : ℝ) = (a : ℝ) + b - 2 * i + 2 := by ring
      rw [e1, e2]
    rw [Finset.sum_congr rfl fun i _ => hterm i]
    have h := Finset.sum_range_sub
      (fun i : ℕ => Real.cos (((a : ℝ) + b + 2 - 2 * (i : ℝ)) * θ)) (m + 1)
    simp only [] at h
    rw [h]
    have e3 : (a : ℝ) + b + 2 - 2 * ((m + 1 : ℕ) : ℝ) = (a : ℝ) + b - 2 * m := by
      push_cast; ring
    have e4 : (a : ℝ) + b + 2 - 2 * ((0 : ℕ) : ℝ) = (a : ℝ) + b + 2 := by
      push_cast; ring
    rw [e3, e4]
  rw [htele]
  have hx := sin_mul_sin ((a + 1) * θ) ((b + 1) * θ)
  have ex1 : ((a : ℝ) + 1) * θ - ((b : ℝ) + 1) * θ = ((a : ℝ) - b) * θ := by ring
  have ex2 : ((a : ℝ) + 1) * θ + ((b : ℝ) + 1) * θ = ((a : ℝ) + b + 2) * θ := by ring
  rw [ex1, ex2] at hx
  have hc : Real.cos (((a : ℝ) + b - 2 * m) * θ) = Real.cos (((a : ℝ) - b) * θ) := by
    rcases le_total a b with h | h
    · have hma : m = a := by rw [hm]; exact Nat.min_eq_left h
      rw [hma, ← Real.cos_neg (((a : ℝ) - b) * θ)]
      congr 1
      ring
    · have hmb : m = b := by rw [hm]; exact Nat.min_eq_right h
      rw [hmb]
      congr 1
      ring
  rw [hc]
  linarith

/-- Affine reflection (truncation folding) at the SU(2)_k angles. -/
theorem sin_fold (m c : ℕ) (hc : c + 1 ≤ 2 * (k + 2)) :
    Real.sin ((c + 1) * (Real.pi * (m + 1) / (k + 2)))
    = -Real.sin ((2 * (k + 2) - c - 1) * (Real.pi * (m + 1) / (k + 2))) := by
  have h1 : (2 * ((k : ℝ) + 2) - c - 1) * (Real.pi * (m + 1) / (k + 2))
      = 2 * Real.pi * (m + 1) - (c + 1) * (Real.pi * (m + 1) / (k + 2)) := by
    have hk0 : ((k : ℝ) + 2) ≠ 0 := by positivity
    have hk : ((k : ℝ) + 2) * (Real.pi * (m + 1) / (k + 2)) = Real.pi * (m + 1) := by
      field_simp
    linear_combination 2 * hk
  rw [h1]
  have h2 : Real.sin (2 * Real.pi * (m + 1) - (c + 1) * (Real.pi * (m + 1) / (k + 2)))
      = Real.sin (-((c + 1) * (Real.pi * (m + 1) / (k + 2)))) := by
    rw [show 2 * Real.pi * (m + 1) - (c + 1) * (Real.pi * (m + 1) / (k + 2))
        = -((c + 1) * (Real.pi * (m + 1) / (k + 2))) + ((m + 1 : ℕ) : ℝ) * (2 * Real.pi) by
      push_cast; ring]
    exact Real.sin_add_nat_mul_two_pi _ _
  rw [h2, Real.sin_neg]
  ring

/-- Characterisation of admissible triples (WLOG `b ≤ a`). -/
private theorem admissible_iff {a b : Fin (k + 1)} (hab : b.val ≤ a.val)
    (c : Fin (k + 1)) :
    Admissible k a b c ↔
      ∃ j ∈ Finset.range (Nat.min (b.val + 1) (k - a.val + 1)),
        c.val = a.val - b.val + 2 * j := by
  unfold Admissible
  constructor
  · rintro ⟨hpar, h1, h2, h3, h4⟩
    have hc1 : a.val - b.val ≤ c.val := by omega
    have hdvd : 2 ∣ (c.val - (a.val - b.val)) := by omega
    obtain ⟨j, hj⟩ := hdvd
    have hjb : j < b.val + 1 := by omega
    have hjk : j < k - a.val + 1 := by omega
    exact ⟨j, Finset.mem_range.2 (lt_min hjb hjk), by omega⟩
  · rintro ⟨j, hj, hjc⟩
    have hcl := c.isLt
    have hal := a.isLt
    have hj1 : j < b.val + 1 := by
      have h : j < Nat.min (b.val + 1) (k - a.val + 1) := Finset.mem_range.1 hj
      exact Nat.lt_of_lt_of_le h (Nat.min_le_left _ _)
    have hj2 : j < k - a.val + 1 := by
      have h : j < Nat.min (b.val + 1) (k - a.val + 1) := Finset.mem_range.1 hj
      exact Nat.lt_of_lt_of_le h (Nat.min_le_right _ _)
    omega

/-- The sine-sum form of fusion diagonalisation (WLOG `b ≤ a`). -/
private theorem sin_sum_fusion_le {a b : Fin (k + 1)} (hab : b.val ≤ a.val)
    (m : Fin (k + 1)) :
    (∑ j ∈ Finset.range (b.val + 1),
      Real.sin ((a.val + b.val - 2 * j + 1) * (Real.pi * (m.val + 1) / (k + 2))))
    = ∑ c : Fin (k + 1),
      (if Admissible k a b c then
        Real.sin ((c.val + 1) * (Real.pi * (m.val + 1) / (k + 2))) else 0) := by
  classical
  set θ : ℝ := Real.pi * (m.val + 1) / (k + 2) with hθ
  have hal := a.isLt
  have hbl := b.isLt
  set n := Nat.min (b.val + 1) (k - a.val + 1) with hn
  have hlt : ∀ j ∈ Finset.range n, a.val - b.val + 2 * j < k + 1 := by
    intro j hj
    have h : j < n := Finset.mem_range.1 hj
    have hj1 : j < b.val + 1 := lt_of_lt_of_le h (Nat.min_le_left _ _)
    have hj2 : j < k - a.val + 1 := lt_of_lt_of_le h (Nat.min_le_right _ _)
    omega
  let f : ℕ → Fin (k + 1) := fun j =>
    if h : a.val - b.val + 2 * j < k + 1 then ⟨a.val - b.val + 2 * j, h⟩ else 0
  have hf : ∀ j ∈ Finset.range n, (f j).val = a.val - b.val + 2 * j := by
    intro j hj
    simp only [f, dif_pos (hlt j hj), Fin.val_mk]
  have himg : (Finset.univ.filter (fun c : Fin (k + 1) => Admissible k a b c))
      = (Finset.range n).image f := by
    ext c
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_image]
    constructor
    · intro h
      obtain ⟨j, hj, hjc⟩ := (admissible_iff k hab c).1 h
      exact ⟨j, hj, Fin.ext (by rw [hf j hj]; exact hjc.symm)⟩
    · rintro ⟨j, hj, rfl⟩
      exact (admissible_iff k hab _).2 ⟨j, hj, hf j hj⟩
  rw [← Finset.sum_filter, himg, Finset.sum_image (fun i hi j hj h => by
    have h' := congrArg Fin.val h
    rw [hf i (Finset.mem_coe.1 hi), hf j (Finset.mem_coe.1 hj)] at h'
    omega)]
  have hR : (∑ j ∈ Finset.range n, Real.sin ((((f j).val : ℕ) + 1 : ℝ) * θ))
      = ∑ j ∈ Finset.range n, Real.sin (((a.val : ℝ) - b.val + 2 * j + 1) * θ) := by
    refine Finset.sum_congr rfl fun j hj => ?_
    have e : (((f j).val : ℕ) : ℝ) = (a.val : ℝ) - b.val + 2 * j := by
      rw [hf j hj, Nat.cast_add, Nat.cast_sub hab, Nat.cast_mul]
      push_cast
      ring
    rw [e]
  rw [hR]
  by_cases hcase : a.val + b.val ≤ k
  · have hmin : n = b.val + 1 := by
      rw [hn]
      exact Nat.min_eq_left (by omega)
    rw [hmin]
    rw [← Finset.sum_range_reflect
      (fun j : ℕ => Real.sin (((a.val : ℝ) + b.val - 2 * j + 1) * θ)) (b.val + 1)]
    refine Finset.sum_congr rfl fun i hi => ?_
    have hib : i ≤ b.val := Nat.lt_succ_iff.1 (Finset.mem_range.1 hi)
    have e : (((b.val + 1 - 1 - i : ℕ)) : ℝ) = (b.val : ℝ) - i := by
      rw [Nat.add_sub_cancel]
      exact Nat.cast_sub hib
    show Real.sin (((a.val : ℝ) + b.val - 2 * ((b.val + 1 - 1 - i : ℕ) : ℝ) + 1) * θ) = _
    rw [e]
    congr 1
    ring
  · have hmin : n = k - a.val + 1 := by
      rw [hn]
      exact Nat.min_eq_right (by omega)
    rw [hmin]
    obtain ⟨j0, hj0⟩ : ∃ j0, j0 = a.val + b.val - k := ⟨_, rfl⟩
    have hsplit : b.val + 1 = j0 + (k - a.val + 1) := by omega
    rw [hsplit, Finset.sum_range_add]
    have hfold : (∑ j ∈ Finset.range j0,
        Real.sin (((a.val : ℝ) + b.val - 2 * j + 1) * θ)) = 0 := by
      have hrefl := Finset.sum_range_reflect
        (fun j : ℕ => Real.sin (((a.val : ℝ) + b.val - 2 * j + 1) * θ)) j0
      have hpair : ∀ i ∈ Finset.range j0,
          Real.sin (((a.val : ℝ) + b.val - 2 * i + 1) * θ)
          + Real.sin (((a.val : ℝ) + b.val - 2 * ((j0 - 1 - i : ℕ) : ℝ) + 1) * θ) = 0 := by
        intro i hi
        have hij : i < j0 := Finset.mem_range.1 hi
        have hc1 : a.val + b.val - 2 * i + 1 ≤ 2 * (k + 2) := by omega
        have hf1 : Real.sin ((((a.val + b.val - 2 * i : ℕ) : ℝ) + 1) * θ)
            = -Real.sin ((2 * ((k : ℝ) + 2) - ((a.val + b.val - 2 * i : ℕ) : ℝ) - 1) * θ) :=
          sin_fold k m.val (a.val + b.val - 2 * i) hc1
        have e1 : (((a.val + b.val - 2 * i : ℕ)) : ℝ) = (a.val : ℝ) + b.val - 2 * i := by
          rw [Nat.cast_sub (by omega)]
          push_cast
          ring
        have e2 : (((j0 - 1 - i : ℕ)) : ℝ) = (j0 : ℝ) - 1 - i := by
          rw [Nat.cast_sub (by omega), Nat.cast_sub (by omega)]
          push_cast
          ring
        have e3 : (j0 : ℝ) = (a.val : ℝ) + b.val - k := by
          rw [hj0, Nat.cast_sub (by omega)]
          push_cast
          ring
        rw [e1] at hf1
        rw [e2, e3]
        have e4 : (2 * ((k : ℝ) + 2) - ((a.val : ℝ) + b.val - 2 * i) - 1)
            = ((a.val : ℝ) + b.val - 2 * ((a.val : ℝ) + b.val - k - 1 - i) + 1) := by ring
        rw [e4] at hf1
        linarith
      have h0 : (∑ i ∈ Finset.range j0,
          (Real.sin (((a.val : ℝ) + b.val - 2 * i + 1) * θ)
          + Real.sin (((a.val : ℝ) + b.val - 2 * ((j0 - 1 - i : ℕ) : ℝ) + 1) * θ))) = 0 :=
        Finset.sum_eq_zero hpair
      rw [Finset.sum_add_distrib] at h0
      have hBA : (∑ i ∈ Finset.range j0,
          Real.sin (((a.val : ℝ) + b.val - 2 * ((j0 - 1 - i : ℕ) : ℝ) + 1) * θ))
          = ∑ i ∈ Finset.range j0, Real.sin (((a.val : ℝ) + b.val - 2 * i + 1) * θ) := hrefl
      linarith
    rw [hfold, zero_add]
    rw [← Finset.sum_range_reflect
      (fun x : ℕ => Real.sin (((a.val : ℝ) + b.val - 2 * ((j0 + x : ℕ) : ℝ) + 1) * θ))
      (k - a.val + 1)]
    refine Finset.sum_congr rfl fun i hi => ?_
    have hik : i ≤ k - a.val := Nat.lt_succ_iff.1 (Finset.mem_range.1 hi)
    show Real.sin (((a.val : ℝ) + b.val
      - 2 * ((j0 + (k - a.val + 1 - 1 - i) : ℕ) : ℝ) + 1) * θ) = _
    have e : ((j0 + (k - a.val + 1 - 1 - i) : ℕ) : ℝ) = (b.val : ℝ) - i := by
      have h1 : j0 + (k - a.val + 1 - 1 - i) = b.val - i := by omega
      rw [h1]
      exact Nat.cast_sub (by omega)
    rw [e]
    congr 1
    ring

/-- Sine-sum fusion diagonalisation, general case (both label orders). -/
theorem sin_sum_fusion (a b : Fin (k + 1)) (m : Fin (k + 1)) :
    (∑ j ∈ Finset.range (Nat.min a.val b.val + 1),
      Real.sin ((a.val + b.val - 2 * j + 1) * (Real.pi * (m.val + 1) / (k + 2))))
    = ∑ c : Fin (k + 1),
      (if Admissible k a b c then
        Real.sin ((c.val + 1) * (Real.pi * (m.val + 1) / (k + 2))) else 0) := by
  rcases le_total b.val a.val with h | h
  · have hm : Nat.min a.val b.val = b.val := Nat.min_eq_right h
    rw [hm]
    exact sin_sum_fusion_le k h m
  · have h' := sin_sum_fusion_le k (a := b) (b := a) h m
    have hm : Nat.min a.val b.val = a.val := Nat.min_eq_left h
    rw [hm]
    have e : ∀ j : ℕ, ((a.val : ℝ) + b.val - 2 * j + 1) = ((b.val : ℝ) + a.val - 2 * j + 1) :=
      fun j => by ring
    simp only [e]
    rw [h']
    refine Finset.sum_congr rfl fun c _ => ?_
    rw [if_congr (admissible_swap k b a c) rfl rfl]

/-- Fusion diagonalisation: `S a m * S b m = S 0 m * sum_c N a b c * S c m`. -/
theorem fusion_diagonalisation (a b : Fin (k + 1)) (m : Fin (k + 1)) :
    S k a m * S k b m
    = S k 0 m * ∑ c : Fin (k + 1), N k a b c * S k c m := by
  set θ : ℝ := Real.pi * (m.val + 1) / (k + 2) with hθ
  have hcg := sin_mul_sin_sum_telescope a.val b.val θ
  have hfus : (∑ j ∈ Finset.range (Nat.min a.val b.val + 1),
      Real.sin (((a.val : ℝ) + b.val - 2 * j + 1) * θ))
      = ∑ c : Fin (k + 1),
        (if Admissible k a b c then Real.sin (((c.val : ℝ) + 1) * θ) else 0) :=
    sin_sum_fusion k a b m
  have e1 : (∑ j ∈ Finset.range (Nat.min a.val b.val + 1),
      2 * Real.sin θ * Real.sin (((a.val : ℝ) + b.val - 2 * j + 1) * θ))
    = 2 * Real.sin θ * (∑ j ∈ Finset.range (Nat.min a.val b.val + 1),
      Real.sin (((a.val : ℝ) + b.val - 2 * j + 1) * θ)) := by
    rw [Finset.mul_sum]
  have e2 : (∑ c : Fin (k + 1),
      (if Admissible k a b c then Real.sin (((c.val : ℝ) + 1) * θ) else 0))
    = ∑ c : Fin (k + 1), N k a b c * Real.sin (((c.val : ℝ) + 1) * θ) := by
    refine Finset.sum_congr rfl fun c _ => ?_
    unfold N
    split_ifs with h
    · rw [one_mul]
    · rw [zero_mul]
  have key : Real.sin (((a.val : ℝ) + 1) * θ) * Real.sin (((b.val : ℝ) + 1) * θ)
      = Real.sin θ * ∑ c : Fin (k + 1), N k a b c * Real.sin (((c.val : ℝ) + 1) * θ) := by
    have h2 : 2 * (Real.sin (((a.val : ℝ) + 1) * θ) * Real.sin (((b.val : ℝ) + 1) * θ))
        = 2 * (Real.sin θ * ∑ c : Fin (k + 1), N k a b c * Real.sin (((c.val : ℝ) + 1) * θ)) := by
      calc 2 * (Real.sin (((a.val : ℝ) + 1) * θ) * Real.sin (((b.val : ℝ) + 1) * θ))
          = 2 * Real.sin (((a.val : ℝ) + 1) * θ) * Real.sin (((b.val : ℝ) + 1) * θ) := by ring
        _ = ∑ j ∈ Finset.range (Nat.min a.val b.val + 1),
              2 * Real.sin θ * Real.sin (((a.val : ℝ) + b.val - 2 * j + 1) * θ) := hcg
        _ = 2 * Real.sin θ * (∑ j ∈ Finset.range (Nat.min a.val b.val + 1),
              Real.sin (((a.val : ℝ) + b.val - 2 * j + 1) * θ)) := e1
        _ = 2 * Real.sin θ * ∑ c : Fin (k + 1),
              (if Admissible k a b c then Real.sin (((c.val : ℝ) + 1) * θ) else 0) := by
          rw [hfus]
        _ = 2 * (Real.sin θ * ∑ c : Fin (k + 1),
              N k a b c * Real.sin (((c.val : ℝ) + 1) * θ)) := by
          rw [e2, mul_assoc]
    linarith
  have h0 : S k 0 m = Real.sqrt (2 / (k + 2)) * Real.sin θ := by
    rw [S_eq k 0 m]
    have hz : ((0 : Fin (k + 1)).val : ℝ) = 0 := by simp
    rw [hz, zero_add, one_mul]
  have hsum : (∑ c : Fin (k + 1), N k a b c * S k c m)
      = Real.sqrt (2 / (k + 2)) * ∑ c : Fin (k + 1),
          N k a b c * Real.sin (((c.val : ℝ) + 1) * θ) := by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun c _ => ?_
    rw [S_eq k c m]
    ring
  rw [S_eq k a m, S_eq k b m, h0, hsum]
  rw [← hθ]
  linear_combination (Real.sqrt (2 / (k + 2)) * Real.sqrt (2 / (k + 2))) * key

/-- The Verlinde formula for SU(2)_k (all triples). -/
theorem verlinde_all (a b c : Fin (k + 1)) :
    N k a b c = ∑ m, S k a m * S k b m * S k c m / S k 0 m := by
  have hdiag := fusion_diagonalisation k a b
  have hne : ∀ m : Fin (k + 1), S k 0 m ≠ 0 := fun m => by
    rw [S_symm k 0 m]
    exact S_vac_ne k m
  have step : ∀ m : Fin (k + 1),
      S k a m * S k b m * S k c m / S k 0 m
      = ∑ c' : Fin (k + 1), N k a b c' * (S k c' m * S k c m) := by
    intro m
    rw [hdiag m, mul_assoc, mul_div_cancel_left₀ _ (hne m), Finset.sum_mul]
    refine Finset.sum_congr rfl fun c' _ => ?_
    ring
  have hN : (∑ c' : Fin (k + 1), N k a b c' * (if c' = c then (1 : ℝ) else 0)) = N k a b c := by
    simp
  calc N k a b c
      = ∑ c' : Fin (k + 1), N k a b c' * (if c' = c then (1 : ℝ) else 0) := hN.symm
    _ = ∑ c' : Fin (k + 1), N k a b c' * ∑ m, S k c' m * S k c m := by
        refine Finset.sum_congr rfl fun c' _ => ?_
        rw [S_ortho' k c' c]
    _ = ∑ c' : Fin (k + 1), ∑ m, N k a b c' * (S k c' m * S k c m) := by
        refine Finset.sum_congr rfl fun c' _ => ?_
        rw [Finset.mul_sum]
    _ = ∑ m, ∑ c' : Fin (k + 1), N k a b c' * (S k c' m * S k c m) := by
        rw [Finset.sum_comm]
    _ = ∑ m, S k a m * S k b m * S k c m / S k 0 m :=
        Finset.sum_congr rfl fun m _ => (step m).symm

/-- The S-matrix data for SU(2)_k. -/
structure SMatrixData where
  S : Fin (k + 1) → Fin (k + 1) → ℝ
  S_symm : ∀ a b, S a b = S b a
  S_ortho : ∀ m n, (∑ a, S a m * S a n) = if m = n then 1 else 0
  S_vac_ne : ∀ m, S 0 m ≠ 0

/-- The concrete SU(2)_k S-matrix data instance. -/
noncomputable def su2kSMatrixData : SMatrixData k where
  S := S k
  S_symm := S_symm k
  S_ortho := S_ortho k
  S_vac_ne := fun m => by
    rw [S_symm k 0 m]
    exact S_vac_ne k m

/-- The remaining hypothesis for the full FusionData instance (now proved). -/
def VerlindeFormula : Prop :=
  ∀ a b c : Fin (k + 1),
    N k a b c = ∑ m, S k a m * S k b m * S k c m / S k 0 m

/-- The concrete SU(2)_k FusionData instance. -/
noncomputable def su2kFusionData : VerlindeCounting.FusionData where
  Label := Fin (k + 1)
  instFintype := inferInstance
  vac := 0
  S := S k
  N := N k
  S_symm := S_symm k
  S_ortho := fun m n => by convert S_ortho k m n
  S_vac_ne := fun m => by
    rw [S_symm k 0 m]
    exact S_vac_ne k m
  verlinde := verlinde_all k
  N_bool := N_bool k
  N_symm := N_symm k

/-- The VerlindeFormula statement is now proved (by verlinde_all). -/
theorem verlindeFormula_holds : VerlindeFormula k := verlinde_all k

open scoped Classical in
/-- Concrete counting formula for SU(2)_k: for any connected trivalent
multigraph G (the dual of a torus triangulation), the count equals
`sum_{c : Fin (k+1)} (S_{0c}^{-1})^{#Vert}` — the SU(2)_k specialisation of
manuscript Proposition prop:counting, `N_T = sum_j S_{0j}^{-F}` with F = #Vert. -/
theorem counting_formula_su2k (G : VerlindeCounting.TrivalentMultigraph) :
    (∑ m : G.Vert → Fin (k + 1),
      (∏ v, (S k 0 (m v))⁻¹)
        * (∏ e, ∑ a, VerlindeCounting.edgeFactor (su2kFusionData k) G m e a))
    = ∑ c : Fin (k + 1), (S k 0 c)⁻¹ ^ Fintype.card G.Vert :=
  VerlindeCounting.counting_formula (su2kFusionData k) G

end SU2k

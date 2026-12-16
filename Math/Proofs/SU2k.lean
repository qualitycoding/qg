import Mathlib.Data.Real.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Data.Fintype.Basic

open Real Finset BigOperators

/-- The SU(2)_k modular S-matrix (manuscript Proposition prop:counting /
math/proofs/M-003.md, hypothesis H4).

Labels are `Fin (k+1)`, corresponding to spins `j = i/2` for `i : Fin (k+1)`
(so `L_k = {0, 1/2, 1, ..., k/2}`). The S-matrix is

    S_{ij} = sqrt(2 / (k+2)) * sin(pi * (i+1) * (j+1) / (k+2)).

This file defines the matrix and proves the two structurally easy FusionData
hypotheses: symmetry (S_symm) and the nonvanishing vacuum row (S_vac_ne, from
`sin_pos_of_pos_of_lt_pi` since `pi * (i+1) / (k+2)` lies in `(0, pi)`).

The remaining hypotheses are the real-analysis core and are future work on this
branch:
- S_ortho (discrete sine orthogonality):
    `sum_i sin(pi(i+1)(m+1)/(k+2)) * sin(pi(i+1)(n+1)/(k+2)) = (k+2)/2 * delta_{mn}`,
  which follows from the Dirichlet kernel / geometric series;
- the Verlinde formula and the {0,1}/symmetry properties of the SU(2)_k fusion
  multiplicities (combinatorics of admissible triples, overlapping CountingMin).

Once these are proved, a `su2kFusionData` instance gives the concrete case for
which VerlindeCounting.counting_formula yields N_T = sum_j S_{0j}^{-F}. -/

namespace SU2k

variable (k : ℕ)

/-- The SU(2)_k S-matrix entry. -/
noncomputable def S (i j : Fin (k + 1)) : ℝ :=
  Real.sqrt (2 / (k + 2)) * Real.sin (Real.pi * (i + 1) * (j + 1) / (k + 2))

/-- S is symmetric: the sine argument is symmetric in the two labels. -/
theorem S_symm (i j : Fin (k + 1)) : S k i j = S k j i := by
  unfold S
  rw [mul_comm (i + 1 : ℝ) (j + 1 : ℝ)]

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
    rw [div_lt_iff (by positivity)]
    rw [mul_comm]
    exact (mul_lt_mul_left hpi).2 hik
  unfold S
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
  linear_combination (Real.cos_sub x y - Real.cos_add x y) / 2

/-- Reduction of a sum of sine products to a difference of cosine sums: the
first step of the discrete sine orthogonality argument. With
`A i = pi*(i+1)*(m+1)/(k+2)` and `B i = pi*(i+1)*(n+1)/(k+2)` this expresses the
orthogonality sum as `(sum_i cos (pi*(i+1)*(m-n)/(k+2)) - sum_i cos
(pi*(i+1)*(m+n+2)/(k+2))) / 2`, leaving only the Dirichlet-kernel evaluation of
the cosine sums (future work). -/
theorem sum_sin_mul_sin_eq_cos_sums (A B : Fin (k + 1) → ℝ) :
    (∑ i, Real.sin (A i) * Real.sin (B i))
    = (∑ i, Real.cos (A i - B i)) / 2 - (∑ i, Real.cos (A i + B i)) / 2 := by
  rw [← Finset.sum_div, ← Finset.sum_div, ← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun i _ => sin_mul_sin k (A i) (B i)

end SU2k

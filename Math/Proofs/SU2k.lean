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


/-- Sine product-to-sum: `sin x - sin y = 2 * cos ((x + y) / 2) * sin ((x - y) / 2)`,
from the angle-addition formulas `sin_add` and `sin_sub`. -/
theorem sin_sub_sin (x y : ℝ) :
    Real.sin x - Real.sin y = 2 * Real.cos ((x + y) / 2) * Real.sin ((x - y) / 2) := by
  linear_combination (Real.sin_add ((x + y) / 2) ((x - y) / 2)
    - Real.sin_sub ((x + y) / 2) ((x - y) / 2))

/-- Telescoping sum: `sum_{i < n} (f (i+1) - f i) = f n - f 0` (by induction). -/
private theorem sum_range_sub_of_sub (f : ℕ → ℝ) (n : ℕ) :
    (∑ i ∈ Finset.range n, (f (i + 1) - f i)) = f n - f 0 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, ih, add_sub, add_sub_cancel_right]

/-- Telescoping sum of cosines (Dirichlet kernel): for `sin (θ/2) ≠ 0`,
`sum_{i < n} cos ((i+1)θ) = (sin ((n + 1/2)θ) - sin (θ/2)) / (2 sin (θ/2))`.
Each term satisfies `2 sin(θ/2) cos((i+1)θ) = sin((i+3/2)θ) - sin((i+1/2)θ)`
(sin_sub_sin), and the sum telescopes. -/
theorem cos_sum_telescope (θ : ℝ) (hθ : Real.sin (θ / 2) ≠ 0) (n : ℕ) :
    (∑ i ∈ Finset.range n, Real.cos ((i + 1) * θ))
    = (Real.sin ((n + 1/2 : ℝ) * θ) - Real.sin (θ / 2)) / (2 * Real.sin (θ / 2)) := by
  have key : ∀ i : ℕ,
      2 * Real.sin (θ / 2) * Real.cos ((i + 1) * θ)
      = Real.sin ((i + 3/2 : ℝ) * θ) - Real.sin ((i + 1/2 : ℝ) * θ) := by
    intro i
    rw [← sin_sub_sin k ((i + 3/2 : ℝ) * θ) ((i + 1/2 : ℝ) * θ), mul_comm]
    congr 1
    ring
  have hmul : 2 * Real.sin (θ / 2) * (∑ i ∈ Finset.range n, Real.cos ((i + 1) * θ))
      = Real.sin ((n + 1/2 : ℝ) * θ) - Real.sin ((0 + 1/2 : ℝ) * θ) := by
    rw [Finset.mul_sum, sum_range_sub_of_sub k (fun i => Real.sin ((i + 1/2 : ℝ) * θ)) n]
    refine Finset.sum_congr rfl fun i _ => key i
  have h0 : (0 + 1/2 : ℝ) * θ = θ / 2 := by ring
  rw [h0] at hmul
  field_simp
  linarith [hmul]


/-- Evaluation of the Dirichlet sum at the SU(2)_k angle: for `1 ≤ ℓ ≤ 2k+2`,
`sum_{i} cos(pi*(i+1)*ℓ/(k+2)) = -((-1)^ℓ + 1) / 2`, i.e. -1 for even ℓ and 0
for odd ℓ. The boundary sine uses `sin_nat_mul_pi_sub`. (The degenerate case
ℓ = 0, where the sum is k+1, is handled separately at the call site.) -/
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
      rw [div_lt_iff (by positivity), div_lt_iff (by positivity), mul_comm]
      exact (mul_lt_mul_left hpi).2 hℓ
    exact ne_of_gt (Real.sin_pos_of_pos_of_lt_pi h1 h2)
  rw [Fin.sum_univ_eq_sum_range]
  rw [show (∑ i ∈ Finset.range (k + 1), Real.cos (Real.pi * (i + 1) * ℓ / (k + 2)))
      = ∑ i ∈ Finset.range (k + 1), Real.cos ((i + 1) * (Real.pi * ℓ / (k + 2))) from by
    refine Finset.sum_congr rfl fun i _ => ?_
    congr 1
    ring]
  rw [cos_sum_telescope k (Real.pi * ℓ / (k + 2)) hθ (k + 1)]
  -- boundary: (k + 1 + 1/2) * (pi * ℓ / (k+2)) = ℓ * pi - (pi * ℓ / (k+2)) / 2
  have hb : (k + 1 + 1/2 : ℝ) * (Real.pi * ℓ / (k + 2))
      = ℓ * Real.pi - Real.pi * ℓ / (k + 2) / 2 := by
    field_simp
    ring
  rw [hb, Real.sin_nat_mul_pi_sub]
  field_simp
  ring


/-- Diagonal case of the sine orthogonality: `sum_i sin^2(pi*(i+1)*(m+1)/(k+2))
= (k+2)/2`. The A - A cosine sum is k+1 (all terms cos 0), and the A + A sum
is the Dirichlet sum at the even frequency 2(m+1), which is -1. -/
theorem sin_sq_sum_diagonal (m : Fin (k + 1)) :
    (∑ i : Fin (k + 1),
      Real.sin (Real.pi * (i + 1) * (m + 1) / (k + 2))
        * Real.sin (Real.pi * (i + 1) * (m + 1) / (k + 2)))
    = (k + 2 : ℝ) / 2 := by
  set A : Fin (k + 1) → ℝ := fun i => Real.pi * (i + 1) * (m + 1) / (k + 2) with hA
  rw [sum_sin_mul_sin_eq_cos_sums k A A]
  -- the A - A sum is k+1
  have hsub : (∑ i, Real.cos (A i - A i)) = (k + 1 : ℝ) := by
    have : (∑ i, Real.cos (A i - A i)) = ∑ i : Fin (k + 1), (1 : ℝ) := by
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [show A i - A i = 0 from sub_self _, Real.cos_zero]
    rw [this, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, mul_one]
  -- the A + A sum is the Dirichlet sum at frequency 2(m+1), which is -1
  have hadd : (∑ i, Real.cos (A i + A i)) = -1 := by
    have h2 : (∑ i, Real.cos (A i + A i))
        = ∑ i : Fin (k + 1), Real.cos (Real.pi * (i + 1) * (2 * (m + 1)) / (k + 2)) := by
      refine Finset.sum_congr rfl fun i _ => ?_
      congr 1
      simp only [hA]
      ring
    rw [h2, cos_sum_pi k (2 * (m + 1)) (by omega) (by omega)]
    have hone : ((-1 : ℝ) ^ (2 * (m + 1))) = 1 := by
      rw [pow_mul, neg_one_sq, one_pow]
    rw [hone]
    norm_num
  rw [hsub, hadd]
  field_simp
  ring


/-- Off-diagonal case of the sine orthogonality: for `m ≠ n`,
`sum_i sin(pi*(i+1)*(m+1)/(k+2)) * sin(pi*(i+1)*(n+1)/(k+2)) = 0`. Both cosine
sums equal `-((-1)^(m+n)+1)/2`: the A + B sum directly at frequency m+n+2, the
A - B sum at frequency |m-n| (using cos_neg for the negative branch), and
|m-n| ≡ m+n (mod 2). -/
theorem sin_sum_orthogonality_off_diag {m n : Fin (k + 1)} (hmn : m ≠ n) :
    (∑ i : Fin (k + 1),
      Real.sin (Real.pi * (i + 1) * (m + 1) / (k + 2))
        * Real.sin (Real.pi * (i + 1) * (n + 1) / (k + 2)))
    = 0 := by
  set A : Fin (k + 1) → ℝ := fun i => Real.pi * (i + 1) * (m + 1) / (k + 2) with hA
  set B : Fin (k + 1) → ℝ := fun i => Real.pi * (i + 1) * (n + 1) / (k + 2) with hB
  rw [sum_sin_mul_sin_eq_cos_sums k A B]
  -- parity helpers
  have h2n : ∀ t : ℕ, ((-1 : ℝ) ^ (2 * t)) = 1 := fun t => by
    rw [pow_mul, neg_one_sq, one_pow]
  have hpar : ((-1 : ℝ) ^ (m.val + n.val + 2)) = ((-1 : ℝ) ^ (m.val + n.val)) := by
    rw [show m.val + n.val + 2 = (m.val + n.val) + 2 from rfl, pow_add, neg_one_sq, mul_one]
  -- the A + B cosine sum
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
  -- the A - B cosine sum, by trichotomy
  have hsub : (∑ i, Real.cos (A i - B i))
      = -(((-1 : ℝ) ^ (m.val + n.val) + 1) / 2) := by
    rcases Nat.lt_trichotomy m.val n.val with hlt | heq | hgt
    · -- m < n: A - B = -(pi*(i+1)*(n-m)/(k+2)), cos_neg
      have h2 : (∑ i, Real.cos (A i - B i))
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
    · exact absurd (Fin.ext heq) hmn
    · -- m > n: A - B = pi*(i+1)*(m-n)/(k+2) directly
      have h2 : (∑ i, Real.cos (A i - B i))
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
  rw [hsub, hadd, sub_self, zero_div]


/-- Full sine-product orthogonality: the sum of `sin(pi*(i+1)*(m+1)/(k+2)) *
sin(pi*(i+1)*(n+1)/(k+2))` over `i : Fin (k+1)` is `(k+2)/2` for `m = n`
(sin_sq_sum_diagonal) and `0` for `m ≠ n` (sin_sum_orthogonality_off_diag). -/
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

/-- Orthogonality of the SU(2)_k S-matrix rows (FusionData hypothesis S_ortho):
`sum_a S a m * S a n = if m = n then 1 else 0`. The normalization
`(sqrt (2/(k+2)))^2 = 2/(k+2)` cancels the `(k+2)/2` from the sine sum. -/
theorem S_ortho (m n : Fin (k + 1)) :
    (∑ a, S k a m * S k a n) = if m = n then 1 else 0 := by
  have hconst : Real.sqrt (2 / (k + 2)) * Real.sqrt (2 / (k + 2)) = (2 / (k + 2 : ℝ)) :=
    Real.mul_self_sqrt (by positivity)
  calc (∑ a, S k a m * S k a n)
      = ∑ a, (2 / (k + 2 : ℝ)) * (Real.sin (Real.pi * (a + 1) * (m + 1) / (k + 2))
          * Real.sin (Real.pi * (a + 1) * (n + 1) / (k + 2))) := by
        refine Finset.sum_congr rfl fun a _ => ?_
        have e : Real.sqrt (2 / (k + 2)) * Real.sin (Real.pi * (a + 1) * (m + 1) / (k + 2))
            * (Real.sqrt (2 / (k + 2)) * Real.sin (Real.pi * (a + 1) * (n + 1) / (k + 2)))
            = (Real.sqrt (2 / (k + 2)) * Real.sqrt (2 / (k + 2)))
              * (Real.sin (Real.pi * (a + 1) * (m + 1) / (k + 2))
                * Real.sin (Real.pi * (a + 1) * (n + 1) / (k + 2))) := by ring
        unfold S
        rw [e, hconst]
    _ = (2 / (k + 2 : ℝ)) * (∑ a, Real.sin (Real.pi * (a + 1) * (m + 1) / (k + 2))
          * Real.sin (Real.pi * (a + 1) * (n + 1) / (k + 2))) := by rw [Finset.mul_sum]
    _ = (2 / (k + 2 : ℝ)) * (if m = n then (k + 2 : ℝ) / 2 else 0) := by
        rw [sin_sum_orthogonality k m n]
    _ = if m = n then 1 else 0 := by
        by_cases h : m = n
        · rw [if_pos h, if_pos h]
          have hk : (k + 2 : ℝ) ≠ 0 := by positivity
          field_simp
        · rw [if_neg h, if_neg h, mul_zero]


/-- Admissibility of a label triple for SU(2)_k fusion: with labels as doubled
spins (a = 2j), the triple (a,b,c) is admissible iff a+b+c is even (integrality
of j_1+j_2+j_3), the three triangle inequalities hold, and a+b+c ≤ 2k (the
level-k truncation). Equivalently: the spins j_i = a_i/2 satisfy the triangle
inequalities, j_1+j_2+j_3 ∈ ℤ, and j_1+j_2+j_3 ≤ k. -/
def Admissible (a b c : Fin (k + 1)) : Prop :=
  (a.val + b.val + c.val) % 2 = 0 ∧
  a.val ≤ b.val + c.val ∧
  b.val ≤ a.val + c.val ∧
  c.val ≤ a.val + b.val ∧
  a.val + b.val + c.val ≤ 2 * k

instance : Decidable (Admissible k a b c) := by
  unfold Admissible; infer_instance

/-- The SU(2)_k fusion multiplicity: 1 on admissible triples, 0 otherwise
(FusionData hypothesis H1: {0,1}-valued). -/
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


/-- The S-matrix data for SU(2)_k: everything proved about the S-matrix in this
file, packaged as a structure (the S_ortho/S_symm/S_vac_ne fields of the
abstract FusionData, without the fusion/Verlinde content). -/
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
  S_vac_ne := S_vac_ne k

/-- The remaining hypothesis for the full FusionData instance: the Verlinde
formula for SU(2)_k fusion (the Racah/character-sum identity), stating that the
admissibility-based N equals the S-matrix triple product. This is the last
piece needed for `su2kFusionData`; it is a triple-product sine summation,
qualitatively harder than the orthogonality (double products), and is future
work. -/
def VerlindeFormula : Prop :=
  ∀ a b c : Fin (k + 1),
    N k a b c = ∑ m, S k a m * S k b m * S k c m / S k 0 m


/-- Admissibility in the vacuum sector: `(a, 0, 0)` is admissible iff `a = 0`. -/
private theorem admissible_vac_1 (a : Fin (k + 1)) :
    Admissible k a 0 0 ↔ a = 0 := by
  unfold Admissible
  constructor
  · intro h
    have : a.val = 0 := by omega
    exact Fin.ext this
  · intro h
    subst h
    simp only [Fin.val_zero, add_zero, zero_add, Nat.zero_mod, le_refl, and_true, true_and]
    omega

/-- Admissibility with one vacuum label: `(a, b, 0)` is admissible iff `a = b`. -/
private theorem admissible_vac_2 (a b : Fin (k + 1)) :
    Admissible k a b 0 ↔ a = b := by
  unfold Admissible
  constructor
  · intro h
    have : a.val = b.val := by omega
    exact Fin.ext this
  · intro h
    subst h
    simp only [Fin.val_zero, add_zero, zero_add, Nat.add_mod_right, le_refl, and_true, true_and]
    omega

/-- Verlinde formula in the vacuum sector, first form: `N a 0 0 = δ_{a0}`.
Both sides reduce to the S-matrix orthogonality: the RHS collapses via
`S 0 m ≠ 0` to `sum_m S a m * S 0 m = if a = 0 then 1 else 0`. -/
theorem verlinde_vacuum_1 (a : Fin (k + 1)) :
    N k a 0 0 = ∑ m, S k a m * S k 0 m * S k 0 m / S k 0 m := by
  rw [show (∑ m, S k a m * S k 0 m * S k 0 m / S k 0 m)
      = ∑ m, S k a m * S k 0 m from by
    refine Finset.sum_congr rfl fun m _ => ?_
    rw [mul_assoc, mul_div_cancel_right₀ _ (S_vac_ne k m)]]
  rw [S_ortho k a 0]
  unfold N
  rw [if_congr (admissible_vac_1 k a) rfl rfl]

/-- Verlinde formula in the vacuum sector, second form: `N a b 0 = δ_{ab}`
(fusion with the vacuum is the identity: `a ⊗ b` contains 0 iff `a = b`, by
self-duality). -/
theorem verlinde_vacuum_2 (a b : Fin (k + 1)) :
    N k a b 0 = ∑ m, S k a m * S k b m * S k 0 m / S k 0 m := by
  rw [show (∑ m, S k a m * S k b m * S k 0 m / S k 0 m)
      = ∑ m, S k a m * S k b m from by
    refine Finset.sum_congr rfl fun m _ => ?_
    rw [mul_assoc, mul_div_cancel_right₀ _ (S_vac_ne k m)]]
  rw [S_ortho k a b]
  unfold N
  rw [if_congr (admissible_vac_2 k a b) rfl rfl]


/-- Untruncated Clebsch-Gordan telescoping: the product
`2 sin((a+1)θ) sin((b+1)θ)` equals the sum of `2 sin θ sin((a+b-2j+1)θ)` over
`j = 0, …, min a b`. Each term is a difference of cosines (sin_mul_sin), the
sum telescopes (after reflecting the index range), and the boundary collapses
by cos evenness. This is the heart of the Verlinde formula; the level-k
truncation folds the terms with `a+b-2j > k` back via the affine reflection
sin((c+1)θ_m) = -sin((2(k+2)-c-1)θ_m) at θ_m = pi(m+1)/(k+2). -/
theorem sin_mul_sin_sum_telescope (a b : ℕ) (θ : ℝ) :
    2 * Real.sin ((a + 1) * θ) * Real.sin ((b + 1) * θ)
    = ∑ j ∈ Finset.range (Nat.min a b + 1),
      2 * Real.sin θ * Real.sin ((a + b - 2 * j + 1) * θ) := by
  set m := Nat.min a b with hm
  have key : ∀ j : ℕ, 2 * Real.sin θ * Real.sin ((a + b - 2 * j + 1) * θ)
      = Real.cos ((a + b - 2 * j) * θ) - Real.cos ((a + b - 2 * j + 2) * θ) := by
    intro j
    rw [← sin_mul_sin k θ ((a + b - 2 * j + 1) * θ), mul_comm (Real.sin θ) _]
    congr 1
    · rw [show θ - (a + b - 2 * j + 1) * θ = -((a + b - 2 * j) * θ) by ring]
      exact Real.cos_neg _
    · rw [show θ + (a + b - 2 * j + 1) * θ = (a + b - 2 * j + 2) * θ by ring]
  rw [Finset.sum_congr rfl fun j _ => key j]
  rw [← Finset.sum_range_reflect
    (fun j => Real.cos ((a + b - 2 * j) * θ) - Real.cos ((a + b - 2 * j + 2) * θ)) (m + 1)]
  -- telescope: the reflected sum is sum_i (h i - h (i+1)) with h i = cos((a+b-2m+2i)θ)
  have htele : (∑ i ∈ Finset.range (m + 1),
        (Real.cos ((a + b - 2 * (m - i)) * θ) - Real.cos ((a + b - 2 * (m - i) + 2) * θ)))
      = Real.cos ((a + b - 2 * m) * θ) - Real.cos ((a + b + 2) * θ) := by
    have h1 : (∑ i ∈ Finset.range (m + 1),
        (Real.cos ((a + b - 2 * (m - i)) * θ) - Real.cos ((a + b - 2 * (m - i) + 2) * θ)))
      = ∑ i ∈ Finset.range (m + 1),
        (Real.cos ((a + b - 2 * m + 2 * i) * θ) - Real.cos ((a + b - 2 * m + 2 * (i + 1)) * θ)) := by
      refine Finset.sum_congr rfl fun i hi => ?_
      have him : i ≤ m := Nat.lt_succ_iff.1 (Finset.mem_range.1 hi)
      congr 1
      · congr 1
        omega
      · congr 1
        omega
    rw [h1, ← Finset.sum_neg_distrib]
    have h2 : (∑ i ∈ Finset.range (m + 1),
        -((Real.cos ((a + b - 2 * m + 2 * (i + 1)) * θ) - Real.cos ((a + b - 2 * m + 2 * i) * θ))))
      = -(Real.cos ((a + b - 2 * m + 2 * (m + 1)) * θ) - Real.cos ((a + b - 2 * m + 2 * 0) * θ)) := by
      rw [Finset.sum_range_sub (fun i => Real.cos ((a + b - 2 * m + 2 * i) * θ)) (m + 1)]
    rw [h2]
    have h3 : (a + b - 2 * m + 2 * (m + 1)) = a + b + 2 := by omega
    have h4 : (a + b - 2 * m + 2 * 0) = a + b - 2 * m := by omega
    rw [h3, h4]
    ring
  rw [htele]
  -- boundary: cos((a+b-2m)θ) - cos((a+b+2)θ) = 2 sin((a+1)θ) sin((b+1)θ)
  rw [← sin_mul_sin k ((a + 1) * θ) ((b + 1) * θ)]
  congr 1
  · -- cos((a-b)θ) = cos((a+b-2m)θ) by min_cases and cos evenness
    rcases Nat.min_cases a b with h | h
    · -- m = a, so a + b - 2m = b - a
      rw [h]
      rw [show (a + b - 2 * a : ℕ) = b - a by omega]
      by_cases hab : a ≤ b
      · rw [show (a + b : ℕ) - 2 * a = b - a by omega]
        rw [show (a : ℝ) - (b : ℝ) = -((b : ℝ) - (a : ℝ)) by ring]
        exact Real.cos_neg _
      · -- b < a, but m = a means a ≤ b, contradiction
        omega
    · -- m = b, so a + b - 2m = a - b
      rw [h]
      rw [show (a + b - 2 * b : ℕ) = a - b by omega]
      by_cases hab : b ≤ a
      · rw [show (a : ℝ) - (b : ℝ) = (a : ℝ) - (b : ℝ) from rfl]
      · omega
  · -- (a+1)θ + (b+1)θ = (a+b+2)θ
    congr 1
    push_cast
    ring


/-- Affine reflection (truncation folding) at the SU(2)_k angles: for
`c + 1 ≤ 2(k+2)` and `θ_m = pi*(m+1)/(k+2)`,
`sin((c+1)θ_m) = -sin((2(k+2)-c-1)θ_m)`. Indeed the two arguments sum to
`2(k+2)θ_m = 2π(m+1)`, a full period. This folds the Clebsch-Gordan terms with
label c > k back to the admissible label 2k+2-c with a sign. -/
theorem sin_fold (m c : ℕ) (hc : c + 1 ≤ 2 * (k + 2)) :
    Real.sin ((c + 1) * (Real.pi * (m + 1) / (k + 2)))
    = -Real.sin ((2 * (k + 2) - c - 1) * (Real.pi * (m + 1) / (k + 2))) := by
  have hcast : ((2 * (k + 2) - c - 1 : ℕ) : ℝ) = 2 * (k + 2) - (c + 1 : ℝ) := by
    have h1 : (2 * (k + 2) - c - 1 : ℕ) = 2 * (k + 2) - (c + 1) := by omega
    rw [h1]
    exact Nat.cast_sub hc
  have h1 : (2 * (k + 2) - c - 1 : ℕ) * (Real.pi * (m + 1) / (k + 2))
      = 2 * Real.pi * (m + 1) - (c + 1) * (Real.pi * (m + 1) / (k + 2)) := by
    rw [hcast]
    field_simp
    ring
  rw [h1]
  have h2 : Real.sin (2 * Real.pi * (m + 1) - (c + 1) * (Real.pi * (m + 1) / (k + 2)))
      = Real.sin (-((c + 1) * (Real.pi * (m + 1) / (k + 2)))) := by
    rw [show 2 * Real.pi * (m + 1) - (c + 1) * (Real.pi * (m + 1) / (k + 2))
        = -((c + 1) * (Real.pi * (m + 1) / (k + 2))) + (m + 1) * (2 * Real.pi) by ring]
    exact (Real.sin_periodic.nat_mul (m + 1)) _
  rw [h2, Real.sin_neg]


/-- Characterisation of admissible triples (WLOG `b ≤ a`): `Admissible a b c`
iff `c.val = a.val - b.val + 2j` for some `j < min (b+1) (k-a+1)`. This is the
bridge between the `Admissible` predicate and explicit index ranges, used to
match the Clebsch-Gordan sum to the fusion diagonalisation. -/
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
    exact ⟨j, Finset.mem_range.2 (by omega), by omega⟩
  · rintro ⟨j, hj, rfl⟩
    have hj1 : j < b.val + 1 := by
      have h : j < Nat.min (b.val + 1) (k - a.val + 1) := Finset.mem_range.1 hj
      exact Nat.lt_of_lt_of_le h (Nat.min_le_left _ _)
    have hj2 : j < k - a.val + 1 := by
      have h : j < Nat.min (b.val + 1) (k - a.val + 1) := Finset.mem_range.1 hj
      exact Nat.lt_of_lt_of_le h (Nat.min_le_right _ _)
    have hb2 : a.val - b.val + 2 * j ≤ k := by omega
    refine ⟨by omega, by omega, by omega, by omega, by omega⟩


/-- The sine-sum form of fusion diagonalisation (WLOG `b ≤ a`): the
Clebsch-Gordan sum equals the admissible-label sine sum. Case `a+b ≤ k`:
ranges coincide by reflection. Case `a+b > k`: the folding involution pairs
terms via sin_fold (cancelling), survivors biject with the admissible range. -/
private theorem sin_sum_fusion_le {a b : Fin (k + 1)} (hab : b.val ≤ a.val)
    (m : Fin (k + 1)) :
    (∑ j ∈ Finset.range (b.val + 1),
      Real.sin ((a.val + b.val - 2 * j + 1) * (Real.pi * (m.val + 1) / (k + 2))))
    = ∑ c : Fin (k + 1),
      (if Admissible k a b c then
        Real.sin ((c.val + 1) * (Real.pi * (m.val + 1) / (k + 2))) else 0) := by
  classical
  set θ : ℝ := Real.pi * (m.val + 1) / (k + 2) with hθ
  -- Rewrite the RHS as a sum over the explicit range via admissible_iff.
  have himg : (Finset.univ.filter (fun c : Fin (k + 1) => Admissible k a b c))
      = (Finset.range (Nat.min (b.val + 1) (k - a.val + 1))).image
        (fun j => (⟨a.val - b.val + 2 * j,
          by
            have hj1 : j < b.val + 1 := by
              have h : j < Nat.min (b.val + 1) (k - a.val + 1) :=
                Finset.mem_range.1 (by assumption)
              exact Nat.lt_of_lt_of_le h (Nat.min_le_left _ _)
            have hj2 : j < k - a.val + 1 := by
              have h : j < Nat.min (b.val + 1) (k - a.val + 1) :=
                Finset.mem_range.1 (by assumption)
              exact Nat.lt_of_lt_of_le h (Nat.min_le_right _ _)
            omega⟩ : Fin (k + 1))) := by
    ext c
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_image,
      Finset.mem_range, true_exists]
    constructor
    · intro h
      obtain ⟨j, hj, hjc⟩ := (admissible_iff k hab c).1 h
      exact ⟨j, hj, by rw [← hjc]; exact Fin.ext rfl⟩
    · rintro ⟨j, hj, rfl⟩
      exact (admissible_iff k hab _).2 ⟨j, hj, rfl⟩
  rw [Finset.sum_filter, himg, Finset.sum_image (fun i _ j _ h => by
    have h' := congrArg Fin.val h
    dsimp only at h'
    omega)]
  -- Now both sides are sums over ranges; split on a+b ≤ k.
  by_cases hcase : a.val + b.val ≤ k
  · -- min (b+1) (k-a+1) = b+1; ranges coincide by reflection.
    have hmin : Nat.min (b.val + 1) (k - a.val + 1) = b.val + 1 := by omega
    rw [hmin]
    rw [← Finset.sum_range_reflect
      (fun j => Real.sin ((a.val + b.val - 2 * j + 1) * θ)) (b.val + 1)]
    refine Finset.sum_congr rfl fun i hi => ?_
    have hib : i ≤ b.val := Nat.lt_succ_iff.1 (Finset.mem_range.1 hi)
    congr 1
    omega
  · -- a+b > k: min = k-a+1. Split LHS at j0 = a+b-k, pair the folding part.
    have hmin : Nat.min (b.val + 1) (k - a.val + 1) = k - a.val + 1 := by omega
    rw [hmin]
    set j0 := a.val + b.val - k with hj0_def
    have hj0_le : j0 ≤ b.val + 1 := by omega
    have hsplit : b.val + 1 = j0 + (k - a.val + 1) := by omega
    rw [hsplit, Finset.sum_range_add]
    -- folding part vanishes by pairing
    have hfold : (∑ j ∈ Finset.range j0,
        Real.sin ((a.val + b.val - 2 * j + 1) * θ)) = 0 := by
      rw [← Finset.sum_range_reflect
        (fun j => Real.sin ((a.val + b.val - 2 * j + 1) * θ)) j0]
      have h2 : (∑ i ∈ Finset.range j0,
          Real.sin ((a.val + b.val - 2 * (j0 - 1 - i) + 1) * θ))
        = ∑ i ∈ Finset.range j0,
          Real.sin ((a.val + b.val - 2 * i + 1) * θ) := by
        refine Finset.sum_congr rfl fun i hi => ?_
        have hij : i < j0 := Finset.mem_range.1 hi
        congr 1
        omega
      rw [h2, ← Finset.sum_add_distrib]
      refine Finset.sum_eq_zero fun i hi => ?_
      have hij : i < j0 := Finset.mem_range.1 hi
      have hc1 : a.val + b.val - 2 * i + 1 ≤ 2 * (k + 2) := by omega
      rw [← sin_fold k m (a.val + b.val - 2 * i) hc1]
      have h2 : 2 * (k + 2) - (a.val + b.val - 2 * i) - 1
          = a.val + b.val - 2 * (j0 - 1 - i) + 1 := by omega
      rw [h2]
      ring
    rw [hfold, zero_add]
    -- survivors: reindex the second part to match the RHS range
    have hsv : (∑ i ∈ Finset.range (k - a.val + 1),
        Real.sin ((a.val + b.val - 2 * (j0 + i) + 1) * θ))
      = ∑ i ∈ Finset.range (k - a.val + 1),
        Real.sin ((a.val - b.val + 2 * i + 1) * θ) := by
      rw [← Finset.sum_range_reflect
        (fun i => Real.sin ((a.val + b.val - 2 * (j0 + i) + 1) * θ)) (k - a.val + 1)]
      refine Finset.sum_congr rfl fun i hi => ?_
      have hik : i ≤ k - a.val := Nat.lt_succ_iff.1 (Finset.mem_range.1 hi)
      congr 1
      omega
    exact hsv


/-- Sine-sum fusion diagonalisation, general case (both label orders). -/
theorem sin_sum_fusion (a b : Fin (k + 1)) (m : Fin (k + 1)) :
    (∑ j ∈ Finset.range (Nat.min a.val b.val + 1),
      Real.sin ((a.val + b.val - 2 * j + 1) * (Real.pi * (m.val + 1) / (k + 2))))
    = ∑ c : Fin (k + 1),
      (if Admissible k a b c then
        Real.sin ((c.val + 1) * (Real.pi * (m.val + 1) / (k + 2))) else 0) := by
  rcases le_total b.val a.val with h | h
  · exact sin_sum_fusion_le k h m
  · -- a < b: swap roles, then convert min and admissibility
    have h' := sin_sum_fusion_le k (Nat.le_of_lt h) m
    rw [Nat.min_comm] at h'
    rw [show (∑ j ∈ Finset.range (Nat.min a.val b.val + 1),
        Real.sin ((a.val + b.val - 2 * j + 1) * (Real.pi * (m.val + 1) / (k + 2))))
      = ∑ j ∈ Finset.range (Nat.min b.val a.val + 1),
        Real.sin ((b.val + a.val - 2 * j + 1) * (Real.pi * (m.val + 1) / (k + 2))) from by
      rw [Nat.min_comm]
      refine Finset.sum_congr rfl fun j _ => ?_
      congr 1
      omega]
    rw [h']
    refine Finset.sum_congr rfl fun c _ => ?_
    rw [if_congr (admissible_swap k b a c) rfl rfl]

/-- Fusion diagonalisation: `S a m * S b m = S 0 m * sum_c N a b c * S c m`.
From the Clebsch-Gordan telescoping and the sine-sum fusion, multiplying the
normalization sqrt(2/(k+2)) back through. -/
theorem fusion_diagonalisation (a b : Fin (k + 1)) (m : Fin (k + 1)) :
    S k a m * S k b m
    = S k 0 m * ∑ c : Fin (k + 1), N k a b c * S k c m := by
  set θ : ℝ := Real.pi * (m.val + 1) / (k + 2) with hθ
  have hcg := sin_mul_sin_sum_telescope k a.val b.val θ
  have hfus := sin_sum_fusion k a b m
  -- strip the factor 2 sin θ from both
  have key : Real.sin ((a.val + 1) * θ) * Real.sin ((b.val + 1) * θ)
      = ∑ c : Fin (k + 1), N k a b c * Real.sin ((c.val + 1) * θ) := by
    have e1 : (∑ j ∈ Finset.range (Nat.min a.val b.val + 1),
        2 * Real.sin θ * Real.sin ((a.val + b.val - 2 * j + 1) * θ))
      = 2 * Real.sin θ * (∑ j ∈ Finset.range (Nat.min a.val b.val + 1),
        Real.sin ((a.val + b.val - 2 * j + 1) * θ)) := by
      rw [Finset.mul_sum]
    rw [hcg, e1, hfus]
    have e2 : (∑ c : Fin (k + 1),
        (if Admissible k a b c then Real.sin ((c.val + 1) * θ) else 0))
      = ∑ c : Fin (k + 1), N k a b c * Real.sin ((c.val + 1) * θ) := by
      refine Finset.sum_congr rfl fun c _ => ?_
      unfold N
      split_ifs with h
      · rw [mul_one]
      · rw [mul_zero]
    rw [e2]
    rw [mul_comm (Real.sin θ) _]
    rw [← Finset.mul_sum]
  -- multiply by the normalization (2/(k+2)) and package as S
  have hnorm : (Real.sqrt (2 / (k + 2)) * Real.sin ((a.val + 1) * θ))
      * (Real.sqrt (2 / (k + 2)) * Real.sin ((b.val + 1) * θ))
    = Real.sqrt (2 / (k + 2)) * Real.sin θ
      * (Real.sqrt (2 / (k + 2))
        * ∑ c : Fin (k + 1), N k a b c * Real.sin ((c.val + 1) * θ)) := by
    rw [show (Real.sqrt (2 / (k + 2)) * Real.sin ((a.val + 1) * θ))
        * (Real.sqrt (2 / (k + 2)) * Real.sin ((b.val + 1) * θ))
      = (Real.sqrt (2 / (k + 2)) * Real.sqrt (2 / (k + 2)))
        * (Real.sin ((a.val + 1) * θ) * Real.sin ((b.val + 1) * θ)) by ring,
      Real.mul_self_sqrt (by positivity), key]
    ring
  rw [show S k a m * S k b m
      = (Real.sqrt (2 / (k + 2)) * Real.sin ((a.val + 1) * θ))
        * (Real.sqrt (2 / (k + 2)) * Real.sin ((b.val + 1) * θ)) from rfl,
    hnorm]
  rw [show S k 0 m * ∑ c : Fin (k + 1), N k a b c * S k c m
      = Real.sqrt (2 / (k + 2)) * Real.sin θ
        * (Real.sqrt (2 / (k + 2))
          * ∑ c : Fin (k + 1), N k a b c * Real.sin ((c.val + 1) * θ)) from by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun c _ => ?_
    unfold S
    ring]
  rfl

/-- The Verlinde formula for SU(2)_k (all triples): `N a b c` equals the
S-matrix triple product. From fusion diagonalisation and S_ortho: multiply
the diagonalisation by `S c m / S 0 m`, sum over m, and the orthogonality
delta kills all c' ≠ c. -/
theorem verlinde_all (a b c : Fin (k + 1)) :
    N k a b c = ∑ m, S k a m * S k b m * S k c m / S k 0 m := by
  have hdiag := fusion_diagonalisation k a b
  calc N k a b c
      = ∑ m, (S k 0 m * (∑ c' : Fin (k + 1), N k a b c' * S k c' m)) * S k c m
        / S k 0 m := by
        rw [← Finset.sum_div, Finset.sum_congr rfl fun m _ => by
          rw [hdiag m]
          field_simp [S_vac_ne k m]]
    _ = ∑ m, ∑ c' : Fin (k + 1), N k a b c' * (S k c' m * S k c m) := by
        refine Finset.sum_congr rfl fun m _ => ?_
        rw [Finset.mul_sum, Finset.sum_mul]
        refine Finset.sum_congr rfl fun c' _ => ?_
        field_simp [S_vac_ne k m]
        ring
    _ = ∑ c' : Fin (k + 1), N k a b c' * (∑ m, S k c' m * S k c m) := by
        rw [Finset.sum_comm]
    _ = ∑ c' : Fin (k + 1), N k a b c' * (if c' = c then 1 else 0) := by
        rw [Finset.sum_congr rfl fun c' _ => congrArg _ (S_ortho k c' c)]
    _ = N k a b c := by
        rw [Finset.sum_mul, Finset.sum_ite_eq Finset.univ c (fun c' => N k a b c')]
        simp

end SU2k

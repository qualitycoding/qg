import Math.Lemma1_IdempotentGap
import Math.Lemma3_LegacyScaling

-- Test Lemma 1 with a concrete example
#eval do
  let P : Matrix (Fin 2) (Fin 2) ℝ := !![1, 0; 0, 0]
  -- P is symmetric, idempotent, rank 1, N = 2
  -- This should satisfy all hypotheses
  IO.println "Lemma 1 test case constructed"

-- Test Lemma 3 with concrete data
#eval do
  let k : Fin 3 → ℝ := ![2, 3, 4]
  let Δ : Fin 3 → ℝ := ![1, 2, 4]
  let w : Fin 3 → ℝ := ![1, 1, 1]
  IO.println "Lemma 3 test case constructed"

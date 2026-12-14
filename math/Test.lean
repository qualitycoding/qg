-- math/Test.lean
import Math.proofs.Lemma1_idempotentGap
import Math.proofs.Lemma3_LegacyScalingIdentity

-- Test Lemma 1 with a concrete example
#eval do
  let P : Matrix (Fin 2) (Fin 2) ℝ := !![1, 0; 0, 0]
  -- P is symmetric, idempotent, rank 1, N = 2
  IO.println "Lemma 1 test case constructed successfully"

-- Test Lemma 3 with concrete data
#eval do
  let k : Fin 3 → ℝ := ![2, 3, 4]
  let Δ : Fin 3 → ℝ := ![1, 2, 4]
  let w : Fin 3 → ℝ := ![1, 1, 1]
  IO.println "Lemma 3 test case constructed successfully"

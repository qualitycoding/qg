-- math/Test.lean
import Math.proofs.Lemma1_idempotentGap
import Math.proofs.Lemma3_LegacyScalingIdentity

#eval do
  let P : Matrix (Fin 2) (Fin 2) ℝ := !![1, 0; 0, 0]
  IO.println "Lemma 1 test case constructed successfully"

#eval do
  let k : Fin 3 → ℝ := ![2, 3, 4]
  let Δ : Fin 3 → ℝ := ![1, 2, 4]
  let w : Fin 3 → ℝ := ![1, 1, 1]
  IO.println "Lemma 3 test case constructed successfully"

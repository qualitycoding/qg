/- Scratch negative control for Math/AxiomCheck.lean. Never merged. -/
namespace ZzNeg

axiom public_unused : True

private axiom private_unused : False

private def private_def_native : Bool :=
  have _h : 2 ^ 10 = 1024 := by native_decide
  true

theorem _underscore_thm : True := trivial

end ZzNeg

import Lean
import Math.Proofs.CountingMin
import Math.Proofs.LatticeGeneral
import Math.Proofs.LatticeGeneralChecks
import Math.Proofs.LatticeTables
import Math.Proofs.LatticeTriangulation
import Math.Proofs.Lemma1IdempotentGap
import Math.Proofs.Lemma2Commuting
import Math.Proofs.Lemma3LegacyScalingIdentity
import Math.Proofs.MinimalTorusCount
import Math.Proofs.SU2k
import Math.Proofs.SU2kFusionRules
import Math.Proofs.TorusMap
import Math.Proofs.TorusTriangulation
import Math.Proofs.VerlindeCounting
import Math.Proofs.X001FluxCount
import Math.Proofs.ZzNeg

/- Axiom check. Collects the axioms on which the declarations of all `Math.Proofs` modules depend
and makes the build fail if there is any beyond the three standard ones: `propext`,
`Classical.choice`, `Quot.sound`. An unfinished proof or `native_decide` adds a further axiom, so
either is caught. The roots are all theorems (private ones included) and all other declarations,
private ones included, whose user-written name is not internal; left out are only the code generator's auxiliary constants (`_spec_1`,
`_elambda_1`, `_cstage1`, ...), which are not used in proofs. It proves nothing itself. A module not imported above is reported as an error by
`tests/test_axiom_check_imports.py`. -/

open Lean Elab Command

elab "#check_project_axioms" : command => do
  let env ← getEnv
  let mut st : CollectAxioms.State := {}
  let mut mods : Nat := 0
  let mut decls : Nat := 0
  for (m, d) in env.header.moduleNames.zip env.header.moduleData do
    if (`Math.Proofs).isPrefixOf m then
      mods := mods + 1
      for c in d.constNames, i in d.constants do
        let isThm := match i with | .thmInfo _ => true | _ => false
        -- a private name is internal; judge it by the name the user wrote
        let userName := (privateToUserName? c).getD c
        if isThm || !userName.isInternal then
          decls := decls + 1
          st := (((CollectAxioms.collect c).run env).run st).2
  let allowed : Array Name := #[``propext, ``Classical.choice, ``Quot.sound]
  let extra := st.axioms.filter fun a => !allowed.contains a
  if mods == 0 || decls == 0 then
    throwError "axiom check: no Math.Proofs module found"
  unless extra.isEmpty do
    throwError "axiom check failed, further axioms used: {extra}"
  logInfo m!"axiom check passed: {mods} modules, {decls} declarations, axioms used: {st.axioms}"

#check_project_axioms

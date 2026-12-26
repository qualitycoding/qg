# Review WRITTEN-PROOFS, round 1 — fresh Sonnet reviewer (issue #42)

Reviewer model: Claude Sonnet 5.6. Item: branch `lean-records`, commit 92fa74e50a2365643dd87f5703baf3676cb4dbdc (PR #93):
`Math/Proofs/fusion-rule-and-torus-maps.md`, `Math/AxiomCheck.lean`, `tests/test_axiom_check_imports.py`, and the corrected wording in
`SU2k-fusion-identification.md` and `torus-model.md`. No file under review was changed; no evidence class is changed.

## Verdict

**accept-with-fixes (wording; E1, E2; G1 recommended).** Propositions 1-4 and their proofs are correct, and match what Lean states within the
limits below. The fixes are to the description of the axiom check and to one of the corrected notes, not to the propositions.

## Findings, worst first

### Errors

**E1. `AxiomCheck.lean` misstates its own roots.** The header says the roots are all theorems "and all other declarations with a non-internal
name; left out are only the code generator's auxiliary constants". Private names are internal, so private definitions, instances, structures and
**axioms** written by hand are also left out as roots. The project has such definitions (`Lemma2Commuting.Q`, `falseCount`, `annPoly`;
`VerlindeCounting.IsConstantColouring`). Negative control below: an unused `private axiom : False` was not reported. No theorem escapes: all
theorems are roots, private ones included, and the collection is transitive, so anything a theorem uses is found. *Fix:* take every constant of the
module as a root (nothing else changes for the present files, presumably; CI will tell), or say "private non-theorem declarations are checked only
if a root uses them". `EVIDENCE_LOG.md` ("fail on any axiom beyond ...") needs the same qualification.

**E2. The correction of `SU2k-fusion-identification.md` is incomplete.** (i) "H1/H2 of M-003 (fusion multiplicities equal the admissibility
indicator; total symmetry) are proved in Lean": Lean never mentions fusion multiplicities (LEAN-FUSION-r1, finding 1); the later qualification
"as statements about the Lean `N`" contradicts the parenthesis. *Fix:* "The Lean `N` agrees with the truncated rule and is totally symmetric".
(ii) The closing section says "cited" was replaced where no accepted source has been read, but "remains `cited` at best with the locators above"
(section "Locators actually read") and "the cited input of item 4" (Bakalov-Kirillov section) remain.

### Gaps

**G1.** `test_axiom_check_imports.py` uses `glob("*.lean")`, and its regex admits no dot. A module in a subdirectory `Math/Proofs/X/Y.lean` would
be built by lake, pass the test and not be a root. None exists. *Fix:* `rglob` and dotted module names.

**G2.** The check trusts the environment: a proof admitted under `set_option debug.skipKernelTC true` would not show as an axiom (not tested; no
such option occurs, by grep). Modules outside `Math.Proofs` (`Math.lean`, `Math/Test.lean`) are not roots; `Test.lean` states no theorem.

### Nits

1. "Upper triangle" `v, v+(1,0), v+(1,1)` lies below the diagonal (name inherited from the Lean docstrings). Harmless.
2. The last sentence of the note ("by construction the quotient of the triangulated plane") is a remark outside Propositions 1-4; it is not
   checked in Lean (the header of `LatticeTriangulation.lean` says so) and belongs to no recorded sentence.
3. The note's status line "DRAFT ... not reviewed" and the last `EVIDENCE_LOG.md` entry need updating when the class is decided.

## Check of the propositions

- **1.** The equivalence is elementary and holds at k = 0 (only (0,0,0), N = 1). Lean: `TruncatedCG` is taken in the integers (no truncated
  subtraction); `N_eq_one_iff_truncatedCG`, `N_eq_zero_iff_truncatedCG`, `N_symm` (a, b), `N_perm` (b, c). "All permutations" follows from the two
  exchanges but is not itself a Lean theorem.
- **2.** Matches `allFacesTriangles` (three distinct darts, order 3) and `monodromy_transitive`; phi = rho o sigma is `phiPerm`. Lean's colourings
  are `Bool`-valued, which is equivalent.
- **3.** phi(t,i) = (1-t,i+1) has order 6 on 6 darts. Matches `Tmin` (connectedness is a field of the structure), `Tmin_numVertices`, `Tmin_numEdges`.
- **4.** Side order and both boundaries agree with `bdry` term by term. Each of the six steps occurs once among the six side types, with base a
  translate of v, so darts are the pairs (u,s), also for Lx or Ly equal to 1 or 2 (steps are kept in Z^2). rho(u,s) = (u+s,n(s)) is `bdry_chain`;
  the cycle s -> n(-s) was recomputed step by step and is one 6-cycle. The three adjacencies are right and (1,0), (0,-1) generate G. `latSigma` is
  this sigma (`T11_geometric`, `T22_geometric`, `T32_geometric`). Lean: `T11_main`, `T22_main`, `T32_main` (E, V), F = 2 Lx Ly by `mkLattice`,
  connectedness by `connected_of_parent`. No Lean map exists for other sizes.
- **Notes.** The `torus-model.md` corrections are right, including the by-hand directions for `T11`.

## May these be recorded as `formally-checked`?

Yes for (a), (b) and the three sizes in (c), **once E1 and E2 are applied** (D-028: accept-with-fixes counts when the fixes are applied) and the
files are on main. The class change is the author's. Exact words:

**(a)** "For every natural number k and all a, b, c in {0, ..., k} (doubled spins), let N(a,b,c) be 1 if a+b+c is even, a <= b+c, b <= a+c,
c <= a+b and a+b+c <= 2k, and 0 otherwise. Then N(a,b,c) = 1 if and only if a+b+c is even and |a-b| <= c <= min(a+b, 2k-a-b), and N(a,b,c) is
unchanged when a and b, or b and c, are exchanged."

**(b)** "Take F >= 1 triangles with darts (t,i), i in Z/3, rho(t,i) = (t,i+1), a fixed-point-free involution sigma of the darts, phi = rho o sigma,
and suppose every two-valued function on the darts invariant under rho and phi is constant. Then every rho-orbit has exactly three darts and the
group generated by rho and phi is transitive on the darts."
"The map T_min (two triangles, sigma(t,i) = (1-t,i)) is connected and has (V,E,F) = (1,3,2)."

**(c)** `formally-checked`: "The lattice maps T_{1x1}, T_{2x2} and T_{3x2} are connected, with (V,E,F) = (1,3,2), (4,12,8) and (6,18,12), so
V - E + F = 0."
`proved` only: "For all other Lx, Ly >= 1, the lattice map T_{Lx x Ly} is connected with (V,E,F) = (LxLy, 3LxLy, 2LxLy), so V - E + F = 0."

None of these says anything about fusion categories, Hom spaces, or that a map is a triangulation of the topological torus.

## Independent checks

- `Math/reviews/checks/written-proofs/check.py` (own code, imports nothing from the repository; output `check.out`): Proposition 1 for k <= 40,
  Proposition 3, Proposition 4 for all 1 <= Lx, Ly <= 12 including the 6-cycle; two controls that give other counts or a disconnected map.
  Numerical corroboration only.
- CI at 92fa74e: `build` (job 160696240442) and `test` succeeded. Log: "axiom check passed: 15 modules, 694 declarations, axioms used:
  [propext, Quot.sound, Classical.choice]"; 15 is the number of `.lean` files in `Math/Proofs/`. No `private` theorem is skipped (`isThm` branch).
- Negative control: scratch branch from 92fa74e (`scratch-axneg-written`, commit 3b4b319, no PR; **deletion was refused with HTTP 403, the branch is still on the remote and should be deleted by hand**), dispatched build job 160699523835, failed as intended:
  "further axioms used: [ZzNeg.public_unused, Lean.ofReduceBool]". The module added a public axiom (reported), a `native_decide` inside a private
  definition (reported), and an unused `private axiom private_unused : False` (**not** reported; E1).

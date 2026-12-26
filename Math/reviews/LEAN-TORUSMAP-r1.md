# Review LEAN-TORUSMAP, round 1 — fresh Sonnet reviewer (issue #39)

Reviewer model: Claude Sonnet 5.6. Item: `Math/Proofs/TorusMap.lean` (last changed c47ce8c), its imports
`TorusTriangulation.lean`, `LatticeTriangulation.lean` (with `VerlindeCounting.lean`'s edge quotient), and
`Math/Proofs/torus-model.md`, all at `origin/main` 17460da. Refs #42. No Lean file changed; no evidence class changed.

## Verdict

**accept-with-fixes (wording; E1-E3).** The theorems of `TorusMap.lean` are true and are compiled in CI. I found no vacuous
hypothesis in the torus conditions. Three claims of the note go beyond, or misdescribe, what Lean states.

**`formally-checked` under Rule 7: not yet.** Rule 7: "`formally-checked`: `proved`, and additionally checked in a proof
assistant." `proved` comes first: "a complete written proof exists in `Math/Proofs/` and has passed adversarial proof review".
`torus-model.md` only describes the proofs (one clause each; nothing on how V and E are counted). Either a short written proof
is added and reviewed, or the author rules that the Lean source in `Math/Proofs/` is that written proof (it would then count
this review). I do not decide that.

Sentence that may be recorded once that condition is met, and nothing wider:

> For every `ClosedTriangulation` T (F > 0, a fixed-point-free involution σ on `Fin F × Fin 3`, connectedness assumed in
> colouring form) the group ⟨ρ, ρ∘σ⟩ is transitive on darts and every ρ-orbit has three elements (both immediate from the
> definition of the structure); and the four maps `Tmin`, `T11`, `T22`, `T32` have V − E + F = 0, with (V, E, F) =
> (1,3,2), (1,3,2), (4,12,8), (6,18,12).

Not part of it: that such a map is a triangulation of the torus (cited: classification of surfaces and the map-surface
dictionary); orientability (built into the definition of the model); other lattice sizes; that `Tmin` equals
`tvtorus.lattice.minimal_torus()` or `T11`.

## Findings

### Errors (in the note and docstrings; no Lean theorem is wrong)

**E1. `DeltaCompatible` says nothing about directions for `T11`.** `TorusMap.lean` (docstring of `DeltaCompatible`, header
bullet) and the note ("Simplicial status") say it shows that each edge has a single direction compatible with p < q < r,
"(proved for `T11`, `T22`, `T32`)". On `T_{1x1}` every endpoint is vertex 0, so `(id, tail, head) ∈ geomEdges` only says that
the edge id exists. Check: all 5 wrong corner orders of triangle 0, and two triangles whose sides form a directed 3-cycle
(no Δ-simplex), satisfy the predicate (`maps.out`). On `T22`, `T32` all 5 wrong orders are rejected. The conclusion for
`T_{1x1}` is true (by hand from `torus_lattice`: e_pq, e_qr, e_pr step by (1,0),(0,1),(1,1) or (0,1),(1,0),(1,1), from p
towards q, r, r), but `T11_delta` does not show it. *Fix:* say that `T11_delta` is empty as to direction; to prove it, a
later theorem should compare `OSeg` steps, not vertex identifiers.

**E2. "None of the four maps is a strict simplicial complex" is tagged formally-checked; Lean has three.** Both the file header
and the note say this. `IsSimplicialLattice` is defined only for lattice sizes; there are `T11/T22/T32_not_simplicial` and
nothing about `Tmin`. Also the table says "every edge is a loop (`T11_hasLoop`)"; `T11_hasLoop` says that *some* side is a
loop. (Both facts follow by hand from V = 1.) *Fix:* "none of the three lattice maps"; "some edge is a loop".

**E3. The note assigns a class to itself.** Headings "[formally-checked once CI is green]" (twice). Rule 7 does not allow this
on CI alone (above). *Fix:* "[compiled in CI; class unchanged]".

### Gaps

**G1. Axioms are not checked anywhere.** CI's check is `grep -r "sorry" Math/`; no `#print axioms` runs. By my grep, `Math/**/*.lean`
has no `axiom`, `native_decide`, `admit`, `sorryAx`, `opaque`, `implemented_by`, `extern` or `ofReduceBool`, and the build log
has no "declaration uses sorry" warning. I could not run `#print axioms` (no Mathlib locally; I may not add Lean files).
*Fix:* a CI step printing the axioms of the cited theorems (expected: `propext`, `Classical.choice`, `Quot.sound` only).

**G2. No Lean statement ties `Tmin` to anything.** Not to `minimal_torus()`, not to `T11`. True by my computation (below).

### Nits

1. Note: "`T_{2x1}` and `T_{3x3}` appear in the Python code only". Their tables are in Lean (`LatticeGeneralChecks.lean`,
   sizes up to 8; `torus_lattice_tables` for all sizes). What is missing is a *map* (`ClosedTriangulation`).
2. `AllFacesTriangles` does not depend on T beyond F; `MonodromyTransitive` restates the field `connected`. So
   `IsTorusMap T ↔ IsTorus T` is immediate. The note says so honestly; "triangular faces checked" should not be listed as a
   finding about the four maps.
3. `genus T = (2 − χ)/2` is integer division: `genus T = 1` does not imply χ = 0 in Lean (χ = −1 also gives 1); χ even is not
   proved. Harmless for the stated direction.
4. File header: "the strongest statement ... available without a topological realisation functor" is not shown; delete.

## The questions asked

**(1) Statements against docstrings.** Permutations: `phiPerm = sigmaPerm.trans rhoPerm` is ρ∘σ as stated. Edges are
σ-orbits, vertices the classes of `EqvGen` of φ. `eulerChar` casts to ℤ before subtracting (no ℕ subtraction). `Fin 3`
addition is cyclic. `F_pos` excludes the empty map. `face_orbit_iff`, `bdry_ccw` (all Lx, Ly; the `Fin`/ℕ side index is
restricted to i < 3) and `LatticeOriented` say what is claimed. `HasMultiEdge` (same ordered endpoints, distinct σ-orbit) is
right, since σe covers the reversed direction. `HasRepeatedFace` uses inclusion of corner sets, as documented; with no loops
on `T22` that is equality. Proofs use kernel `decide`; no `native_decide`.

**(2) Same complex as `lattice.py`?** Yes. My own re-transcription of `bdry`/`latSigma`, compared with the gluing and
orientation derived from the Python tables alone, agrees **dart for dart** for all 1 ≤ Lx, Ly ≤ 6 (Lean has maps only for
1×1, 2×2, 3×2), including sides of length 1 and 2; each is connected, orientable, (V,E,F) = (LxLy, 3LxLy, 2LxLy). `T_min`
(Python), `Tmin` (Lean) and `latSigma 1 1` are isomorphic maps. Negative control: a reflected gluing gives χ = 2 and no
isomorphism. Inside Lean, for `T11`, `T22`, `T32`, the hypotheses `hEinv`, `hEsep` and `sigma_no_fixed` force σ to be the
gluing by the Python edge identifier (they are discharged by `decide`, not exported as a named theorem).

**(3) What is not proved, and is it said?** Not proved: that a connected oriented map with χ = 0 is a triangulation of T²
(classification of closed surfaces; map-surface dictionary; χ(Σ_g) = 2 − 2g). The file header, the `genus` and `IsTorusMap`
docstrings and the note's "cited input" section say this clearly. Also not proved: any geometric realisation, and the descent
of the plane orientation to the quotient (asserted in prose). Citation: A. Putman, *The classification of surfaces*,
Theorem 4.12 and Lemma 4.10: EXTRACT (WebFetch, stored copy of 2026-12-24) agrees with the note. Gallier-Xu, Bouttier,
Lando-Zvonkin, Mohar-Thomassen, Hatcher: NOT READ by me.

**(4) Use in M-003.** None in the proof: `M-003.md` does not cite `TorusMap`, and no Lean file imports it. M-003 needs only a
connected trivalent graph (`count_eq_sum` holds for every `ClosedTriangulation`, any genus). The torus property only names
the instances. The one consumer I found is the proposed log row in `plan/DECISION-BRIEF-42.md` (Q6), whose wording
"connected, triangular, chi = 0" should be read with nit 2.

## CI evidence (that the file is really compiled)

Head 17460da: run 51968869975, job 160678911855 (`build`, success, 2026-12-26). `lakefile.lean` builds `globs :=
#[.andSubmodules `Math]`; the job log has `Built Math.Proofs.TorusTriangulation`, `Built Math.Proofs.LatticeTriangulation`
and `[1742/1745] Built Math.Proofs.TorusMap` (with two lint warnings at line 232), then "Build completed successfully" and
the passing `sorry` step (a text search, see G1).

## Independent checks

`review/checks/lean-torusmap/maps.py` (output `maps.out`); it uses only `torus_lattice` and `minimal_torus` from the
repository. Run: `python maps.py <repo>/src`.

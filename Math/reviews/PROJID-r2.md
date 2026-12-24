# Review PROJID, round 2 — fresh Sonnet reviewer (issue #39)

**Item:** `Math/Proofs/projector-identification.md` (issue #37, draft PR #46).
**Commit reviewed:** `524096b1e0c3c82af59a64f30c7076ad6082906a` on `issue-37-projector-identification` (CI: `test` and `build` success).
Round 1 reviewed `2824ffc` (`PROJID-r1.md`, PR #51).

**Verdict: accept-with-fixes (minor).**
Proposition IV (closure of (C3)), the S^3 value, the re-scoped (C2) and the stronger (C1) hold up. However, **Theorem I is false as literally
stated**: it is asserted for every closed Delta-complex surface satisfying (a), (b), and there is a non-orientable counterexample (E1). Adding
"connected orientable" repairs it, and no computation in the repository is affected (all its surfaces are tori). Section 0 also asserts a
conjugacy that the body records as open (E2); that conjugacy can in fact be proved in a few lines (G2), which removes both E2 and the open item
`h = g`. Round 1 missed E1; the fix commit repeats it in Section 0.

## Round-1 findings

| r1 finding | status | comment |
|---|---|---|
| G1 cylinder checks blind to the phases | **resolved** (wording: see G3) | S^3 check in script, results and tests; reproduced |
| G2 (C3) provable | **resolved** | Proposition IV is correct (but see G4 on its hypothesis) |
| G3 spherical structure | **resolved** | new paragraph in Section 6 is correct |
| G4 (C2) scope, Def. 3.1, BW | **partly** | scope and Def. 3.1 correct; (C1) dropped where the theorem is applied (G1); BW route mis-described (C-1) |
| G5 hypotheses of Lemma 3 | **resolved** | the softening "need not be a projector" is correct; r1's proposed "is not" would have generalised from samples |
| G6 `h = g`, components | **partly** | Theorem I and item 2 fixed; item 4 still asserts a change of basis (E2) |
| G7 stronger (C1) | **resolved** | |
| Citation (BK10 `sqrt(d_X)`) | **resolved** | verified in the PDF, p. 2 |
| N1 | **resolved** | but the broadened wording of item 2 is too broad (E1) |
| N2, N3, N4, N5 | **resolved** | the identifier in N2 matches the script |
| N6 | no change needed | |

## Errors

**E1. Theorem I, Lemma 3 and Section 0 item 2 need orientability.** Item 2 says "proved here for closed triangulated surfaces satisfying (a) ...
and (b)"; Section 4 works with "a closed Delta-complex surface T". The proof of Lemma 3(ii) uses `V = F/2`, `E = 3F/2`, "on the torus".
Counterexample: the projective plane obtained from the octahedron by the antipodal map, with vertex classes `0 < 1 < 2`: triangles `(0,1,2)`
four times, `V = 3`, `E = 6`, `F = 4`, all degrees 4 (a), both `0-2` edges long in both of their triangles (b). Then
`sum_int psi = 14F + 2 chi = 58 = 2 mod 4`, so `chi(z_0) = -1` and `S_0` is not a function of the boundary residues. Numerically
(`rp2.py`): `max ||A| - |P_T|| = 0.250` (k = 1, supports differ in 32 entries) and `0.088` (k = 2), so no diagonal +-1 `G_1, G_2` exist.
(`P_T` and `A` are each idempotent of trace 1 here.) For non-orientable surfaces the state sum is not the BK10 invariant of an oriented
manifold anyway, so the fix is only to the statement.
*Fix:* require T closed, **connected, orientable** in item 2, Lemma 3, Theorem I, the Section 7 row and the `cylinder_projector` docstring.
Replace the computation in (ii) by `sum_int psi = 10F + 2(V+E) = 14F + 2 chi(T) = 0 mod 4` (F and chi even). Connectedness is used for
`H^1(M,dM;Z_2) = Z_2`. On orientable surfaces (b) already implies (a) (G2).

**E2. Section 0 item 4 asserts what Section 4 says is open.** "Therefore `P_T` is, up to a diagonal +-1 change of basis, the projector
`A_N`." Theorem I gives `A = G_1 P_T G_2`, which is a change of basis only if `G_2 = G_1`; the note says `h = g` is "not proved" (item 2) and
"needed to say that `P_T` is conjugate to `A`" (Section 4). *Fix:* either write "up to multiplication by diagonal +-1 matrices on both sides
(same rank)", or, better, prove `h = g` as in G2, after which item 4 is true as written (given (C1), (C2)).

## Gaps

**G1. (C1) is omitted where BK10 invariance is applied to (E1).** Section 0 item 3 ("cited invariance, subject to (C2)"), Proposition III,
the last paragraph of Proposition IV ("proved for `Lx, Ly >= 3` by citation, subject to (C2) otherwise") and the Section 7 row for
Proposition III. BK10 Thm 4.4(2) concerns the categorical amplitude; it says nothing about (E1) until (C1) identifies the two. So for
`Lx, Ly >= 3`, `A(M_stack) = A` is **not** proved outright: it is conditional on (C1). Section 6 states this correctly.
*Fix:* add "(C1)" in those four places.

**G2. `h = g` is provable (improvement; closes E2 and the last open item of Theorem I).** Let T be connected, orientable and satisfy (b).
1. Orient T and give triangle f the sign `e_f = +-1` comparing its vertex order with the orientation. The induced direction of a side is
   `e_f s` times the edge direction, `s = +1` for a short side and `-1` for the long one. Opposite induced directions and (b) (`s_f = s_g`)
   give `e_f = -e_g`. So the dual graph is bipartite (hence all degrees are even: (a) is automatic).
2. For a boundary labelling x with even face sums, take `y = x`, `t = 0`, `delta = x`; every face is admissible, so `(x,x)` is in the support.
3. In `psi_{x_e} + psi_{y_e} + psi_{delta_e}` the coefficient of `x_e` is 10 for every e (short edge: 4 + 6; long edge: 2 + 8), so
   `S_0 = i^{10 sum_e x_e} = (-1)^{sum_e x_e}`.
4. `sum_e x_e` = sum over the triangles with `e_f = +1` of their face sums, hence even. So `S_0(x,x) = 1`.
5. Writing the character as `S_0(x,y) = gamma(x) eta(y)`, step 4 gives `eta = conj(gamma)`, so `A = Gamma P_T Gamma^*`. Since `S_0 = +-1`,
   `gamma` can be normalised to `+-1` on each component of the support. Hence `A = G P_T G`. ∎

Consequently `P_T` is conjugate to `A`, so it is itself a projector of rank `rank A` (given (C1), (C2)). Checked: `S_0(x,x) = 1` on `T_min`,
`T_{1x2}`, `T_{2x2}`, `T_{2x3}`, `T_{3x3}`; `max |A - G P_T G| <= 7.8e-16` (`hg.py`); all gluings of 2 and 4 ordered triangles with (b) that are
orientable have bipartite dual graph (`glue.py`).

**G3. What the S^3 and tent checks discriminate is overstated.** Section 4 lists four wrong-convention variants that the cylinders cannot
see and then says "the discriminating evidence is" the tents and S^3. Both reject only the plain 6j (no tetrahedron phase). On S^3 the
principal-branch `G`, and positive interior weights with either `tau` or the principal-branch `G`, also give `1/D^2` exactly for k = 1, 2, 3
(`s3iv.py`). The interior sign `(-1)^n` and the branch are therefore fixed by DG (E1) (a citation), not by any check in the note.
*Fix:* "... discriminate the tetrahedron phase; they do not test the sign of the interior weights or the branch of `v_j`."

**G4. Proposition IV omits its hypothesis.** "`P_v = E Z_v E` for every v" and "holds unconditionally" need the hypothesis of Section 5 and
Proposition II that every star triangle has three distinct vertices. `T_min` and lattices with a side equal to 1 have no `P_v`
(`vertex_projectors` raises). *Fix:* add "for T as in Proposition II at every vertex".

## Citations

* **C-1.** Section 5 offers "BW Thm 5.1, stated for oriented singular manifolds in the sense of their Def. 4.10" as a possible route for (C2).
  Def. 4.10 (p. 19) requires the link of every edge to be a circle and of every face two points: these complexes are closed. `T x I` has
  boundary, so Thm 5.1 does not apply as it stands; at most the relative local equality (p. 21) could. *Fix:* say so.
* Verified in the arXiv PDFs: BK10 p. 2 (fixed `sqrt(d_X)`), Def. 3.1 and the non-injectivity remark (p. 11), Thm 3.4 (p. 12, "and their
  inverses"), Def. 4.2 and Thm 4.4 (pp. 17-18); BW Def. 4.10 and Thm 5.1 (p. 19).
* Not re-read this round: DG, Kirillov, BW pp. 20-24, TV10. Those passages are unchanged by the fix commits except for wording.

## Nits

* N1. The PR #46 body still lists (C3) as open and "`G_1 = G_2` verified, not proved"; the `EVIDENCE_LOG.md` entry of this branch likewise
  records (C3) as open and the note as unreviewed. Update the body; append a dated line to the log.
* N2. "Changes after review r1 (2026-12-19)": the fix commits are dated 2026-12-24.
* N3. "(degrees (4,8), and some of degrees (6,6))": samples of degrees (2,10) with (a), not (b), also fail at k = 2 (`faila.out`).

## What was attacked and held

* **Proposition IV.** `Z_v[x,y] = 0` unless x = y off the edges at v; the other factors of `E(x)E(y)` are squares. Correct, and composing with
  Proposition III is correct. With my own ball amplitude, `max |P_v - E Z_v E| <= 1.7e-16` on `T_{2x2}` (k = 1, 2, 3), `T_{2x3}`, `T_{3x3}`,
  `T_{3x4}` (k = 1; rows sampled on all but the first); dropping E gives 0.354 (k = 2) and 0.217 (k = 3). At k = 1 the control is 0, so
  k = 1 cases do not test the gauge.
* **S^3.** `D^{-10}` is right (five interior vertices); values and negative control reproduced.
* **(C2) scope.** The staircase is simplicial iff `min(Lx, Ly) >= 3` for all `1 <= Lx, Ly <= 8`; the tent stack of a simplicial T is simplicial.
* **(C1) restatement.** Matches what BK10 Def. 4.2 needs (simultaneous bases and dual pairing).
* **Failures without (a).** Degrees (1,11), (3,9): idempotence error 0.243-0.265, `A` idempotent, as stated (`faila.py`).
* **Reproduction.** The verification script re-run at `524096b` agrees with the committed JSON (floats within 1e-10, timings and provenance
  excluded); its 12 tests pass; the frozen manifest is OK.

## Independent checks

Scripts and outputs: `review/checks/projid-r2/`. Run from that directory with `PYTHONPATH=<repo>/src /home/claude/venv/bin/python <script>`.
`own.py` has its own q-6j (Racah formula) and its own (E1) state sum; from the repository it takes only `tvtorus.lattice` (combinatorics) and,
as objects under test, `cylinder_projector` and `vertex_projectors`.

| script | content |
|---|---|
| `rp2.py` | E1 counterexample; own `P_T` agrees with `cylinder_projector` to 3.3e-16 |
| `hg.py`, `glue.py` | G2: `S_0(x,x)`, `A = G P_T G`, orientable + (b) gives bipartite dual |
| `s3iv.py` | S^3 under six conventions; Proposition IV; simpliciality |
| `faila.py` | idempotence of `P_T` over two-vertex, four-triangle orientable gluings (up to six per class) |

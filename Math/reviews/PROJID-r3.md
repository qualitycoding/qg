# Review PROJID, round 3 — fresh Sonnet reviewer (issue #39)

**Item:** `Math/Proofs/projector-identification.md` (issue #37, draft PR #46).
**Commit reviewed:** `e9061b6fc18003ea1587759a571190c336e54095` on `issue-37-projector-identification` (CI: `test` and `build` success).
Round 2 reviewed `524096b` (`PROJID-r2.md`). Consistency checked against `M-005-commuting-tents.md` at `8d0180d` (branch `fix-39-r2`, PR #60).

**Verdict: accept-with-fixes (wording).**
No error or gap was found in Theorem I, Lemma 3 or Proposition IV. The proof of `h = g` holds. What remains is two statements
that the narrowing of the rank to the torus did not reach (W1), one missing distinction (W2) and small wording points. This verdict
does not make the note `proved`: (C1), and (C2) for singular complexes, are still open, as the note says.

## Round-2 findings

| r2 finding | status | comment |
|---|---|---|
| E1 (orientability) | **resolved** | hypothesis present in Section 0 item 2, Lemma 3, Theorem I, Section 7 and the docstring; Section 6 is for tori; counterexample reproduced |
| E2 (item 4 asserted conjugacy) | **resolved** | true now that `h = g` is proved; (C1), (C2) stated |
| G1 ((C1) omitted) | **resolved** | present in Section 0 items 3 and 4, Propositions III and IV, Sections 6 and 7 |
| G2 (`h = g`) | **resolved** | re-derived; see below |
| G3 (scope of S^3 and tent checks) | **resolved** | the six variants in `s3` are as described |
| G4 (hypothesis of Proposition IV) | **resolved** | |
| C-1 (BW Thm 5.1) | **resolved** | BW Def. 4.10 and the local equality for the disks D1, D2 re-read in the arXiv PDF |
| N1, N2, N3 | **resolved** | PR body and log updated; (2,10) agrees with `projid-r2/faila.out` |

## The proof of `h = g`, re-derived

* **Orientation.** With order-preserving gluings the direction induced on a side, relative to the edge, is `e_f s` (`boundary[012] = [12]-[02]+[01]`).
  Opposite induced directions and (b) give `e_f = -e_g`. The dual graph is bipartite, so the closed walk of corners at a vertex has even length.
* **Diagonal.** Per side of e, the tetrahedra containing `delta_e` number 2 (short) or 3 (long), and those containing `x_e` or `y_e` together 3 or 2.
  With Lemma 2 the exponent of `x_e` in `S_0(x,x)` is `(3+3-2) + (4+2) = 10` (short) and `(2+2-2) + (6+2) = 10` (long).
* **Parity.** Each edge lies on exactly one positive triangle, so `sum_e x_e` is a sum of face sums.
* **Conclusion.** `(x,x)` lies in the group L for every parity-admissible x, so `gamma eta = 1` there. Along a path in the support graph the ratios of
  `gamma` are products of values of `S_0`, hence +-1.
* **Lemma 3(ii).** `V + E = chi + 2F`, `10F + 2(V+E) = 14F + 2 chi`, with F even and chi even. `H^1(M,dM;Z_2) = Z_2` uses connectedness only.

Independent check (`proof_check.py`, `S_0` evaluated from the faces): all labelled (b)-gluings of 2 and 4 triangles, a sample of about 1/211 at 6,
and random orientable ones at 8 and 10 (genus up to 3). Every orientable case has even degrees and `S_0(x,x) = 1`. Every non-orientable case
sampled also has even degrees but has some x with `S_0(x,x) = -1`: the negative control can fail, and does. (For 12 or more edges x is sampled.)

## Wording

**W1. "rank (k+1)^2 for all computed cases" is now false.** Section 8: "idempotence and rank `(k+1)^2` of `A` for all computed cases".
Section 6: "The numerical agreement `trace P_T = (k+1)^2` for all computed cases is in the table above". The note's own `other_genus` section
has sphere cases of trace 1 and a genus-2 case of trace 16, and `rp2` has trace 1. *Fix:* "for all computed torus cases". "The table above" in
Section 6 is not a table of traces; point to Section 4, "Computed confirmation".

**W2. The distinction from M-005 at odd degree is not stated.** M-005 (at `8d0180d`) proves the D-004 tents to be commuting projectors on any
surface satisfying (H1), odd degrees included. This note needs (b), hence even degrees, for the D-003 `P_T`. Both are true and they are
consistent: Propositions II and IV here have no parity condition, so `prod P_v = E A E` at odd degree too, while (b) necessarily fails on an
orientable surface with an odd-degree vertex. Checked (`odd_degree.py`):

| T | degrees | k | max idem. error of `P_v` | `max abs(prod P_v - E A E)` | idem. error of `P_T` | trace A / trace P_T |
|---|---|---|---|---|---|---|
| boundary of the tetrahedron | 3,3,3,3 | 1, 2, 3 | <= 5.6e-16 | <= 6.9e-17 | 0.156, 0.032, 0.007 | 1 / 0.50, 0.19, 0.14 |
| `T_2x2` with one triangle split in three | 7,6,7,7,3 | 1 | 7.2e-16 | 7.6e-17 | 0.078 | 4 / 2 |

A reader of the two notes side by side could take "projector at odd degree" to cover `P_T`. *Fix:* add to Section 5, after Proposition IV:
"No parity condition enters Propositions II and IV. At a vertex of odd degree the tents still multiply to `E A E`, but (b) fails and `P_T` need
not be gauge-equivalent to A nor idempotent."

**W3.** (C2) is defined (Sections 0 and 7) for `T_min` and lattices with a side <= 2 only, but Theorem I, its corollary and Section 6 cover any T,
or any torus, satisfying (b), including other singular ones (the two-vertex tori, the one-vertex genus-2 surface). *Fix:* "whenever the
staircase or tent stack is not simplicial; among the lattices, ...".

**W4.** Theorem I, step 3: "if x is admissible at level k every face is admissible, so `(x,x)` lies in the support". Admissible faces do not by
themselves make a 6j non-zero. It is true here because every tetrahedron of the diagonal labelling has a vertical edge labelled 0. The remark is
not used by the proof. In step 1, "the link of a vertex is a cycle in it" should read "a closed walk" (a triangle may meet a vertex at several
corners).

**W5.** Outside this item: `ambient-space-sources.md` (on `main`, merged into this branch) still describes this note as of round 1 (`P_T = G_1 A G_2`,
`G_1 = G_2` not proved). A dated pointer would do when PR #46 is merged.

## Scrutiny points that held

* **Use of the narrowed theorem.** No passage applies Theorem I or Lemma 3 to a non-orientable or disconnected surface. Proposition IV needs
  neither, and its appeal to BK10 is for lattices.
* **Projective plane.** `S_0(x,x) = -1` for some x; the committed `rp2` values (0.250, 0.088) are reproduced by the script re-run.
* **Genus and Verlinde.** `dim Z_TV = (sum_j S_{0j}^{2-2g})^2`. At k = 1, g = 2 this is `(2+2)^2 = 16`. With my own state sums the diagonal trace of A
  (and of `P_T`) is 1 on the sphere (k = 1, 2, 3), 4 and 9 on a torus, 16, 100 and 400 at genus 2 (k = 1, 2, 3), and 64 at genus 3 (k = 1),
  all equal to Verlinde squared. Restricting `(k+1)^2` to the torus is correct.
* **`A = G P_T G`** on spheres, a two-vertex torus and genus 2 (k = 1), with my own 6j and state sums: entrywise to <= 6e-17.
* **Reproduction.** The verification script re-run at `e9061b6` agrees with the committed JSON (floats within 1e-10; only two timing fields differ);
  the 15 tests of the file pass; the frozen manifest is OK.
* **Not re-read:** BK10, DG, Kirillov, TV10 (those passages are unchanged since round 2 apart from the added conditions).

## Independent checks

Scripts and outputs: `review/checks/projid-r3/`. Run from that directory with `PYTHONPATH=<worktree of e9061b6>/src`. `own.py` has its own q-6j
(Racah formula), state sums and gluing code; from the repository the checks take only `tvtorus.lattice` and, as the object under test,
`vertex_projectors` (`odd_degree.py`).

| script | content |
|---|---|
| `proof_check.py` | degree parity and `S_0(x,x)` on (b)-gluings, orientable and not |
| `genus_check.py` | traces against Verlinde squared; `A = G P_T G` |
| `odd_degree.py` | tents against `E A E` and `P_T` at odd degree |

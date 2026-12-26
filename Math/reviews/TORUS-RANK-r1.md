# Review TORUS-RANK, round 1 — fresh Sonnet reviewer (issue #39)

Reviewer model: Claude Sonnet 5.6, 2026-12-26. Item: `Math/Proofs/torus-rank.md` on branch `torus-rank-all` (PR #81) at
`e6e9a6ad16c9746f9a043040d5073841cc165f67` (CI `build` and `test` succeeded on that commit). Base read for the cited notes: `origin/main`
at `17c07b3`.

## Verdict

**accept-with-fixes (minor).** The main steps hold. One statement (item 2, and with it the last sentences of item 3) is **false as
written**, because a hypothesis is missing (E1); one clause repairs it and no argument changes. One new step is asserted and not argued
(G1; the argument is given below). Nothing I did makes a main step fail.

## Errors

**E1. Item 2, Step 5 and item 3: the two triangles on an edge must give it the same direction.** Section 0 defines a Delta torus with
"ordered or unordered corners, sides glued in pairs by linear maps". Item 2 then speaks of "a Delta torus T with ordered triangles
satisfying (b)". Nothing says the gluings preserve the corner order. Without that, `delta_e` denotes one diagonal in one prism and the
other diagonal in the neighbouring prism, the D-003 sum is not the state sum of a complex, and Theorem I does not apply.

*Counterexample.* Take `torus_lattice(2, 1)` and swap corners 0 and 2 in one triangle (`(p,q,r,e_pq,e_qr,e_pr) -> (r,q,p,e_qr,e_pq,e_pr)`).
Long edges stay long, so (b) holds; the underlying torus is unchanged. The repository's `cylinder_projector` then gives
`max|P^2 - P| = 0.250` at k = 1 and k = 2, for each of the four choices of triangle. On `T_min` the same swap gives 0.000 at k = 1 and
0.500 at k = 2 (trace still (k+1)^2 in all cases). Script `review/checks/torus-rank/run3.py`.

*Fix.* In Section 0 item 2 and in Step 5: "T with ordered triangles, glued order-preservingly (the two triangles on an edge induce the same
direction on it)". Theorem I's own wording ("edges ... directed accordingly"), and `T_min` and `torus_lattice`, already satisfy this, so
nothing about the project's lattices changes. (Outside this note: the `cylinder_projector` docstring lists its precondition without this
clause.)

## Gaps

**G1. Step 3, "Layers as a product region": "It is PL homeomorphic to |N| x I by a map that preserves x".** True, but no argument is given,
and `singular-complexes.md` 3.3 warns that the obvious fibrewise rescaling is not PL, so a reader needs one. *Argument.* Let f = -h and
g = 1 + h, with g - f >= 1. Triangulate |N| so that both are linear on each simplex, and order its vertices. Over a simplex with vertices
`u_0 < ... < u_m` both the region between the graphs and `simplex x [0,1]` are prisms with all vertical edges of positive length. Give both
the same staircase triangulation and map `(u_i, f(u_i)) -> (u_i, 0)`, `(u_i, g(u_i)) -> (u_i, 1)` simplicially. The map preserves x, agrees
on shared faces because the order is global, and takes the graphs to the two levels.

## Citations

| source | status for this review | finding |
|---|---|---|
| Lickorish, arXiv:math/9911256: Def. 2.3, p. 302; p. 303; Theorem 5.9, p. 315 | READ (PDF text) | Quotations and pages agree. It is about combinatorial (simplicial) manifolds, and the note applies it only to `sd^2` complexes. |
| TV92 section 2.3, p. 871; Theorem 3.2.A, p. 873 | READ (PDF text of the author's copy) | Statements agree. The appendix proof was not re-read. |
| Masbaum-Vogel, FNWW, Chen, Dittrich-Geiller | NOT READ this time | Relied on only through the reviewed drafts. |
| Newman, Alexander (under TV92 3.2.A); Rourke-Sanderson | NOT READ | As the note says. |
| Quotations (S2), (S3), (S4), (S7)-(S10) from repository files | READ against `main` | Agree. The hypotheses of the Lean theorems are exactly `h_idem`, `h_comm`, `H = sum (1 - P v)`. |

## Nits

* **N1, Step 6(a).** "Because the three corners of every triangle are distinct, h_V = 1": `h_V = 1` holds on every Delta surface, since each
  corner is exactly one vertex; phi_i is also well defined without (H1). What (H1) gives is that each region `h_{i-1} <= t <= h_i` over a
  star triangle is **one tetrahedron**. Also, the open star is embedded but the closed star need not be (on N3 each link edge occurs twice in
  the link of v), so the "balls" have identified boundary. The simplest wording: the stack is the prism triangulation of T x I for one global
  vertex order, which the note's formula `[u1,u1',u2,u3]`, ... already shows.
* **N2, Section 11.** Theorem E also uses a computer comparison of two finite sets of face triples (`match_staircase`,
  `skein-normalisation.md` 8.5). Item 1 inherits it; list it.
* **N3, Section 10.** `Math/STATEMENTS.md` records `M-005 -> M-004`. The route here does not use M-004; say so beside the table.

## The links, one by one

1. **Theorem E to all Delta tori.** Sound. `A_K = Phi A_N Phi^T` follows from gluing one tetrahedron at both ends, Theorem B (both complexes
   have boundary structure K with identity ends) and G1. With `Phi^T Phi = 1` it gives `A_N = Phi^T A_K Phi`, equal rank and equal trace. The
   2-2 move is used only when the two triangles on the edge differ, which holds in `sd` (3.4) and in every simplicial surface; then neither
   end of the edge becomes interior. 3-1 is the inverse of 1-3. Lickorish is applied only to triangulations and only for the existence of a
   sequence; no homeomorphism enters the comparison of operators. (This step repeats `singular-complexes.md` 3.5.3-3.5.4.) Idempotence for
   singular N is gluing plus Theorem B with identity ends.
2. **Symmetry and reality.** Correct. The reflection t -> 1 - t exchanges the labels "bottom" and "top" and keeps the identification
   `x -> (x, level)` on each, so the reflected complex is again an admissible C, with operator `A^T`. Theorem B requires only equal boundary
   structure; (E1) has no orientation and `tau` has all 24 symmetries, including the odd ones. For reality, the count of i-powers is right:
   interior faces occur twice, boundary faces once, each boundary edge lies on two boundary face-sides, and all remaining weights are real.
3. **P_T.** E1. With it, the hypotheses of Theorem I are met by any torus satisfying (b). The counterexample in `ambient-space-sources.md`
   violates (a), hence (b), and its ordering is order-preserving, so it is consistent with item 2.
4. **Tents.** Correct (N1). Each edge of an intermediate surface is created once and consumed once because its two ends are distinct; no
   vertex is interior; so `Z(stack)` is the product of the `Z_v`. Multi-edges cause no difficulty. The order is irrelevant by Theorem B of the
   M-005 note, and one gauge E serves all v (Proposition IV).
5. **H_loc.** Correct. `lemma2_spectrum` and `lemma2_kernel` need only idempotence and commutation. The first level is non-empty for every
   k >= 1 and every (H1) torus: `prod P_v` cannot be the identity, since `N_H = sum_j s_j^{-V} >= (k+1)^{V+1} > (k+1)^2` (`s_j = S_{0j}^2`,
   `sum s_j = 1`, Jensen, V >= 3). Nothing is claimed about which integer it is, and rightly.
6. **Circularity, k-ranges.** None found. Theorem E uses nothing from this note; Theorem B does not use a rank; M-004 and (C1) are not used.
   Through the `skein-normalisation.md` route every identity holds for every k >= 1, so Sears is not needed.
7. **Frozen rows.** The table of Section 10 is accurate clause by clause, given E1. "Within tau_num" is correctly marked as not covered, and
   M-004's "cited" class is correctly said not to be met as such. NOTATION defines `H_TV(T^2)` as the image of the TV cylinder operator, which
   is how the note reads it.

## Independent checks

Code in `review/checks/torus-rank/` (`ev.py`, `run1.py` to `run4.py`, with outputs). Own (E1) evaluator: from the repository only
`SU2k.sixj`, `dim` and `admissible`, plus the functions under test. The complex C is **not** the staircase: each square face of a prism is
cut by one diagonal (either one) and the prism is coned from its centre, so no vertex order on N is needed. Floating point, errors about
1e-14 or smaller where "holds" is said.

* **A_N real, symmetric, idempotent, trace = rank = (k+1)^2:** `T_min` (k = 1, 2, 3, several diagonal choices); tori reached from it by moves,
  with degrees (3,9), (10,2) and (11,1), the last with a folded triangle (k = 1, 2; (11,1) also k = 3); `T_{1x1}`, `T_{2x1}`, `T_{1x2}`
  (k = 1, 2), `T_{3x1}` (k = 1).
* **Step 3:** `Phi` real, `Phi^T Phi = 1`, `A_K = Phi A_N Phi^T` and `A_N = Phi^T A_K Phi` for a 1-3 move and for **2-2 moves** (not checked by
  the author), k = 1, 2.
* **Tents:** `torus_lattice(2,2)` with one diagonal flipped (V = 4, degrees 5, 7, 5, 7; (H1) holds, (b) fails). k = 1: all 24 orders give the
  same product, equal to `E A E` with A from my C. k = 2 (N = 528): orders agree, product is a symmetric idempotent of rank 9; `E A E` not
  computed. `spec H_loc` = {0,2,4} (k = 1), {0,...,4} (k = 2), kernel 4 and 9.
* **P_T:** `A = G P_T G` on the lattices with a side 1. Negative controls: on the flipped torus the D-003 formula has idempotence error 0.156
  and trace 2; the plain-6j cylinder on `T_min` fails at k = 2 (error 0.188, rank 10) and, as the note remarks for another torus, does not
  discriminate at k = 1; E1.
* The author's script reproduces its committed records; its test passes; the frozen manifest is unchanged.
* Not checked: k >= 4; Step 4's full move sequence (it is existential); Theorem E's algebra (reviewed before).

## Answers

Is rank (k+1)^2 established, for every k >= 1, as a written argument (nothing here is `proved`)?

* **(a) All Delta tori, operator `A_N`: yes.**
* **(b) `P_T` on the project's lattices (and `T_min`): yes.** For general T only with the clause of E1.
* **(c) The tent product on (H1) tori, hence lattices with Lx, Ly >= 2: yes.**

Conditional on exactly:

1. Algebra: Wenzl's recursion / Jones-Wenzl (FNWW Theorem 2.15); negligible morphisms form an ideal (Chen Lemma 5.2.2); Masbaum-Vogel
   Theorems 1 and 2; Reidemeister II and III; the coloured Hopf link (FNWW (3.5)); the finite comparison of N2.
2. Topology: Turaev-Viro Theorem 3.2.A (with Newman's and Alexander's theorems under it, unread); subdivisions making a PL homeomorphism
   simplicial; PL collar absorption; uniqueness of PL structures on the torus; Lickorish Theorem 5.9. (`P_{T_min}` alone needs none of
   these: Corollary E'.)
3. The definitions: DG (E1) as the meaning of the cylinder operator.
4. The repository drafts (skein-normalisation, singular-complexes, projector-identification, M-005 commuting tents), all reviewed, none
   `proved`.

## What would still be needed before the author could consider `proved`

E1 and G1 written into the note and looked at once; the author's acceptance of the drafts it assembles and of the cited inputs above
(in particular the unread theorems of Newman and Alexander); and, for M-004 or M-005 as frozen, a decision on what class an argument about
the exact (E1) operators supports, since "within tau_num" and "cited" are not what it shows.

# Review SINGULAR, round 1 — fresh Sonnet reviewer (issue #39)

**Item:** `Math/Proofs/singular-complexes.md`, branch `research-c2-singular`, commit `ae54170779d8fe31429c320f0cbd275a33e6df91` (draft PR #66).
CI on that commit: `build` and `test` succeeded. Reviewer: Claude Sonnet 5.6, 2026-12-25.

## Verdict

| part | verdict |
|---|---|
| Lemma A and Theorem A (complexes satisfying (S) are BK10 polytope decompositions) | **accept-with-fixes (minor)**: the lemma and theorem are correct; the remark "(S) cannot be dropped" is false (E2) |
| "BK10 Thm 4.4 applies to them as stated" as an answer to (C2) | true of the hypotheses only; for manifolds with boundary 4.4 rests on BK10 Lemma 3.5, whose written proof is incomplete (G1) |
| Theorem B and Section 3.5 | **accept-with-fixes (minor)**: one step of the proof is false as written (E1, two-line repair), and the cited relative theorem is not the one needed (G2, repair proposed) |

I found no counterexample to Lemma A, Theorem A, Theorem B or the consequences 1-5. I do not recommend `proved` for the note until E1 and G2 are repaired and re-reviewed.

## Errors

**E1. Section 3.4: the stated surface moves do not give the barycentric subdivision.** Quoted: "`sd` of a surface is a sequence of 1-3 and 2-2 moves: a 1-3 move in every
triangle, then a flip of every old edge". This is false. 1-3 moves add one vertex per triangle and flips add none, so the result has V+F vertices; `sd N` has V+E+F.
On `T_min` it has 3 vertices and 6 triangles, `sd N` has 6 and 12 (`t_surf.out`, 3x3 and 4x4 tori: (27,81,54) against (54,162,108)). The proof then sets
`K = sd^2 N`, "a triangulation (Lemma 0)", and attaches W built from those moves, so as written `D^_i` does not have boundary K and Lemma 0 is not available for its
boundary. Section 3.5.3 ("With `K = sd^2 N`") inherits this. `Surface.barycentric` (`delta_moves.py`) performs the same wrong operation under that name; the test only checks
that the resulting Phi is an isometry, and the numerics use a different K (7 vertices), so nothing could detect it.
*Fix:* after the 1-3 move in every triangle, for each old edge do a 1-3 move in **one** of its two triangles and then flip the old edge (the new vertex is the edge's
midpoint). This gives exactly `sd N` (checked: (54,162,108)). The layers, `Phi^T Phi = 1` and the rest of the proof are unchanged.

**E2. Section 2: "(S) cannot be dropped from Lemma A" is false, and its example is not a counterexample.** For the one-tetrahedron S^3 with face pairings (01), (23)
(checked: `Z = 1/D^2`, k = 1,2,3) I obtain D from `sd D` by 52 moves, each passing every hypothesis of M1-M3 (`t_order.out`, "reviewer order"). Stage 1 is the
note's. In a triangle with two sides on one edge, with common vertex v and another vertex u that is a different point from v: remove by M2 the four spokes other than
c-v and c-u; M1 at the centre c; then M1 at the edge midpoints (the two germs are now separated by the path v-c-u, so the leaves are distinct); only then M2 on that path.
The note shows only that its own order fails at M1 (which I also reproduce). Since `sd D` satisfies (S), this D **is** a polytope decomposition.
*Fix:* delete the heading and say that the proof's order needs (S); whether the lemma needs it is not known from the note, and this example does not show it.

## Gaps

**G1. Theorem A alone does not close (C2).** BK10 Thm 4.4(2) for manifolds with boundary (and hence (3), (4)) is proved in Section 5 from Thm 3.4(2), which is Lemma 3.5 plus
Lemma 3.6. I read pp. 12-14: the whole proof of Lemma 3.5 is "Follows from the relative version of Pachner moves [Cas1995]", while its M1, M2 are arbitrary polytope
decompositions agreeing with the triangulation N on the boundary. The author's objection is right: Casali's theorem concerns triangulations, and Def. 3.1 allows the moves from a
triangulation to M_i to alter the boundary, so no reduction fixing the boundary is supplied. Lemma 3.6 is in addition proved for one case only ("left to the reader").
So the statement that 4.4 "applies to them as stated" is correct about its hypotheses and Theorem A does not use Lemma 3.5, but the conclusions obtained that way are only as good
as BK10's proof. I know of no reason to think Lemma 3.5 false.
*Fix:* drop "Two answers, independent of each other" in favour of: A verifies the hypotheses of BK10 4.4; B proves what is needed for the (E1) sum without Lemma 3.5;
the categorical amplitude then depends on (C1) (through B) or on BK10 Lemma 3.5 (through A). Carry this into Section 7 before recording (C2) as closed.

**G2. (RP) is not what the cited source is reported to say.** (RP) requires that the two identifications with M agree on the boundary and concludes that moves fixing K relate the two
triangulations. The two reports of Casali's Main Theorem that I could reach have weaker hypotheses: "∂K = ∂K'" with M, M' PL homeomorphic (academia.edu extract, EXTRACT,
garbled), and "isomorphic boundaries, ∂Δ ≅ ∂Γ" (Juhnke-Kubitzke and Venturello, arXiv:1804.06270, Prop. 2.3, READ). Neither asks the homeomorphism to respect the boundary.
Read with "bistellar equivalent" meaning literal equality after moves, this is false: take two solid tori with one and the same boundary triangulation, having no
non-trivial automorphism, and different meridians; they are PL homeomorphic, but moves fixing the boundary cannot change the meridian. Read with equivalence up to
simplicial isomorphism it is plausible but loses the identification: it would give `Z(D1)(x) = Z(D2)(alpha x)` for an unknown boundary automorphism alpha, not `Z(D1) = Z(D2)`.
So the citation does not deliver (RP). The same abstract-level source is what BK10 Lemma 3.5 uses.
The note's (RP) itself is true, I believe, and Theorem B can avoid Casali altogether:

* the relative Alexander theorem of Turaev-Viro, quoted as Theorem 2.14 of Banagl-Friedman, arXiv:math/0408156 (Algebr. Geom. Topol. 4 (2004), p. 535; READ as a quotation, the
  Turaev-Viro paper NOT READ): "any two triangulations of P that coincide on Q can be transformed one to another by a finite sequence of Alexander star moves and their
  inverses, which do not change the triangulation of Q" (P dimensionally homogeneous). Take P = M, Q = dM, and `E_1`, `E_2`.
* Z is invariant under each star move on a simplex with interior in M - dM, by the moves already used in 3.4: a tetrahedron is one 1-4, a triangle is Barrett-Westbury Lemma 4.8,
  an edge is Lemma 4.9; all are applications of 3.2. Inverse star moves then follow because the statement is an equality of values.

*Fix:* replace (RP) by this (or confirm from Casali's text that her Proposition 2 is relative to homeomorphisms that are the identity on the common subcomplex and cite
Propositions 2 and 4 rather than the Main Theorem). The replacement is my suggestion and needs its own review once written.

**G3. 3.5.4, "with a rank independent of T".** Consequence 3 compares a surface only with surfaces obtained from it by 1-3 and 2-2 moves. To compare two different tori add:
any two triangulations of the torus are related, up to isomorphism, by 1-3, 3-1 and 2-2 moves (Pachner in dimension 2), and each preserves the rank by consequence 3. One
sentence; BK10 4.4(4) would bring back (C1).

## Citations

| source | status | what it was checked for |
|---|---|---|
| BK10, arXiv:1004.1533 | READ (PDF text; pp. 11-12 as rendered pages) | Def. 3.1, M1-M3, Thm 3.3, 3.4, Lemmas 3.5, 3.6, Thm 4.4, Section 5. Def. 3.1 and the moves are reported correctly, including: only removals, no restriction to interior cells, regularity asked in M2, M3 only. 3.4: see G1. Manifolds there are oriented. |
| Barrett-Westbury, hep-th/9311155 | READ (PDF text) | Lemmas 4.8, 4.9, Def. 4.10. Both lemmas are used correctly; the author's correction of the range in 4.9 (j to p-1) is right. |
| Casali 1995 | EXTRACT only; Springer page NOT READ | G2. The extract also gives bistellar k-operations for 0 < k < n, which would exclude 1-4 and 4-1; probably a scanning fault, to be confirmed. |
| Juhnke-Kubitzke, Venturello, arXiv:1804.06270 | READ (PDF text) | Prop. 2.3, the quotation of Casali. |
| Banagl-Friedman, arXiv:math/0408156 | READ (PDF text) | Thm 2.14 and Prop. 2.16 (relative Alexander theorem, then Casali). |
| Lickorish, arXiv:math/9911256 | READ (PDF text, parts) | Thm 4.5, 5.9, 5.10. No relative statement in the form of (RP) is stated; 5.10 is about shellings. |
| Turaev-Viro 1992; Pachner 1991 | NOT READ | |

## Wording and small points

- N1. 3.4 "At every k for which (O) and (TV-BE) hold": add the tetrahedral symmetry of tau (exact for k <= 18, as 3.1 assumes it).
- N2. 3.3: fibrewise rescaling is not literally a PL map; say "PL collar absorption".
- N3. 3.5.2: say why some Delta structure C on `N x I` exists when N's triangles carry no compatible vertex order (cone each prism from its centre; this works).
- N4. `Surface.barycentric` should be corrected or renamed (E1).

## Answers to the points attacked

1. **Legality of the moves.** Lemma A is right. I implemented the moves myself and ran the note's three stages with every hypothesis tested at every step (regularity by
   injectivity of the abstract closed cell, two distinct neighbours, the open-book condition at the vertex, Euler characteristic of the merged cell, final cells equal to D):
   all accepted for `sd D -> D` on the `T_min` staircase, staircases 1x2, 1x3, 2x2, 2x3, 4x2, tent stacks 2x2, 2x3, 4x2, and `sd^2 -> sd` for `T_min`. Boundary cells need no
   special treatment since Def. 3.1 does not protect them. (S) holds for the staircase of every lattice up to 8x8 with a side <= 2; the general face-by-face argument is correct.
2. **Theorem B without (C1).** Correct: only real 6j identities are used. 2-3 and 1-4 (with 3-2, 4-1 as the same equalities) cover the interior subdivision, faces may be
   identified on the boundary of the replaced ball, and no vertex order or orientation enters. The layer operators are right, signs included. See E1.
3. **Casali.** See G2: the boundary triangulation is kept, the identification is not guaranteed by the statement as reported.
4. **Consequences.** `A_N^2 = A_N`, `rank A_N = rank Phi A_N Phi^T` and `P_T = G A_T G` imply `P_T^2 = P_T`; Theorem I is used only for connected, closed, orientable surfaces
   with (b). Independence of the rank from T: G3.

## Independent checks

Own code in `Math/reviews/checks/singular/` (Delta complexes, subdivision, moves, staircase, coned prisms, tent stack, state sum). From the repository only `SU2k.sixj`, `dim` and
`admissible`. Run with `PYTHONPATH=<repo>/src:.` from that directory; under 2 GB. Floating point.

- `t_order.py` / `t_order.out`: the move sequences (point 1 and E2). `t_neg.py`: on `T_min` itself 6 of 10 edges and all 14 triangles are non-regular and no removal is accepted.
- `t_ss.py` / `t_ss.out`: 2-3 identity and identity (I), k = 1..4, defects <= 2e-15 (plain 6j fails the 2-3 identity by > 1.5). Closed manifolds from 1, 2, 3 tetrahedra,
  all violating (S), one non-orientable: `Z(D) = Z(sd D)` to 4e-15, on 29 of 39 at k = 1 and 11 at k = 2; the rest, and all of k = 3, were out of my memory budget.
  Plain 6j control differs by 0.25 at k = 2 (it does not discriminate at k = 1).
- Singular boundary, no moves involved: `T_min x I` as the staircase and as 27 coned-prism structures, k = 1: all equal (2e-15), idempotent, rank 4. Control: weight D^-1 on
  interior vertices gives a difference of 3.66. (Plain 6j does not discriminate on these cylinders.)
- `t_ss2.py` / `t_ss2.out`: k = 2, 3, on `T_min` and on a two-triangle sphere made of two folded cones (violates (S)): base structure idempotent with rank 9, 16 and 1, 1;
  other structures agree to 5e-15 (all rows at k = 2, every seventh row at k = 3; one variant on `T_min` out of budget).
- `t_surf.py` / `t_surf.out`: E1 and its repair.

## What would still be needed before the author could consider `proved`

1. Repair E1 and re-review.
2. Replace or confirm (RP) (G2); if the Banagl-Friedman quotation is used, ideally check it against Turaev-Viro 1992.
3. Remove or correct the claim E2; add the sentence of G3.
4. State the (C2) closure as resting on Theorem B (G1), with its k-range for the cited identities (exact k <= 17/18, cited beyond).
5. (C1) remains open and is needed for the categorical amplitude and for the value `(k+1)^2` through BK10 4.4(4).

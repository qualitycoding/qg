# Review SINGULAR, round 2 — fresh Sonnet reviewer (issue #39)

**Item:** `Math/Proofs/singular-complexes.md`, branch `research-c2-singular` (draft PR #66), commit `cd46e5c36c1103ae1da9c95f5fb02904714f5fe6`.
Round 1 reviewed `ae54170`. CI on `cd46e5c`: `build` and `test` succeeded. Reviewer: Claude Sonnet 5.6, 2026-12-25.
Theorem B's proof was reviewed as a whole, as new, not only the diff.

## Verdict

| part | verdict |
|---|---|
| Theorem B (Sections 3.1-3.4), including the new Step 3 | **accept-with-fixes (minor)**: no broken step; one case of the edge move is used but not covered by the text (G1) |
| Consequences 3.5 | **accept-with-fixes (wording)**: 3.5.2 must say how the ends of `N x I` are identified with N (N1) |
| Theorem A and Section 2 (changed text only) | **accept**: the changes state what round 1 asked; Lemma A itself is textually unchanged in its proof and was not re-checked |

**Is (C2) closed for the uses in `projector-identification.md`? Yes**, by Theorem B (not by Theorem A), once G1 and N1 are written in, conditional on exactly:

1. **The relative Alexander theorem** (Turaev-Viro 1992, Theorem 3.2.A), as a citation. Its statement is READ as a quotation in the published Banagl-Friedman paper and
   EXTRACT from Turaev-Viro; its proof (their Appendix 1) is NOT READ.
2. **The identities at the level k in question**: orthogonality, tetrahedral symmetry, (TV-BE). Exact (computer-assisted) for k <= 17. Symmetry is proved for all k
   (`BE-gauge.md` section 2). For k >= 18, (TV-BE) rests on the cited (BE-R), whose conversion to the repository's gauge `BE-gauge.md` section 5 records as open; for k >= 19
   orthogonality is also only cited.
3. PL facts of standard textbook kind: subdivisions making a PL homeomorphism simplicial (proved in three lines below), collar absorption, and that two triangulations of the torus are PL homeomorphic.

What (C2) closed does and does not give: idempotence of `A_N` and `P_T` for singular T, stack = staircase for sides equal to 2 (and, without (C1), for all sides >= 2), and
`rank P_T = rank A_K` with K simplicial need nothing else (the second and third use Propositions III/IV and Theorem I of `projector-identification.md`, itself a reviewed draft).
The value `(k+1)^2` still needs (C1) and the M-004 chain (BK10 4.4(4) applied to the triangulation K).

## Round-1 findings

| r1 finding | status | check |
|---|---|---|
| E1 (surface moves did not give `sd N`) | resolved | New sequence checked by hand (quadrilateral `x m y c'`, four triangles around m); loop edges x = y included. `Surface.barycentric` performs it; its input format presumes each edge directed from earlier to later slot, and the moves preserve that. Repository tests: 13 passed. |
| E2 ("(S) cannot be dropped") | resolved | Claim removed; "About (S)" claims no more than is shown. |
| G1 (Theorem A does not close (C2)) | resolved | Header, Section 2, Section 7. |
| G2 (Casali as cited did not give (RP)) | resolved (with new G1) | Replaced by (RA) and a new Step 3; reviewed below. |
| G3 (rank independent of T) | resolved | Lickorish Theorem 5.9 and Definition 2.3 (READ, arXiv PDF text): bistellar moves and isomorphisms, closed combinatorial manifolds; in dimension 2 these are 1-3, 2-2, 3-1. |
| N1 (symmetry hypothesis) | resolved | |
| N2 (collar) | resolved | |
| N3 (existence of C) | resolved | Coned squares are independent of the edge direction, so prisms match also when two sides of a triangle are one edge. |
| N4 (code name) | resolved | |
| r1 "still needed" 2 (check against Turaev-Viro) | partly | EXTRACT only; see Citations. |

## Errors

None found.

## Gaps

**G1. The edge move with n = 2 is needed and is not covered.** 3.2 states the edge star subdivision for an edge "in the tetrahedra `uw p_i p_{i+1}` (i mod n, n >= 3)", inside a lemma
about triangulations. Step 2 of 3.4 then applies "the sequences of 3.2" to the Delta-complex `D^_i`. After all tetrahedra and triangles have been starred, an interior edge of
degree d in `D^_i` has degree 2d, so an edge of degree 1 (folded tetrahedra have them) gives n = 2. This occurs: `checks/singular-r2/n2.out` shows edge moves of degree 2 for a
one-tetrahedron ball with two faces glued and for a one-tetrahedron S^3.
The statement survives: for n = 2 the same sequence with no 2-3 move works (1-4 on `uw p_0 p_1`, then 3-2 on `uw m p_1`, `uw p_1 p_0`, `uw p_0 m`, three distinct
tetrahedra), which gives the 2n = 4 tetrahedra `m u p_i p_{i+1}`, `m w p_i p_{i+1}`, i = 0, 1. The code (`subdivide_edge`, `assert n >= 2`) already does this.
*Fix:* in 3.4 Step 2 add: "an edge may have n = 2; the edge sequence of 3.2 then has no 2-3 move and is valid as it stands (the abstract link vertices p_0, p_1, m are
distinct labels)".

## Step 3 of 3.4: attempts to break it

**Is there a PL homeomorphism `|D_1| -> |D_2|` equal to the identity on the boundary?** Yes, by hypothesis, and only by hypothesis. "Inducing the same structure N on dM (same
identification on the boundary)" means the two PL homeomorphisms `h_i: |D_i| -> M` agree on `|N|`; then `f = h_2^{-1} h_1` is PL and the identity on `|N|`, linear on every
boundary simplex. No mapping-class problem can enter Theorem B: a Dehn twist on one end of `T^2 x I` gives a structure which does **not** satisfy the hypothesis. It can enter a
use of the theorem, if "N on both ends" is read as a combinatorial isomorphism of the end with N (N1).

**Numerical attempt at a counterexample** (`checks/singular-r2/mcg.py`, `mcg.out`). `T_min x I` with layers of up to 7 flips on top, the final one-vertex torus identified with
`T_min` by every combinatorial isomorphism; the class `M` in GL_2(Z) of the resulting identification is tracked through edge slopes. These are many singular structures on
`T^2 x I`. For k = 1, 2, 3: the matrix depends only on +-M (spread <= 9e-16, including 8 structures with M = I, all equal to A); matrices compose like the group (defect <= 9e-15
over 691344 pairs); A is idempotent of trace 4, 9, 16; a Dehn twist differs from A (by 1.00, 2.00, 1.62); at k = 3 only M = +-I gives A among the 2292 classes (at k = 1, 2 some
other classes do too, as a finite representation image requires). This is what Theorem B with its boundary hypothesis predicts. No counterexample.

**The construction.**
* `S ∩ K` consists of vertices: after the first 1-3 round every triangle of N is covered, and every edge of N is removed by a 2-2 attachment, so the height function h is positive
  off the vertices of N. This is what allows `J_i` to subdivide S while C' keeps K fixed. Without the layers the step would fail (an edge of N in the boundary could be subdivided by `J_i`).
* C and S are the same for i = 1, 2: W depends only on N, and barycentric subdivision relative to K is determined cell by cell (no cell of N of positive dimension lies in K).
* `J_1`, `J_2` induce the same S' because f is the identity on `|N|` and `J_2 = f(J_1)`.
* C' (cone from the barycentre over the subdivided boundary, up the skeleta) is a subdivision of C inducing S' on S and K on K; S' and K agree on `S ∩ K`. So `L_i = J_i ∪ C'` is a
  linear subdivision of `E_i`, and `f ∪ id` is a simplicial isomorphism `L_1 -> L_2` fixing K. Correct, also for N empty.
* **The layers are legitimately removed.** `Z(D_i ∪ W) = Phi Z(D_i)` with one Phi for both i, and `Phi^T Phi = 1` on H(N) (columns with different x have disjoint rows or are
  orthogonal by (I), resp. (O); the outer edges of a flipped quadrilateral may coincide but never equal the flipped edge). Injectivity gives `Z(D_1) = Z(D_2)`.

**(SM) need not be second hand** for the use made of it. f is linear on the simplices of some subdivision K' of `X_1`; f is a homeomorphism, so f(K') is a triangulation of `|X_2|`;
take a common subdivision `J_2` of f(K') and `X_2` and put `J_1 = f^{-1}(J_2)`. The note may say this instead of relying on the unread book.

**Hypotheses of the relative theorem.** P dimensionally homogeneous (a compact 3-manifold is), Q a subpolyhedron (here `dP = |K|`), two triangulations of the one set P coinciding
on Q: `E_i` and `L_i` are linear complexes on `|E_i|` with boundary subcomplex exactly K. Conclusion: moves and inverses not changing the triangulation of Q. Such a move is along a
simplex not in K (a move on a vertex is trivial; a move on a positive-dimensional simplex of K would change K), and a simplex not in the boundary subcomplex K has its open interior in
the interior of P. So its link is a sphere and 3.2 applies. No dimension restriction and no restriction on the vertices of the simplex.

## Star moves, weights and identities

* Tetrahedron: one 1-4. Triangle: 1-4 on `abcN`, then 2-3 between `Oabc` and `abcS` yields the six tetrahedra of the star subdivision (checked by hand). Edge, n >= 3: the sequence of 3.2
  yields the 2n tetrahedra stated (checked by hand).
* Weights: every edge created contains the new vertex, so is interior (`v^2`); the only edge destroyed is the starred one, interior; edges and triangles merely touching the boundary keep
  their status. Boundary cells on the surface of the replaced ball keep `v`, `D^-1` and their labels. Correct also when `dB` is glued to itself.
* Where the identities enter: 2-3 and 3-2 use (TV-BE); 1-4 and 4-1 use (TV-BE) and identity (I), which uses (O), symmetry and (FUS); the 1-3 layer isometry uses (I), the 2-2 one (O);
  symmetry also makes Z independent of vertex order (moves, simplicial isomorphism in Step 3). Condition (S) of Theorem A is used nowhere in Theorem B. Signs in `Phi` and in (I) checked.
* `sd_K(sd_K D)` (Lemma 0) and its realisation by star moves: correct apart from G1.

## Consequences

* `A_N^2 = A_N`: gluing two copies of C along N is a structure on `N x I`; weights `D^-1 D^-1`, `v v` give `D^-2`, `v^2`. Correct.
* `A_K = Phi A_N Phi^T`: layers on both ends give a structure on `N x I` whose ends are identified with K by the same vertical projection. Correct; hence equal rank and trace.
* `P_T = G A_T G` is idempotent; (4.1) of `projector-identification.md` is Z of the staircase with the same weights. Correct.
* Sides equal to 2: the stack is the region between successive height functions over T, so both ends are identified with T by the projection. Theorem B applies.

## Citations

| source | status | what it was checked for |
|---|---|---|
| Banagl-Friedman, AGT 4 (2004), msp.org published PDF (also arXiv:math/0408156) | **READ** (PDF text, pp. 533-536) | Theorem 2.14 is quoted on p. 535 exactly as used: P dimensionally homogeneous, triangulations coinciding on Q, moves and inverses not changing Q. Attributed there to "Theorem 3.1.A" of Turaev-Viro. Definition 2.11 (star move); [18, Theorem 2.14] for (SM). |
| Turaev-Viro, Topology 31 (1992) | **EXTRACT** (WebFetch of the ScienceDirect page; curl is refused) | Short quotations of 3.2.A: "Let P be a dimensionally homogeneous polyhedron and Q its subpolyhedron", "Any two triangulations of P coinciding on Q can be transformed one to another by a sequence of Alexander moves", not changing Q; 3.1.A is the absolute version, so the note's numbering 3.2.A is the one to keep. Appendix 1: heading only, proof NOT READ. |
| Lickorish, arXiv:math/9911256 | **READ** (PDF text, parts) | Definition 2.3, Theorem 5.9. |
| Rourke-Sanderson, Theorem 2.14 | **NOT READ** | Not needed (argument above). |
| Barrett-Westbury Lemmas 4.8, 4.9 | **NOT READ** this round (round 1: READ) | The move sequences were checked by hand instead. |
| BK10 | **NOT READ** this round | Not used by Theorem B. |

## Wording and small points

- N1. 3.5.2 "C any Delta structure on `N x I` with N on both ends": add "the two ends being identified with N by `x -> (x,0)` and `x -> (x,1)`". With another combinatorial
  identification the statement is false (mapping cylinder; see the Dehn twist above).
- N2. 3.1 "The tetrahedral symmetry of `tau` is used as well (exact for k <= 18; cited for all k)": it is proved for all k (`BE-gauge.md` section 2).
- N3. Section 6 / 3.1: for k >= 18 say that the cited (TV-BE) carries the gauge gap of `BE-gauge.md` section 5, not only that it is "cited".
- N4. Section 7's list of edits omits the sentence of `projector-identification.md` Section 4 "conditionally on (C1), (C2)" and the two "(C1), (C2)" clauses after Proposition IV
  and at the end of Section 6.

## Independent checks

`Math/reviews/checks/singular-r2/`; run with `PYTHONPATH=<research-c2-singular>/src`, under 2 GB, floating point.
- `mcg.py` / `mcg.out`: own staircase state sum and own flip-layer operators; from the repository only `SU2k.sixj`, `dim`, `admissible`, `total_dim_sq`. Negative control: the
  Dehn twist and the other classes differ from A.
- `n2.py` / `n2.out`: **uses the author's** `delta_moves.py`, only to exhibit that degree-2 edge moves occur.
- The repository's `tests/test_singular_complexes.py`: 13 passed. `scripts/verify_singular_complexes.py` was not re-run.

## What would still be needed before the author could consider `proved`

1. Write in G1 and N1 (a few lines; no new mathematics).
2. Decide whether Turaev-Viro 3.2.A suffices as `cited` with the access above; for a full check, read the article itself (statement and Appendix 1) from a copy of the PDF.
3. State the k-range: k <= 17 computer-assisted; beyond, conditional on the cited identities, including the open gauge step of `BE-gauge.md` section 5.
4. (C1), and M-004, remain for the categorical amplitude and for the value `(k+1)^2`; `projector-identification.md` needs its edits (Section 7 of the note, plus N4).

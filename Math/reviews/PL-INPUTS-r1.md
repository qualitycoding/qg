# Review PL-INPUTS, round 1 — fresh Sonnet reviewer (issue #39)

Reviewer model: Claude Sonnet 5.6, 2026-12-26. Item: the change "PL inputs: remove collar absorption, prove (SM), locate Newman/Alexander",
branch `pl-inputs`, commit `2dafa02d8f8dd6e1a145deda8bad65f3d1bf684e` (`Math/Proofs/singular-complexes.md` 3.1, 3.3, 3.4, 3.5;
`Math/Proofs/torus-rank.md`; `research/SOURCES.md`). Line references are to that commit. Issue #80.

## Verdict

**accept-with-fixes (wording).** Lemma C, its Corollary, the new proof of (SM), the Alexander locators and the Barrett-Westbury range
correction hold. No load-bearing step broke. The fixes are places where the text still speaks as if `|D^|` were known to be M, one garbled
sentence and one stale paragraph in another note. No class is changed by this review.

## Findings

### Gaps (none load-bearing for Theorem B)

**G1. `singular-complexes.md` 3.6 still uses M ∪ W = M.** "after them `E_1`, `E_2` are two triangulations of M extending the triangulation K
of `dM`, so one may also conclude `Z(E_1) = Z(E_2)` by citing 1.4.A in place of Step 3." Step 2 now says only that `E_i` triangulates
`|D_i ∪ W|` and that this need not be M. So the sentence rests on collar absorption, which the note no longer proves or cites, and on
`dE_i` being K inside one manifold M. This is the one remaining silent use found. The alternative route is not used by Theorem B.
*Fix:* delete the sentence, or say that it needs `M ∪ W = M` (collar absorption), not proved here.

**G2. 3.2 "Star moves on interior simplices" (and 3.1) are stated for manifolds only.** The hypothesis reads "Let T be a triangulation of a
compact PL 3-manifold with boundary subcomplex K" and the proof "its open interior lies in the interior of M, so its link is a sphere"; `Z`
in 3.1 is defined for a Delta-complex "on a 3-manifold", with boundary `dD`. In Step 3 the statement is applied to triangulations of `|E_i|`,
which is deliberately not identified with a manifold. The Corollary in 3.3 supplies everything the proof uses, but the reader has to assemble
it. *Fix:* restate as: T a dimensionally homogeneous 3-dimensional triangulation with a subcomplex K such that every triangle not in K lies in
two tetrahedra and every edge not in K has a circle as link; `Z(T)` takes K as the boundary (weights `D^-1`, `v` on K, `D^-2`, `v^2` off K).

**G3. `torus-rank.md` (S6), "A triangulated closed surface is a combinatorial 2-manifold"** is asserted without argument or source, and
Lickorish 5.9 needs it. *Argument:* for an edge, local homology gives two triangles; so every vertex link is a graph with all degrees 2,
and `H_1(X, X - v) = H_0~(lk v) = 0` makes it connected. It is the argument of the Corollary one dimension down.

### Wording

**W1. (SM), 3.1.** "Subdivide Z to a simplicial complex `J_1` without new vertices on the 0-skeleton by coning" does not parse: new vertices
*are* added, one inside each cell of dimension >= 2 that is not a simplex. *Fix:* "Subdivide Z to a simplicial complex `J_1` by coning, up the
skeleta, ...".

**W2. `projector-identification.md`, Update, (C2) bullet** still says "the theorems of Newman and Alexander it rests on are unread; standard
PL facts". Bring it into line with `singular-complexes.md` (head).

### Citations

| source | read for this review | result |
|---|---|---|
| Alexander, Ann. of Math. 31 (1930): pp. 293-294, 298-300, 311-313, 319-320 | rendered pages | All locators correct: see item 4. |
| TV92: pp. 896-897 (rendered); Theorem 3.2.A, p. 873 (PDF text) | yes | Statement, A.1.A, A.1.B and the proof agree with the note's account. |
| Barrett-Westbury 1996, pp. 4012-4014 (PDF text); Theorem 2.9 (statement); title page | yes | Locators and range correction correct. |
| Lickorish, published GTM 2 PDF, Def. 2.3, Theorem 5.9 (PDF text) | yes | Statement as quoted: closed combinatorial n-manifolds. |
| Barrett-Westbury arXiv lemma numbers; Rado 1925; Rourke-Sanderson; BW99; Masbaum-Vogel; Lickorish PJM | NOT READ this time | None of the first four is load-bearing. |

## The five questions

### 1. Lemma C and Corollary: **hold**

Own derivation. A point of an open edge of a Delta 3-complex has as link the suspension of the "edge graph" L, whose nodes are the triangle
sides at the edge and whose arcs are the tetrahedron corners. A corner of a tetrahedron t meets two faces. When t is attached along glued faces
F, the corner at an edge of t lies on 0, 1 or 2 faces of F. 2: only the edge e, and the corner joins the two ends of the chain, so L becomes a
circle. 1: the corner extends the chain at that end by an arc whose far end is a new boundary face, so L stays an arc. 0: a new edge with an arc
of length one. Several edges of t may be glued to one old edge (on `T_min` the outer edges are identified in pairs, and a triangle may have two
sides on one edge); each such corner is a different slot and attaches at a different side, so the chain is extended at both ends and stays an
arc. The two boundary triangles at e must be distinct, which is assumed. Triangle interiors become two half-balls. No point is left out: the
points that leave the boundary are exactly the open covered faces and, for 2-2, the open edge e.

**Vertices need nothing.** 1-3 and 2-2 moves remove no vertex, so no vertex passes from boundary to interior; interior vertices are untouched;
and Lemma C claims nothing at points of K. (In fact all vertex links stay discs, see the check.)

**Dimensional homogeneity** holds (D^ is a union of tetrahedra), and `Q = |K|` is a subpolyhedron of `|E_i|`. TV92 3.2.A asks for neither a
manifold nor `Q = dP`. `L_i` subdivides `E_i`, so the two triangulations are of one polyhedron with one PL structure, and agree on K.

**Corollary.** `H_i(X, X - x) = H~_{i-d-1}(lk E)` for x in an open d-simplex E not in K, and it is that of `R^3` because x has a ball
neighbourhood. d = 2: `H~_0 = Z`, two points. d = 1: a graph; every vertex p corresponds to the triangle `E*p`, not in K since E is not, hence
of degree 2; `H~_0 = 0` gives connectedness. So a circle. This applies to every complex in the Alexander sequence, each being a triangulation of
`|E_i|` with K unchanged.

**What 3.2 uses.** Vertex move: a renaming. Tetrahedron: nothing. Triangle: two tetrahedra. Edge: a circle link (n >= 3 automatically, the
complex being simplicial). Weights: E is not in K, so everything destroyed or created is off K. No other property of the space. Step 2 of 3.4
uses, for the Delta-cells of `D^_i`, only Lemma C(i). Only the wording of G2 remains.

### 2. (SM) and Step 3: **hold**

`sigma ∩ f^{-1}(tau)` is cut out of `sigma` by the affine inequalities "barycentric coordinates of f(x) in tau are >= 0". A face is obtained
by making some of the inequalities for sigma or tau equalities, so it is again of this form; and the intersection of two cells is
`(sigma ∩ sigma') ∩ f^{-1}(tau ∩ tau')`, obtained in that way from each. So Z is a cell complex, covering `|X_1|` and refining K'. Coning up the
skeleta treats each cell once, so shared faces agree. A cell that is a simplex has only simplex faces, none of them subdivided, so it can be
left alone. f is affine and injective on each simplex of `J_1` with image in one simplex of `X_2`, and bijective globally, so `f(J_1)` is a
linear triangulation of `|X_2|` subdividing `X_2`. (Only W1.)

Step 3: `J_i` restricts to a subdivision of the subcomplex S; `f` is the identity on `|N| = |S|` and simplicial `J_1 -> J_2`, so the simplices
of `J_1` in `|S|` are simplices of `J_2`, and conversely. **Yes, the same S'.** `C'` agrees with S' on S and with K on K (`S ∩ K` is vertices),
and `L_i` is a linear subdivision of `E_i`.

### 3. Silent uses of collar absorption, M ∪ W = M, uniqueness, unread facts

One: G1 (not load-bearing). Otherwise none found.

* `torus-rank.md` Steps 1, 2: the prisms coned from face centres, gluing of two cylinders and the reflection `t -> 1 - t` are explicit PL
  homeomorphisms.
* Step 3: **proved without collars.** The added regions `{1 <= t <= 1 + h}`, `{-h <= t <= 0}` are tetrahedra glued along the move (h vanishes on
  the boundary of the open triangle or quadrilateral, which is embedded because the two triangles are distinct). For `f = -h`, `g = 1 + h`, both
  linear on a fine triangulation of `|N|`, `g - f >= 1`, so each column over a simplex is a non-degenerate prism; one global vertex order gives
  matching staircases, and `(u, f(u)) -> (u, 0)`, `(u, g(u)) -> (u, 1)` is simplicial and preserves x. This also re-checks the fix of
  TORUS-RANK-r1 G1.
* Step 4: PL equivalence of K, K0 is by the definition of a Delta torus; G3 is the only unargued fact.
* Tent stack: over a triangle of the star of `v_i` the region `h_{i-1} <= t <= h_i` is the single tetrahedron with vertices `(v_i, 0)`,
  `(v_i, 1)`, `(u_1, h(u_1))`, `(u_2, h(u_2))`. So the stack is a triangulated-prism structure on `|T| x I` with identity ends. No collar.
* `M-005-commuting-tents.md`: Theorems A, B are algebraic on a closed surface; no PL input. `projector-identification.md`: Theorem I and
  Propositions II, IV are algebraic; the invariance is Theorem B (W2 is stale text, not a dependency).

### 4. Alexander 1930: **locators correct; they give A.1.A and A.1.B for a triangulated simplex**

p. 293: a "partition" is a linear subdivision. p. 294: the equivalence of PL correspondence and common partitions is called easy, and
dimensions 0, 1, 2 are asserted ("We know that"). p. 298-299: simple subdivisions, inverses, renaming. p. 300: internal = leaves the boundary
invariant; inverses of internal are internal. p. 311: to star E is to reach `a dE` by simple internal transformations. p. 313: Theorem [13:2],
"Every n-element E may be starred", where an n-element is a complex equivalent to an n-simplex, so TV's "formal cell". p. 319: "every partition
J of an n-simplex A is formally an n-element", attributed to Newman; pp. 319-320 the outline. A is fixed by internality, as TV's step (ii) needs.

**The outline is not a full proof** ("it will be legitimate to assume", "By an argument like the one used"), and Newman's papers were not read.
It is adequate as a locator, not as something the repository could call proved by itself. It does not matter under D-027: the input cited is
TV92 Theorem 3.2.A, a published theorem whose statement has been read, and "a theorem on which the cited source itself relies is covered by
citing the source's own theorem".

### 5. Barrett-Westbury 1996: **correct**

The published Section 4 has no Lemmas 4.8, 4.9; the triangle move (two bistellar moves, "link of the triangle is S^0") is at p. 4013 and the
edge move at pp. 4013-4014, in the proof of Theorem 4.6. Count: the 1-4 move on `NSE_1E_2` gives p + 3 tetrahedra; each 2-3 move on `ONSE_j`,
`NSE_jE_{j+1}` adds one; `2p + 1` needs p - 2 moves, j = 2, ..., p-1. (At j = p one would recreate `ONSE_1`, which exists.) The final 3-2 move
on `ONSE_p`, `ONSE_1`, `NSE_1E_p` gives 2p. So the range ends at p-1; the printed n there is their p.

## Ready for `proved` under D-027, D-028 (exact-operator statements)?

The "within tau_num" clauses of M-005 concern floating-point matrices and are not covered. No class is changed here.

Common to all four: apply G1, G2, W1, W2 (under D-028 an accept-with-fixes counts once they are applied), and G3 where `torus-rank.md` is used;
an `EVIDENCE_LOG` row naming TV92 Theorem 3.2.A (p. 873) and, through `skein-normalisation.md` Theorems A-C, Masbaum-Vogel 1994 and Lickorish,
Pacific J. Math. 149 and 159, with their locators.

| statement | answer | what rests where; what is still missing |
|---|---|---|
| (a) P_T on `T_{2x1}`, `T_{2x2}` | **yes, on conditions** | Theorem I; Theorem B (idempotence, T singular); rank by `torus-rank.md` Steps 1-4. Row must also name Lickorish Theorem 5.9 (GTM 2) and `skein-normalisation.md` Theorem E. |
| (b) rank of the tent product, `T_{2x2}`, `T_{3x3}` | **yes, on conditions** | Propositions II, IV; M-005 Theorems A, B; `A(stack) = A_T` by Theorem B; rank of `A_T` as in (a). Same extra citations as (a). |
| (c) gauge agreement on `T_{2x2}` | **yes, on conditions** | Theorem I, Propositions II, IV, Theorem B. Needs neither Lickorish nor the rank. |
| (d) rank (k+1)^2 on every Delta torus, k >= 1 | **yes, on conditions** | Theorem B, Theorem E at `T_min`, the layers, Lickorish 5.9. The statement must carry the definition (`|N|` PL homeomorphic to `T^2`). It is not one of the frozen rows: how to record it is the author's choice. |

Note for the author (not a defect of this change): Theorem E uses the finite exact comparison `match_staircase` (`skein-normalisation.md` 8.5).
(a), (b), (d) inherit it. Decide whether D-030 then requires the label "proved (computer-assisted)", or write the six-tetrahedron comparison out
by hand; the existing M-007 row, which also uses it, says "proved".

Not re-reviewed here: Theorem I, Propositions II and IV, M-005 Theorems A, B, the skein theorems, and the sequences of 3.2 (earlier rounds).

## Independent checks

`Math/reviews/checks/pl-inputs/lemma_c.py` (output `lemma_c.out`; own code, no repository functions; under 10 minutes, under 1.2 GB). Delta
3-complexes as tetrahedra with face pairings. After **every** attached tetrahedron it recomputes every edge link (arc or circle, ends on unglued
faces) and every vertex link (sphere or disc), and checks that no vertex leaves the boundary.

* `T_min x I` staircase with the layers of 3.4 applied twice (boundary 4 -> 24 -> 144 triangles), and 20 runs with random moves then layers.
* 2726 valid bounded one- and two-tetrahedron complexes found (583 with a boundary triangle having two sides on one edge); 150 of those and 80
  others run with 8 random moves and one set of layers.
* 8332 1-3 and 5888 2-2 attachments in total: no violation.
* Control: the same checker rejects 330 of 636 random gluings, so it can fail.

It checks the invariant combinatorially, including vertex links (stronger than Lemma C). It does not construct the barycentric subdivisions or
evaluate Z.

## What would still be needed before the author could consider `proved`

The fixes G1, G2, W1, W2 (and G3 for `torus-rank.md`), then the log rows described above. No further mathematical input was found to be missing.

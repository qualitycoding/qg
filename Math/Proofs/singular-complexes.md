# Singular staircase and tent-stack complexes: open point (C2) of the projector identification (issue #37)

**Current status (2026-12-26): merged. The evidence classes that rest on this note were approved by the author (PRs #85, #88, #90) and are listed in `Math/EVIDENCE_LOG.md`. Remarks below such as "draft", "not reviewed" or "nothing is marked proved" are dated history; reviews are in `Math/reviews/`.**

**Status: DRAFT, 2026-12-25. Reviewed in rounds 1, 2 and 3 (`Math/reviews/SINGULAR-r1.md`, `SINGULAR-r2.md`, `SINGULAR-r3.md`, PR #75). Round 3
accepts Theorem B, including the edge move with n = 2, and answers "Yes" to whether (C2) is closed for the uses in
`projector-identification.md`, subject to the conditions listed below; it asked for wording fixes only, applied here and not re-reviewed. Nothing
here is `proved`: that is the author's decision. No evidence class, frozen statement, notation, manuscript or Lean file is changed, and
`projector-identification.md` was not edited by the work reviewed (its pointers to this note were added on 2026-12-26).**

**Conditions of the closure of (C2).**

1. **The relative Alexander theorem** (Turaev-Viro 1992, Theorem 3.2.A), used as a citation: statement (p. 873) and proof (Appendix 1,
   pp. 896-897) read. The two theorems it quotes are now read in J. W. Alexander, Ann. of Math. 31 (1930) 292-320, in the cases used (3.1).
2. **PL facts, proved here since 2026-12-26 (review PL-INPUTS-r1: accept with wording fixes, applied):** a PL homeomorphism is simplicial for suitable subdivisions (3.1); PL collar
   absorption is no longer used (Lemma C, 3.3). "Torus" in 3.5.4 means PL homeomorphic to T^2, so uniqueness of PL structures is not used.
3. **The identities at the level k** (orthogonality, tetrahedral symmetry, 2-3 identity). Symmetry holds for every k (`BE-gauge.md`
   section 2). The closure is computer-assisted for 1 <= k <= 17; `BE-specialisation.md` (merged from PR #65) removes this limit, **subject to
   the author's decision** (3.1, "The level").

Subject: (C2) of `projector-identification.md`: do the cited theorems (Balsam-Kirillov, arXiv:1004.1533, Thm 3.4 and 4.4) apply to the staircase
and tent-stack complexes that are not simplicial (`T_min`, lattices with a side <= 2)? What this note offers:

* **Theorem B** (Section 3), on which a closure of (C2) would rest. For the (E1) state sum (the amplitude with `tau`), relative invariance, gluing,
  idempotence and independence of the rank hold for **arbitrary** Delta-complexes, singular boundary included, by reduction to triangulations.
  It uses orthogonality, the tetrahedral symmetry, the 2-3 identity and two results of PL topology (the relative Alexander theorem of
  Turaev-Viro; subdivisions making a PL map simplicial). It does not use (C1), BK10's Def. 3.1 or BK10 Lemma 3.5.
* **Theorem A** (Section 2). It only verifies a **hypothesis** of BK10's theorems: every Delta-complex structure on a compact PL 3-manifold (or
  surface) in which no triangle has two sides on the same edge is a polytope decomposition in the sense of BK10 Def. 3.1, and the complexes of
  (C2) satisfy the condition. It does not close (C2) by itself: for manifolds with boundary, BK10 Thm 4.4(2)-(4) rest on BK10 Lemma 3.5, whose
  printed proof is incomplete (Section 2, end).

Evidence: `src/tvtorus/delta_moves.py`, `scripts/verify_singular_complexes.py`, `configs/singular_complexes.json`,
`results/singular_complexes.json`, `tests/test_singular_complexes.py`. The code is independent of `projectors.py` and `tv_state_sum.py`.

## 0. Setting

A **Delta-complex structure** on a compact PL n-manifold M is a finite set of n-simplices with their faces identified in pairs by linear
maps, no face identified with itself non-trivially, such that the quotient is PL homeomorphic to M. Different faces of one simplex may be
identified. Every complex in (C2) is one. A *triangulation* is a Delta-complex that is simplicial (distinct vertices on each simplex, and a
simplex determined by its vertex set). `sd D` is the barycentric subdivision. Simplices of `sd D` are the flags `rho_0 < rho_1 < ...` of faces
of the *abstract* simplices of D, modulo the identifications; so each simplex of `sd D` has distinct vertices (they are barycentres of cells
of distinct dimensions).

**Lemma 0.** Let K be a simplicial subcomplex of D (possibly empty), and let `sd_K D` be the barycentric subdivision of the cells not in K,
the cells of K being left alone. Then `sd_K (sd_K D)` is a triangulation. In particular (K empty) `sd^2 D` is.

*Proof.* A simplex of `sd_K D` is `[rho; b(s_1), ..., b(s_m)]` with `rho` a simplex of K (possibly empty), `s_1 < ... < s_m` cells not in K,
and `rho` a face of `s_1`; here `b` is the barycentre. Its vertices are distinct: those of `rho` because K is simplicial, the `b(s_i)` because
the dimensions differ. So `D' = sd_K D` has distinct vertices on every simplex and still contains K. A simplex of `sd_K D'` has the same form
with the `s_i` simplices of D'. Its vertex set gives the vertex set of `rho` and the cells `s_i`; a simplex of K is determined by its vertex
set, and a face of `s_i` with a given vertex set is unique because `s_i` has distinct vertices. So the vertex set determines the simplex. ∎

## 1. What Def. 3.1 asks (BK10, read: Sections 3, 4, 5; pp. 10-12 as rendered pages, the rest as PDF text)

Def. 3.1 (p. 11): a polytope decomposition is a cellular decomposition "which can be obtained from a triangulation by a sequence of moves
M1-M3". Only the three **removals** are allowed in the definition (inverses appear in Thm 3.3/3.4, not here), with no restriction to interior
cells. A cell is *regular* if its map extends to a homeomorphism of the closed cube onto its image; cell maps need not be injective on the
boundary (p. 11). The moves are:

* **M1**: remove a vertex v whose neighbourhood in the 2-skeleton is an open book with k >= 1 leaves, the leaves distinct 2-cells and the two
  1-cells distinct; the two 1-cells become one. No regularity is asked.
* **M2**: remove a regular 1-cell adjacent to exactly two distinct 2-cells, merging them.
* **M3**: remove a regular 2-cell adjacent to exactly two distinct 3-cells, merging them.

There is no "lens" condition. Self-glued cells are allowed in the result; the conditions bear only on the cell being removed (and, for M1, on
distinctness of the neighbours).

## 2. Theorem A

**Condition (S):** no triangle of D has two of its sides on the same edge of D.

**Lemma A.** If D is a Delta-complex structure on a compact PL 3-manifold (or surface) satisfying (S), then D is obtained from `sd D` by
moves M1-M3 (M1, M2 for a surface).

*Proof.* Three stages; every move takes place inside one open simplex of D (except that its closure may reach the boundary of that simplex).

**Stage 1 (each open 3-simplex s of D).** Let S = `sd(ds)`, the 2-sphere with 24 triangles (abstract, before any identification), and b the
barycentre of s. The cells of `sd D` inside s are the cones `b * c` over the cells c of S (open joins) and b. Label a triangle of S by the
flag `v0 < v0v1 < v0v1v2`, written `v0v1v2`, in the local vertex numbers 0..3 of s. Let `T0 = 012`. The other 23 triangles, in the order

    013 031 032 023 021 103 130 132 123 201 203 230 301 302 310 312 320 321 231 213 210 120 102

form a shelling of the disc `S - T0`: each meets the union R of the preceding ones in exactly one edge or exactly two edges (of the closed
triangle), and then `R ∪ T` is again a disc. (A finite check on the abstract sphere S, the same for every s; `CellDecomposition.reduce`
constructs this order and every move made along it is checked.) Keep one 3-cell
`b * int(R)`, starting with the tetrahedron over the first triangle. To add T:

* if T meets R in one edge e: apply M3 to the triangle `b * e`. It is a simplex of `sd D` with distinct vertices, hence regular, and it
  separates the two distinct 3-cells `b * int(R)` and `b * int(T)`;
* if T meets R in two edges e, e' with common vertex x: x becomes interior to `R ∪ T`, and all other edges of S at x are interior to R, so
  their cones are already gone. Hence the edge `b * x` (regular: its ends are barycentres of cells of different dimension) lies on exactly the
  two distinct 2-cells `b * e`, `b * e'`. Apply M2, then M3 to `b * (e ∪ x ∪ e')`: its closure is the union of two faces of the simplex
  `b * T` of `sd D`, hence embedded, so it is regular; it separates `b * int(R)` from `b * int(T)`.

Now two 3-cells remain, `F1 = b * int(S - T0)` and `F2 = b * int(T0)`, and inside s also the three triangles `b * e` (e a side of T0), the three
edges `b * x` (x a vertex of T0) and b. Apply M2 to one edge `b * z` (two distinct triangles). Then b has exactly two edges `b * x`, `b * y`
and two 2-cells around it: an open book with k = 2 distinct leaves. M1 removes b and joins the two edges into one edge g from x to y. g is
regular (x and y are different points of M: barycentres of cells of different dimension) and lies on exactly those two 2-cells: M2 removes it,
leaving one 2-cell c, the open disc obtained by coning `dT0` from b. Its closure is the union of three faces of the
simplex `b * T0` of `sd D`, so it is regular, and it separates F1 from F2. M3 removes it. The result is the single 3-cell `int(s)`. Each cell
formed on the way is an open cone over an open cell of S, or a union of two such balls along an open disc of their boundaries, so it is a ball.

**Stage 2 (each open triangle t of D).** Now the only cells meeting `int(t)` are its barycentre c, six edges from c, and six triangles. (The
3-cells on the two sides of t, possibly the same, play no part in M1 and M2.) Keep the edge x to one corner of t and the edge y to the midpoint
of the opposite side. Remove the other four edges by M2: each is regular (c is not on `dt`) and lies on exactly two distinct 2-cells, the
sectors on its two sides. Then c is an open book with two distinct leaves and two distinct edges: M1. The joined edge g has two different ends
(a corner and a midpoint), so it is regular, and it lies on two distinct 2-cells: M2. The result is the single 2-cell `int(t)`.

**Stage 3 (each edge e of D).** The midpoint m of e now has two edges (the halves of e, distinct) and, around it, one leaf for each occurrence
of e as a side of a triangle of D. By (S) these leaves are distinct 2-cells, and in a 3-manifold (or surface) there is at least one. M1 removes
m. The result is D. ∎

**Theorem A.** Under (S), D is a polytope decomposition of M in the sense of BK10 Def. 3.1.

*Proof.* `sd D` satisfies (S) (its simplices have distinct vertices). By Lemma A applied to `sd D` and then to D, D is obtained from `sd^2 D`
by moves M1-M3, and `sd^2 D` is a triangulation of M (Lemma 0). ∎

**The complexes of (C2) satisfy (S).** Every triangle of `T_min` and of `torus_lattice(Lx, Ly)` has three distinct edges. In the staircase, a
prism face is a bottom or top copy of such a triangle, or has sides among `x_e` (or `y_e`), one vertical edge and `delta_e`, or has sides
`x_{e1}, delta_{e2}, delta_{e3}` or `delta_{e1}, y_{e2}, delta_{e3}` with e2 != e3, resp. e1 != e3: three distinct edges. In a tent over v
(three distinct vertices per star triangle) a face is a cap (a copy of a triangle of T) or has sides `t_v, x_e, y_e`. So the staircase, the
tent stack and the surfaces themselves are polytope decompositions, so **the hypothesis of BK10 Thm 4.4 (1)-(4) holds for them**. The
conclusions of (2)-(4) are then only as complete as BK10's proof of them (below).

**About (S).** The order of moves used in Lemma A needs (S). Whether the lemma itself needs it is not settled here. The one-tetrahedron S^3
with face pairings (01) and (23) violates (S), and the order above fails on it at M1 (leaves not distinct); this does not show that it is not a
polytope decomposition. The round-1 review (E2) reports another sequence of moves, each satisfying the hypotheses of M1-M3, from its barycentric
subdivision to it (not reproduced in this note's code).

**A remark on BK10's proof of Thm 3.4** (the source of 4.4(2), on manifolds with boundary). Lemma 3.5 states the case where the boundary
decomposition N is a triangulation, for any two polytope decompositions M1, M2 coinciding with N on the boundary, and its proof is one line:
the relative version of Pachner moves [Cas1995] (and Lemma 3.6, the other half of Thm 3.4(2), is proved there for one case, the others
"left to the reader"). Casali's theorem is about triangulations; M1, M2 are by definition coarsenings of
triangulations whose boundary may be finer than N (as `sd^2 D` is above). The reduction of M_i to a triangulation by moves fixing `dM` is not
written there. Section 5 of
BK10 proves Thm 4.4 from Thm 3.4. I do not claim that any of these statements is false. Theorem B supplies what is needed for the (E1) sum on
Delta-complexes without relying on them.

## 3. Theorem B

### 3.1 Conventions and the identities used

`w_n^2 = v_n^2 = (-1)^n d_n`, `v_n = i^n sqrt(d_n)`, `tau = i^{-(sum of the six twice-spins)} {6j} = G` (Lemma 1 of
`projector-identification.md`), totally tetrahedrally symmetric. For a Delta-complex D on a 3-manifold,

    Z(D)(x) = sum_{interior labels} prod_{boundary vertices} D^-1 prod_{interior vertices} D^-2
              prod_{boundary edges} v  prod_{interior edges} v^2  prod_{tetrahedra} tau,          x = labelling of dD.

`Z(D)` lies in H(dD), the span of the labellings of `dD` admissible on every triangle. No orientation or vertex order enters.

Used at level k: **(O)** orthogonality `sum_x d_x d_f {a b x; c d f}{a b x; c d g} = delta_fg`; **(TV-BE)** the 2-3 identity
`tau[abcd] tau[abce] = sum_r w_r^2 tau[abde] tau[bcde] tau[acde]`, for all labels (`BE-gauge.md`); **(FUS)**
`sum_{p,q: N_pq^c = 1} d_p d_q = d_c D^2` (proved, `M-005-commuting-tents.md` section 2). The tetrahedral symmetry of `tau` is used as well; it
is proved by hand for all k in `BE-gauge.md` section 2.

**The level.** On `main`: (O) is exact for k <= 18 (M-008) and (TV-BE) exact for k <= 17 (`BE-gauge.md` section 6), so everything in this note
that uses them is computer-assisted for k <= 17. For k >= 18, (TV-BE) rests on the cited identity (BE-R), whose conversion to the repository's
gauge `BE-gauge.md` section 5 records as **open**; for k >= 19, (O) is also only cited.
`BE-specialisation.md` (merged from PR #65; accepted in review `BE-SPEC-r2.md` at commit 4c6b6e5, that review's optional wording points applied
afterwards) gives hand proofs
of (BE-R) (its Theorem B) and of orthogonality (its Theorem O, section 5a) for every k >= 1, citing one classical theorem, Sears' transformation
of a terminating balanced 4phi3 (DLMF 17.9.14). (TV-BE) then follows from (BE-R) by the phase algebra of `BE-gauge.md` sections 2 and 4. **If
the author accepts that note**, (O), symmetry and (TV-BE) are available for every k >= 1, the limit k <= 17 is lifted, and the dependence on the
open gauge step disappears; the cited input from the q-series literature is Sears' theorem. That note is a draft, not `proved`, and the decision
has not been taken.

**(RA), cited: the relative Alexander theorem** (V. G. Turaev and O. Y. Viro, Topology 31 (1992) 865-902; read from the article, supplied by
the author; page numbers are the journal's). Theorem 3.2.A, p. 873: "Let P be a dimensionally homogeneous polyhedron and Q its subpolyhedron.
Any two triangulations of P coinciding on Q can be transformed one to another by a sequence of Alexander moves and transformations inverse to
Alexander moves, which do not change the triangulation of Q." An *Alexander move* (3.1) is the star subdivision along a simplex E: the star of E
is replaced by the cone, centred at a point b of E, over the boundary of the star.

*The proof (Appendix 1, pp. 896-897), followed here.* It quotes A.1.A (Newman: a linearly triangulated convex compact subset of Euclidean space
is a formal cell, that is, reducible to a simplex by star subdivisions and inverses) and A.1.B (Alexander: a formal cell can be taken to the
cone over its boundary by *internal* such operations). (i) One may assume that one triangulation Y subdivides the other X: cone, up the skeleta,
the cells not in Q of the cell complex of intersections of simplices. (ii) Induction on dim P. On each n-simplex A of X, A.1.A and A.1.B take
Y|A to the cone over its boundary, without touching the boundary of A; the result is Z. (iii) By induction the triangulation which Z induces on
the (n-1)-skeleton of X is taken to X's, identically on Q, and because Z is a cone on every A these moves extend to P. I found no gap that
matters. *The quoted theorems.* In (ii) they are applied to a triangulation Y|A of a simplex A. For this case both are in J. W. Alexander,
*The combinatorial theory of complexes*, Ann. of Math. (2) 31 (1930) 292-320 (read; supplied by the author, not committed): "every partition J of
an n-simplex A is formally an n-element" (p. 319, attributed to Newman; proof given in outline, pp. 319-320), and Theorem [13:2], p. 313, "Every
n-element E may be starred", where starring is by simple transformations leaving the boundary invariant (pp. 300, 311). Three steps are left implicit: in (ii), n-simplices A lying in Q must be skipped (Y = X there already), and after (iii) each remaining A
is still a cone, removed by one inverse star move along A; neither occurs or is a difficulty for Q the boundary of a 3-manifold. Third (review r3,
W1), the induction in (iii) must keep every simplex of X a subcomplex, that is, every intermediate triangulation must refine X, so that the cone
over the boundary of A stays defined; the moves constructed in the proof have this property.
Reduction (i) is not needed in step 3 of 3.4, where one triangulation already subdivides the other.
The same statement is quoted as Theorem 2.14 of Banagl-Friedman, arXiv:math/0408156 (Algebr. Geom. Topol. 4 (2004), p. 535), who label it 3.1.A;
in the article 3.1.A is the absolute version.

*What "coinciding on Q" presupposes.* The proof opens with two *combinatorially equivalent* triangulations of one polyhedron P coinciding on Q,
and intersects their simplices: both are linear in one PL structure of one set, with the same subcomplex on Q. Two abstract triangulations of one
PL manifold are in general **not** two such triangulations, so (RA) cannot be applied to them directly; step 3 of 3.4 is still needed. A move on
a simplex E lying in Q of positive dimension puts a new vertex in Q, so the moves of (RA) are along simplices not in Q (a move on a vertex changes
nothing).

**(SM), standard PL topology.** For a PL homeomorphism `f: |X_1| -> |X_2|` there are subdivisions `J_i` of `X_i` such that `f: J_1 -> J_2` is
simplicial. *Proof* (rewritten 2026-12-26; reviewed, PL-INPUTS-r1). By definition f is linear on the simplices of some subdivision K' of `X_1`. The sets
`sigma ∩ f^{-1}(tau)`, sigma in K', tau in `X_2`, are convex polytopes, f being linear on sigma; their faces are of the same form and two of them
meet in a common face, so they form a cell complex Z subdividing K'. Subdivide Z to a simplicial complex `J_1` by coning, up the skeleta, each cell of dimension >= 2 that is not a simplex from an interior point over its subdivided boundary. f is
linear and injective on each simplex of `J_1`, and maps it into a simplex of `X_2`; since f is a homeomorphism, `J_2 = f(J_1)` is a
triangulation subdividing `X_2`. ∎ No source is needed. (Alexander 1930, p. 294, states the corresponding equivalence as easy. For general PL maps:
Rourke-Sanderson, Theorem 2.14, as cited by Banagl-Friedman; only the front matter of the book was available.)

Casali, Geom. Dedicata 56 (1995) 257-262 (abstract and a partial extract only), the source of BK10 Lemma 3.5 and of the first draft of this note,
is background and is no longer used.

**Identity (I).** For admissible (a,b,c): `D^-2 sum_{p,q,r} d_p d_q d_r {a b c; p q r}^2 = 1`.
*Proof.* (O) and tetrahedral symmetry give `sum_r d_r {a b c; p q r}^2 = 1/d_c` if (p,q,c) is admissible and 0 otherwise (apply (O) with
g = f = c to `{p b r; a q c}`, a tetrahedral image of `{a b c; p q r}`). Then (FUS). ∎

### 3.2 Interior moves preserve Z on any Delta-complex

A move 2-3, 3-2, 1-4 or 4-1 replaces tetrahedra forming an abstract ball B (embedded on its interior, its boundary possibly glued to itself or
to other things) by another ball B' with the same boundary. `Z(D)` is the sum, over the labels not interior to B, of the rest of the summand
times the sum over the interior labels of B. So the move preserves `Z(D)` if the two interior sums agree **for every labelling of dB**;
identifications on `dB` merely specialise that identity. For 2-3 this is (TV-BE). For 1-4 (new vertex m, labels alpha, beta, gamma, delta on
ma, mb, mc, md): (TV-BE) with apexes d, m over abc sums out delta to `tau[abcd] tau[abcm]`. There remains
`tau[abcd] D^-2 sum w_alpha^2 w_beta^2 w_gamma^2 tau[abcm]^2`, and `w^2 w^2 w^2 tau[abcm]^2 = d_alpha d_beta d_gamma {..}^2` (the face sum
ab+ac+bc is even), so the factor is 1 by (I); if `abc` is inadmissible both sides are 0. ∎

**Star moves on interior simplices.** Let T be a dimensionally homogeneous 3-dimensional simplicial complex with a subcomplex K such that
every triangle not in K lies in exactly two tetrahedra and every edge not in K has a circle as link (for example a triangulated compact PL
3-manifold with boundary K, or any triangulation of `|D^|` as in the Corollary of 3.3). In `Z(T)` the cells of K count as boundary (weights `D^-1`, `v`),
all others as interior (`D^-2`, `v^2`). Let E be a simplex of T **not in K**, and `sigma_E T` the star subdivision. Then `Z(T) = Z(sigma_E T)`, with the same boundary labels. The vertices of E, and simplices of the
link of E, may well lie in K; only E itself may not.

* E a vertex: `sigma_E T` is T with the vertex renamed.
* E a tetrahedron: `sigma_E T` is obtained by one 1-4 move.
* E a triangle abc, in the two tetrahedra abcN, abcS (N != S): a 1-4 move on abcN with new vertex O, then a 2-3 move across abc, between Oabc and
  abcS (Barrett-Westbury, Trans. Amer. Math. Soc. 348 (1996), proof of Theorem 4.6, p. 4013; Lemma 4.8 in arXiv:hep-th/9311155; stated there for closed
  manifolds, the move is local).
* E an edge uw, in the tetrahedra `uw p_i p_{i+1}` (i mod n, n >= 3; for n = 2, which occurs only in Delta-complexes, see below): a 1-4 move on `uw p_0 p_1` with new vertex m; then for j = 1, ..., n-2 a 2-3
  move across `uw p_j`, between `uw m p_j` and `uw p_j p_{j+1}`; then a 3-2 move removing uw from `uw m p_{n-1}`, `uw p_{n-1} p_0`, `uw p_0 m`.
  The result is the 2n tetrahedra `m u p_i p_{i+1}`, `m w p_i p_{i+1}` (Barrett-Westbury, pp. 4013-4014, Lemma 4.9 in the arXiv text; with p tetrahedra, p = our n, the range "j = 2, ..., n" printed
  there should end at p-1, as their own count of 2p+1 tetrahedra shows).

**The edge move with n = 2** (needed in step 2 of 3.4; review r2, G1). In a Delta-complex an interior edge uw may lie in exactly two
tetrahedra, `T = uw p_0 p_1` and `T' = uw p_1 p_0` (abstract vertex names; `p_0`, `p_1` may be the same vertex of the complex). The sequence
above then has no 2-3 move. The 1-4 move on T with new vertex m gives `m w p_0 p_1`, `m u p_0 p_1`, `uw m p_1`, `uw p_0 m`. The edge uw now lies
in exactly the three distinct tetrahedra `uw m p_1`, `uw p_1 p_0` (= T'), `uw p_0 m`, with link cycle m, p_1, p_0, so the 3-2 move applies and
replaces them by `m u p_1 p_0`, `m w p_1 p_0`. The result is the 2n = 4 tetrahedra `m u p_i p_{i+1}`, `m w p_i p_{i+1}`, i = 0, 1 (the two
triangles `m p_i p_{i+1}` are different cells with the same vertex names). The 3-2 move is the inverse of 2-3, so `Z` is preserved by (TV-BE)
and (I), as before.

Each step is a move of 3.2 on a Delta-complex. *Weights* (all n >= 2; for n = 2 the new edges are mu, mw, mp_0, mp_1, all from the 1-4 move). A cell carries `D^-1` or `v` if it lies in `dM` and `D^-2` or `v^2` if it does not, and
the moves leave `dM` as it is. So cells on the boundary of the ball being replaced keep their weights and labels, whether or not they lie in
`dM`. Cells inside the ball lie inside M: they carry `D^-2`, `v^2` and are summed, as in the identities of 3.2. Every edge created contains the
new vertex (O or m), so no new edge joins two boundary vertices; the only edge destroyed is E = uw, which is interior and was summed with `v^2`.
The new vertex gets `D^-2` (from the 1-4 move). ∎

### 3.3 Boundary layers are real isometries

Attach a tetrahedron t to D along one boundary triangle (a 1-3 move on the surface N = dD) or along the two triangles at a boundary edge e
(a 2-2 move; the two triangles distinct). Directly from the definition, `Z(D ∪ t) = Phi Z(D)` with

    1-3 on a triangle (a,b,c), new edges p,q,r:   Phi[(x,pqr), x] = D^-1 v_p v_q v_r tau = (-1)^{(a+b+c)/2} D^-1 sqrt(d_p d_q d_r) {abc;pqr},
    2-2, old diagonal e, new f, outer a,b,c,d:    Phi[(x,f), (x,e)] = v_e v_f tau        = (-1)^{(a+b+c+d)/2} sqrt(d_e d_f) {6j}.

(The old edge e acquires its second factor v_e and is summed; in the 1-3 case the triangle becomes interior and carries no weight.) Both are
real, and `Phi^T Phi = 1` on H(N): by (I), resp. by (O). Phi depends only on the surface move, not on D.

**Lemma C** (2026-12-26; replaces PL collar absorption; reviewed, PL-INPUTS-r1). Let D be a Delta-complex structure on a compact PL 3-manifold M, and
D^ the result of attaching finitely many tetrahedra one after another, each along one boundary triangle or along the two distinct boundary
triangles at a boundary edge. Then |D^| is a dimensionally homogeneous polyhedron, and every point off its boundary surface K has a neighbourhood PL
homeomorphic to a 3-ball in which it is interior.

*Proof.* At every stage keep the invariant: (i) the points off the boundary have ball neighbourhoods; (ii) for every boundary edge, the tetrahedron
corners around it form a chain (an arc) from one boundary triangle to another (counted as sides of triangles). Both hold for D. Attach t. It meets
the old complex only in its boundary, so old points off the boundary keep their neighbourhoods, and points inside t are clear. No vertex leaves the
boundary, because 1-3 and 2-2 moves remove none. The points that do leave the boundary are therefore: points of an open triangle now covered, which
have a half-ball on each side; and, in the 2-2 case, points of the open edge e. The chain at e runs between the two triangles covered, and t adds
one corner joining its ends, so the link of e is a circle and its points have ball neighbourhoods. This is (i). For (ii): a new edge lies on t
alone, between two new boundary triangles, so its chain has length one; an old boundary edge that stays on the boundary has its chain
lengthened at the end or ends where t was attached. ∎

**Corollary.** Let T be *any* triangulation of |D^| in which K is a subcomplex, and E a simplex of T not in K. Then E lies in exactly two tetrahedra
if it is a triangle, and has a circle as link if it is an edge. *Proof.* The open simplex E misses |K|, as K is a subcomplex, so its points have
local homology that of R^3. For a triangle this gives two tetrahedra. For an edge, the link is a graph all of whose vertices have degree 2 (by the case
of triangles), and it is connected, by the local homology in degree 2. ∎ These are the only properties of the ambient space used by "Star moves on interior
simplices" (3.2). So Theorem B needs no homeomorphism between |D^| and M.

### 3.4 The theorem

**The boundary layers.** For a Delta surface N, `sd N` is obtained by: a 1-3 move in every triangle; then, for every edge e of N, a 1-3 move in
**one** of the two triangles now lying on e, followed by the 2-2 move removing e. *Proof.* After the first step the two triangles on e are
distinct (also if both came from one triangle of N): `(x y c)` and `(x y c')`, where x, y are the ends of e (possibly equal) and c, c' the new
vertices. The 1-3 move in `(x y c)` with new vertex m gives `(x y m)`, `(x c m)`, `(y c m)`; e now lies on `(x y m)` and `(x y c')`, and the 2-2
move replaces them by `(x m c')`, `(y m c')`. The four triangles around m are those of `sd N` around the midpoint of e, and the operations for
different edges involve disjoint triangles. ∎ (`Surface.barycentric`; test: (V, E, F) = (V+E+F, 2E+6F, 6F) and isomorphism with `sd N`.)

**Theorem B.** Let D1, D2 be Delta-complex structures on a compact PL 3-manifold M inducing the same structure N on `dM` (same identification
on the boundary). At every k for which (O), the tetrahedral symmetry of tau and (TV-BE) hold, and given (RA) and (SM), `Z(D1) = Z(D2)`. No
condition (S), no orientability.

*Proof.*

**Step 1: layers.** Let W be the tetrahedra of the 1-3 and 2-2 attachments performing `sd` twice on N, and `D^_i = D_i ∪ W`. W and the way it
is attached depend only on N. The boundary of `D^_i` is `K`, a copy of `sd^2 N` (a triangulation, Lemma 0), and `Z(D^_i) = Phi Z(D_i)` with the
**same** real isometry Phi (3.3). Moreover N, now a surface inside `D^_i`, meets K **only in the vertices of N**: every triangle of N has been
covered by a 1-3 attachment and every edge of N removed by a 2-2 attachment.

**Step 2: subdivision.** Let `E_i` be obtained from `D^_i` by the barycentric subdivision of the cells not in K, done twice. By Lemma 0 it is
a triangulation of `|D^_i| = M ∪ W` with boundary K (that this is again M is not needed: Lemma C). It is reached by star moves on interior cells in decreasing dimension (all
tetrahedra, then triangles, then edges), which are the sequences of 3.2; for these cells of a Delta-complex the tetrahedra involved are distinct
at the stage where they are used. An interior edge of degree d in `D^_i` has degree 2d once all tetrahedra and triangles have been starred, so
an edge of degree 1 (folded tetrahedra have them) gives n = 2, and n = 1 never occurs at an edge move; the edge sequence of 3.2 then has no 2-3 move and is valid as it stands. So
`Z(E_i) = Z(D^_i)`. Since the subdivision is defined cell by cell, `E_i = X_i ∪_S C`, where `X_i` is a
subdivision of `D_i`, C is a subdivision of W and `S = X_i ∩ C` is a subdivision of N, with **C and S the same for i = 1, 2**; and `S ∩ K`
consists of vertices.

**Step 3: comparison.** `E_1` and `E_2` are abstract triangulations; (RA) needs two triangulations of one set. Since D1, D2 induce the same
structure on `dM`, there is a PL homeomorphism `f: |D_1| -> |D_2|` (compose the two homeomorphisms with M) which is the identity on `|N|`. By
(SM) there are subdivisions `J_i` of `X_i` such that `f: J_1 -> J_2` is a simplicial isomorphism. As f is the identity on `|S| = |N|`, `J_1` and
`J_2` induce the same subdivision S' of S. Now subdivide C so that it induces S' on S and is unchanged on K: take S' on S and K on K (they agree
on `S ∩ K`, which consists of vertices), then go up the skeleta of C, replacing each simplex not in `S ∪ K` by the cone from its barycentre over
its already subdivided boundary. Call the result C'. Then `L_i = J_i ∪_{S'} C'` is a subdivision of `E_i` with boundary K, and `f ∪ id` is a
simplicial isomorphism `L_1 -> L_2` which is the identity on K. Hence `Z(L_1) = Z(L_2)`.

Finally `E_i` and `L_i` are two triangulations of the one set `|E_i|` which coincide on `Q = |K| = d|E_i|`. By (RA) they are related by star
subdivisions on simplices not in K, and their inverses, so `Z(E_i) = Z(L_i)` by 3.2 ("star moves"; its hypotheses on links hold in every
triangulation of `|E_i|` by the Corollary in 3.3; an inverse move needs nothing more, the
statement being an equality).

Altogether `Phi Z(D1) = Z(E_1) = Z(L_1) = Z(L_2) = Z(E_2) = Phi Z(D2)`, and `Phi^T Phi = 1` gives `Z(D1) = Z(D2)`. ∎

(The layers do two jobs: they make the boundary simplicial, and they push N into the interior, so that `J_i` may subdivide it without touching
the boundary.)

### 3.5 Consequences

1. **Gluing** holds for any Delta-complexes by inspection of the definition: the two factors `D^-1` (resp. `v`) on a glued boundary vertex
   (resp. edge) give `D^-2` (resp. `v^2`), and the glued labels are summed.
2. **Projector, singular boundary included.** For a closed Delta surface N (e.g. `T_min`) let `A_N = Z(C)`, C any Delta structure on `N x I`
   with N on both ends, **the two ends being identified with N by the identity**, that is by `x -> (x,0)` and `x -> (x,1)`. This cannot be
   dropped: an identification of an end with N that is not isotopic to the identity need not give `A_N` (mapping cylinder). For example, on the
   torus, a Dehn twist at the upper end gives another operator. (An automorphism isotopic to the identity, such as a translation of a lattice torus,
   does give `A_N`: review r3, E1.) (Dehn twist: numerically, review r2, `Math/reviews/checks/singular-r2/mcg.py` on PR #73; not reproduced in this note's code). One such C exists even if the triangles of N carry no compatible vertex order: in each prism (triangle) x I, cone every square
   face from its centre, then cone the boundary of the prism from its centre (the subdivision of a square does not depend on the direction of its
   edge). By Theorem B it does not depend on C, and by gluing and Theorem B `A_N^2 = A_N` (`C ∪_N C` is another such C).
3. **Reduction to a triangulation.** For K obtained from N by 1-3 and 2-2 moves, `A_K = Phi A_N Phi^T` (glue the layers to both ends and apply
   Theorem B; that the result is a structure on `K x I` with identity ends is shown in `torus-rank.md` Step 3). Hence `A_N = Phi^T A_K Phi`, `rank A_N = rank A_K`, `trace A_N = trace A_K`. With K = `sd^2 N` simplicial (3.4): **the rank of
   the projector of a singular surface equals that of a triangulation of it**.
4. **Independence of the surface.** A triangulation of the torus here means one of a polyhedron PL homeomorphic to T^2 (as in `torus-rank.md` Section 0);
   any two are then PL homeomorphic, hence related by the two-dimensional Pachner moves
   1-3, 2-2, 3-1 and simplicial isomorphisms (Lickorish, arXiv:math/9911256, Theorem 5.9 and the moves shown after Definition 2.3, read). 1-3 and
   2-2 preserve `rank A` by 3, 3-1 is the inverse of 1-3, and an isomorphism only relabels. With 3, `rank A_N` is the same for every Delta
   structure N on the torus.
5. **D-003.** By Theorem I of `projector-identification.md` (algebraic; singular complexes included), `P_T = G A_T G` for T connected, closed,
   orientable with (b). So `P_T` is a projector for `T_min` and every lattice, with a rank independent of T (by 4). This needs neither (C1) nor any topological statement about singular complexes.
6. **Tents.** For the lattices with a side equal to 2 (where the stack exists), `A(M_stack) = A_T` by Theorem B (both are Delta structures on
   `T x I` fibred over T, with both ends identified with T by the projection), so Proposition IV gives `prod_v P_v = E A_T E`.

What this does **not** touch: the value `(k+1)^2 = rank A_K` still rests on the identification of `A_K` for a triangulation with the
categorical `Z_TV`, hence on (C1), and on BK10 Thm 4.4(4) (M-004) as published.

### 3.6 What Turaev and Viro already prove, and what Theorem B adds

For **triangulations** the statements are theirs. Their initial data (p. 867) are a symmetric symbol (1), weights `w_i`, `w`, and the conditions
(*) orthogonality, (**) Biedenharn-Elliott and (***) `w^2 = w_j^-2 sum_{(j,k,l) admissible} w_k^2 w_l^2` (pp. 867-868). The data of 3.1 are
such data: `w_n = v_n`, `w = D`, and (***) is (FUS), since the parities give `w_j^-2 sum w_k^2 w_l^2 = d_j^-1 sum d_k d_l = D^2`. Their weighting
(5), p. 870, is the Z of 3.1.

* **Theorem 1.4.A** (p. 870; proof in 5.2, p. 883): all extensions to M of a triangulation of `dM` give the same state sum, for every admissible
  colouring of `dM`. This is Theorem B for D1, D2 triangulations. Their proof reduces by the relative Alexander theorem (cited there as "3.2.B",
  evidently 3.2.A) to star moves, and handles these on the dual 2-polyhedra (3.4, 4.4), partly by figures; 3.2 above does it by face moves.
* **What Theorem B adds:** D1 and D2 may be singular, *boundary included*. Steps 1 and 2 of 3.4 are what achieve this; Step 3 is
  used rather than 1.4.A, because 1.4.A speaks of triangulations of M, and that `|E_i|` is again M (collar absorption) is not proved here.
* **Gluing and idempotence.** `Phi_{W2 o W1} = Phi_{W2} o Phi_{W1}` is their Theorem 2.2.A (p. 871), and section 2.3 (same page) uses it with
  invariance for the unit cobordism `F x [0,1]`, ends `x -> (x,0)`, `(x,1)`, to get an idempotent `Phi_{id_F}` and the module `Q(F)` for a
  triangulated closed surface F. So `A_N = Phi_{id_N}` and `A_N^2 = A_N` are theirs when N is a triangulation; 3.5 extends them to singular N.

## 4. The other routes considered

* **Turaev-Viro A.2.5, singular triangulations** (pp. 900-902). Corollary A.2.5.A (p. 901): two singular triangulations of a compact 3-manifold
  with the same number of vertices are related by the moves dual to `M^{+-1}`, `L^{+-1}`; with the star move along a 3-simplex, any two are. It is
  deduced from the Matveev-Piergallini theorem for spines (6.2.B), and **nothing is said about keeping a boundary triangulation fixed**. It is
  therefore not a substitute for Theorem B where there is boundary, which is the case (C2) needs (`T x I`); it was not used.
* **Turaev-Viro 6.4, collar skeletons** (pp. 886-887). This one is relative. For a simple graph Gamma in `dM`, any two *collar* spines of
  (M, Gamma) are related by `M^{+-1}`, `L^{+-1}` (Theorem 6.4.B), and any two collar 2-skeletons by `M`, `L`, `B` and inverses (Corollary 6.4.C),
  all of which preserve the state sum with fixed boundary colouring (Lemmas 4.4.A-C). The paper does not say which singular triangulations are
  dual to collar skeletons. The following sketch suggests that enough of them are; it is **new, not reviewed, and nothing here rests on it**.
  Let D have boundary structure N, Gamma the dual graph of N, and `D' = sd_N D` (every cell not in `dM` subdivided once; `Z(D') = Z(D)` by the
  star moves of 3.2). Every simplex of D' is the join of a face in `dM` (possibly empty) and a face with all vertices inside M. Hence the dual
  cells of the interior edges form a closed simple polyhedron X (an interior triangle has at most one boundary edge), the complement of X is a
  collar of `dM` and balls about the interior vertices, and the dual cells of the boundary edges form `Gamma x I` attached to X. So the dual
  2-skeleton of D' would be a collar 2-skeleton of (M, Gamma), and 6.4.C with 4.4 would give Theorem B with singular boundary directly, without
  boundary layers, (SM) or Step 3. What it would rest on: the sketch just given; the proof of 6.4.B, which is brief (the families of immersions
  and the moves at their exceptional parameters are asserted rather than checked) and uses Matveev-Piergallini (not read); 6.4.C, stated without
  a separate proof. It is weaker as evidence than Section 3 at present, but is a candidate second route.

* **Barrett-Westbury Def. 4.10 / Thm 5.1** (PDF text: Section 4 and the start of Section 5). Their "singular manifolds" are closed. They are
  characterised there as face pairings of tetrahedra, but the proof of Thm 5.1 works with a "closed simplicial manifold", and no version with
  boundary is stated beyond the local equality on p. 21. So it does not cover `T x I`, and it was not used.
* **Algebraic route**: it is Theorem B (layers built from 1-3 and 2-2 moves as isometries), with interior moves and (RA) for the part that is
  not boundary.

## 5. Computational checks (`results/singular_complexes.json`; floating point; no part of the proofs except the shelling)

* **Theorem A.** A separate implementation performs the moves of Lemma A on `sd D` and asserts at every move the hypotheses of M1-M3
  (regularity, adjacency, the open-book condition), that the merged cell has the Euler characteristic of a ball, and at the end that the cells
  are exactly those of D: `sd D -> D` and `sd^2 D -> sd D` for D = `T_min` staircase, `sd D -> D` for the staircases `T_{1x1}, T_{1x2},
  T_{2x2}, T_{2x3}` and tent stacks `T_{2x2}, T_{2x3}`. Negative control: on the one-tetrahedron S^3 this order of moves is refused at M1.
* **Theorem B, interior.** `T_min` staircase, 6 -> 104 tetrahedra by 1-4, 2-3, 3-2 moves only, the manifold conditions checked after every
  move; `Z` unchanged at k = 1, 2 on 9 boundary entries (boundary `T_min` stays singular). Control: with the plain 6j the value changes.
* **Theorem B, single star moves.** On the `T_min` staircase (10 interior triangles, 4 interior edges, degrees 4 and 6) and on a staircase over
  a 7-vertex torus (70 and 28, degrees 4, 5, 6; simplicial, and the result is compared tetrahedron by tetrahedron with the star subdivision),
  each interior triangle and edge is star-subdivided on its own by the sequences of 3.2, with the manifold conditions checked after every move.
  All vertices lie on the boundary. `Z` is unchanged on 16 boundary entries, k = 1, 2, to 1e-10 of the largest entry. Control: with the plain 6j,
  some triangle move and some edge move change `Z`.
* **Theorem B, edge move with n = 2** (review r2, G1). D = one tetrahedron with face 0 glued to face 1 (a ball). After the 1-4 move and the
  triangle star its edge of degree 1 has degree 2; that edge alone is starred (1-4, then 3-2; 8 -> 10 tetrahedra, manifold conditions checked).
  `Z` is unchanged on every labelling of the 3 boundary edges, k = 1, 2, to 1e-10 of the largest entry. Negative control: with the plain 6j the
  same move changes `Z`.
* **Theorem B, barycentric layers.** `T_min -> sd T_min` by the layers of 3.4: (V, E, F) = (6, 18, 12), `Phi^T Phi = 1`, and 16 entries of the
  staircase on `sd T_min` agree with `Phi A_{Tmin} Phi^T`, k = 1, 2. (Tests compare the surface with `sd N` for `T_min`, two further tori, the
  tetrahedron and a two-triangle sphere violating (S); the first draft's sequence is a failing control.)
* **One-vertex S^3** (violates (S)): `Z = 1/D^2` before and after one interior subdivision (k = 1, 2); two rounds give a triangulation
  (combinatorial check).
* **Theorem B, layers.** 28 surface moves take `T_min` to the 7-vertex triangulated torus K (simplicial). `Phi^T Phi = 1`. At k = 1 the whole
  256 x 256 matrix `A_K`, computed from a staircase built on K alone, equals `Phi A_{Tmin} Phi^T`, is idempotent and has trace 4 (the layered
  complex is compared on 32 rows). At k = 2 a sample: 4 rows x 8 entries of the staircase on K, 1 row of the layered complex, and vanishing of
  sampled diagonal entries outside the image of Phi. Control: without the factor D^-1, `Phi` is not an isometry. Two interior subdivisions of
  the layered complex give a triangulation (combinatorial check only).

## 6. Open / not shown

* The wording fixes after round 3 are not re-reviewed.
* (RA) is cited; its statement and proof were read, and the theorems it rests on, for simplices, in Alexander 1930 (3.1). Review r3 sketches a replacement
  resting on Lickorish, arXiv:math/9911256, Theorems 3.6 and 4.5, instead; it is not independently reviewed and not used here.
* The collar-skeleton route of Section 4 is a sketch.
* The identities at level k: computer-assisted for k <= 17; for all k through `BE-specialisation.md` (a reviewed draft resting on Sears' theorem), if the
  author accepts it (3.1, "The level").
* (C1) is untouched, so the categorical amplitude of BK10 is still not identified with (E1) here.
* Whether Lemma A holds without (S) is not settled here (not needed for (C2)).
* The proof of BK10 Lemma 3.5 for general polytope decompositions (non-simplicial cells) is not supplied; only Delta-complexes are treated.
* The numerics reach k = 2 only; no state sum was evaluated on a twice-subdivided complex.

## 7. Proposed consequences (author to decide)

* Per review r2, (C2) can be recorded as closed in draft for the (E1) sum on the strength of Theorem B (not of Theorem A), under the conditions
  listed at the head of this note. Edits that `projector-identification.md` would need, none made here: status line ("(C1), (C2) are open");
  Section 0 item 3 and item 4 ("and, for singular complexes, (C2)"); the sentence of Section 4 "conditionally on (C1), (C2)"; the end of
  Proposition III ("That reachability has not been shown here", and the BW sentences, to be replaced by a pointer to Theorem B); the two "(C1),
  (C2)" clauses after Proposition IV; Section 6 ("also on (C2)", and "same conditions (C1), (C2)" at its end); the (C2) row of the table in
  Section 7; the paragraph of Section 7 on what is not derived; Section 8.
* `M-005-commuting-tents.md` and `DEVIATIONS.md` D-010 (singularity of `T_min`) could cite this note.
* No change of evidence class is proposed on the strength of this note alone.

## 8. Reproduction

    export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
    PYTHONPATH=src python scripts/verify_singular_complexes.py configs/singular_complexes.json results/singular_complexes.json  # about 5 min, < 2.5 GB
    PYTHONPATH=src python -m pytest -q tests/test_singular_complexes.py                                                         # seconds

## Changes after review r1 (2026-12-25)

| finding | change |
|---|---|
| E1 (surface moves did not give `sd N`) | 3.4 "The boundary layers": corrected sequence, with proof; `Surface.barycentric` corrected; tests on (V, E, F), isomorphism with `sd N` and a failing control; new check with Phi for `sd T_min`. |
| E2 ("(S) cannot be dropped") | Claim removed; Section 2 "About (S)". |
| G1 (Theorem A alone does not close (C2)) | Header, Section 2 and Section 7: closure would rest on Theorem B; A verifies a hypothesis only. |
| G2 ((RP) not what Casali is reported to say) | (RP) removed. (RA) = Turaev-Viro 3.2.A, with star moves proved in 3.2. The reviewer's proposed direct application to two abstract triangulations was not adopted as it stood: **new**, not reviewed, Step 3 of 3.4 (common set, via (SM) and the layers). |
| G3 (rank independent of T) | 3.5.4: Pachner in dimension 2, Lickorish Thm 5.9. |
| N1 | Tetrahedral symmetry added to 3.1 and Theorem B. |
| N2 | 3.3: "PL collar absorption". |
| N3 | 3.5.2: coned prisms. |
| N4 | See E1. |

Also new: checks of single star moves on interior triangles and edges, with a control (Section 5).

## Changes after review r2 (2026-12-25)

| finding | change |
|---|---|
| G1 (edge move with n = 2 not covered) | 3.2: case n = 2 stated and proved, with the weights; 3.4 step 2: why it occurs. Section 5 and `degree2_edge_checks`: n = 2 check with a negative control; one test added. |
| N1 (identification of the ends of N x I) | 3.5.2: identity on both ends, with the Dehn-twist caveat; 3.5.6 says the same for the stack. |
| N2 (symmetry "cited for all k") | 3.1: proved for all k (`BE-gauge.md` section 2). |
| N3 (gauge gap for k >= 18) | 3.1 "The level" and Section 6. Added, not asked by the review: what PR #65 would change, subject to the author's decision. |
| N4 (edits missing from Section 7) | Section 7. |
| (SM) "need not be second hand" | 3.1: the three-line argument. |
| Verdict on (C2) | Status paragraph: closed in draft under the listed conditions. |

## Changes after reading Turaev-Viro 1992 (2026-12-25, after review r2; not reviewed)

The article was supplied by the author (it is not committed).

| item | change |
|---|---|
| (RA) | 3.1: from "quoted" to read, statement (p. 873) and proof (pp. 896-897), with what the proof rests on and two implicit steps; Step 3 is still needed. |
| Theorem 1.4.A | New 3.6: it is Theorem B for triangulations; Theorem B adds singular complexes, boundary included. |
| Theorem 2.2.A, section 2.3 | New 3.6: gluing and idempotence are theirs for triangulated surfaces. |
| A.2.5.A, 6.4.B/C | Section 4: A.2.5.A says nothing relative to the boundary; 6.4 is relative, and a sketched (unreviewed) argument would give a second route. |

## Changes after review r3 (2026-12-25)

Verdict accept-with-fixes (wording); no broken step.

| finding | change |
|---|---|
| E1 (converse claim in 3.5.2 false in general) | 3.5.2: restricted to identifications not isotopic to the identity; the example kept. |
| W1 (third implicit step in Turaev-Viro's Appendix 1) | 3.1 (RA). Also: reduction (i) is not needed here. |
| W2 (which head of PR #65 was accepted) | 3.1 "The level"; PR #65 is now merged. |
| n = 1 | 3.4 step 2: never occurs at an edge move. |
| Replacement for Newman and Alexander | Recorded in Section 6 as an unreviewed option. |

## Changes of 2026-12-26 (not reviewed)

The edits proposed in section 7 have been applied to `projector-identification.md`. Condition 3 at the head is also met by `skein-normalisation.md` Theorems B, C (reviewed draft; Masbaum-Vogel and Wenzl) for every k. In 3.5, the closing remark that `(k+1)^2` still rests on (C1) records the position before `skein-normalisation.md` Section 8, which gives the count without (C1) (reviewed draft). No argument of this note is changed.

## Changes of 2026-12-26 (issue #80): PL inputs. Reviewed in PL-INPUTS-r1

Sources supplied by the author: Alexander 1930; Barrett-Westbury 1996 (published); Rado 1925; front matter of Rourke-Sanderson.

* PL collar absorption removed: Lemma C and its Corollary (3.3), used in steps 2 and 3 of 3.4.
* (SM): complete proof in 3.1.
* The two theorems under (RA): located in Alexander 1930 for the case used, triangulations of a simplex.
* Barrett-Westbury: the published text has no Lemmas 4.8, 4.9; the moves are in the proof of Theorem 4.6, pp. 4013-4014.
* Rado 1925, Hilfssatz 2 (p. 111) is existence of triangulations, not uniqueness; not used. Uniqueness is not needed, by the definition of a torus.

## Changes after review PL-INPUTS-r1 (2026-12-26)

Verdict accept with wording fixes; applied, not re-reviewed. G1: 3.6 no longer uses that `|E_i|` is M. G2: "Star moves" (3.2) stated for complexes with the link conditions it uses.
W1: sentence in (SM). (G3 is in `torus-rank.md`, W2 in `projector-identification.md`.)

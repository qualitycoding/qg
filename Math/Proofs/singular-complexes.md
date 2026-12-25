# Singular staircase and tent-stack complexes: open point (C2) of the projector identification (issue #37)

**Status: DRAFT, 2026-12-25. No adversarial review. No evidence class, frozen statement, notation, manuscript or Lean file is changed.**
Subject: (C2) of `projector-identification.md`: do the cited theorems (Balsam-Kirillov, arXiv:1004.1533, Thm 3.4 and 4.4) apply to the staircase
and tent-stack complexes that are not simplicial (`T_min`, lattices with a side <= 2)? Two answers, independent of each other:

* **Theorem A** (Section 2). Every Delta-complex structure on a compact PL 3-manifold (or surface) in which no triangle has two sides on the
  same edge **is** a polytope decomposition in the sense of BK10 Def. 3.1. All complexes of (C2) satisfy the condition. So BK10 Thm 4.4 applies to
  them as stated.
* **Theorem B** (Section 3). For the (E1) state sum (the amplitude with `tau`), relative invariance, gluing, idempotence and independence of the
  rank hold for **arbitrary** Delta-complexes, singular boundary included, by reduction to triangulations. It uses only orthogonality, the 2-3
  identity and the relative Pachner theorem, i.e. what the simplicial case already needs. It does not use (C1), BK10's Def. 3.1, or BK10 Lemma 3.5.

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
tent stack and the surfaces themselves are polytope decompositions, and **BK10 Thm 4.4 (1)-(4) applies to them as stated**.

**(S) cannot be dropped from Lemma A.** For the one-tetrahedron S^3 with face pairings (01) and (23), a triangle has two sides on one edge, and
M1 at its midpoint is not allowed (leaves not distinct). This does not show that such a D is not a polytope decomposition by some other route.

**A remark on BK10's proof of Thm 3.4** (the source of 4.4(2), on manifolds with boundary). Lemma 3.5 states the case where the boundary
decomposition N is a triangulation, for any two polytope decompositions M1, M2 coinciding with N on the boundary, and its proof is one line:
the relative version of Pachner moves [Cas1995]. Casali's theorem is about triangulations; M1, M2 are by definition coarsenings of
triangulations whose boundary may be finer than N (as `sd^2 D` is above). The reduction of M_i to a triangulation by moves fixing `dM` is not
written there. I do not claim that the statement is false. Theorem B supplies what is needed for Delta-complexes without relying on it.

## 3. Theorem B

### 3.1 Conventions and the identities used

`w_n^2 = v_n^2 = (-1)^n d_n`, `v_n = i^n sqrt(d_n)`, `tau = i^{-(sum of the six twice-spins)} {6j} = G` (Lemma 1 of
`projector-identification.md`), totally tetrahedrally symmetric. For a Delta-complex D on a 3-manifold,

    Z(D)(x) = sum_{interior labels} prod_{boundary vertices} D^-1 prod_{interior vertices} D^-2
              prod_{boundary edges} v  prod_{interior edges} v^2  prod_{tetrahedra} tau,          x = labelling of dD.

`Z(D)` lies in H(dD), the span of the labellings of `dD` admissible on every triangle. No orientation or vertex order enters.

Used at level k: **(O)** orthogonality `sum_x d_x d_f {a b x; c d f}{a b x; c d g} = delta_fg`; **(TV-BE)** the 2-3 identity
`tau[abcd] tau[abce] = sum_r w_r^2 tau[abde] tau[bcde] tau[acde]`, for all labels (`BE-gauge.md`); **(FUS)**
`sum_{p,q: N_pq^c = 1} d_p d_q = d_c D^2` (proved, `M-005-commuting-tents.md` section 2). Status: (O) exact for k <= 18 (M-008), (TV-BE) exact
for k <= 17 (`BE-gauge.md`); both cited for all k.

**(RP), cited.** Two triangulations of a compact PL 3-manifold with the same triangulation K of the boundary (the two identifications with M
agreeing on the boundary) are related by bistellar moves 1-4, 4-1, 2-3, 3-2 that leave K unchanged. Source: M. R. Casali, Geom. Dedicata 56
(1995) 257-262. Read only: the abstract (institutional record, unimore.unifind.cineca.it/resource/item/16529) and a partial, garbled extract of
the main theorem (academia.edu/12586294, via WebFetch); not the proof. It is the same citation BK10 Lemma 3.5 uses, in the form used there.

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

### 3.3 Boundary layers are real isometries

Attach a tetrahedron t to D along one boundary triangle (a 1-3 move on the surface N = dD) or along the two triangles at a boundary edge e
(a 2-2 move; the two triangles distinct). Directly from the definition, `Z(D ∪ t) = Phi Z(D)` with

    1-3 on a triangle (a,b,c), new edges p,q,r:   Phi[(x,pqr), x] = D^-1 v_p v_q v_r tau = (-1)^{(a+b+c)/2} D^-1 sqrt(d_p d_q d_r) {abc;pqr},
    2-2, old diagonal e, new f, outer a,b,c,d:    Phi[(x,f), (x,e)] = v_e v_f tau        = (-1)^{(a+b+c+d)/2} sqrt(d_e d_f) {6j}.

(The old edge e acquires its second factor v_e and is summed; in the 1-3 case the triangle becomes interior and carries no weight.) Both are
real, and `Phi^T Phi = 1` on H(N): by (I), resp. by (O). Phi depends only on the surface move, not on D.

Geometrically each attachment is a pinched collar: the tetrahedron is the region between the graphs of two functions `h <= h'` on |N|, equal
outside the open triangle (resp. quadrilateral) concerned. Hence after any sequence W of such moves, `M ∪ W = M ∪ {0 <= t <= h(x)}` is PL
homeomorphic to M (absorb into a collar of `dM` by rescaling `-1 <= t <= h(x)` fibrewise), the new boundary (the graph of h) being identified
with N by projection. This holds although h vanishes at some points (the vertices of N are never lifted).

### 3.4 The theorem

**Theorem B.** Let D1, D2 be Delta-complex structures on a compact PL 3-manifold M inducing the same structure N on `dM` (same identification
on the boundary). At every k for which (O) and (TV-BE) hold, and given (RP), `Z(D1) = Z(D2)`. No condition (S), no orientability.

*Proof.* Let K = `sd^2 N`, a triangulation of `dM` (Lemma 0). `sd` of a surface is a sequence of 1-3 and 2-2 moves: a 1-3 move in every
triangle, then a flip of every old edge (after the first step its two triangles are distinct). Attach the corresponding tetrahedra W to both
D_i: `D^_i = D_i ∪ W` has boundary K, and `Z(D^_i) = Phi Z(D_i)` with the **same** Phi (3.3). Next subdivide the interior of `D^_i`
barycentrically, leaving K alone, using only moves of 3.2:

* each tetrahedron: one 1-4 move (stellar subdivision);
* then each interior triangle of `D^_i`: a 1-4 move in the tetrahedron on one side, then a 2-3 move across the triangle (Barrett-Westbury,
  hep-th/9311155, Lemma 4.8, p. 18); the tetrahedra on the two sides are distinct at this stage;
* then each interior edge, lying in n >= 2 tetrahedra which are now distinct: one 1-4 move, n-2 moves 2-3, one 3-2 move (Barrett-Westbury,
  Lemma 4.9, p. 18; the range "j = 2, ..., n" printed there should end at n-1, as their own count of 2p+1 tetrahedra shows).

Do this twice. By Lemma 0 the result `E_i` is a triangulation, with boundary K, of `M ∪ W = M` (3.3), and `Z(E_i) = Z(D^_i)` (3.2). By (RP)
and 3.2, `Z(E_1) = Z(E_2)`. So `Phi Z(D1) = Phi Z(D2)`, and `Phi^T Phi = 1` gives `Z(D1) = Z(D2)`. ∎

### 3.5 Consequences

1. **Gluing** holds for any Delta-complexes by inspection of the definition: the two factors `D^-1` (resp. `v`) on a glued boundary vertex
   (resp. edge) give `D^-2` (resp. `v^2`), and the glued labels are summed.
2. **Projector, singular boundary included.** For a closed Delta surface N (e.g. `T_min`) let `A_N = Z(C)`, C any Delta structure on `N x I`
   with N on both ends. By Theorem B it does not depend on C, and by gluing and Theorem B `A_N^2 = A_N` (`C ∪_N C` is another such C).
3. **Reduction to a triangulation.** For K obtained from N by 1-3 and 2-2 moves, `A_K = Phi A_N Phi^T` (glue the layers to both ends and apply
   Theorem B). Hence `A_N = Phi^T A_K Phi`, `rank A_N = rank A_K`, `trace A_N = trace A_K`. With K = `sd^2 N` simplicial: **the rank of
   the projector of a singular surface equals that of a triangulation of it**.
4. **D-003.** By Theorem I of `projector-identification.md` (algebraic; singular complexes included), `P_T = G A_T G` for T connected, closed,
   orientable with (b). So `P_T` is a projector for `T_min` and every lattice, with a rank independent of T (that of `A_K` for a simplicial
   torus K). This needs neither (C1) nor any topological statement about singular complexes.
5. **Tents.** For the lattices with a side equal to 2 (where the stack exists), `A(M_stack) = A_T` by Theorem B (both are Delta structures on
   `T x I` fibred over T with the same ends), so Proposition IV gives `prod_v P_v = E A_T E`.

What (C2) does **not** touch: the value `(k+1)^2 = rank A_K` still rests on the identification of `A_K` for a triangulation with the
categorical `Z_TV` (BK10 Thm 4.4(4), M-004), hence on (C1).

## 4. The other routes considered

* **Barrett-Westbury Def. 4.10 / Thm 5.1** (PDF text: Section 4 and the start of Section 5). Their "singular manifolds" are closed. They are
  characterised there as face pairings of tetrahedra, but the proof of Thm 5.1 works with a "closed simplicial manifold", and no version with
  boundary is stated beyond the local equality on p. 21. So it does not cover `T x I`, and it was not used.
* **Algebraic route**: it is Theorem B (layers built from 1-3 and 2-2 moves as isometries), with interior moves and (RP) for the part that is
  not boundary.

## 5. Computational checks (`results/singular_complexes.json`; floating point; no part of the proofs except the shelling)

* **Theorem A.** A separate implementation performs the moves of Lemma A on `sd D` and asserts at every move the hypotheses of M1-M3
  (regularity, adjacency, the open-book condition), that the merged cell has the Euler characteristic of a ball, and at the end that the cells
  are exactly those of D: `sd D -> D` and `sd^2 D -> sd D` for D = `T_min` staircase, `sd D -> D` for the staircases `T_{1x1}, T_{1x2},
  T_{2x2}, T_{2x3}` and tent stacks `T_{2x2}, T_{2x3}`. Negative control: the one-tetrahedron S^3 is refused at M1.
* **Theorem B, interior.** `T_min` staircase, 6 -> 104 tetrahedra by 1-4, 2-3, 3-2 moves only, the manifold conditions checked after every
  move; `Z` unchanged at k = 1, 2 on 9 boundary entries (boundary `T_min` stays singular). Control: with the plain 6j the value changes.
* **One-vertex S^3** (violates (S)): `Z = 1/D^2` before and after one interior subdivision (k = 1, 2); two rounds give a triangulation
  (combinatorial check).
* **Theorem B, layers.** 28 surface moves take `T_min` to the 7-vertex triangulated torus K (simplicial). `Phi^T Phi = 1`. At k = 1 the whole
  256 x 256 matrix `A_K`, computed from a staircase built on K alone, equals `Phi A_{Tmin} Phi^T`, is idempotent and has trace 4 (the layered
  complex is compared on 32 rows). At k = 2 a sample: 4 rows x 8 entries of the staircase on K, 1 row of the layered complex, and vanishing of
  sampled diagonal entries outside the image of Phi. Control: without the factor D^-1, `Phi` is not an isometry. Two interior subdivisions of
  the layered complex give a triangulation (combinatorial check only).

## 6. Open / not shown

* No adversarial review.
* (RP) is cited from an abstract and a partial extract; the exact form stated in 3.1 (in particular that the identification of the boundary is
  preserved) should be checked against Casali's text. It is the only topological input of Theorem B and, I judge, its weakest point.
* (O), (TV-BE): exact only for k <= 18, k <= 17; cited beyond.
* (C1) is untouched, so the categorical amplitude of BK10 is still not identified with (E1) here.
* Lemma A without (S) is open (not needed). The reduction step missing from BK10 Lemma 3.5 for general polytope decompositions (non-simplicial
  cells) is not supplied; only Delta-complexes are treated.
* The numerics reach k = 2 only; no state sum was evaluated on a twice-subdivided complex.

## 7. Proposed consequences (author to decide)

* (C2) can be recorded as closed (draft, pending review). Edits that `projector-identification.md` would need, none made here: status line
  ("(C1), (C2) are open"); Section 0 item 4 and item 3 ("and, for singular complexes, (C2)"); the end of Proposition III ("That reachability has
  not been shown here", and the BW sentences, to be replaced by a pointer to Theorems A and B); Section 6 ("also on (C2)"); the (C2) row of the
  table in Section 7; the paragraph of Section 7 on what is not derived; Section 8.
* `M-005-commuting-tents.md` and `DEVIATIONS.md` D-010 (singularity of `T_min`) could cite this note.
* No change of evidence class is proposed on the strength of this note alone.

## 8. Reproduction

    export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
    PYTHONPATH=src python scripts/verify_singular_complexes.py configs/singular_complexes.json results/singular_complexes.json  # about 4 min, < 2.5 GB
    PYTHONPATH=src python -m pytest -q tests/test_singular_complexes.py                                                         # seconds

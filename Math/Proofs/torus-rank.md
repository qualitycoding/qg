# The rank (k+1)^2 on every triangulated torus, and for the operators of M-005 (issue #80)

**Current status (2026-12-26): merged. The evidence classes that rest on this note were approved by the author (PRs #85, #88, #90) and are listed in `Math/EVIDENCE_LOG.md`. Remarks below such as "draft", "not reviewed" or "nothing is marked proved" are dated history; reviews are in `Math/reviews/`.**

**Status: DRAFT, 2026-12-26, for the author's decision. Reviewed in round 1** (`Math/reviews/TORUS-RANK-r1.md`, PR #84: accept with minor fixes;
"yes" to rank (k+1)^2 for all Delta tori, for P_T on the project's lattices and for the tent product, for every k >= 1, under the inputs of
Section 11). The fixes asked for are applied below and have not been re-reviewed. Nothing here is marked `proved`. It assembles results from reviewed
drafts. No evidence class, frozen statement, notation entry, manuscript sentence or Lean file is changed.

## 0. Result

Let k >= 1. A *Delta torus* N is a Delta-complex structure on the torus: finitely many triangles with ordered or unordered corners, sides glued
in pairs by linear maps, |N| PL homeomorphic to T^2. A *triangulation* is a simplicial one. H(N) has as basis the labellings of the edges of N
by 0..k that are admissible on every triangle; N_H = dim H(N).

1. For **every** Delta torus N (`T_min`, every `torus_lattice(Lx, Ly)` with Lx, Ly >= 1, every triangulated torus) the (E1) operator A_N of the
   cylinder is a real symmetric idempotent with rank = trace = (k+1)^2.
2. For a Delta torus T with ordered triangles, **glued order-preservingly** (the two triangles on an edge give it the same direction), and
   satisfying (b) of Step 5, the D-003 operator P_T is a real symmetric idempotent of rank (k+1)^2,
   and P_T = G A_T G with G diagonal, entries +-1. Both conditions hold for `T_min` and all lattices. Neither can simply be dropped.
3. For a Delta torus T satisfying (H1) (each triangle has three distinct vertices), the tent product Pi = prod_v P_v (D-004) equals E A_T E, E
   diagonal +-1; so it is a real symmetric idempotent of rank (k+1)^2. If T satisfies (H1) and the conditions of item 2, then Pi and P_T agree up to a diagonal +-1
   gauge. This covers all lattices with Lx, Ly >= 2.
4. For T satisfying (H1) and H_loc = sum_v (1 - P_v) with V = number of vertices: spec(H_loc) is contained in {0, ..., V}; 0 is an eigenvalue of
   multiplicity (k+1)^2; the lowest non-zero eigenvalue exists and is an integer in {1, ..., V}. **Its value is not obtained** (X-001).

## 1. Setting

For a Delta-complex D on a compact 3-manifold, with x a labelling of dD (`singular-complexes.md` 3.1; this is DG (E1)):

    Z(D)(x) = sum_{interior labels} prod_{boundary vertices} D^-1 prod_{interior vertices} D^-2
              prod_{boundary edges} v  prod_{interior edges} v^2  prod_{tetrahedra} tau,

with v_n = i^n sqrt(d_n), d_n = [n+1], D^2 = sum d_n^2, tau = i^{-(sum of the six twice-spins)} {6j}.

For a Delta surface N, A_N := Z(C), where C is a Delta structure on |N| x [0,1] whose two ends are copies of N, **identified with N by x -> (x,0)
and x -> (x,1)**; A_N[x,y] has x on the bottom and y on the top. (With other identifications of the ends the operator can differ,
`singular-complexes.md` 3.5.2.)

## 2. The statements used

**(S1)** `skein-normalisation.md` Theorems A, B, C (reviewed draft). For every k >= 1: tau = G is invariant under all 24 symmetries of the
tetrahedron; the 2-3 identity (TV-BE) `tau[abcd] tau[abce] = sum_r w_r^2 tau[abde] tau[bcde] tau[acde]` holds "for every label tuple"; orthogonality
(TV-O) holds for all a, b, c, d, j, j' "with (a,d,j), (b,c,j), (a,d,j'), (b,c,j') level-admissible" (w_n^2 = v_n^2).

**(S2)** `skein-normalisation.md` Theorem E (reviewed draft, rounds 3, 4): "A^2 = A and rank A = trace A = (k+1)^2, for every k >= 1", where A is
"the (E1) matrix (formula (4.1) of `projector-identification.md`) of the staircase `T_min` x I". That staircase is a C for N = `T_min` in the
sense of Section 1, so A = A_{T_min}.

**(S3)** `singular-complexes.md` Theorem B (reviewed draft, rounds 1-3): "Let D1, D2 be Delta-complex structures on a compact PL 3-manifold M
inducing the same structure N on `dM` (same identification on the boundary). At every k for which (O), the tetrahedral symmetry of tau and
(TV-BE) hold, and given (RA) and (SM), `Z(D1) = Z(D2)`. No condition (S), no orientability." By (S1) the condition on k holds for every k >= 1.
(RA) is the relative Alexander theorem, TV92 Theorem 3.2.A, p. 873: "Let P be a dimensionally homogeneous polyhedron and Q its subpolyhedron.
Any two triangulations of P coinciding on Q can be transformed one to another by a sequence of Alexander moves and transformations inverse to
Alexander moves, which do not change the triangulation of Q." (SM): for a PL homeomorphism f there are subdivisions of source and target making
it simplicial (argument in that note, 3.1).

**(S4)** `singular-complexes.md` Lemma 0 (stated there in dimension-independent form): the barycentric subdivision `sd^2 D` of a Delta-complex D
is a triangulation. And its 3.4, "The boundary layers": `sd N` is obtained from a Delta surface N by a 1-3 move in every triangle, then, for every
edge e of N, a 1-3 move in one of the two triangles on e followed by the 2-2 move removing e.

**(S5)** (in the quotations d is the boundary symbol and * the join) W. B. R. Lickorish, *Simplicial moves on complexes and manifolds*, Geom. Topol. Monogr. 2, arXiv:math/9911256. Definition 2.3, p. 302:
"Suppose that A is an r-simplex in an abstract simplicial complex K and that lk(A,K) = dB for some (n-r)-simplex B not in K. The bistellar move
kappa(A,B) consists of changing K by removing A * dB and inserting dA * B." P. 303: "Complexes related by a finite sequence of these bistellar
moves and simplicial isomorphisms are called bistellar equivalent." Theorem 5.9 (p. 315): "Two closed combinatorial n-manifolds are piecewise
linearly homeomorphic if and only if they are bistellar equivalent." **It is a statement about simplicial complexes**, not about Delta-complexes.
For n = 2 the moves are 1-3 (A a triangle), 2-2 (A an edge) and 3-1 (A a vertex).

**(S6)** A triangulated closed surface X is a combinatorial 2-manifold: local homology at a point of an open edge gives two triangles on every edge,
so every vertex link is a graph with all degrees 2, and `H_1(X, X - v) = H~_0(lk v) = 0` makes it connected, a circle. Two triangulations of the torus are PL homeomorphic
**by the definition of a Delta torus in Section 0**, which asks for |N| PL homeomorphic to T^2; for the lattices the homeomorphism is an affine map of the
flat torus. Uniqueness of PL structures on surfaces would be needed only to weaken "PL homeomorphic" to "homeomorphic" in that definition; Alexander,
Ann. of Math. 31 (1930), p. 294, states it for dimension <= 2 without proof ("We know that"), and it is not used.

## 3. Step 1: A_N exists and does not depend on C

Some C exists for every Delta surface N: in each prism (triangle) x I, cone every square face from its centre, then cone the boundary of the
prism from its centre; the subdivision of a square is symmetric, so identified faces match (`singular-complexes.md` 3.5.2). By (S3), with
M = |N| x I and dM = two copies of N, Z(C) is the same for all C. In particular A_N = A_{T_min} of (S2) for N = `T_min`.

## 4. Step 2: A_N is a real symmetric idempotent (every closed Delta surface)

*Idempotent.* Stack two copies of C, identifying the top of one with the bottom of the other. The result C u_N C is a Delta structure on N x [0,2]
with both ends identified with N by the identity. Gluing holds by inspection of the formula (the two factors D^-1, resp. v, on a glued vertex,
resp. edge, give D^-2, resp. v^2, and the glued labels are summed), so Z(C u_N C) = A_N^2. By (S3) it equals A_N.

*Symmetric.* (New.) Z involves no orientation and no vertex order. Keep the complex C and compose its homeomorphism to |N| x I with the
reflection (x,t) -> (x,1-t). This is again a structure as in Section 1, whose bottom is the former top. Its operator has (x,y) entry A_N[y,x], and by
(S3) it is A_N. So A_N[x,y] = A_N[y,x].

*Real.* (New.) Take one term of the state sum with non-zero tetrahedron factors; each face then has even label sum. Each edge of a tetrahedron
lies on two of its faces, so the sum of the six labels of a tetrahedron is the sum over its faces of m_f = (face sum)/2. Summing over tetrahedra,
an interior face is counted twice and a boundary face once, so prod tau contributes the phase (-1)^{sum_int m_f} i^{-sum_bd m_f}. Each boundary
edge is a side of two boundary triangles (dC is a closed surface), so sum_bd m_f = sum_{boundary edges} n_e. The boundary weights v contribute
i^{+ sum_{boundary edges} n_e}, and interior weights v^2 are real. The i-powers cancel and the term is real.

Hence A_N is an orthogonal projector, so rank A_N = trace A_N. This holds also where the D-003 formula is not a projector (Step 5): the two
differ there.

## 5. Step 3: the rank is unchanged by 1-3 and 2-2 moves on N

Let K be obtained from N by a 1-3 move, or by a 2-2 move removing an edge e whose two triangles are distinct. Define Phi : H(N) -> H(K) by
(`singular-complexes.md` 3.3)

    1-3 on a triangle (a,b,c), new edges p,q,r:   Phi[(x,pqr), x] = D^-1 v_p v_q v_r tau(abc;pqr),
    2-2, old diagonal e, new f, outer a,b,c,d:    Phi[(x,f), (x,e)] = v_e v_f tau,

zero on all other pairs. It is Z of one attached tetrahedron: Z(D u t) = Phi Z(D). Phi is real by the face parities, and **Phi^T Phi = 1** on H(N):
in the 1-3 case by identity (I) of `singular-complexes.md` 3.1, `D^-2 sum_{p,q,r} d_p d_q d_r {a b c; p q r}^2 = 1` for admissible (a,b,c), which
rests on (TV-O), symmetry and the fusion identity (FUS); in the 2-2 case by (TV-O).

*Layers as a product region.* Attach the tetrahedron **at both ends** of C. Geometrically: in |N| x R take a PL function h >= 0 on |N|, zero
outside the open triangle (quadrilateral) of the move and positive inside, and add the regions 1 <= t <= 1 + h(x) and -h(x) <= t <= 0. Each is a
PL 3-ball whose boundary is cut like that of a tetrahedron (the old triangle(s) on one side, the new ones on the other). The union
is {-h(x) <= t <= 1 + h(x)}, the region between two PL functions whose difference is at least 1. It is PL homeomorphic to |N| x I by a map that
preserves x and takes the lower graph to level 0, the upper to level 1. (*Argument*, review r1, G1. Let f = -h, g = 1 + h. Triangulate |N| so that f and g are linear
on every simplex, and order its vertices. Over a simplex with vertices u_0 < ... < u_m both the region between the graphs and simplex x I are
prisms whose vertical edges have positive length. Give both the same staircase triangulation and map (u_i, f(u_i)) to (u_i, 0) and (u_i, g(u_i)) to
(u_i, 1), simplicially. This preserves x, and agrees on common faces because the vertex order is global.) Its two boundary graphs are copies of K, identified with |K| = |N| by the
same projection. So the enlarged complex is a Delta structure on |K| x I with identity ends, and by (S3) its Z is A_K. (Because the region has
positive thickness, no collar absorption is needed here; nor, since 2026-12-26, in (S3).) Therefore

    A_K = Phi A_N Phi^T,    and with Phi^T Phi = 1:    A_N = Phi^T A_K Phi.

The first gives rank A_K <= rank A_N, the second rank A_N <= rank A_K. So **rank A_K = rank A_N** (and trace A_K = trace(A_N Phi^T Phi) = trace A_N).
The 2-2 case needs the two triangles on e to be distinct; a 3-1 move is the inverse of a 1-3 move, so the equality holds for it too. A simplicial
isomorphism K -> K' only permutes the basis labellings, so it preserves the rank.

## 6. Step 4: rank A_N = (k+1)^2 for every Delta torus

Let N be a Delta torus. By (S4), `sd^2 N` is reached from N by 1-3 and 2-2 moves, and it is a triangulation K. Likewise `T_min` leads to a
triangulation K0 = `sd^2 T_min`. By Step 3, rank A_N = rank A_K and rank A_{K0} = rank A_{T_min} = (k+1)^2 (S2, Step 1).

K and K0 are triangulated tori, so PL homeomorphic (S6), hence bistellar equivalent (S5): K0 = L_0, L_1, ..., L_m = K, each step a move 1-3, 2-2,
3-1 or a simplicial isomorphism, all complexes simplicial. By Step 3 the rank is the same at every step. Hence rank A_N = (k+1)^2, and by Step 2
A_N is idempotent with trace = rank. **This is item 1.**

*On the choice of homeomorphism.* No map K -> K0 is ever used to compare the operators. Theorem 5.9 is used only for the **existence** of a finite
sequence of moves and relabellings, and each preserves the rank. Which isotopy class the resulting homeomorphism lies in is therefore irrelevant.
(It would matter for the matrix A_N itself: a mapping class acts non-trivially.)

This route does not use TV92 Theorem 1.4.A, Matveev-Piergallini, BK10 or point (C1).

## 7. Step 5: the staircase projector P_T

**(S7)** `projector-identification.md` Theorem I (reviewed draft): "Let T be a closed, connected, orientable surface satisfying (b). Then (a) holds,
and `A = G P_T G` with one diagonal matrix `G = diag(g)`, `g = +-1`". Here A is the (E1) amplitude (4.1) of the staircase of T x I, T a Delta-complex
with ordered triangles `(p,q,r)` and edges `e_pq, e_qr, e_pr` directed accordingly. **(b): each edge is the long edge (corners 0-2) of both of its
triangles or of neither.** (a): every vertex has even degree.

The staircase is a C for N = T, so A = A_T by Step 1. Hence P_T = G A_T G: **real, symmetric, idempotent, rank (k+1)^2** for every Delta torus T
with ordered triangles, glued order-preservingly, satisfying (b). This includes `T_min` and every `torus_lattice(Lx, Ly)`, Lx, Ly >= 1.

**The gluing condition is needed** (review r1, E1). Theorem I supposes it ("directed accordingly"). Without it the diagonals of neighbouring prisms do
not match and the D-003 sum is not the state sum of a complex: exchanging corners 0 and 2 in one triangle of `torus_lattice(2,1)` keeps (b), but gives
max |P^2 - P| = 0.250 at k = 1 and 2.

**Outside (b)** nothing is claimed. `ambient-space-sources.md` Step 3: on `T_min` with one triangle split 1->3 (degrees include 3, so (a) and (b)
fail) P_T is neither symmetric nor idempotent (max |P^2 - P| = 0.250 at k = 1), although A_T is a projector there by item 1. (b) is sufficient,
not necessary: `projector-identification.md` section 4 reports tori with (a) and without (b) on some of which P_T is still a projector.

## 8. Step 6: the tents

Let T be a Delta torus with (H1): every triangle has three distinct vertices.

**(S8)** `M-005-commuting-tents.md` Theorems A, B (reviewed draft). Under (H1) (closed surface): "for every vertex v and all t, u:
Lambda^v_t Lambda^v_u = sum_r N_{tu}^r Lambda^v_r", whence "each P_v is an orthogonal projector"; and "for all vertices v != w and all t, u:
Lambda^v_t Lambda^w_u = Lambda^w_u Lambda^v_t. Hence [P_v, P_w] = 0." Their identities (S), (TV-BE), (TV-O), (FUS) hold for every k >= 1 by (S1).

**(S9)** `projector-identification.md` Propositions II and IV (reviewed draft). With Z_v[x,y] := D^-2 prod_{e at v} v_{x_e} v_{y_e} sum_t v_t^2
prod_{star tetrahedra [v,v',u1,u2]} tau (zero unless y = x off the edges at v), and E(x) = (-1)^{sum_{all edges e of T} floor(x_e/2)}:
"`P_v = E Z_v E` for every v, and therefore `prod_v P_v = E (prod_v Z_v) E`". (The point: the principal root w_n used by D-004 is
(-1)^{floor(n/2)} v_n, and w_t^2 = v_t^2.)

**(a) The stack of tents is a Delta structure on T x I with identity ends.** (Proposition III asserts this; here is the argument.) Order the
vertices v_1, ..., v_V, and let phi_i be the PL function on |T| that is 1 at v_i, 0 at the other vertices and linear on each triangle. It is well
defined because v_i is at most one corner of each triangle. Put h_i = phi_1 + ... + phi_i, so h_0 = 0 and h_V = 1. **Because the three corners of every
triangle are distinct**, over a triangle of the star of v_i the region h_{i-1} <= t <= h_i is exactly one tetrahedron, [v_i, v_i', u1, u2]; over
the whole open star, which is an open disc embedded in |T|, these form the tent ball (its closed star need not be embedded: link edges may be identified). So the V balls fill {0 <= t <= 1} = |T| x I, each ball
attached along the graph of h_{i-1}, identifications of link edges and link vertices being those of T. Over one triangle with corners moved in
the order u1, u2, u3 the three tetrahedra are the prism staircase [u1,u1',u2,u3], [u2,u2',u1',u3], [u3,u3',u1',u2']; the diagonal on each side
face depends only on the two ends of that edge, so adjacent prisms match. The bottom is T and the top is T, both by projection. ∎

**(b) Weights.** Each edge of an intermediate surface is created by one tent (weight v) and consumed by another (weight v), giving v^2; bottom and
top edges occur once; the edges v_i v_i' carry v^2 inside Z_{v_i}; each of the 2V boundary vertices carries D^-1. Hence
Z(stack) = Z_{v_1} ... Z_{v_V}. By (a) and Step 1, Z(stack) = A_T.

So **Pi = prod_v P_v = E A_T E** (any order, by (S8)), a real symmetric idempotent of rank (k+1)^2 by item 1. With the conditions of Step 5 also,
P_T = G A_T G = (G E) Pi (E G). **This is item 3.** Without (H1) there are no tents (`T_min`, lattices with a side 1: `vertex_projectors` raises).

## 9. Step 7: consequence for H_loc through Lemma 2

**(S10)** `Lemma2Commuting.lean`. Hypotheses: `P : Fin V -> Matrix (Fin N) (Fin N) R` with `h_idem : forall v, P v * P v = P v`,
`h_comm : forall v w, Commute (P v) (P w)`, and `H = sum v, (1 - P v)`. No symmetry is assumed. Conclusions: `lemma2_spectrum` (every x in
spectrum of H equals some j : Fin (V+1)); `lemma2_kernel` (H x = 0 iff x is in the image of the `noncommProd` of the P v); `lemma2_gap` (two
eigenvalues x < y differ by some d with 0 < d <= V).

Under (H1) the hypotheses hold by (S8) with N = N_H. Hence spec(H_loc) is in {0, ..., V}, and ker H_loc = im Pi has dimension (k+1)^2. H_loc is
symmetric (Lemma R of the M-005 note), so this is the multiplicity of 0. There is a non-zero eigenvalue because N_H > (k+1)^2: by M-003,
N_H = sum_j S_{0j}^{-F} with F = 2V triangles; with s_j = S_{0j}^2, sum_j s_j = 1, convexity gives sum_j s_j^{-V} >= (k+1)^{V+1}, and V >= 3 by
(H1). So the smallest non-zero eigenvalue is an integer in {1, ..., V}.

**Not obtained:** which integer (X-001 conjectures 2 for k = 1 and 1 for k >= 2), the multiplicities of the excited levels, or which integers in
{0, ..., V} occur.

## 10. Comparison with the frozen rows of `Math/STATEMENTS.md`

| clause | covered here (in draft) | remark |
|---|---|---|
| M-005: P_T real symmetric idempotent of rank (k+1)^2, `T_min` k=2..12 | yes, every k >= 1 | exact operator |
| M-005: the same, `T_{2x1}` k=1,2 and `T_{2x2}` k=1 | yes, every k | |
| M-005: prod P_v, `T_{2x2}` k=1,2,3 and `T_{3x3}` k=1 | yes, every k and every (H1) torus | |
| M-005: agreement up to a diagonal +-1 gauge, `T_{2x2}` k=1 | yes, every k, every torus with (H1), (b) | |
| M-005: optional `T_{2x2}` k=4, `T_{3x2}` k=3 | yes mathematically | the D-006 computations are not thereby run |
| M-005: "within tau_num" | **no** | a claim about computed floating-point matrices; this note is about the exact ones |
| M-004: dim H_TV(T^2) = (k+1)^2, labels L_k | for the (E1) construction: yes | H_TV read as the image of the (E1) cylinder (NOTATION), on any Delta torus |
| M-004: with the target class "cited (TV92/Rob95/BK10)" | **not as such** | this is an argument, not a locator for a published statement of the number |
| M-004: identification of the (E1) sum with other constructions | partly | TV92: for triangulated K, Q(K) = C(K)/Ker Phi_{id_K} (section 2.3, p. 871), Phi_{id_K} = A_K for their Section 7.1 data (`skein-normalisation.md` 8.6, not re-checked here), so dim Q(T^2) = (k+1)^2. BK10: needs `skein-normalisation.md` Theorem D; BK10 Theorem 4.4(2)-(4) is not used |

(`Math/STATEMENTS.md` records the dependency M-005 -> M-004. The argument here does not use M-004.)

## 11. Cited inputs, locators, reading status

(S2) uses one finite comparison of six tetrahedra, now written out as a table in `skein-normalisation.md` 8.5 (formerly by `match_staircase`).

"This note" = read while writing it; "repo" = recorded as read in the named note, not re-read.

| input | locator | status | used in |
|---|---|---|---|
| Lickorish, arXiv:math/9911256 | Def. 2.3 p. 302; p. 303; Theorem 5.9 pp. 303, 315 | read, this note (PDF text); proof not checked | Step 4 |
| Turaev-Viro 1992 | section 2.3 p. 871 (Q(F)); Theorem 3.2.A p. 873 | 2.3 read, this note (PDF text of the author's copy); 3.2.A repo (`singular-complexes.md` 3.1, with its proof) | S3, Section 10 |
| Newman, Alexander (quoted in TV92 A.1.A, A.1.B) | Alexander, Ann. of Math. 31 (1930): pp. 319-320 (for a simplex; outline), Theorem [13:2] p. 313 | read (repo, `singular-complexes.md` 3.1) | under (RA) |
| (SM) | none needed | proved in `singular-complexes.md` 3.1; PL collar absorption no longer used (Lemma C there) | inside (S3) |
| uniqueness of PL structures on surfaces | | **not used** (definition in Section 0) | (S6) |
| Jones-Wenzl, Wenzl recursion | FNWW arXiv:0806.1926, Theorem 2.15 | repo (`skein-normalisation.md`); another agent is replacing this citation | S1, S2 |
| negligible morphisms form an ideal | Chen arXiv:1502.06845, Lemma 5.2.2 | repo; the same | S1, S2 |
| theta and tetrahedron networks | Masbaum-Vogel, Pacific J. Math. 164, Theorems 1, 2, p. 364 | repo | S1, S2 |
| Reidemeister II, III; coloured Hopf link | FNWW (3.5) | repo | S2 |
| Dittrich-Geiller arXiv:1604.05195 | (E1), (3.5) | repo (`projector-identification.md`) | the definition of Z |
| M-003 (Verlinde formula, Ver88) | `M-003.md` | repo; Ver88 cited | Step 7 |
| repo drafts | (S1)-(S4), (S7)-(S9) | reviewed drafts, none `proved` | |
| `Lemma2Commuting.lean` | | formal proof; statements read, this note | Step 7 |

## 12. Numerical check (not part of the argument)

`scripts/check_torus_rank_all.py`, `results/torus_rank_all_check.json`, `tests/test_torus_rank_all.py`. Own 6j symbols and state sum; the
repository's D-003/D-004 functions appear only as objects compared with. The torus N3 = Z^2 / {x + y = 0 mod 3} (3 vertices, degrees 6; not a
`torus_lattice`) and N3s = N3 with one triangle split 1->3 (degrees 7, 7, 7, 3; (H1) holds, (b) fails).

* N3, k = 1, 2, 3 (N_H = 16, 136, 800); N3s, k = 1, 2 (32, 528): A is real, symmetric, idempotent with trace = rank = 4, 9, 16; the two staircase
  orders agree; prod P_v = E A E; ker H_loc has dimension (k+1)^2 and spec(H_loc) is integral. All to 1e-9 or better.
* A_{N3s} = Phi A_{N3} Phi^T and Phi^T Phi = 1, k = 1, 2 (Step 3 for one 1-3 move).
* N3: the D-003 formula equals G A G (k = 1, 2 required; k = 3 recorded); the repository's `cylinder_projector` agrees with it at k = 1.
* Negative controls on N3s: the D-003 formula is not idempotent (error 0.156 at k = 1, 0.024 at k = 2), and the tent product with plain 6j is not
  idempotent. On N3 the plain-6j tent product **is** a projector, so it discriminates nothing there.
* Not checked numerically: a 2-2 move, Step 4's sequence of moves, any k >= 4.

## 13. Open

* No adversarial review of this note. The assembled results are all drafts; (S3) rests on TV92 3.2.A.
* (b) is not characterised as necessary and sufficient for P_T.
* The value of the gap of H_loc (X-001).
* **Proposed evidence-class change (for author decision): none is made here.** If a review accepts this note, the author could consider it as the
  written argument for the rank clauses of M-005 and, for the (E1) model, of M-004.

## Reproduction

    export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
    PYTHONPATH=src python scripts/check_torus_rank_all.py results/torus_rank_all_check.json   # under a minute
    PYTHONPATH=src python -m pytest -q tests/test_torus_rank_all.py

## Changes after review r1 (2026-12-26)

| finding | change |
|---|---|
| E1 (gluings must preserve the corner order) | Items 2 and 3, Step 5, end of Step 6. The lattices and `T_min` are unaffected. `cylinder_projector` docstring: precondition added. |
| G1 (product region) | Argument written into Step 3. |
| N1 (what (H1) is used for) | Step 6(a). |
| N2 (computer comparison in Theorem E) | Section 11. |
| N3 (M-004 not used) | Section 10. |

## Changes of 2026-12-26: PL inputs (reviewed in PL-INPUTS-r1: accept with wording fixes, applied; G3 = the argument in (S6))

(S6), Section 11 and Step 3 follow the changes of the same date in `singular-complexes.md` (Lemma C, (SM), Alexander 1930).

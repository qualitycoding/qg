# M-005: idempotence and commutation of the tent projectors on larger triangulations, and what is known of the rank (draft, issue #17)

**Current status (2026-12-26): merged. The evidence classes that rest on this note were approved by the author (PRs #85, #88, #90) and are listed in `Math/EVIDENCE_LOG.md`. Remarks below such as "draft", "not reviewed" or "nothing is marked proved" are dated history; reviews are in `Math/reviews/`.**

**Status: DRAFT, therefore not `proved`.** Three rounds of adversarial review (issue #39, `Math/reviews/M-005-r1.md`,
`Math/reviews/M-005-r2.md`, `Math/reviews/M-005-r3.md`) returned accept-with-fixes (minor, or wording); all three sets of fixes
are applied here (last three sections), and the round-3 fixes have not been re-reviewed. Nothing here changes the
evidence class of M-005 (numerically-supported); promotion is the author's decision. The k-range and rank statements were brought up to date on 2026-12-26 (not reviewed). Sections 1-5 are an algebraic proof from four local
identities, for part of the frozen statement M-005 only (scope: section 0); section 6 records what is and is not established about the rank;
section 7 relates the result to Levin-Wen and Kirillov and records a negative finding about a naive identification with Levin-Wen.

## 0. Result in one paragraph

Let T be a closed Delta-complex surface in which every triangle has three distinct vertices
(all `torus_lattice(Lx, Ly)` with Lx, Ly >= 2 qualify). For every vertex v put
Lambda^v_t (t = 0..k) for the TV amplitude of the single-label tent (D-004 without the sum over t), so that
P_v = D^{-2} sum_t w_t^2 Lambda^v_t. Then (Theorem A) Lambda^v_t Lambda^v_u = sum_r N_{tu}^r Lambda^v_r, hence P_v is a real symmetric
idempotent; and (Theorem B) Lambda^v_t Lambda^w_u = Lambda^w_u Lambda^v_t for all t, u and all v, w, hence the P_v commute, **on every such T, including the multi-edge
adjacencies of T_{2x2} and T_{3x2}**. The proof uses only the tetrahedral symmetry, the 2-3 identity (Biedenharn-Elliott), the bubble
identity (orthogonality) and the fusion-dimension identity of the repository's q-6j symbols. These are cited in general and verified
**exactly** in Q(2cos(pi/(k+2))) for k <= 12 (BE) and k <= 18 (tetrahedral symmetry and orthogonality); for k <= 12 the argument is
a complete computer-assisted proof within this note. For **every k >= 1**, BE and orthogonality are supplied by the reviewed draft
`BE-specialisation.md` (Theorem B and section 5a; it cites Sears' transformation), so Theorems A and B hold for every k >= 1
resting on that draft and on Sears; `skein-normalisation.md` Theorems B, C (reviewed draft; Masbaum-Vogel, Wenzl) give the same
identities by another route. Tetrahedral symmetry follows for all k from the Racah formula (section 2).

**Scope.** The proof covers **only** the D-004 vertex tents on closed Delta-complex surfaces satisfying (H1) of section 1, and gives
only that they are commuting real symmetric idempotents. It does **not** cover:

* the staircase projector P_T, on any triangulation;
* T_min, T_{Lx x 1} or T_{1 x Ly}, where (H1) fails (for example, each of the four triangles of `torus_lattice(2, 1)` has a
  repeated vertex, and the tent construction `_vertex_star` raises `ValueError`);
* the rank (k+1)^2 (section 6; for lattices with Lx, Ly >= 2 see the note of 2026-12-26 there), or the agreement of the tents with the staircase projector up to a diagonal gauge. That
  agreement cannot hold on all of this class: at odd degree it fails. On the boundary of the tetrahedron and on a triangular
  bipyramid at k = 1, `cylinder_projector` (default, symmetrised output) is not idempotent (max |P_T^2 - P_T| = 0.156 and 0.070,
  trace 0.50) while the tent product is (trace 1), and their entrywise moduli differ, so no diagonal gauge relates them
  (`test_staircase_is_not_gauge_equivalent_to_tents_at_odd_degree`; `review/checks/m005-r3/cyl.out`, PR #63). The agreement
  quoted in section 6 is on degree-6 tori.

M-005 in `Math/STATEMENTS.md` covers, besides tents on T_{2x2} and T_{3x3}, the staircase projector, the rank and the diagonal-gauge
agreement. This note does not itself prove those parts (section 6 records where later reviewed drafts address them), so M-005 as a whole stays numerically-supported (the exact finite cases are listed in
sections 6 and 8).

## 1. Setting

* T: a finite Delta-complex triangulating a closed surface; **(H1)** every triangle has three distinct vertices (so no loop edges
  and `_vertex_star` applies); every edge lies in exactly two triangles. The degree n_v of a vertex is the number of triangles at v,
  which equals the number of edges at v; it may be odd (earlier versions also assumed (H2), every degree even, which no step uses).
  (The two counts agree because, by (H1), every triangle at v has two edges at v, and every edge at v lies in two triangles at v.)
* For a vertex v: `inc(v)` its n edges e_1..e_n, `star(v)` its n triangles D_1..D_n, `link(v)` the edges l_j opposite v in D_j. Each e in
  inc(v) lies in exactly two star triangles; D_j has the two inc-edges e_j, e_{j+1} and the other two vertices h_j, h_{j+1}. Because T triangulates a closed *surface*, the link of v is a single circle, so the indices j
  are cyclic in one cycle. **The proof of Theorem A needs this** (at "all r_j equal one r"). It is not implied by (H1): on two
  two-triangle spheres glued at one vertex (distinct vertices in each triangle, every edge in two triangles; not a surface) P_v at the
  glued vertex is not idempotent (max |P_v^2 - P_v| = 0.25 at k = 2, 0.20 at k = 3; `test_pseudo_surface_breaks_idempotence`).
* Labels n in {0..k} are twice-spins; (a,b,c) is *admissible* iff |a-b| <= c <= a+b, a+b+c even, a+b+c <= 2k; N_{tu}^r = 1 iff (t,u,r)
  admissible, else 0 (the SU(2)_k fusion rule, `SU2k.admissible`). d_n = [n+1], D^2 = sum d_n^2, **w_n^2 = (-1)^n d_n**, w_n = principal root = i^{[n odd]} sqrt(d_n).
* **Tetrahedron symbol.** tau(j1..j6) := i^{-(j1+...+j6)} {j1 j2 j3; j4 j5 j6} (the repository's `tet_phase * sixj`). Columns are pairs of opposite
  edges. By tetrahedral symmetry (M-008 (S); Dittrich-Geiller (3.9b), exact check in PR #31) tau depends only on the labelled tetrahedron: write tau[abcd] for the
  tetrahedron on four points with edge labels given. Faces are the four triads.
* D-004 rewritten. For x, y labellings of T that agree off inc(v), with x_l = y_l for link edges l, and a star triangle D_j with vertices v, h_j, h_{j+1}:
  tau(t, y_{e_j}, x_{e_j}; x_{l_j}, x_{e_{j+1}}, y_{e_{j+1}}) = tau[v, v', h_j, h_{j+1}], the tetrahedron with edges vv' = t, vh = x, v'h = y, h_j h_{j+1} = x_{l_j} (h = h_j or h_{j+1})
  (its opposite pairs are (t,l), (y_{e_j}, x_{e_{j+1}}), (x_{e_j}, y_{e_{j+1}}), as in the six-j). So

  Lambda^v_t(x,y) := prod_{j} tau[v,v',h_j,h_{j+1}] * prod_{e in inc(v)} w_{x_e} w_{y_e},     P_v = D^{-2} sum_t w_t^2 Lambda^v_t     (zero unless y = x off inc(v)).

  Geometrically v' is a second copy of v: P_v is the TV amplitude of the 3-ball join({v v'}, link of v).

## 2. The four local identities (all labels in 0..k; 6j symbols zero on inadmissible data)

* **(S)** tau is invariant under the 24 tetrahedral symmetries. (For all k this follows from the Racah formula: the proof is
  written out in `Math/Proofs/BE-gauge.md` section 2, "(S), for all k" (reviewed draft). Also exact for k <= 18 in PR #31 (M-008);
  source Dittrich-Geiller arXiv:1604.05195 (3.9b), p. 16.)
* **(TV-BE)** (2-3 move). For five points a,b,c,d,e and labels on the nine edges other than de:
  tau[abcd] tau[abce] = sum_r w_r^2 tau[abde] tau[bcde] tau[acde]   (r = label of de).
* **(TV-O)** (bubble). If (a,d,f),(c,b,f),(a,d,g),(c,b,g) are admissible then
  sum_x w_x^2 tau(a,b,x;c,d,f) tau(a,b,x;c,d,g) = delta_fg / w_f^2.
* **(FUS)** sum_{t,u} w_t^2 w_u^2 N_{tu}^r = D^2 w_r^2 for every r.

*Evidence.*
(FUS) is proved here: N_{tu}^r = N_{ru}^t, and for fixed t, r one has sum_u N_{tu}^r d_u = d_t d_r. Indeed with theta = pi/(k+2), d_n sin(theta) = sin((n+1)theta),
2 sin(theta) sum_{u=|t-r|, step 2}^{t+r} sin((u+1)theta) = sum (cos(u theta) - cos((u+2)theta)) = cos((t-r)theta) - cos((t+r+2)theta) = 2 sin((t+1)theta) sin((r+1)theta), which is the claim
when t+r <= k. When t+r > k the range is cut at 2k-t-r; the omitted u+1 run over a set symmetric under n -> 2(k+2)-n, on which sin(n theta) is antisymmetric, so they sum to 0. Then
sum_{t,u} d_t d_u N_{tu}^r = sum_t d_t^2 d_r = D^2 d_r; N_{tu}^r != 0 forces t+u = r mod 2, hence (-1)^{t+u} = (-1)^r. (Also checked exactly, `results/m005_local_identities_exact.json`.)

(TV-O) follows from the Racah orthogonality (M-008 (O); Dittrich-Geiller (3.9c) with (A8)): sum_x d_x d_f {a b x; c d f}{a b x; c d g} = delta_fg. Multiplying by the phases,
i^{-(2(a+b+c+d+x)+f+g)}, with i^{-2x} w_x^2 = i^{-2x} (-1)^x d_x = d_x and (-1)^{a+b+c+d} = 1 (the faces (a,d,f), (c,b,f) force a+d = c+b = f mod 2), gives (TV-O) for f = g with right-hand side (-1)^f / d_f = 1/w_f^2 and, for f != g, f = g mod 2 so the phase is real and the sum vanishes.

(TV-BE) is the Biedenharn-Elliott identity in the TV gauge. The literature form for the repository's symbols is
(BE-R)  sum_x (-1)^{(S9+x)/2} d_x {a b x; c d p}{c d x; e f q}{e f x; b a r} = {q p r; a e d}{q p r; b f c},  S9 = a+b+c+d+e+f+p+q+r (twice-spins),
which is the pentagon of Dittrich-Geiller (3.9f), p. 16, written in 6j form via (A8) (I did not carry out that conversion symbolically; Barrett-Westbury Prop. 5.2 and TV92 (**) state the same identity in other normalisations, not mapped; for the pending written-out conversion see below). (TV-BE) is (BE-R) multiplied by phases:
**Lemma S**: the relative phase (-1)^r i^{S_L - S_R(r)} equals (-1)^{(S9+r)/2} for all label patterns satisfying the face parities. It depends on the labels mod 4 only
and is verified exhaustively over all 4^10 residue patterns (`check_PH` in `scripts/verify_m005_local_exact.py`).

*Status on 2026-12-26.* (BE-R), (TV-BE) and (TV-O) for every k >= 1: `BE-specialisation.md` (reviewed draft, Sears), or `skein-normalisation.md` Theorems B, C (reviewed draft, Masbaum-Vogel and Wenzl).

*As recorded on 2026-12-25:* `Math/Proofs/BE-gauge.md` (issue #38; then an unmerged draft; round 1 read at commit 48dac28,
since revised, head 1f80042 on 2026-12-25) writes out the conversion of
Dittrich-Geiller (3.9f) with (A8) to (BE-R) (its sections 2-3), replaces Lemma S by a hand proof (section 4) and reports the exact check of
(TV-BE) on every label tuple up to k = 17 (section 6). It leaves open one point of citation (its section 5.3): that (3.9f), equivalently
Taylor-Woodward eq. (5), holds for the repository's 6j at level k is cited, not derived. Its round-1 review (draft PR #49) accepts the
conversion and the orbit reduction with minor fixes and did not rerun the full k = 13..17 enumeration; its Lemma G (in the gauge
argument of section 5), false as stated at 48dac28, has been revised, and the round-2 review (`Math/reviews/BE-GAUGE-r2.md`) returned
accept-with-fixes (wording). The exact range verified by this note's own scripts is k <= 12; `BE-gauge.md` section 6 (merged) reports k <= 17.

*Exact verification* (`scripts/verify_m005_local_exact.py`, python-flint, field K_k = Q(2cos(pi/(k+2))), no square roots evaluated: radical parts of the two sides are asserted equal and the K_k coefficients compared):
(TV-BE) for **all** label 9-tuples with k <= 12 (a nonzero term needs six faces, abd, abe, bcd, bce, acd, ace, admissible, so the enumeration runs over exactly the tuples satisfying them; all other tuples give 0 = 0; instance counts per k are in the JSON, 5,770,583 at k = 12), (TV-O) for all admissible data with k <= 18, (FUS) for k <= 18, Lemma S. Negative controls in `tests/test_m005_exact.py` use a wrong weight (d_n^2 in place of w_n^2), which is rejected. There is no
flipped-phase control (an earlier version wrongly said so), and replacing i^{-sum j} by i^{+sum j} could not serve as one: it conjugates
both sides, whose relative phase is +-1 (round-2 review of the BE-gauge note, `Math/reviews/BE-GAUGE-r2.md`, N4).

## 3. Lemmas on a single tent

**Lemma A (locality; proved).** (i) Lambda^v_t(x,y) depends only on x restricted to inc(v) u link(v) and on y restricted to inc(v). (ii) P_v is block diagonal over the labelling of E - inc(v). (iii) The sum over intermediate states y in a product of two tent operators may be taken over **all** y in {0..k}^{inc(v)}, because the faces (y_{e_j}, y_{e_{j+1}}, x_{l_j}) are faces of the tetrahedra, so inadmissible y give zero. (Proof: the six-j symbols involve only the labels listed, and every triangle containing an edge of inc(v) is in star(v).)

**Lemma R (real and symmetric; proved).** Under (H1) every Lambda^v_t(x,y) is real, and Lambda^v_t(x,y) = Lambda^v_t(y,x).
*Proof.* Phases: sum_j S_j = n t + 2 sum_e (x_e+y_e) + sum_j l_j, so the phase of a term is i^{-nt} (-1)^{sum_e(x_e+y_e)} i^{-sum_j l_j} i^{nu(x)+nu(y)}, nu(x) = #{e in inc(v): x_e odd} (from w_n = i^{[n odd]} sqrt(d_n), where d_n > 0 because 0 <= n <= k gives n+1 < k+2). For nonzero terms the faces give (P1) t = x_e + y_e mod 2 for every e in inc(v), and summing the faces (l_j, x_{e_j}, x_{e_{j+1}}) gives (P2) sum_j l_j even. The factor i^{-sum l} = (-1)^{sum l/2} is real by (P2). If t is even, (P1) gives y_e = x_e mod 2, so nu(x)+nu(y) = 2 nu(x) is even, and nt is even; both i^{-nt} and i^{nu(x)+nu(y)} are real. If t is odd, (P1) gives y_e = 1 - x_e mod 2, so nu(y) = n - nu(x) and i^{-nt} i^{nu(x)+nu(y)} = i^{-n(t-1)}, which is real because t-1 is even. Hence the term is real for every degree n. (So "take the real part" in D-004 is vacuous under (H1).) Symmetry: exchanging x and y exchanges columns 2 and 3 of the six-j, a tetrahedral symmetry (S); weights and phases are symmetric. ∎

**Lemma B (non-adjacent tents commute; proved).** If v and w are not joined by an edge, inc(w) is disjoint from inc(v) u link(v) and vice versa, so by Lemma A the two products have the same matrix elements. (Also a special case of Theorem B with no shared triangle.)

## 4. Theorem A (fusion) and idempotence

**Theorem A.** Under (H1), for every vertex v and all t, u: Lambda^v_t Lambda^v_u = sum_r N_{tu}^r Lambda^v_r.

*Proof.* Fix x, z (z = x off inc(v), link labels l_j = x_{l_j} = z_{l_j}); write a_j = x_{e_j}, b_j = y_{e_j}, c_j = z_{e_j}. By Lemma A(iii),
(Lambda_t Lambda_u)(x,z) = sum_{b in {0..k}^n} prod_j [ tau[v,v',h_j,h_{j+1}] tau[v',v'',h_j,h_{j+1}] ] prod_j w_{a_j} w_{b_j}^2 w_{c_j},
the first tetrahedron in D_j having labels (t; a, b; l) and the second (u; b, c; l) (v'' = a third copy of v). In D_j the two tetrahedra share the face (v', h_j, h_{j+1}) (labels b_j, b_{j+1}, l_j) and the five points v, v', v'', h_j, h_{j+1} carry nine labelled edges, the tenth edge vv'' being unlabelled: (TV-BE) applies with (a,b,c) = (v',h_j,h_{j+1}), d = v, e = v'':
tau tau = sum_{r_j} w_{r_j}^2 Xi(r_j; b_j) Y_j(r_j) Xi(r_j; b_{j+1}),
where Xi(r; b) = tau[v,v',v'',h] with vv' = t, v'v'' = u, vv'' = r, vh = a, v'h = b, v''h = c (it depends on a, c of the corresponding vertex h, suppressed) and Y_j(r) = tau[v,v'',h_j,h_{j+1}] has labels (r; a, c; l_j): this is exactly the tent tetrahedron of Lambda_r(x,z) in D_j (by (S)). Substituting,
(Lambda_t Lambda_u)(x,z) = sum_{r_1..r_n} prod_j w_{r_j}^2 Y_j(r_j) prod_j w_{a_j} w_{c_j} prod_j [ sum_{b_j} w_{b_j}^2 Xi(r_{j-1}; b_j) Xi(r_j; b_j) ].
In the bracket the two tetrahedra have the same labels t, u, a_j, c_j, b_j and differ in the edge r opposite b_j (vv'' is opposite v'h_j in tau[v,v',v'',h_j]); their faces containing r are (t,u,r) and (r,a_j,c_j). In the column notation of (TV-O),
Xi(r; b) = tau(t, a_j, b; c_j, u, r): its faces are (t,a_j,b) = vv'h, (t,u,r) = vv'v'', (c_j,a_j,r) = vv''h and (c_j,u,b) = v'v''h. So (TV-O) is applied
with (a,b,x;c,d,f,g) := (t, a_j, b_j; c_j, u, r_{j-1}, r_j) (left-hand names are those of (TV-O)), and gives
sum_b = delta_{r_{j-1} r_j} chi_j(r) / w_r^2, chi_j(r) = [(t,u,r) and (r,a_j,c_j) admissible]. If r_{j-1} != r_j the term vanishes; (r,a_j,c_j) admissible is implied by Y_j(r) != 0 (it is a face of Y_j(r)); so all r_j equal one r, the factors w_r^{2n} from the BE sums cancel the w_r^{-2n} from the n bonds, and
(Lambda_t Lambda_u)(x,z) = sum_r N_{tu}^r prod_j Y_j(r) prod_j w_{a_j} w_{c_j} = sum_r N_{tu}^r Lambda_r(x,z). ∎

**Corollary (idempotence).** P_v = D^{-2} sum_t w_t^2 Lambda_t is real symmetric (Lemma R) and
P_v^2 = D^{-4} sum_r (sum_{t,u} w_t^2 w_u^2 N_{tu}^r) Lambda_r = D^{-4} sum_r D^2 w_r^2 Lambda_r = P_v by (FUS). So each P_v is an orthogonal projector, on every T satisfying (H1) (vertices of odd degree included: checked exactly on the boundary
of the tetrahedron, k = 1, 2, and on T_{2x2} with one triangle split in three, k = 1, `test_exact_tents_odd_degree`; in floating
point on the tetrahedron and a triangular bipyramid, k = 1, 2, 3, `test_odd_degree_vertices_theorems_A_B`).

*Remark (what the proof does and does not discriminate).* The argument is per label t: Theorem A holds for each (t,u), and (FUS) holds with d_t in place of w_t^2 (N != 0 forces t+u = r mod 2). Hence P'_v = D^{-2} sum_t d_t Lambda^v_t is also a commuting family of projectors (checked exactly: `test_sign_of_w_squared_does_not_matter_for_theorems_A_B`; for T_{2x2}, k=1,2 its product also has trace (k+1)^2). So idempotence and commutation are insensitive to the sign (-1)^t in the weight w_t^2 of the sum over t (not to the signs in the edge weights w_n, which enter (TV-BE) and (TV-O)); the quantity that matters is the phase i^{-sum j} (without the phases the BE sign in Lemma S fails; the T-038 control, which omits the phases and also replaces w_x by sqrt(d_x), is not a
projector).

The operators B^s_v := (-1)^s Lambda^v_s satisfy B^s B^t = sum_r N_{st}^r B^r too (N != 0 forces s+t = r mod 2) and P_v = sum_s (d_s/D^2) B^s_v: this is Levin-Wen's relation (C3) with their a_s = d_s / sum d^2 (section 7).

## 5. Theorem B (commutation), including multi-edge adjacency

**Theorem B.** Under (H1), for all vertices v != w and all t, u: Lambda^v_t Lambda^w_u = Lambda^w_u Lambda^v_t. Hence [P_v, P_w] = 0.

*Proof.* Let S = inc(v) n inc(w) (the shared edges, |S| >= 0). A triangle containing both v and w has exactly one v-w edge, so the triangles of star(v) n star(w) are exactly the 2|S| triangles D_s, D'_s (s in S) on the two sides of the shared edges, and no triangle serves two s.
Compare (Lambda^v_t Lambda^w_u)(x,z) = sum_y Lambda^v_t(x,y) Lambda^w_u(y,z) with the other order; z - x is supported on inc(v) u inc(w).

1. *Triangles in only one star.* If D in star(v) does not contain w then its two inc-edges and its link edge are not incident to w, so they are untouched by P_w: its tetrahedron factor is the same function of (x, z) in both orders. Same for w-only triangles. The dichotomy "both vertices / only one" is exhaustive for this purpose: a triangle of star(v) not containing w has its link edge outside inc(w), whereas one containing w has its link edge in inc(w) - inc(v); the latter is a shared triangle, treated in step 2, where that link label is x_q in one order and z_q in the other. Edge weights: w_{x_e} w_{z_e} for e in inc(v) triangle (+) inc(w) symmetric difference in both orders, and w_{x_s} w_{y_s}^2 w_{z_s} for s in S (y_s = the intermediate label) in both orders.
2. *Shared triangles.* For s in S let D_s = (v,w,alpha), D'_s = (v,w,beta) with edges s = vw, p = valpha, q = walpha (p', q' for beta). p is in inc(v) only, q in inc(w) only. The labels of a pair {D_s, D'_s} that enter the remaining factor are x_s, z_s, x_p, z_p, x_q, z_q (and primed): none of the labels summed in the *other* shared edges, and none summed at all except y_s. So the claim is a separate identity for each s:
   (LC) sum_y w_y^2 prod_{D in {D_s, D'_s}} tau[A_D] tau[C_D] = sum_{y'} w_{y'}^2 prod_D tau[C'_D] tau[A'_D],
with, using points v, v', w, w', alpha (and labels t of the v-tent, u of the w-tent) and labels vv' = t, ww' = u, vw = sigma = x_s, v'w' = sigma' = z_s, valpha = p, v'alpha = z_p, walpha = q, w'alpha = z_q:
order (v then w): A = [v,v',w,alpha] (edges t, sigma, p, y, z_p, q) and C = [w,w',v',alpha] (edges u, y, q, sigma', z_q, z_p), with y = v'w;
order (w then v): C' = [w,w',v,alpha] (edges u, sigma, q, y', z_q, p) and A' = [v,v',w',alpha] (edges t, y', p, sigma', z_p, z_q), with y' = vw'.
(One reads these off from D-004: in the second order the link label seen by the v-tent is the already updated z_q, in the first order the link label seen by the w-tent is z_p.)
   *Proof of (LC).* (The label of vw' summed over after (TV-BE) is called m; z_s, z_p, z_q are values of the final labelling z.) A and C share the face (v', w, alpha); apply (TV-BE) with (a,b,c) = (v',w,alpha), d = v, e = w' to the left-hand pair, for D_s and for D'_s:
   tau[A] tau[C] = sum_m w_m^2 tau[E_{y,m}] tau[F_m] tau[G_m],  E_{y,m} = [v,v',w,w'] (edges t, u, sigma, sigma', y, m), F_m = [w,alpha,v,w'] (edges q, sigma, u, p, z_q, m), G_m = [v',alpha,v,w'] (edges z_p, t, sigma', p, z_q, m),
and similarly with m' and the primed points. E depends neither on alpha nor on beta. Hence the left side of (LC) is sum_{m,m'} w_m^2 w_{m'}^2 [tau[F_m] tau[G_m] tau[F'_{m'}] tau[G'_{m'}]] sum_y w_y^2 tau[E_{y,m}] tau[E_{y,m'}].
In E the edges y = v'w and m = vw' are opposite, and the faces containing m, (v,w,w') and (v,v',w'), are faces of F_m and G_m; (TV-O) gives sum_y = delta_{mm'} / w_m^2 whenever the rest is nonzero. The left side becomes sum_m w_m^2 tau[F_m] tau[G_m] tau[F'_m] tau[G'_m]. But F_m = C'_{y'=m} and G_m = A'_{y'=m} (same points, same nine labels), and likewise for beta. This is the right side of (LC). ∎

The proof never assumes |S| = 1, and it does not assume that D_s, D'_s have distinct third vertices or share no further edge: all labels are parameters of an identity that holds for arbitrary labels, so multi-edge adjacency needs no separate treatment.

**Corollary.** For every T with (H1) and every k for which the local identities hold, the family {P_v} is a commuting family of real symmetric idempotents, so Pi = prod_v P_v is an orthogonal projector with rank(Pi) = tr(Pi). In particular Lemma 2's hypothesis (commuting tents) holds for all torus_lattice(Lx, Ly), Lx, Ly >= 2, for every k >= 1, resting on `BE-specialisation.md` (reviewed draft; Sears) for k > 12; tetrahedral symmetry holds for all k (section 2).

## 6. Rank

*(2026-12-26; assembled from reviewed drafts, not itself reviewed.)* For every `torus_lattice(Lx, Ly)` with Lx, Ly >= 2 and every k >= 1, `rank Pi = (k+1)^2`, given: `prod P_v = E A(M_stack) E` (`projector-identification.md` Proposition IV); `A(M_stack) = A`, the staircase operator (`singular-complexes.md` Theorem B and 3.5.6; for triangulations this is Turaev-Viro 1992, Theorem 1.4.A); and `rank A = (k+1)^2` (`skein-normalisation.md` Theorem E with section 8.6 for triangulated tori and `singular-complexes.md` 3.5.3-3.5.4 for the others). Also `P_T = G A G` (Theorem I of the identification note), so `P_T` and `Pi` agree up to a diagonal +-1 gauge on these lattices. Conditions: all of those drafts; the identities at level k (Sears, or Masbaum-Vogel and Wenzl); the relative Alexander theorem and standard PL facts; Masbaum-Vogel, Wenzl, Reidemeister II and III and the Hopf link for Theorem E; for side lengths giving triangulations, Turaev-Viro 1992 and Matveev-Piergallini; Lickorish Theorem 5.9 for the others. Neither (C1) nor M-004 is used. `T_{Lx x 1}` and `T_{1 x Ly}` fail (H1), so there is no tent product there; for their `P_T`, and `T_min`'s, see the update in the identification note. The paragraph below is the position as written before these drafts.

Rank(Pi) = (k+1)^2 is **not** proved here. It reduces to M-004 (dim Z_TV(T^2) = (k+1)^2, whose cited chain is in `M-004-sources.md` (PR #26, merged), still numerically-supported) together with the identification of Pi with the TV cylinder operator Z(T x I): Kirillov arXiv:1106.6033 defines Z_TV(Sigma) as the image of Z(Sigma x I) (Section 4, p. 11, immediately before Theorem 5.1) and proves that there is a canonical isomorphism H^string(Sigma) ≃ Z_TV(Sigma) (Theorem 5.1, p. 11, for closed oriented surfaces; an isomorphism, not an equality) and that the B_p are commuting projectors with image isomorphic to H^string(Sigma) (Theorem 3.9 (1)-(3), p. 9; Theorem 7.3, p. 22, for surfaces with boundary). That Pi equals the TV cylinder operator needs TV invariance relative to the boundary (not verified here); it is supported by the exact/numerical agreement of Pi with the staircase projector up to a +-1 diagonal gauge (`results/m005_staircase_fast.json`, `results/m005_staircase_rows.json`). tr(Pi) = (k+1)^2 is verified exactly for T_{2x2} (k=1,2), T_{3x2} (k=1), T_{3x3} (k=1) in K_k, and numerically for the cases of `results/m005_tents_blocked*.json`.

## 7. Relation to Levin-Wen and Kirillov

Read from the PDFs (arXiv listing versions): Levin-Wen cond-mat/0404617: Eq. (8) (F-symbol axioms: tetrahedral symmetry with the factors v_m v_n / (v_j v_l), v_i = sqrt(d_i) **positive**, and the pentagon), p. 6; Eq. (10) B_p = sum_s a_s B_p^s with a_s = d_s / sum d_i^2, Eq. (13) B_p^s as a product of six F-symbols, Eq. (14) (unitarity) and Sec. IV.B items 1-3, p. 7; Eq. (C2), (C3) B_p^{s2} B_p^{s1} = sum_k delta_{k* s2 s1} B_p^k and the remark that B_p is a projector for a_s = d_s / sum d^2, together with the commutation argument for adjacent plaquettes (Fig. 18), p. 19. Kirillov: Theorem 3.9 (p. 9), Theorem 5.1 (p. 11), Theorem 7.3 (p. 22). Dittrich-Geiller: (3.9a)-(3.9f) p. 16 and (A3)-(A8) (appendix A, p. 58; v_j^2 = (-1)^{2j} d_j is stated in the prose after (A3), which itself defines [n]).

**What is established.** Theorem A says that the single-label tents (-1)^s Lambda^v_s are a representation of the SU(2)_k fusion algebra and P_v is the corresponding Levin-Wen projector with a_s = d_s / D^2; Theorem B is the commutation property of Sec. IV.B item 1 (their Appendix C argument, which is the graphical form of the 2-3 and bubble identities used above). No appeal to Levin-Wen or Kirillov is needed for idempotence or commutation.

**A false identification, recorded so that it is not reintroduced.** An earlier version of this note asserted that the D-004 amplitude equals the product of six F-symbols of Levin-Wen Eq. (13) up to a common diagonal gauge, with F the Dittrich-Geiller symbols (A8). This is **false**. For SU(2) each factor of Eq. (13) with F = (-1)^{i+j+k+l} sqrt(d_m d_n) {ijm;kln} is, up to sign, the same tetrahedron and weight sqrt(d d') as in D-004, so the moduli agree entrywise (<= 6.7e-16) but, for degree 6, the signs combine to (-1)^{n s + sum_e(x_e+y_e) + sum_l x_l} = 1: the operator obtained is exactly the negative-control operator of T-038 (no phase, positive weights), which is **not** idempotent (idempotence error 0.50 for T_{2x2} k=2, 1.0 for T_{3x2} k=1, 0.72 for T_{2x2} k=3), while P_v is; the entrywise sign ratio takes both values in near equal numbers, and a +-1 diagonal gauge G (G^2 = 1) cannot turn a non-idempotent operator into an idempotent one (`scripts/m005_lw_gauge_check.py`, `results/m005_lw_gauge_check.json`). Reason: Levin-Wen's axiom (8) takes v_i = sqrt(d_i) real, whereas the SU(2)_k symbols have v_j^2 = (-1)^{2j} d_j (Dittrich-Geiller, sentence following (A3)), i.e. the Frobenius-Schur twist for half-integer spins that D-010 already flags. The TV phases i^{-sum j} and the edge weights w_x of D-004 are exactly what repairs this. The sign (-1)^t in the weight w_t^2 of the sum over t is **not** needed for that: by the Remark of section 4, d_t in place of w_t^2 also gives commuting projectors. Its role is in matching Levin-Wen's form P_v = sum_s (d_s/D^2) B^s_v with B^s_v = (-1)^s Lambda^v_s. A factor-by-factor identification with Eq. (13) therefore needs an FS-corrected F; it is not needed for any statement above and is **not** carried out.

## 8. Computed evidence for the reductions (not part of the proof)

* `results/m005_local_identities_exact.json`: the local identities in K_k (section 2).
* `results/m005_tents_exact.json` (script `scripts/verify_m005_tents_exact.py`, `src/tvtorus/exact_tents.py`): in the gauge P~_v = G^{-1} P_v G (G a global diagonal matrix with entries sqrt of elements of K_k; checked against `vertex_projectors` to 1e-15) the entries of P~_v and of every single-label Lambda~_t lie in K_k, and the following are verified **exactly**: block-wise idempotence of every P~_v; Theorem A on every block; Theorem B for the listed pairs and every (t,u); [P~_v, P~_w] = 0; tr P_v (rational integer); for N <= 1100 tr(P_0...P_{V-1}) = (k+1)^2 and Pi idempotent. Cases and counts are in the JSON.
* Exact, k = 4 (T_{2x2}, N = 42065): block-wise idempotence of all four P~_v and tr P_v = 3611 (`results/m005_tents_exact_k4.json`); the exact dense class-wise commutators exceed 4 GB at k = 4 and were not run (the proof covers them).
* Floating point, new cases: tents T_{2x2} k = 5 (N = 241472; `results/m005_tents_blocked_k5.json`: idempotence 5.0e-16, commutators 4.3e-17, tr(P_0 P_1 P_2 P_3) = 36 to 1.8e-13); staircase T_{2x1} k = 7, 8 (`results/m005_staircase_fast_k78.json`); rows of the staircase projector of T_{2x2} k = 2, 3 against the tent product (`results/m005_staircase_rows.json`: 12 rows each, 16784 entries compared at k = 3, moduli agree to 7e-18, supports identical, sign ratios consistent with one diagonal +-1 gauge; this is a row sample, not the full matrix). Earlier cases: `results/m005_tents_blocked.json`, `results/m005_staircase_fast.json`.

## 9. Open points for the reviewer

1. *(Closed in reviewed draft on 2026-12-26: `BE-specialisation.md`, resting on Sears, supplies (TV-BE) and (TV-O) for every k >= 1. The text of this point is the earlier position.)* For k > 18 the argument also rests on the cited orthogonality (M-008, exact for k <= 18 only). (S) needs no citation (section 2).
   (TV-BE) for k > 12 rests, within this note, on (BE-R) (cited, conversion from DG (3.9f) not written out) and Lemma S (exhaustive mod-4 check). `Math/Proofs/BE-gauge.md` (merged; section 2) supplies the conversion and an exact check to k = 17.
2. (Closed by review r2: odd-degree vertices need no separate treatment; Lemma R.) `src/tvtorus/exact_tents.py` accepts every
   degree since review r3; the committed result files of section 8 are for even degrees only, and the odd-degree exact checks are
   the small cases of `test_exact_tents_odd_degree`.
3. Rank, section 6: M-004 and the identification Pi = Z(T x I). *(2026-12-26: see the note at the head of section 6.)*
4. Lemma A(iii) and the face bookkeeping in Theorem A / (LC) (which labels are shared, which are summed) are the places where an off-by-one in the combinatorics would hide; the exact checks of section 8 test them on T_{2x2}, T_{3x2}, T_{3x3}.
5. The exact arithmetic (`src/tvtorus/exact_k.py`, `scripts/verify_m005_local_exact.py`), on which "complete computer-assisted proof for k <= 12" rests, was not audited line by line in round 1. The reviewer's independent floating-point code covered (TV-BE) exhaustively for k <= 4 and only by random sampling at k = 5; k = 5..12 rest on the exact run.
6. Page locators: Dittrich-Geiller p. 16 and p. 58 (A3), (A8) could not be checked by the M-005 reviewer (text without page markers, appendix cut off). The Levin-Wen locators, Barrett-Westbury Prop. 5.2 and TV92 (**) were not checked in round 1.
7. Rank and staircase parts of M-005, and T_min, T_{Lx x 1}, T_{1 x Ly}: outside this proof (section 0; for later reviewed drafts see section 6).

## Changes after review r1 (2026-12-24)

| Finding (`Math/reviews/M-005-r1.md`) | Change |
|---|---|
| E1 (section 7 sign remark contradicts section 4) | Section 7 corrected; section 4 Remark now distinguishes the sign in the sum over t from the edge weights. |
| G1 (scope against STATEMENTS M-005) | Scope paragraph in section 0, with the `torus_lattice(2,1)` counterexample; title and section 9 point 7. The review gives the degree there as 4; counted with multiplicity it is 6 (even either way). |
| G2 (TV-BE for k > 12) | Claim kept as conditional; pointers to the pending BE-gauge note (draft PR #47) in sections 2 and 9. No Kirillov-Reshetikhin or Kirillov 6j locator added: not read. |
| G3 (dictionary for (TV-O) in Theorem A) | Added in the proof of Theorem A. |
| G4 (exhaustiveness in Theorem B, step 1) | Sentence added to step 1. |
| G5 (exact code not audited) | Not fixable by text; recorded as section 9 point 5. |
| (c) Kirillov Theorem 5.1 is an isomorphism | Section 6 corrected (Theorems 3.9, 5.1, 7.3 re-read in arXiv:1106.6033). |
| (c) unverified or unchecked locators | Not resolved; recorded as section 9 point 6. |
| Nit 1 (drafting language) | "First draft" wording removed; status paragraph rewritten. |
| Nit 2 (clash on u) | Vertices u_j renamed h_j; u is now only a tent label. |
| Nit 3 (n counts edges and triangles) | One-line argument added in section 1. |
| Nit 4 (clash on z) | Label of vw' in the proof of (LC) renamed m; z is only the final labelling and its values. |
| Nit 5 (d_n > 0) | Stated in Lemma R. |

## Changes after review r2 (2026-12-24)

Review: `Math/reviews/M-005-r2.md`, plus finding N4 of `Math/reviews/BE-GAUGE-r2.md`. No evidence class is changed. (The heading of the
round-1 change log was also misdated 2026-12-19 and is corrected.)

| Finding | Change |
|---|---|
| E1 (amplitude is real for every degree; (H2) unnecessary) | Lemma R proof extended to odd degree; (H2) dropped from the hypotheses of Lemma R, Theorems A and B and the corollaries (it was used nowhere else in this note); section 9 point 2 rewritten. This widens the class of surfaces covered and has not been re-reviewed. New float test on odd-degree surfaces. |
| E2 ("never needs a single cycle" is false) | Section 1 corrected: Theorem A uses the single-cycle link of a surface vertex; pseudo-surface counterexample committed as a test. |
| G1 (conditions for k > 18) | Sections 0, 5 (corollary) and 9 point 1. |
| N1 (BE-gauge "once merged") | Section 9 point 1. |
| N2 (pinned commit of PR #47) | Section 2 updated to the revised head and the round-2 review. |
| N3 (v_j^2 is in the prose after (A3)) | Section 7. |
| N4 (image isomorphic; oriented surfaces) | Section 6. |
| N5 ("without the phases") | Section 4 Remark. |
| N6 (status line) | Updated. |
| BE-GAUGE-r2 N4 (no flipped-phase control exists) | Section 2 corrected; no such control added, since the obvious one cannot fail. |

## Changes after review r3 (2026-12-25)

| Finding (`Math/reviews/M-005-r3.md`, PR #63) | Change |
|---|---|
| N1 ((S) said to be cited for k > 18) | Sections 0, 2, 5 and 9: (S) follows from the Racah formula for all k (PR #47, `BE-gauge.md` section 2); for k > 18 the cited inputs are BE and orthogonality. |
| N2 (stale pinned head) | Section 2: `1f80042`. |
| N3 (agreement with P_T at odd degree) | Section 0, Scope: it cannot hold on all of the class; test added. |
| N4 (even-degree guard) | Guard and docstring remark lifted in `src/tvtorus/exact_tents.py` (the per-term real-phase assertion is kept); `test_exact_tents_odd_degree` added; "floating point" wording in sections 4 and 9 replaced. |
| N5 (`DEVIATIONS.md` says even vertex degrees) | Dated line appended to `DEVIATIONS.md`. |

## Changes of 2026-12-26 (not reviewed)

k-range statements (sections 0, 2, 5, 9): every k >= 1, resting on `BE-specialisation.md` and Sears. Rank and staircase agreement on lattices with Lx, Ly >= 2 (section 6): pointer to the reviewed drafts and their conditions. Stale PR references removed. No argument of this note and no evidence class is changed.

# M-005: idempotence, commutation and rank of the tent projectors on larger triangulations (draft, issue #17)

**Status: DRAFT, not adversarially reviewed, therefore not `proved`.** Nothing here changes the evidence class of M-005
(numerically-supported); promotion is the author's decision. Sections 1-5 are an algebraic proof from four local identities;
section 6 records what is and is not established about the rank; section 7 relates the result to Levin-Wen and Kirillov and
records a negative finding about the naive identification used in the first draft of this note.

## 0. Result in one paragraph

Let T be a closed Delta-complex surface in which every triangle has three distinct vertices and every vertex has even degree
(all `torus_lattice(Lx, Ly)` with Lx, Ly >= 2 qualify: degree 6). For every vertex v put
Lambda^v_t (t = 0..k) for the TV amplitude of the single-label tent (D-004 without the sum over t), so that
P_v = D^{-2} sum_t w_t^2 Lambda^v_t. Then (Theorem A) Lambda^v_t Lambda^v_u = sum_r N_{tu}^r Lambda^v_r, hence P_v is a real symmetric
idempotent; and (Theorem B) Lambda^v_t Lambda^w_u = Lambda^w_u Lambda^v_t for all t, u and all v, w, hence the P_v commute, **on every such T, including the multi-edge
adjacencies of T_{2x2} and T_{3x2}**. The proof uses only the tetrahedral symmetry, the 2-3 identity (Biedenharn-Elliott), the bubble
identity (orthogonality) and the fusion-dimension identity of the repository's q-6j symbols. These are cited in general and verified
**exactly** in Q(2cos(pi/(k+2))) for k <= 12 (BE) and k <= 18 (O); for those k the argument is a complete computer-assisted proof,
for larger k it is conditional on the cited form of BE.

## 1. Setting

* T: a finite Delta-complex triangulating a closed surface; **(H1)** every triangle has three distinct vertices (so no loop edges
  and `_vertex_star` applies); every edge lies in exactly two triangles. **(H2)** every vertex has even degree n_v (= number of triangles at v =
  number of edges at v).
* For a vertex v: `inc(v)` its n edges e_1..e_n, `star(v)` its n triangles D_1..D_n, `link(v)` the edges l_j opposite v in D_j. Each e in
  inc(v) lies in exactly two star triangles; D_j has the two inc-edges e_j, e_{j+1} (indices cyclic along each cycle of the incidence graph; the proof never needs a single cycle).
* Labels n in {0..k} are twice-spins; (a,b,c) is *admissible* iff |a-b| <= c <= a+b, a+b+c even, a+b+c <= 2k; N_{tu}^r = 1 iff (t,u,r)
  admissible, else 0 (the SU(2)_k fusion rule, `SU2k.admissible`). d_n = [n+1], D^2 = sum d_n^2, **w_n^2 = (-1)^n d_n**, w_n = principal root = i^{[n odd]} sqrt(d_n).
* **Tetrahedron symbol.** tau(j1..j6) := i^{-(j1+...+j6)} {j1 j2 j3; j4 j5 j6} (the repository's `tet_phase * sixj`). Columns are pairs of opposite
  edges. By tetrahedral symmetry (M-008 (S); Dittrich-Geiller (3.9b), exact check in PR #31) tau depends only on the labelled tetrahedron: write tau[abcd] for the
  tetrahedron on four points with edge labels given. Faces are the four triads.
* D-004 rewritten. For x, y labellings of T that agree off inc(v), with x_l = y_l for link edges l, and a star triangle D_j with vertices v, u_j, u_{j+1}:
  tau(t, y_{e_j}, x_{e_j}; x_{l_j}, x_{e_{j+1}}, y_{e_{j+1}}) = tau[v, v', u_j, u_{j+1}], the tetrahedron with edges vv' = t, vu = x, v'u = y, u_j u_{j+1} = x_{l_j}
  (its opposite pairs are (t,l), (y_{e_j}, x_{e_{j+1}}), (x_{e_j}, y_{e_{j+1}}), as in the six-j). So

  Lambda^v_t(x,y) := prod_{j} tau[v,v',u_j,u_{j+1}] * prod_{e in inc(v)} w_{x_e} w_{y_e},     P_v = D^{-2} sum_t w_t^2 Lambda^v_t     (zero unless y = x off inc(v)).

  Geometrically v' is a second copy of v: P_v is the TV amplitude of the 3-ball join({v v'}, link of v).

## 2. The four local identities (all labels in 0..k; 6j symbols zero on inadmissible data)

* **(S)** tau is invariant under the 24 tetrahedral symmetries. (M-008; exact for k <= 18 in PR #31; source Dittrich-Geiller arXiv:1604.05195 (3.9b), p. 16.)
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
i^{-(2(a+b+c+d+x)+f+g)}, with i^{-2x} (-1)^x d_x = w_x^2 and (-1)^{a+b+c+d} = 1 (the faces (a,d,f), (c,b,f) force a+d = c+b = f mod 2), gives (TV-O) for f = g with right-hand side (-1)^f / d_f = 1/w_f^2 and, for f != g, f = g mod 2 so the phase is real and the sum vanishes.

(TV-BE) is the Biedenharn-Elliott identity in the TV gauge. The literature form for the repository's symbols is
(BE-R)  sum_x (-1)^{(S9+x)/2} d_x {a b x; c d p}{c d x; e f q}{e f x; b a r} = {q p r; a e d}{q p r; b f c},  S9 = a+b+c+d+e+f+p+q+r (twice-spins),
which is the pentagon of Dittrich-Geiller (3.9f), p. 16, written in 6j form via (A8) (I did not carry out that conversion symbolically; Barrett-Westbury Prop. 5.2 and TV92 (**) state the same identity in other normalisations, not mapped). (TV-BE) is (BE-R) multiplied by phases:
**Lemma S**: the relative phase (-1)^r i^{S_L - S_R(r)} equals (-1)^{(S9+r)/2} for all label patterns satisfying the face parities. It depends on the labels mod 4 only
and is verified exhaustively over all 4^10 residue patterns (`check_PH` in `scripts/verify_m005_local_exact.py`).

*Exact verification* (`scripts/verify_m005_local_exact.py`, python-flint, field K_k = Q(2cos(pi/(k+2))), no square roots evaluated: radical parts of the two sides are asserted equal and the K_k coefficients compared):
(TV-BE) for **all** label 9-tuples with k <= 12 (a nonzero term needs six faces, abd, abe, bcd, bce, acd, ace, admissible, so the enumeration runs over exactly the tuples satisfying them; all other tuples give 0 = 0; instance counts per k are in the JSON, 5,770,583 at k = 12), (TV-O) for all admissible data with k <= 18, (FUS) for k <= 18, Lemma S. Negative controls (a wrong weight or a flipped phase are rejected) are in `tests/test_m005_exact.py`.

## 3. Lemmas on a single tent

**Lemma A (locality; proved).** (i) Lambda^v_t(x,y) depends only on x restricted to inc(v) u link(v) and on y restricted to inc(v). (ii) P_v is block diagonal over the labelling of E - inc(v). (iii) The sum over intermediate states y in a product of two tent operators may be taken over **all** y in {0..k}^{inc(v)}, because the faces (y_{e_j}, y_{e_{j+1}}, x_{l_j}) are faces of the tetrahedra, so inadmissible y give zero. (Proof as in the first draft: the six-j symbols involve only the labels listed, and every triangle containing an edge of inc(v) is in star(v).)

**Lemma R (real and symmetric; proved).** Under (H1),(H2) every Lambda^v_t(x,y) is real, and Lambda^v_t(x,y) = Lambda^v_t(y,x).
*Proof.* Phases: sum_j S_j = n t + 2 sum_e (x_e+y_e) + sum_j l_j, so the phase of a term is i^{-nt} (-1)^{sum_e(x_e+y_e)} i^{-sum_j l_j} i^{nu(x)+nu(y)}, nu(x) = #{e in inc(v): x_e odd} (from w_n = i^{[n odd]} sqrt(d_n)). For nonzero terms the faces give (P1) t = x_e + y_e mod 2 for every e in inc(v), and summing the faces (l_j, x_{e_j}, x_{e_{j+1}}) gives (P2) sum_j l_j even. With n even, i^{-nt} = (-1)^{nt/2} and i^{-sum l} = (-1)^{sum l/2} are real; by (P1) the parity pattern of y equals that of x (t even) or its complement (t odd), so nu(x)+nu(y) = 2 nu(x) or n, even. Hence the term is real. (So "take the real part" in D-004 is vacuous under (H2).) Symmetry: exchanging x and y exchanges columns 2 and 3 of the six-j, a tetrahedral symmetry (S); weights and phases are symmetric. ∎

**Lemma B (non-adjacent tents commute; proved, first draft).** If v and w are not joined by an edge, inc(w) is disjoint from inc(v) u link(v) and vice versa, so by Lemma A the two products have the same matrix elements. (Also a special case of Theorem B with no shared triangle.)

## 4. Theorem A (fusion) and idempotence

**Theorem A.** Under (H1),(H2), for every vertex v and all t, u: Lambda^v_t Lambda^v_u = sum_r N_{tu}^r Lambda^v_r.

*Proof.* Fix x, z (z = x off inc(v), link labels l_j = x_{l_j} = z_{l_j}); write a_j = x_{e_j}, b_j = y_{e_j}, c_j = z_{e_j}. By Lemma A(iii),
(Lambda_t Lambda_u)(x,z) = sum_{b in {0..k}^n} prod_j [ tau[v,v',u_j,u_{j+1}] tau[v',v'',u_j,u_{j+1}] ] prod_j w_{a_j} w_{b_j}^2 w_{c_j},
the first tetrahedron in D_j having labels (t; a, b; l) and the second (u; b, c; l) (v'' = a third copy of v). In D_j the two tetrahedra share the face (v', u_j, u_{j+1}) (labels b_j, b_{j+1}, l_j) and the five points v, v', v'', u_j, u_{j+1} carry nine labelled edges, the tenth edge vv'' being unlabelled: (TV-BE) applies with (a,b,c) = (v',u_j,u_{j+1}), d = v, e = v'':
tau tau = sum_{r_j} w_{r_j}^2 Xi(r_j; b_j) Y_j(r_j) Xi(r_j; b_{j+1}),
where Xi(r; b) = tau[v,v',v'',u] with vv' = t, v'v'' = u(label), vv'' = r, vu = a, v'u = b, v''u = c (it depends on a, c of the corresponding vertex u, suppressed) and Y_j(r) = tau[v,v'',u_j,u_{j+1}] has labels (r; a, c; l_j): this is exactly the tent tetrahedron of Lambda_r(x,z) in D_j (by (S)). Substituting,
(Lambda_t Lambda_u)(x,z) = sum_{r_1..r_n} prod_j w_{r_j}^2 Y_j(r_j) prod_j w_{a_j} w_{c_j} prod_j [ sum_{b_j} w_{b_j}^2 Xi(r_{j-1}; b_j) Xi(r_j; b_j) ].
In the bracket the two tetrahedra have the same labels t, u, a_j, c_j, b_j and differ in the edge r opposite b_j (vv'' is opposite v'u in tau[v,v',v'',u]); their faces containing r are (t,u,r) and (r,a_j,c_j). (TV-O) gives
sum_b = delta_{r_{j-1} r_j} chi_j(r) / w_r^2, chi_j(r) = [(t,u,r) and (r,a_j,c_j) admissible]. If r_{j-1} != r_j the term vanishes; (r,a_j,c_j) admissible is implied by Y_j(r) != 0 (it is a face of Y_j(r)); so all r_j equal one r, the factors w_r^{2n} from the BE sums cancel the w_r^{-2n} from the n bonds, and
(Lambda_t Lambda_u)(x,z) = sum_r N_{tu}^r prod_j Y_j(r) prod_j w_{a_j} w_{c_j} = sum_r N_{tu}^r Lambda_r(x,z). ∎

**Corollary (idempotence).** P_v = D^{-2} sum_t w_t^2 Lambda_t is real symmetric (Lemma R) and
P_v^2 = D^{-4} sum_r (sum_{t,u} w_t^2 w_u^2 N_{tu}^r) Lambda_r = D^{-4} sum_r D^2 w_r^2 Lambda_r = P_v by (FUS). So each P_v is an orthogonal projector, on every T satisfying (H1),(H2).

*Remark (what the proof does and does not discriminate).* The argument is per label t: Theorem A holds for each (t,u), and (FUS) holds with d_t in place of w_t^2 (N != 0 forces t+u = r mod 2). Hence P'_v = D^{-2} sum_t d_t Lambda^v_t is also a commuting family of projectors (checked exactly: `test_sign_of_w_squared_does_not_matter_for_theorems_A_B`; for T_{2x2}, k=1,2 its product also has trace (k+1)^2). So idempotence and commutation are insensitive to the sign (-1)^t in w_t^2; the quantity that matters is the phase i^{-sum j} (without it the BE sign in Lemma S fails and the operator is the T-038 control, not a projector).

The operators B^s_v := (-1)^s Lambda^v_s satisfy B^s B^t = sum_r N_{st}^r B^r too (N != 0 forces s+t = r mod 2) and P_v = sum_s (d_s/D^2) B^s_v: this is Levin-Wen's relation (C3) with their a_s = d_s / sum d^2 (section 7).

## 5. Theorem B (commutation), including multi-edge adjacency

**Theorem B.** Under (H1),(H2), for all vertices v != w and all t, u: Lambda^v_t Lambda^w_u = Lambda^w_u Lambda^v_t. Hence [P_v, P_w] = 0.

*Proof.* Let S = inc(v) n inc(w) (the shared edges, |S| >= 0). A triangle containing both v and w has exactly one v-w edge, so the triangles of star(v) n star(w) are exactly the 2|S| triangles D_s, D'_s (s in S) on the two sides of the shared edges, and no triangle serves two s.
Compare (Lambda^v_t Lambda^w_u)(x,z) = sum_y Lambda^v_t(x,y) Lambda^w_u(y,z) with the other order; z - x is supported on inc(v) u inc(w).

1. *Triangles in only one star.* If D in star(v) does not contain w then its two inc-edges and its link edge are not incident to w, so they are untouched by P_w: its tetrahedron factor is the same function of (x, z) in both orders. Same for w-only triangles. Edge weights: w_{x_e} w_{z_e} for e in inc(v) triangle (+) inc(w) symmetric difference in both orders, and w_{x_s} w_{y_s}^2 w_{z_s} for s in S (y_s = the intermediate label) in both orders.
2. *Shared triangles.* For s in S let D_s = (v,w,alpha), D'_s = (v,w,beta) with edges s = vw, p = valpha, q = walpha (p', q' for beta). p is in inc(v) only, q in inc(w) only. The labels of a pair {D_s, D'_s} that enter the remaining factor are x_s, z_s, x_p, z_p, x_q, z_q (and primed): none of the labels summed in the *other* shared edges, and none summed at all except y_s. So the claim is a separate identity for each s:
   (LC) sum_y w_y^2 prod_{D in {D_s, D'_s}} tau[A_D] tau[C_D] = sum_{y'} w_{y'}^2 prod_D tau[C'_D] tau[A'_D],
with, using points v, v', w, w', alpha and labels vv' = t, ww' = u, vw = sigma = x_s, v'w' = sigma' = z_s, valpha = p, v'alpha = z_p, walpha = q, w'alpha = z_q:
order (v then w): A = [v,v',w,alpha] (edges t, sigma, p, y, z_p, q) and C = [w,w',v',alpha] (edges u, y, q, sigma', z_q, z_p), with y = v'w;
order (w then v): C' = [w,w',v,alpha] (edges u, sigma, q, y', z_q, p) and A' = [v,v',w',alpha] (edges t, y', p, sigma', z_p, z_q), with y' = vw'.
(One reads these off from D-004: in the second order the link label seen by the v-tent is the already updated z_q, in the first order the link label seen by the w-tent is z_p.)
   *Proof of (LC).* A and C share the face (v', w, alpha); apply (TV-BE) with (a,b,c) = (v',w,alpha), d = v, e = w' to the left-hand pair, for D_s and for D'_s:
   tau[A] tau[C] = sum_z w_z^2 tau[E_{y,z}] tau[F_z] tau[G_z],  E_{y,z} = [v,v',w,w'] (edges t, u, sigma, sigma', y, z), F_z = [w,alpha,v,w'] (edges q, sigma, u, p, z_q, z), G_z = [v',alpha,v,w'] (edges z_p, t, sigma', p, z_q, z),
and similarly with z' and the primed points. E depends neither on alpha nor on beta. Hence the left side of (LC) is sum_{z,z'} w_z^2 w_{z'}^2 [tau[F_z] tau[G_z] tau[F'_{z'}] tau[G'_{z'}]] sum_y w_y^2 tau[E_{y,z}] tau[E_{y,z'}].
In E the edges y = v'w and z = vw' are opposite, and the faces containing z, (v,w,w') and (v,v',w'), are faces of F_z and G_z; (TV-O) gives sum_y = delta_{zz'} / w_z^2 whenever the rest is nonzero. The left side becomes sum_z w_z^2 tau[F_z] tau[G_z] tau[F'_z] tau[G'_z]. But F_z = C'_{y'=z} and G_z = A'_{y'=z} (same points, same nine labels), and likewise for beta. This is the right side of (LC). ∎

The proof never assumes |S| = 1, and it does not assume that D_s, D'_s have distinct third vertices or share no further edge: all labels are parameters of an identity that holds for arbitrary labels. This closes gap G2 of the first draft. ∎

**Corollary.** For every T with (H1),(H2) and every k for which the local identities hold, the family {P_v} is a commuting family of real symmetric idempotents, so Pi = prod_v P_v is an orthogonal projector with rank(Pi) = tr(Pi). In particular Lemma 2's hypothesis (commuting tents) holds for all torus_lattice(Lx, Ly), Lx, Ly >= 2, for k <= 12, and for all k given the cited form of (BE-R).

## 6. Rank

Rank(Pi) = (k+1)^2 is **not** proved here. It reduces to M-004 (dim Z_TV(T^2) = (k+1)^2, whose cited chain is PR #26, still numerically-supported) together with the identification of Pi with the TV cylinder operator Z(T x I): Kirillov arXiv:1106.6033 defines Z_TV(Sigma) as the image of Z(Sigma x I) (Section 4, p. 11, immediately before Theorem 5.1) and proves H^string(Sigma) = Z_TV(Sigma) (Theorem 5.1, p. 11) and that the B_p are commuting projectors with image H^string(Sigma) (Theorem 3.9 (1)-(3), p. 9; Theorem 7.3, p. 22, for surfaces with boundary). That Pi equals the TV cylinder operator needs TV invariance relative to the boundary (not verified here); it is supported by the exact/numerical agreement of Pi with the staircase projector up to a +-1 diagonal gauge (`results/m005_staircase_fast.json`, `results/m005_staircase_rows.json`). tr(Pi) = (k+1)^2 is verified exactly for T_{2x2} (k=1,2), T_{3x2} (k=1), T_{3x3} (k=1) in K_k, and numerically for the cases of `results/m005_tents_blocked*.json`.

## 7. Relation to Levin-Wen and Kirillov; correction of the first draft

Read from the PDFs (arXiv listing versions): Levin-Wen cond-mat/0404617: Eq. (8) (F-symbol axioms: tetrahedral symmetry with the factors v_m v_n / (v_j v_l), v_i = sqrt(d_i) **positive**, and the pentagon), p. 6; Eq. (10) B_p = sum_s a_s B_p^s with a_s = d_s / sum d_i^2, Eq. (13) B_p^s as a product of six F-symbols, Eq. (14) (unitarity) and Sec. IV.B items 1-3, p. 7; Eq. (C2), (C3) B_p^{s2} B_p^{s1} = sum_k delta_{k* s2 s1} B_p^k and the remark that B_p is a projector for a_s = d_s / sum d^2, together with the commutation argument for adjacent plaquettes (Fig. 18), p. 19. Kirillov: Theorem 3.9 (p. 9), Theorem 5.1 (p. 11), Theorem 7.3 (p. 22). Dittrich-Geiller: (3.9a)-(3.9f) p. 16 and (A3)-(A8) (appendix A, p. 58).

**What is established.** Theorem A says that the single-label tents (-1)^s Lambda^v_s are a representation of the SU(2)_k fusion algebra and P_v is the corresponding Levin-Wen projector with a_s = d_s / D^2; Theorem B is the commutation property of Sec. IV.B item 1 (their Appendix C argument, which is the graphical form of the 2-3 and bubble identities used above). No appeal to Levin-Wen or Kirillov is needed for idempotence or commutation.

**What the first draft got wrong (gap G1).** Identification I there asserted that the D-004 amplitude equals the product of six F-symbols of Levin-Wen Eq. (13) up to a common diagonal gauge, with F the Dittrich-Geiller symbols (A8). This is **false**. For SU(2) each factor of Eq. (13) with F = (-1)^{i+j+k+l} sqrt(d_m d_n) {ijm;kln} is, up to sign, the same tetrahedron and weight sqrt(d d') as in D-004, so the moduli agree entrywise (<= 6.7e-16) but, for degree 6, the signs combine to (-1)^{n s + sum_e(x_e+y_e) + sum_l x_l} = 1: the operator obtained is exactly the negative-control operator of T-038 (no phase, positive weights), which is **not** idempotent (idempotence error 0.50 for T_{2x2} k=2, 1.0 for T_{3x2} k=1, 0.72 for T_{2x2} k=3), while P_v is; the entrywise sign ratio takes both values in near equal numbers, and a +-1 diagonal gauge G (G^2 = 1) cannot turn a non-idempotent operator into an idempotent one (`scripts/m005_lw_gauge_check.py`, `results/m005_lw_gauge_check.json`). Reason: Levin-Wen's axiom (8) takes v_i = sqrt(d_i) real, whereas the SU(2)_k symbols have v_j^2 = (-1)^{2j} d_j (Dittrich-Geiller (A3)), i.e. the Frobenius-Schur twist for half-integer spins that D-010 already flags. The TV phases i^{-sum j} and the weights w_x of D-004 are exactly what repairs this, and the sign (-1)^t in w_t^2 is part of it. A factor-by-factor identification with Eq. (13) therefore needs an FS-corrected F; it is not needed for any statement above and is **not** carried out.

## 8. Computed evidence for the reductions (not part of the proof)

* `results/m005_local_identities_exact.json`: the local identities in K_k (section 2).
* `results/m005_tents_exact.json` (script `scripts/verify_m005_tents_exact.py`, `src/tvtorus/exact_tents.py`): in the gauge P~_v = G^{-1} P_v G (G a global diagonal matrix with entries sqrt of elements of K_k; checked against `vertex_projectors` to 1e-15) the entries of P~_v and of every single-label Lambda~_t lie in K_k, and the following are verified **exactly**: block-wise idempotence of every P~_v; Theorem A on every block; Theorem B for the listed pairs and every (t,u); [P~_v, P~_w] = 0; tr P_v (rational integer); for N <= 1100 tr(P_0...P_{V-1}) = (k+1)^2 and Pi idempotent. Cases and counts are in the JSON.
* Exact, k = 4 (T_{2x2}, N = 42065): block-wise idempotence of all four P~_v and tr P_v = 3611 (`results/m005_tents_exact_k4.json`); the exact dense class-wise commutators exceed 4 GB at k = 4 and were not run (the proof covers them).
* Floating point, new cases: tents T_{2x2} k = 5 (N = 241472; `results/m005_tents_blocked_k5.json`: idempotence 5.0e-16, commutators 4.3e-17, tr(P_0 P_1 P_2 P_3) = 36 to 1.8e-13); staircase T_{2x1} k = 7, 8 (`results/m005_staircase_fast_k78.json`); rows of the staircase projector of T_{2x2} k = 2, 3 against the tent product (`results/m005_staircase_rows.json`: 12 rows each, 16784 entries compared at k = 3, moduli agree to 7e-18, supports identical, sign ratios consistent with one diagonal +-1 gauge; this is a row sample, not the full matrix). Earlier cases: `results/m005_tents_blocked.json`, `results/m005_staircase_fast.json`.

## 9. Open points for the reviewer

1. (TV-BE) for k > 12 rests on (BE-R) (cited, conversion from DG (3.9f) not written out) and Lemma S (exhaustive mod-4 check).
2. (H2): odd-degree vertices are outside the proof (the D-004 amplitude is then complex and "take the real part" is an extra step).
3. Rank, section 6: M-004 and the identification Pi = Z(T x I).
4. Lemma A(iii) and the face bookkeeping in Theorem A / (LC) (which labels are shared, which are summed) are the places where an off-by-one in the combinatorics would hide; the exact checks of section 8 test them on T_{2x2}, T_{3x2}, T_{3x3}.

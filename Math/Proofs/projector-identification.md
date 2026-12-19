# Identification of the repository's projectors with the Turaev-Viro cylinder operator (issue #37)

**Status: DRAFT, not adversarially reviewed, therefore not `proved`.** No evidence class and no frozen statement is changed. The note
derives, term by term, how the D-003 amplitude `P_T` and the D-004 amplitude `P_v` are the Turaev-Viro (TV) cylinder operator
`Z(T x I)` and its tent factors in the normalisation of one cited construction, states every convention mapping and the origin of the
Frobenius-Schur (FS) phases, and says precisely which links are cited, which are proved here, which are only checked, and which are open.
Evidence is in `results/projector_identification.json` (script `scripts/verify_projector_identification.py`, evaluator
`src/tvtorus/tv_state_sum.py`, config `configs/projector_identification.json`, test `tests/test_projector_identification.py`).

## 0. Result in one paragraph

Take the TV state sum with boundary of Balsam-Kirillov (BK10, Def. 4.2) in the explicit SU(2)_k form of Dittrich-Geiller (DG, eq. (E1)):
boundary vertices carry D^-1, interior vertices D^-2, boundary edges v, interior edges v^2, tetrahedra G, with v_j = (-1)^j sqrt(d_j)
(so v_j^2 = (-1)^{2j} d_j, the quantum trace of a strand) and G = F/(v_m v_n), F = (-1)^{i+j+k+l} sqrt(d_m d_n) {6j} (DG (A8)).

1. **(proved here, elementary)** G^{ijm}_{kln} = i^{-(sum of the six twice-spins)} {ijm;kln}, i.e. exactly the repository's tetrahedron symbol
   `tau = tet_phase * sixj`. The i^{-sum j} phase is therefore the combination of the sign (-1)^{i+j+k+l} of (A8) and the phases of
   1/(v_m v_n); both are FS data. (Section 3.)
2. **(proved here for the torus triangulations used, plus exact checks)** For the staircase triangulation of T x I (D-003), the TV amplitude
   `A = Z_TV(T x I)` of (E1) satisfies `A[x,y] = g(x) h(y) P_T[x,y]` with `g, h = +-1` functions of the boundary colouring only (`h = g` in all computed cases); the
   weights `w_t`, the sign (-1)^t and the phases i^{-sum j} contribute only this diagonal gauge. (Section 4.)
3. **(proved here, algebra)** The D-004 amplitude is, entry by entry, the TV amplitude of the 3-ball `B_v = join({v v'}, link(v))` times the
   DG factor D^n / prod_l v_l, up to the diagonal gauge eps_v(x) eps_v(y), eps_v(x) = (-1)^{sum_{e at v} floor(x_e/2)} (the difference between the
   principal square root used for the boundary weights in D-004 and the DG branch). With the DG branch the ordered product of the tent factors
   equals `A` exactly (checked, no gauge). (Section 5.)
4. **(cited + checked)** Therefore `P_T` is, up to a diagonal +-1 change of basis, the projector `A_N = Z_TV(N x I)` of BK10 Thm 4.4(3), whose image
   is `Z_TV(N)` (Thm 4.4(4)); its rank is dim Z_TV(T^2) = (k+1)^2 by the M-004 chain. The product of the repository's tents has the same
   trace; its identification with `A` by a +-1 gauge is verified in all cases computed but not proved. (Section 6.)

What is **not** derived from the cited texts (Section 7): (C1) that the categorical tetrahedron amplitude of BK10/BW, in a suitable basis
of the one-dimensional triangle spaces, is DG's G (DG asserts it; BK10 and BW remark it; I could not check it against the categorical
definition); (C2) the passage from simplicial/polytope decompositions to the singular Delta-complexes `T_min`, `T_{LxxLy}`; (C3) for the
tent product, a proof (as opposed to verification) that `prod P_v` is gauge-equivalent to `A`.
Section 8 sets out the alternative of recording the identification as a modelling input.

## 1. Sources actually read in this session

All from the arXiv PDFs, text extracted and, where a formula was garbled, the page rendered and read as an image.

* **BK10** B. Balsam, A. Kirillov Jr., *Turaev-Viro invariants as an extended TQFT*, arXiv:1004.1533v3. Read: Introduction, Section 4.
  Def. 4.2 (p. 17-18): `Z_TV(M) = D^{-2 v(M)} sum_l Z_TV(M,l) prod_e dl(e)^{n_e}` with `v(M)` = number of internal vertices + 1/2 (number of
  vertices on the boundary) and `n_e` = 1 for an internal edge, 1/2 for a boundary edge; the remark on p. 16 that for a tetrahedron this is
  [BW1996] and "if C is the category of representations of quantum sl2, these numbers are the 6j-symbols". Thm 4.4 (p. 18): (1) gluing,
  (2) invariance under change of polytope decomposition that agrees on the boundary, (3) `A_N = Z_TV(N x I)` is a projector, (4) `Z_TV(N) = Im A_N`
  is a PL invariant. Thm 3.4 (p. 12): any two polytope decompositions agreeing on the boundary are related by moves M1-M3 not touching the boundary.
* **BW** J. Barrett, B. Westbury, *Invariants of piecewise-linear 3-manifolds*, arXiv:hep-th/9311155. Read: Sections 1, 3, 5. Thm 5.1 (p. 19):
  `C(M) = K^{-v} sum_l Z(M,l) prod_e dim_q(l(e))`, K the dimension of the spherical category. Prop. 5.2 (orthogonality) and the Biedenharn-Elliott
  identity (pp. 20-21) and the displayed local equality `K^{-v1} sum Z(D1) prod dim_q = K^{-v2} sum Z(D2) prod dim_q` with labels fixed on the
  common boundary (p. 21), i.e. the relative invariance. Remarks at the end of Section 5 (pp. 23-24): for U_q sl2 TV use the spherical element
  for which "every simple module is orthogonal", which at q = 1 "takes the value 1 on the even (integer spin) representations and -1 on the odd
  (odd half-integer spin) representations"; every space H(a,b,c) is 0 or C and "the partition function of a labelled tetrahedron is simply a
  number, and these numbers are equal under permutations of the labels".
* **DG** B. Dittrich, M. Geiller, *Quantum gravity kinematics from extended TQFTs*, arXiv:1604.05195. Read: Section III.A (p. 15-16), Section IV.E
  (pp. 30-32), Appendix A (pp. 57-59), Appendix E (pp. 73-74; (E1) read from the rendered page). Eq. (3.5): the quantum trace of a strand is
  `(-1)^{2j} d_j := v_j^2`; the next sentence fixes `v_j = (-1)^j sqrt(d_j)` with `(-1)^{1/2} = i`. (3.8)-(3.9): F-move, physicality, tetrahedral
  symmetry `F^{ijm}_{kln} = F^{jim}_{lkn} = F^{lkm}_{jin} = F^{imj}_{knl} v_m v_n/(v_j v_l)`, orthogonality, reality, normalisation
  `F^{ii0}_{jjk} = v_k/(v_i v_j) delta_{ijk}`, pentagon. (A3)-(A8): [n], d_j, `v_j^2 = (-1)^{2j} d_j`, D, Delta, the Racah-Wigner 6j and
  `F^{ijm}_{kln} = (-1)^{i+j+k+l} sqrt([2m+1][2n+1]) {i j m; k l n}`. (4.22): `K^0_Sigma := Im Z_TV(Sigma x [0,1], Delta, psi)`, "which can be shown
  not to depend on a particular choice of triangulation [BK10]". (4.23)-(4.26): the tent move on a vertex equals `B_face`, with the formula (4.25)
  relating it to `Z_TV` of the ball with the prefactor `D^s / prod_l v_l`. **(E1) (p. 73):**
  `Z_TV(M, Delta, psi) = sum_phi prod_{Delta_0} D^{-1} prod_{bold-Delta_0 \ Delta_0} D^{-2} prod_{Delta_1} v prod_{bold-Delta_1 \ Delta_1} v^2 prod_{bold-Delta_3} G`,
  `G^{ijm}_{kln} := F^{ijm}_{kln}/(v_m v_n)` "the so-called totally tetrahedral-symmetric 6j symbol" (p. 74), where `Delta` is the boundary
  triangulation (its vertices and edges are weighted D^-1 and v), the remaining vertices and edges of the bulk triangulation D^-2 and v^2.
* **Kirillov** arXiv:1106.6033v1: Sections 1-3 read (string nets); the locators Section 4 p. 11, Thm 5.1, Thm 3.9 quoted in
  `M-005-commuting-tents.md` were not re-read.

**Not accessed.** Turaev-Viro 1992 (the host serving the open archive copy is blocked from this environment); Turaev-Virelizier beyond the
locators recorded in `M-004-sources.md`; Pachner's relative theorem (used inside BK10 Thm 3.4, not re-read); the categorical definition of
the tetrahedron amplitude `Z_RT` of the dual graph evaluated against the Kauffman-Lins/Racah-Wigner normalisation (needed for (C1)).

## 2. Conventions: the dictionary

Twice-spin labels n = 2j in 0..k throughout (NOTATION.md). The repository's [n], d_n = [n+1], D^2 = sum d_n^2, Delta and the q-6j
`{j1 j2 j3; j4 j5 j6}` coincide term by term with DG (A3), (A4), (A5)-(A7) (M-008 section 1); `F` is DG (A8) and no further mapping is needed.

| quantity | repository | cited construction (DG (E1) / BK10 Def. 4.2) | relation |
|---|---|---|---|
| vertex weight | `D^{-2V}` in D-003 (2V boundary vertices); `D^-2` in D-004 (v and v') | D^-1 per boundary vertex, D^-2 per interior vertex; BK10: `D^{-2 v(M)}`, `v(M)` counting boundary vertices with 1/2 | identical |
| boundary edge | `sqrt(d_n)` (D-003); `w_n = principal sqrt((-1)^n d_n)` (D-004) | `v_n = i^n sqrt(d_n)` (DG branch); BK10 `dl^{1/2}` | `v_n = eps(n) w_n`, `eps(n) = (-1)^{floor(n/2)}`; `v_n = i^n sqrt(d_n)`, `w_n = i^{[n odd]} sqrt(d_n)` |
| interior edge | `d_n` (D-003: positive); `w_n^2 = (-1)^n d_n` (D-004) | `v_n^2 = (-1)^n d_n = dim_q`, the quantum trace (DG (3.5)); BW `dim_q` | D-004 identical; D-003 differs by `(-1)^n`, see Lemma 3 |
| tetrahedron | `{6j}` (D-003); `tau = i^{-(sum of 6)} {6j}` (D-004) | `G = F/(v_m v_n)` | Lemma 1: `G = tau` exactly |
| 6j argument order | `{e01 e12 e02; e23 e03 e13}` for the ordered tetrahedron `[a0,a1,a2,a3]` | `{i j m; k l n}` | `i=e01, j=e12, m=e02, k=e23, l=e03, n=e13`; `m,n` are opposite edges; no ordering convention is needed because `G` is totally symmetric (Lemma 1) |
| `K`, `dim C` | `D^2 = sum d_n^2` | `K = sum dim_q^2 = sum v_j^4 = D^2` (DG (A4)) | identical |

**Face and theta normalisation.** In the multiplicity-free case each triangle space `H(C,l)` (BK10 (4.1)) is one-dimensional. The 6j `{..}` of the repository is the unitary (Racah-Wigner, `Delta`-normalised)
one, i.e. the trivalent vertices are normalised so that the theta net is `sqrt(d_a d_b d_c)`-free; the factors `sqrt(d_m d_n)` of `F` and the `1/(v_m v_n)` of `G` are the only place where
theta/triangle normalisations enter, and no separate face factor appears in (E1). A different choice of basis vector in a `H(C,l)` multiplies the amplitude of a cylinder by diagonal factors on the boundary labellings,
i.e. conjugates/equivalences the matrix by a diagonal matrix, so it cannot change the rank.

## 3. The tetrahedron symbol and the origin of the Frobenius-Schur phases

**Lemma 1 (proved).** For every admissible (ijm;kln) in SU(2)_k (twice-spins n_i, ..., n_n), with the DG branch `v_j = i^{n_j} sqrt(d_j)`,
`G^{ijm}_{kln} = F^{ijm}_{kln}/(v_m v_n) = i^{-(n_i+n_j+n_m+n_k+n_l+n_n)} {i j m; k l n} = tau`. Consequently G is invariant under the 24 tetrahedral
symmetries, and DG (3.9b), (3.9e) hold for it.

*Proof.* `(-1)^{i+j+k+l}` with spins i = n_i/2 etc. is `(-1)^{(n_i+n_j+n_k+n_l)/2} = i^{n_i+n_j+n_k+n_l}` (the sum is even: the faces (i,j,m), (k,l,m) force
n_i+n_j = n_k+n_l = n_m mod 2). Also sqrt(d_m d_n)/(v_m v_n) = i^{-n_m-n_n}. Hence `G = i^{n_i+n_j+n_k+n_l-n_m-n_n} {6j}` and
`i^{n_i+n_j+n_k+n_l-n_m-n_n} / i^{-(n_i+...+n_n)} = i^{2(n_i+n_j+n_k+n_l)} = 1`. The symmetry of `tau` is M-008 (S), exact for k <= 18 in PR #31;
DG (3.9b) and (3.9e) then follow from the same (S) and the 6j normalisation. `results/projector_identification.json` (section `algebra`) confirms
`max |G - tau| <= 2.2e-16` over all nonzero symbols for k = 1..6 (n = 8, 36, 120, 329, 784, 1680 symbols), full 24-fold symmetry of G, and DG (3.9b) and (3.9e) to <= 5.6e-16. ∎

**Where the FS phases come from, in the cited construction.** (i) The strands of the graphical calculus are unoriented, so a closed loop evaluates to
`(-1)^{2j} d_j` (DG (3.5)): the FS indicator alpha_j = (-1)^{2j} of the self-dual simple object j; this is `dim_q`, the weight of an interior edge, and
`K = sum dim_q^2 = D^2`. BW (pp. 23-24) say the same in Hopf-algebra language: TV's invariant uses the spherical element for which every simple
module is orthogonal, with sign (-1)^{2j} on the trace. (ii) The F-symbol (A8) carries the sign `(-1)^{i+j+k+l}`. (iii) The symmetric symbol is
`G = F/(v_m v_n)`, and the choice `v_j = (-1)^j sqrt(d_j)` (an `i^{2j}`, not the principal root) is what makes G totally symmetric. The three together
are `i^{-sum 2j}`. The weight `w_t^2 = (-1)^t d_t` of D-004 is (i); the principal root `w_n = i^{[n odd]} sqrt(d_n)` used by D-004 for **boundary** weights is a
different square root of the same `v_n^2`, differing from DG's by the sign `eps(n) = (-1)^{floor(n/2)}`; that is the only place where the repository's branch and DG's differ, and it is a
diagonal +-1 gauge (Section 5).

**Remark (correction of a reading in M-008; M-008 is not edited).** `M-008-sources-and-exact-check.md` section 1 reports that the third relation of DG (3.9b) and the sign in
(3.9e) did not reproduce, and attributes it to the garbled PDF text. The cause is the branch: M-008 evaluated them with the principal root. With DG's
`v_j = (-1)^j sqrt(d_j)` all of (3.9b), (3.9e) hold (`max_39b_dg`, `max_39e_dg` <= 5.6e-16, k <= 6), while with the principal root they fail
(for example k = 2: 12 of the (3.9b) instances and 3 of 10 instances of (3.9e); the 24-fold symmetry of G fails in 192 cases). This does not
affect M-008's own exact checks (they are about the 6j, not about G).

## 4. D-003: the staircase cylinder

**The amplitude.** For a closed Delta-complex surface T (triangles `(p,q,r)` with edges `e_pq, e_qr, e_pr`) the staircase of D-003 has the tetrahedra
`[0,1,2,2']`, `[0,1,1',2']`, `[0,0',1',2']` per triangle; edges `x_e` (bottom, E), `y_e` (top, E), `t_v` (vertical, V), `delta_e` (from tail(e) to head(e)', E); vertices:
2V, all on the boundary; tetrahedra 3F. Its (E1)/BK10 amplitude, for boundary colourings (x,y), is

    A[x,y] = D^{-2V} prod_e v_{x_e} v_{y_e} * sum_{t,delta} prod_v v_{t_v}^2 prod_e v_{delta_e}^2 prod_{tets} tau.         (4.1)

D-003 is `P_T[x,y] = D^{-2V} sqrt(prod_e d_{x_e} d_{y_e}) sum_{t,delta} prod d_{t_v} prod d_{delta_e} prod_{tets} {6j}`.

**Term-by-term reduction.** (a) `prod_e v_{x_e} = i^{sum x} sqrt(prod d_x)`, likewise for y. (b) interior weights: `prod v^2 = (-1)^{sum_int n} prod d`. (c) For a tetrahedron the
sum of its six labels equals the sum over its four faces of m_f = (face sum)/2 (each edge lies in two faces). Every interior face is a face of exactly two tetrahedra and
`(-1)^{m_f} = i^{(face sum)}`; the boundary faces give `sum_{bottom} m_f = sum_e x_e`, `sum_{top} m_f = sum_e y_e`. So
`prod_tets i^{-sum edges} = i^{-sum x - sum y} prod_{interior faces} (-1)^{m_f}`. The boundary phases `i^{sum x + sum y}` of (a) and `i^{-sum x - sum y}` of (c)
cancel **exactly**, and

    A[x,y] = D^{-2V} sqrt(prod d_x d_y) sum_{t,delta} (prod d)(prod {6j}) * S_0(n),   S_0(n) = prod_{interior faces} (-1)^{m_f} prod_{interior edges} (-1)^{n_e}.   (4.2)

So `A` is the D-003 sum with an extra sign `S_0(n)` per interior term (`n` = the full labelling): the entire difference between the TV-gauge data (D-004 type: `w^2 = (-1)^n d`,
`tau`) and the positive data of D-003 is `S_0`.

**Lemma 2 (proved; combinatorial identity).** `S_0(n) = i^{sum_e psi_e n_e}` with `psi_e = phi_e + 2 [e interior]`, `phi_e` the number of interior faces containing e.
(*Proof.* `(-1)^{m_f} = i^{a+b+c}` and collect the exponent of each edge.) With `c_e` the number of tetrahedra containing e, `phi_e = c_e` for an interior edge and `c_e - 1` for a boundary
edge (the link of a boundary edge is an arc with two boundary faces). The counts in the staircase are: `c = deg(v)` for the vertical edge at v (one tetrahedron per corner at v);
for a diagonal `delta_e`, `c = r_1 + r_2` where `r = 2` if e is a short edge (slots 0-1 or 1-2) of the triangle and `r = 3` if it is the long edge (slots 0-2) (checked by code: `phi_equals_c_...` in the results).

**Lemma 3 (proved under (a), (b); exact checks).** Suppose (a) every vertex of T has even degree and (b) each edge is the long edge of both of its triangles or of neither
(true for `T_min` and for `torus_lattice(Lx, Ly)`: every vertex has degree 6, the h and v edges are short in both of their triangles and the d edges are long in both; checked by code for 1 <= Lx, Ly <= 6, and `edge_roles_consistent`, `vertex_degrees_even` in the results for the five cases there). Then (i) `psi_e` is even for all interior edges, (ii)
`sum_{interior e} psi_e = 10 F + 2 (V+E) = 14 F = 0 mod 4`, and consequently **`S_0(n)` depends only on the residues mod 4 of the boundary labels (x,y)**; on the support
`S_0(x,y) = g(x) h(y)` with unimodular g, h; since `S_0` is real, g and h are +-1 up to a constant on each connected component of the support. (That h = g, i.e. that `A = G P_T G` with one matrix G, is **not** proved; it holds in every computed case: `phi_symmetric`, `phi_diag_all_plus`.)

*Proof.* (i) `psi = deg(v) + 2` (even by (a)) for vertical edges; `psi = 4+2 = 6` or `6+2 = 8` for diagonals (b). (ii) Per prism the three tetrahedra contain 3 + 4 + 3 = 10 interior-edge slots, and
`V = F/2`, `E = 3F/2` on the torus, F even. For the main claim, let `L` be the group of residues mod 4 of labellings n with every face sum even (a condition on n mod 2) and `chi(n) = i^{sum psi_e n_e}`,
a character of L. If n, n' in L have the same boundary residues, n - n' lies in `L_0 = {n in L: n_boundary = 0 mod 4}`. Such an n has n mod 2 = z a cocycle that vanishes on the boundary; since all
vertices of the staircase lie on the boundary there are no relative coboundaries, so `Z^1(M,dM;Z_2) = H^1(M,dM;Z_2)`, which by the long exact sequence is `Z_2`, generated by the indicator `z_0`
of the interior edges (it is a cocycle: every face has 0 or 2 interior edges). Hence `L_0` is generated by `2 e_j` (j interior) and the lift of `z_0` (boundary entries zero). `chi(2 e_j) = (-1)^{psi_j} = 1` by (i) and
`chi(z_0) = i^{sum_int psi} = 1` by (ii). So chi is trivial on `L_0` and `S_0 = chi` is a function of the boundary residues, a character of the subgroup `r(L)` of `(Z/4)^{2E}`; characters of subgroups extend
to the whole group, which is a product over x- and y-edges, whence the factorisation. ∎

*Exact checks.* `combinatorics` in the results gives, for `T_min`, `T_{2x2}`, `T_{3x2}`, `T_{3x3}`, `T_{4x2}`: the face multiplicities (each interior face in exactly two tetrahedra),
the identity for `phi_e`, (i) and (ii), and by Z_2 linear algebra that the space of cocycles vanishing on the boundary is one-dimensional with `psi`-sum 0 mod 4. For `T_min` the claim
was also verified exhaustively: of the 4^10 residue patterns of the ten labels, 8192 satisfy all face parities; the 256 boundary residue classes each carry a single value of `S_0` (0 violations).

**Theorem I (D-003).** For T satisfying (a), (b), `A = G_1 P_T G_2` with `G_1 = diag(g)`, `G_2 = diag(h)` diagonal +-1 matrices, i.e. `P_T[x,y] = g(x) h(y) Z_TV(T x I, staircase)[x,y]`; in all computed cases `h = g`.
*Proof.* (4.2) and Lemma 3. (Reality: `S_0` is a product of signs.) ∎

*Computed confirmation (independent evaluator, DG branch, `tv_state_sum.py`).* For `T_min` k = 2..6, `T_{2x2}` k = 1, 2, `T_{3x2}` k = 1 (full matrices; N = 10, 20, 35, 56, 84; 32, 528; 128):
`max | |A| - |P_T| |` between 5.6e-17 and 7.8e-16, identical supports, `A` real, the signed graph `Phi = sign(A P_T)` is balanced (every entry is `g(x) g(y)`; the support graph has 4 connected components, isolated labellings included, in every case except `T_min`, k = 2, where it has 7), `max |A - G P_T G| <= 7.8e-16` (one matrix G = diag(g), found by breadth-first search on the support and then checked on every entry), `A` idempotent to <= 1.5e-15, `trace A = (k+1)^2` to 1e-11. For `T_{2x2}`, k = 3 (N = 5600) four rows agree in modulus to 4.8e-18
with the repository's `staircase_rows` and the sign ratios are rank one. **The sign (-1)^t**: replacing the interior weights `(-1)^n d_n` by `d_n` leaves `A` unchanged in every case above
(`max_A_unsigned_minus_A_DG = 0`): on these cylinders `sum_int n` mod 2 is determined by x (the parity of `delta` is `z_x(e) + t_{head e}` and every vertex has in-degree 3), so the sign is invisible there. (M-005 section 4, Remark, records that the tent identities also hold with `d_t` in place of `w_t^2`; the sign is part of the cited weight `v_t^2` and is kept in (4.1), but it carries no information on these cylinders.)

## 5. D-004: the tent as the cylinder over a vertex move

**The ball.** For a vertex v of degree n whose star triangles `(v,u1,u2)` have distinct vertices, `B_v = join({v v'}, link(v))` is the union of the n tetrahedra `[v, v', u1, u2]`; its
boundary is the sphere `star(v) ∪ star(v')`, glued along the link. Its labels: `t` on `vv'` (the only interior edge), `x_e` on `v u`, `y_e` on `v' u` (e at v), `x_l` on the link edges. The 6j of the
tetrahedron is `{t y_{e1} x_{e1}; x_l x_{e2} y_{e2}}` (D-004), i.e. in the order `[v,v',u1,u2]`: `e01 = t`, `e12 = y_{e1}`, `e02 = x_{e1}`, `e23 = x_l`, `e03 = x_{e2}`, `e13 = y_{e2}`. Standalone, (E1) gives

    Z_TV(B_v; x,y) = D^{-(n+2)} prod_{e at v} v_{x_e} v_{y_e} prod_l v_{x_l} sum_t v_t^2 prod_{star triangles} tau.               (5.1)

**Proposition II (D-004; proved, algebra).** `P_v[x,y] = eps_v(x) eps_v(y) * (D^n / prod_l v_{x_l}) * Z_TV(B_v; x,y)`, with `eps_v(x) = (-1)^{sum_{e at v} floor(x_e/2)}` and the product over the link edges
of the n star triangles. The factor `D^n / prod_l v_l` is exactly DG (4.25). *Proof.* Insert (5.1): the link factors and D^n cancel, leaving `D^-2 prod_e v_{x_e} v_{y_e} sum_t v_t^2 prod tau`; `tau = G` (Lemma 1), `v_t^2 = w_t^2`, and
`v_n = eps(n) w_n`. ∎ (The link edges and the vertices u_j carry no weight in `P_v` because in a stack of tents each is shared with, and weighted by, the neighbouring tents; see Proposition III.)

*Computed confirmation.* `T_{2x2}` k = 1, 2 and `T_{3x2}` k = 1, every vertex (degree 6), every (x, y) in the basis and every y of the n labels at v (inadmissible y give zero):
`max |P_v - eps_v eps_v D^n/prod v_l Z_TV(B_v)| <= 7.2e-16`; the ball amplitude does not depend on the order of (u1, u2) in the tetrahedra (<= 6.1e-16), as it must by Lemma 1.
The control with the plain Racah-Wigner symbol (no phase) is not idempotent (`tests/test_projector_identification.py`, after T-038).

**Proposition III (stack of tents; cited + checked).** Let `Z_v := E_v P_v E_v` (E_v = diag(eps_v)) be the DG-branch tent, i.e. the standalone ball amplitude with the factor D^n/prod v_l. Order the vertices
v_1, ..., v_V and let `M_stack` be the union of the V balls glued along the intermediate surfaces `Sigma_i` (the surface obtained from T by moving v_1, ..., v_i). `M_stack` is a triangulation of T x [0,1] with
the same boundary as the staircase. Evaluating (E1) on `M_stack` gives, edge by edge: each intermediate edge (between a moved and an unmoved vertex) is created by one tent as a `y_e` (weight v) and consumed by another as an
`x_e` (weight v), so it appears with `v^2`, the interior weight; each vertex of T appears twice (v and v') with D^-1 each, i.e. `D^{-2V}` in total, which is `D^-2` per tent. Hence
`A(M_stack) = Z_{v_1} Z_{v_2} ... Z_{v_V}` (row convention, `A[x,z] = sum_y Z_1[x,y] Z_2[y,z]`, composition in the order of the moves) as matrices, by the gluing rule BK10 Thm 4.4(1). By BK10 Thm 4.4(2) (and Thm 3.4: the two decompositions of T x I agree on the boundary and
are related by moves not touching it), `A(M_stack) = A(staircase)` **when the cited theorem applies to the singular Delta-complexes in question** (C2).

*Computed confirmation (exact, no gauge).* `max |Z_{v_1}...Z_{v_V} - A_staircase|` = 2.1e-16 (`T_{2x2}`, k = 1), 5.9e-17 (`T_{2x2}`, k = 2, N = 528), 6.9e-17 (`T_{3x2}`, k = 1). The `Z_v` are idempotent
(<= 6.1e-16) and pairwise commute (<= 2.8e-16), so their product is a projector with rank = trace = (k+1)^2 (9.0000000000 at k = 2). For the repository's own product `Pi = prod P_v` (principal branch): trace 4.0000000000, 9.0000000000, 4.0000000000,
moduli equal to `|A|` (<= 5.1e-16), identical supports, and the signed graph `sign(A Pi)` is balanced (a +-1 diagonal gauge). This last statement, `Pi = G' A G'`, is verified, not proved (C3): the tent gauges `E_v` do not commute with the other tents' moves in an obvious way. For
rank questions the DG-branch product `prod Z_v = A` is the object with a proof via Prop. III, and its rank is the trace.

## 6. The rank

`P_T` is related by diagonal +-1 matrices to `A` (conjugate by G in all computed cases), which is `A_N = Z_TV(N x I)` of BK10 Def. 4.2 / Thm 4.4(3) in the basis of labellings (BK10 `H(N) = sum_l H(N,l)`, with `H(C,l)` one-dimensional
for multiplicity-free SU(2)_k; a change of basis vector in each `H(C,l)` conjugates the matrix by a diagonal matrix and does not change the rank). Hence
`rank P_T = rank A = dim Im A_N = dim Z_TV(T^2)` (Thm 4.4(4); DG (4.22)), which is `(k+1)^2` by the chain recorded in `M-004-sources.md` (Turaev-Virelizier Lemma 11.3, Müger Thm 7.10: `Z(C_k) = C_k boxtimes C_k^rev`).
This is the identification that the rank claims of #16-#18, #24 were waiting for. The numerical agreement `trace P_T = (k+1)^2` for all computed cases is in the table above and in `results/minimal_k2_12.json`.

## 7. What is cited, proved, checked, open

| link | status |
|---|---|
| BK10 Def. 4.2, Thm 4.4 (gluing, invariance, projector, image) | cited (read) |
| DG (E1), (3.5), (A8), (4.22), (4.25) | cited (read) |
| `G = tau` (Lemma 1), the weight dictionary, the unsigned/branch relations | proved here (algebra), exact to 5.6e-16 on all symbols, k <= 6 |
| (4.2) `A = D-003 sum x S_0`, Lemma 2, Lemma 3, Theorem I | proved here for T with (a), (b) (`h = g` only checked); exact checks on 5 triangulations (combinatorics) and 8 full-matrix cases |
| Prop. II (D-004 = ball amplitude) | proved here (algebra); checked on 3 cases |
| Prop. III (stack = product of tents; stack = staircase) | gluing: cited (BK10 4.4(1)); invariance: cited (4.4(2)) subject to (C2); checked exactly on 3 cases |
| (k+1)^2 | M-004 chain (cited, class unchanged) |
| **(C1)** categorical `Z(F,l)` of a tetrahedron = G in some basis | asserted by DG (E1), remarked by BK10 p. 16 and BW pp. 23-24; **not re-derived**. Supporting, not sufficient: `tau` satisfies the axioms the invariance proof uses (S), (O), (BE) with weights `v^2` (M-005 section 2, exact for k <= 12/18), and the stack/staircase agreement above is a non-trivial consequence of them |
| **(C2)** BK10 Thm 3.4/4.4 for Delta-complexes with loops and multiple edges (T_min, T_{2x2}) | not verified (D-010 already flags this); verified numerically as the stack = staircase equality |
| **(C3)** `prod P_v = G' A G'` for the principal-branch tents | verified in 3 cases, not proved |
| `S_0` argument for T not satisfying (a), (b) | not treated (the gauge is then not a character on L_0; no example needed in the repository) |

## 8. Option for the author: record it as a modelling input

If the author prefers not to rest the rank claims on (C1)-(C3), the identification can be recorded as a **modelling input**: "the TV cylinder operator of the model is defined by (4.1) (equivalently by D-003 / D-004 in the
normalisation fixed above); this is the Dittrich-Geiller (E1) state sum, which is the Turaev-Viro/Barrett-Westbury/Balsam-Kirillov construction for SU(2)_k". Support for the input that is independent of the sources: the exact identities (S), (O), (BE) of
`tau` with weights `v^2` (M-005), Lemma 1, Theorem I and Propositions II-III (with the exact stack = staircase equality), idempotence and rank `(k+1)^2` of `A` for all computed cases. This is the author's choice;
nothing here changes a class.

## 9. Reproduction

    export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
    PYTHONPATH=src python scripts/verify_projector_identification.py configs/projector_identification.json results/projector_identification.json   # about 3 minutes
    PYTHONPATH=src python -m pytest -q tests/test_projector_identification.py

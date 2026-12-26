# Identification of the repository's projectors with the Turaev-Viro cylinder operator (issue #37)

**Current status (2026-12-26): merged. The evidence classes that rest on this note were approved by the author (PRs #85, #88, #90) and are listed in `Math/EVIDENCE_LOG.md`. Remarks below such as "draft", "not reviewed" or "nothing is marked proved" are dated history; reviews are in `Math/reviews/`.**

**Status: DRAFT. Adversarial reviews `Math/reviews/PROJID-r1.md` (PR #51) and `PROJID-r2.md` (PR #57; accept with minor fixes: Theorem I needed connectedness and orientability) applied; reviewed in rounds 1-3 (accept or accept-with-fixes; round 3, `PROJID-r3.md`, PR #64: accept with wording fixes). The round-3 wording fixes themselves have not been re-reviewed, and nor have the edits of 2026-12-26. (C1) and (C2), open when those reviews were written, are now addressed in reviewed drafts (see the update below). This is not `proved`.** Theorem I is stated for closed, connected, orientable surfaces (narrowed from all closed surfaces), and the rank statement for the torus. No evidence class and no frozen statement is changed. The note
derives, term by term, how the D-003 amplitude `P_T` and the D-004 amplitude `P_v` are the Turaev-Viro (TV) cylinder operator
`Z(T x I)` and its tent factors in the normalisation of one cited construction, states every convention mapping and the origin of the
Frobenius-Schur (FS) phases, and says precisely which links are cited, which are proved here, which are only checked, and which are open.
Evidence is in `results/projector_identification.json` (script `scripts/verify_projector_identification.py`, evaluator
`src/tvtorus/tv_state_sum.py`, config `configs/projector_identification.json`, test `tests/test_projector_identification.py`).

## Update (2026-12-26): (C1), (C2), the identities and the rank

All results named here are reviewed drafts, none is `proved`, and each holds only under the inputs listed.

* **(C1)**: `skein-normalisation.md` Theorem D (reviews SKEIN-r1 to r4) establishes it for the Temperley-Lieb category C of that note, whose quantum dimensions are DG's signed ones, in Balsam-Kirillov's formulation. It cites Wenzl's recursion, Masbaum-Vogel Theorems 1, 2 and BK10's definitions; BW's text is not used. Applying BK10 Thm 4.4(2)-(4) still rests on BK10 Lemmas 3.5, 3.6, whose printed proofs are incomplete.
* **(C2)**: `singular-complexes.md` Theorem B (SINGULAR-r3: accept with wording fixes) gives relative invariance, gluing and idempotence of the (E1) sum on arbitrary Delta-complexes, without (C1) or BK10's theorems. Conditions: the relative Alexander theorem (Turaev-Viro 1992, Theorem 3.2.A, cited; the theorems it rests on are located in Alexander 1930); no other PL input (PL-INPUTS-r1); and orthogonality, tetrahedral symmetry and the 2-3 identity at level k.
* **The identities, every k >= 1**: either `BE-specialisation.md` (BE-SPEC-r2: accept; cites Sears' transformation) or `skein-normalisation.md` Theorems B, C (cite Masbaum-Vogel and Wenzl). Symmetry also follows from the Racah formula (`BE-gauge.md` section 2).
* **Projectors**: with Theorem I below (also a reviewed draft) and `singular-complexes.md` 3.5, `P_T` is a projector for every closed, connected, orientable T satisfying (b), `T_min` and every lattice included, for every k. (C1) is not needed.
* **Rank (k+1)^2 on the torus**, without (C1) or the M-004 chain: at `T_min`, `skein-normalisation.md` Theorem E and Corollary E' (reviewed: SKEIN-r4, accept with minor fixes; and SKEIN-r5; cited inputs, all published and read: Masbaum-Vogel 1994 pp. 361-362, Theorems 1-3, p. 367; Lickorish, Pacific J. Math. 149 p. 338 and 159 pp. 338-339); for triangulated tori, its section 8.6 (in addition Turaev-Viro 1992 and Matveev-Piergallini); for the remaining Delta-complex tori, the independence of the rank from the surface structure, `singular-complexes.md` 3.5.3-3.5.4 (Lickorish, Theorem 5.9).
* **Triangulated tori and the original theory.** By Turaev-Viro 1992, pp. 870-872 and 888 (read), for a triangulated torus K whose staircase `K x I` is a triangulation, the (E1) operator `A_K` is literally their `Phi_{id_K}` for the data of their Section 7.1 at `q_0 = e^{i pi/(k+2)}`: (5), p. 870, has the weights of (E1), their symbol (15), p. 888, is tau, their `w_i` is DG's `v_j` and `w^2 = D^2`; `Q(K) = C(K)/Ker Phi_{id_K}` (p. 871) does not depend on K (p. 872). So `rank A_K = dim Q(K)` with no category, no (C1) and no Balsam-Kirillov. (C1) matters only for comparison with Balsam-Kirillov's formulation. Their invariance theorems assume their conditions (*), (**), (***) (for these data: their Theorem 7.2, or the identities above).

## 0. Result in one paragraph

Take the TV state sum with boundary of Balsam-Kirillov (BK10, Def. 4.2) in the explicit SU(2)_k form of Dittrich-Geiller (DG, eq. (E1)):
boundary vertices carry D^-1, interior vertices D^-2, boundary edges v, interior edges v^2, tetrahedra G, with v_j = (-1)^j sqrt(d_j)
(so v_j^2 = (-1)^{2j} d_j, the quantum trace of a strand) and G = F/(v_m v_n), F = (-1)^{i+j+k+l} sqrt(d_m d_n) {6j} (DG (A8)).

1. **(proved here, elementary)** G^{ijm}_{kln} = i^{-(sum of the six twice-spins)} {ijm;kln}, i.e. exactly the repository's tetrahedron symbol
   `tau = tet_phase * sixj`. The i^{-sum j} phase is therefore the combination of the sign (-1)^{i+j+k+l} of (A8) and the phases of
   1/(v_m v_n); both are FS data. (Section 3.)
2. **(proved here for closed, connected, orientable triangulated surfaces satisfying (b): each edge is the long edge of both of its triangles or of neither; such a surface also satisfies (a): every vertex has even degree; this includes the torus triangulations used; plus exact checks)** For the staircase triangulation of T x I (D-003), the TV amplitude
   `A = Z_TV(T x I)` of (E1) satisfies `A[x,y] = g(x) g(y) P_T[x,y]` with one function `g = +-1` of the boundary colouring, i.e. `A = G P_T G`, `G = diag(g)` (the equality of the two gauge functions is due to review r2, finding G2); the
   weights `w_t`, the sign (-1)^t and the phases i^{-sum j} contribute only this diagonal gauge. (Section 4.)
3. **(proved here, algebra)** The D-004 amplitude is, entry by entry, the TV amplitude of the 3-ball `B_v = join({v v'}, link(v))` times the
   DG factor D^n / prod_l v_l, up to the diagonal gauge eps_v(x) eps_v(y), eps_v(x) = (-1)^{sum_{e at v} floor(x_e/2)} (the difference between the
   principal square root used for the boundary weights in D-004 and the DG branch). One global gauge `E(x) = (-1)^{sum_{all e} floor(x_e/2)}` serves every vertex, so
   `prod_v P_v = E A(M_stack) E` (proved, algebra and gluing), and `A(M_stack)` equals the staircase `A` (relative invariance: `singular-complexes.md` Theorem B, under the conditions of the update above; or cited from BK10 subject to (C1) and, for singular complexes, (C2); checked). This item concerns T for which every star triangle of every vertex has three distinct vertices. (Section 5.)
4. **(cited + checked; through BK10 it needs (C1), and (C2) for singular complexes: both now have reviewed drafts, see the update above)** Therefore `P_T` is, up to the diagonal +-1 change of basis G, the projector `A_N = Z_TV(N x I)` of BK10 Thm 4.4(3), whose image
   is `Z_TV(N)` (Thm 4.4(4)); for T a torus its rank is dim Z_TV(T^2) = (k+1)^2 by the M-004 chain. The product of the repository's tents is `E A E`; that its
   rank is that of the common image of the `P_v` uses their commutation (`M-005-commuting-tents.md`, reviewed draft). (Section 6.)

What this note itself does **not** derive from the cited texts (Section 7; for the later reviewed drafts see the update above): (C1) that one choice of basis vectors in the one-dimensional triangle spaces makes
the categorical tetrahedron amplitudes of BK10/BW all equal to DG's G simultaneously, with face pairing 1 (DG asserts the formula; BK10 and BW
remark it; I could not check it against the categorical definition); (C2) the application of the cited theorems whenever the staircase or tent
stack is not simplicial; among the lattices, those with a side <= 2, and `T_min` (for `Lx, Ly >= 3` the staircase and the tent stack are simplicial). The former
item (C3), the tent product, is now proved (Section 5), and so is `h = g` in Theorem I (Section 4).
Section 8 sets out the alternative of recording the identification as a modelling input.

## 1. Sources actually read in this session

All from the arXiv PDFs, text extracted and, where a formula was garbled, the page rendered and read as an image.

* **BK10** B. Balsam, A. Kirillov Jr., *Turaev-Viro invariants as an extended TQFT*, arXiv:1004.1533v3. Read: Introduction, Sections 1, 3 and 4.
  Def. 4.2 (p. 17-18): `Z_TV(M) = D^{-2 v(M)} sum_l Z_TV(M,l) prod_e dl(e)^{n_e}` with `v(M)` = number of internal vertices + 1/2 (number of
  vertices on the boundary) and `n_e` = 1 for an internal edge, 1/2 for a boundary edge; the remark on p. 16 that for a tetrahedron this is
  [BW1996] and "if C is the category of representations of quantum sl2, these numbers are the 6j-symbols". Thm 4.4 (p. 18): (1) gluing,
  (2) invariance under change of polytope decomposition that agrees on the boundary, (3) `A_N = Z_TV(N x I)` is a projector, (4) `Z_TV(N) = Im A_N`
  is a PL invariant. Thm 3.4 (p. 12): any two polytope decompositions agreeing on the boundary are related by moves M1-M3 and their inverses not touching the boundary. Def. 3.1 (p. 11): a polytope
  decomposition is a cellular decomposition "which can be obtained from a triangulation by a sequence of moves M1-M3"; the cell maps need not be injective on the boundary
  (remark, p. 11). Section 1 (p. 2): a choice of `sqrt(d_X)` is fixed for every simple `X`, with `sqrt(d_X) = sqrt(d_{X*})`.
* **BW** J. Barrett, B. Westbury, *Invariants of piecewise-linear 3-manifolds*, arXiv:hep-th/9311155. Read: Sections 1, 3, 5, and Def. 4.10 (p. 19: "singular manifolds", complexes in which the link of every edge is a circle and the link of every face two points). Thm 5.1 (p. 19):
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

*(2026-12-26.)* Since then Turaev-Viro 1992 has been read (copy supplied by the author, not in the repository; for this note, pp. 869-872 and 888-889), and `skein-normalisation.md` Theorem A evaluates the tetrahedron network against the Racah-Wigner normalisation in the category C (citing Masbaum-Vogel).

## 2. Conventions: the dictionary

Twice-spin labels n = 2j in 0..k throughout (NOTATION.md). The repository's [n], d_n = [n+1], D^2 = sum d_n^2, Delta and the q-6j
`{j1 j2 j3; j4 j5 j6}` coincide term by term with DG (A3), (A4), (A5)-(A7) (M-008 section 1); `F` is DG (A8) and no further mapping is needed.

| quantity | repository | cited construction (DG (E1) / BK10 Def. 4.2) | relation |
|---|---|---|---|
| vertex weight | `D^{-2V}` in D-003 (2V boundary vertices); `D^-2` in D-004 (v and v') | D^-1 per boundary vertex, D^-2 per interior vertex; BK10: `D^{-2 v(M)}`, `v(M)` counting boundary vertices with 1/2 | identical |
| boundary edge | `sqrt(d_n)` (D-003); `w_n = principal sqrt((-1)^n d_n)` (D-004) | `v_n = i^n sqrt(d_n)` (DG branch); BK10 `dl^{1/2}` | `v_n = eps(n) w_n`, `eps(n) = (-1)^{floor(n/2)}`; `v_n = i^n sqrt(d_n)`, `w_n = i^{[n odd]} sqrt(d_n)`; the branch of BK10's `dl^{1/2}` is a fixed but free choice (BK10 Section 1, p. 2), which is what permits taking DG's `v_n` |
| interior edge | `d_n` (D-003: positive); `w_n^2 = (-1)^n d_n` (D-004) | `v_n^2 = (-1)^n d_n = dim_q`, the quantum trace (DG (3.5)); BW `dim_q` | D-004 identical; D-003 differs by `(-1)^n`, see Lemma 3 |
| tetrahedron | `{6j}` (D-003); `tau = i^{-(sum of 6)} {6j}` (D-004) | `G = F/(v_m v_n)` | Lemma 1: `G = tau` exactly |
| 6j argument order | `{e01 e12 e02; e23 e03 e13}` for the ordered tetrahedron `[a0,a1,a2,a3]` | `{i j m; k l n}` | `i=e01, j=e12, m=e02, k=e23, l=e03, n=e13`; `m,n` are opposite edges; no ordering convention is needed because `G` is totally symmetric (Lemma 1) |
| `K`, `dim C` | `D^2 = sum d_n^2` | `K = sum dim_q^2 = sum v_j^4 = D^2` (DG (A4)) | identical |

**Face and theta normalisation.** In the multiplicity-free case each triangle space `H(C,l)` (BK10 (4.1)) is one-dimensional. The 6j `{..}` of the repository is the unitary (Racah-Wigner, `Delta`-normalised)
one, i.e. the trivalent vertices are normalised so that the theta net is `sqrt(d_a d_b d_c)`-free; the factors `sqrt(d_m d_n)` of `F` and the `1/(v_m v_n)` of `G` are the only place where
theta/triangle normalisations enter, and no separate face factor appears in (E1). A different choice of basis vector in a `H(C,l)` multiplies the amplitude of a cylinder by diagonal factors on the boundary labellings,
i.e. conjugates/equivalences the matrix by a diagonal matrix, so it cannot change the rank.

*(2026-12-26.)* For the category C, `skein-normalisation.md` Theorem A (reviewed draft) shows that dividing each trivalent vertex by `sqrt(theta)` turns the tetrahedron network into `G = tau`, and Theorem D that the face pairing is then 1.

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
module is orthogonal: they state the value of the spherical element `w` (`+1` on integer and `-1` on half-integer spin at q = 1), and I infer from `dim_q V = tr_V(w)` that the
sign of the quantum dimension is `(-1)^{2j}`; the direct source of `v_j^2` is DG (3.5). (ii) The F-symbol (A8) carries the sign `(-1)^{i+j+k+l}`. (iii) The symmetric symbol is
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

**The amplitude.** For a closed Delta-complex surface T (triangles `(p,q,r)` with edges `e_pq, e_qr, e_pr`; connectedness and orientability are assumed from Lemma 3 on) the staircase of D-003 has the tetrahedra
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
for a diagonal `delta_e`, `c = r_1 + r_2` where `r = 2` if e is a short edge (slots 0-1 or 1-2) of the triangle and `r = 3` if it is the long edge (slots 0-2) (checked by code: `phi_equals_c_plus_0_interior_or_c_minus_1_boundary` in the results).

**Lemma 3 (proved for T closed, connected, orientable, under (a), (b); exact checks).** Let T be closed, connected and orientable and suppose (a) every vertex of T has even degree and (b) each edge is the long edge of both of its triangles or of neither
(true for `T_min` and for `torus_lattice(Lx, Ly)`: every vertex has degree 6, the h and v edges are short in both of their triangles and the d edges are long in both; checked by code for 1 <= Lx, Ly <= 6, and `edge_roles_consistent`, `vertex_degrees_even` in the results for the five cases there). Then (i) `psi_e` is even for all interior edges, (ii)
`sum_{interior e} psi_e = 10 F + 2 (V+E) = 14 F + 2 chi(T) = 0 mod 4`, and consequently **`S_0(n)` depends only on the residues mod 4 of the boundary labels (x,y)**; on the support
`S_0(x,y) = g(x) h(y)` with unimodular g, h. (Theorem I shows that one may take `h = g = +-1`.)

*Proof.* (i) `psi = deg(v) + 2` (even by (a)) for vertical edges; `psi = 4+2 = 6` or `6+2 = 8` for diagonals (b). (ii) Per prism the three tetrahedra contain 3 + 4 + 3 = 10 interior-edge slots; each of the V + E interior
edges has the extra 2 in psi; `E = 3F/2` and `V = chi(T) + F/2`, so `V + E = chi(T) + 2F`. F is even (`3F = 2E`) and chi(T) is even (T orientable). For the main claim, let `L` be the group of residues mod 4 of labellings n with every face sum even (a condition on n mod 2) and `chi(n) = i^{sum psi_e n_e}`,
a character of L. If n, n' in L have the same boundary residues, n - n' lies in `L_0 = {n in L: n_boundary = 0 mod 4}`. Such an n has n mod 2 = z a cocycle that vanishes on the boundary; since all
vertices of the staircase lie on the boundary there are no relative coboundaries, so `Z^1(M,dM;Z_2) = H^1(M,dM;Z_2)`, which by the long exact sequence is `Z_2` (T connected), generated by the indicator `z_0`
of the interior edges (it is a cocycle: every face has 0 or 2 interior edges). Hence `L_0` is generated by `2 e_j` (j interior) and the lift of `z_0` (boundary entries zero). `chi(2 e_j) = (-1)^{psi_j} = 1` by (i) and
`chi(z_0) = i^{sum_int psi} = 1` by (ii). So chi is trivial on `L_0` and `S_0 = chi` is a function of the boundary residues, a character of the subgroup `r(L)` of `(Z/4)^{2E}`; a character of a subgroup extends
to the whole group (divisibility of U(1)), which is a product over x- and y-edges, whence the factorisation. ∎

*Exact checks.* `combinatorics` in the results gives, for `T_min`, `T_{2x2}`, `T_{3x2}`, `T_{3x3}`, `T_{4x2}`: the face multiplicities (each interior face in exactly two tetrahedra),
the identity for `phi_e`, (i) and (ii), and by Z_2 linear algebra that the space of cocycles vanishing on the boundary is one-dimensional with `psi`-sum 0 mod 4. For `T_min` the claim
was also verified exhaustively: of the 4^10 residue patterns of the ten labels, 8192 satisfy all face parities; the 256 boundary residue classes each carry a single value of `S_0` (0 violations).

**Theorem I (D-003).** Let T be a closed, connected, orientable surface satisfying (b). Then (a) holds, and `A = G P_T G` with one diagonal matrix `G = diag(g)`, `g = +-1`,
i.e. `P_T[x,y] = g(x) g(y) Z_TV(T x I, staircase)[x,y]`.

*Proof.* The argument for `h = g` (steps 1, 3, 4, 5) is that of review r2 (`Math/reviews/PROJID-r2.md`, finding G2), re-derived and checked here.
1. *Orientation.* Orient T and let `e_f = +-1` compare the vertex order of the triangle f with the orientation. Since `boundary[012] = [12] - [02] + [01]`, the direction induced by f on a side,
relative to the direction of the edge, is `e_f s` with `s = +1` for the sides in slots 0-1 and 1-2 (short) and `s = -1` for the side in slots 0-2 (long). The two sides glued to an edge have opposite induced
directions, and by (b) the same s, so they lie in triangles with `e_f = -e_g` (in particular in different triangles). The dual graph is therefore bipartite; the link of a vertex is a closed walk in it (a triangle may meet a vertex at several corners), so every degree is even: (a).
2. *Factorisation.* By 1, Lemma 3 applies: `S_0(x,y) = gamma(x) eta(y)` with characters gamma, eta of `(Z/4)^E`, on all pairs (x,y) of boundary residues that occur in L (the character of `r(L)` extends).
3. *The diagonal.* Let x have all face sums even and take `y = x`, `t = 0`, `delta = x`. Every face of the staircase then carries a triple `(x_1, x_2, x_3)` of one triangle of T or `(x_e, 0, x_e)`, so this labelling lies in L
(and if x is admissible at level k every face is admissible, and every tetrahedron of this labelling has a vertical edge labelled 0, so its 6j is non-zero and `(x,x)` lies in the support). Count, for an edge e of T, the tetrahedra containing its copies, side by side over the two triangles at e: `delta_e` gets 2 from a short side and 3 from a long one, and `x_e`, `y_e` together get 3 from a short side and 2 from a long one.
With `psi = c - 1` on boundary edges and `psi = c + 2` on interior ones (Lemma 2), `psi_{x_e} + psi_{y_e}` is 4 (short e) or 2 (long e), `psi_{delta_e}` is 6 or 8, and the total is 10 for every e. So `S_0(x,x) = i^{10 sum_e x_e} = (-1)^{sum_e x_e}`.
4. *Parity.* By 1 every edge is a side of exactly one triangle with `e_f = +1`, so `sum_e x_e` is the sum over those triangles of their face sums, which is even. Hence `S_0(x,x) = 1`.
5. *Conclusion.* By 2 and 4, `gamma(x) eta(x) = 1`, so `eta = conj(gamma)` on admissible labellings and `S_0(x,y) = gamma(x) conj(gamma(y))`. `S_0` is a product of signs, so on each connected component of the
graph on labellings whose edges are the pairs (x,y) with at least one non-vanishing interior term (the support of the term-wise amplitude, not of the sum, which could in principle cancel), `gamma(x)/gamma(x_0) = +-1` for a fixed `x_0` of that component.
Set `g(x) = gamma(x)/gamma(x_0)`; then `S_0(x,y) = g(x) g(y)` on the support, and outside it `A = P_T = 0`. Now use (4.2). ∎

Consequently `P_T` is conjugate to the TV amplitude A. (That A, and hence `P_T`, is a projector then follows from `singular-complexes.md` 3.5, under the conditions of the update at the head of this note, or from BK10 Thm 4.4(3) given (C1), (C2); it is also observed numerically in every computed case.)

*Check of the proof* (results sections `gauge_proof`, `other_genus`). For `T_min`, all `T_{LxxLy}` with `Lx, Ly <= 6`, and every connected orientable surface satisfying (b) glued from 2, 4 or 6 ordered triangles (81 up to relabelling of the triangles,
genus 0, 1, 2): the orientation signs, the even degrees, the total 10 per edge, `sum_int psi = 14F + 2 chi`, and `S_0(x,x) = 1`, with `S_0` evaluated directly from the faces and interior edges, on generators of the group of parity-admissible x
(exhaustively over `(Z/4)^E` when `E <= 9`); no failures. `A = G P_T G` also holds on a sphere (two triangles, k = 1, 2; four triangles, k = 1) and on a genus-2 surface (six triangles, k = 1; `trace A = 16`).

**Orientability cannot be dropped** (review r2, E1; section `rp2`). The projective plane obtained from the octahedron by the antipodal map (V = 3, E = 6, F = 4, all degrees 4) satisfies (a) and (b), but `sum_int psi = 58 = 2 mod 4`,
`S_0` is not a function of the boundary residues, `S_0(x,x) = -1` for some x, and `max ||A| - |P_T||` is 0.250 (k = 1) and 0.088 (k = 2). (For a non-orientable surface the state sum is in any case not the BK10 invariant of an oriented manifold.)

**The hypotheses (a), (b) are needed in part.** Without (a) the D-003 formula need not be a TV amplitude, and in the sampled cases it is not a projector: the reviewer enumerated the orientable two-vertex, four-triangle
Delta-complex tori and tested samples from each class (`review/checks/projid/check_random2v.py` and `.out`, PR #51; `review/checks/projid-r2/faila.py` and `.out`, PR #57). Every sample failing (a) (degrees (1,11) and (3,9); these also fail (b)) has idempotence
error 0.24-0.27 for k = 1, 2 and a support different from that of `A`, while `A` stays idempotent of trace `(k+1)^2`. With (a) but not (b), some samples give a projector and others do not (failures occur for degrees (2,10), at k = 2 only, (4,8) and (6,6)), so (b) is
not necessary but cannot simply be dropped. `cylinder_projector` does not check connectedness, orientability or (b) (the precondition is stated in its docstring) and should not be used for other T.

**What the cylinder checks cannot see.** The next paragraph does not test the FS-phase convention. The reviewer found that on the staircase cylinders the principal square root, the plain Racah-Wigner symbol with weights `(-1)^n d_n` or with `d_n`,
and the phase `i^{-sum}` with positive weights all give, up to a diagonal +-1 gauge, the same operator, idempotent with trace `(k+1)^2` (`review/checks/projid/check_stair.py` and `.out`, PR #51). Two checks discriminate the tetrahedron phase, i.e. reject the plain 6j: (i) the tents of
Section 5 (plain 6j is not idempotent) and (ii) a closed manifold: for S^3, the boundary of the 4-simplex, `D^{-10} sum prod v^2 prod G` equals `Z(S^3) = 1/D^2` for k = 1, 2, 3, whereas the plain 6j gives -0.125, 0.015625, -0.00691 in
place of 0.5, 0.25, 0.13820 (section `s3` of the results). Neither tests the sign of the interior weights or the branch of `v_j`: on S^3 the principal-branch `G`, and positive interior weights with either `tau` or the principal-branch `G`, give `1/D^2` as well
(review r2, G3; `variants` in section `s3`), and the tent identities also hold with `d_t` in place of `w_t^2` (M-005 section 4). That sign and that branch rest on the citation DG (E1), (3.5), not on a check in this note.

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
`A(M_stack) = Z_{v_1} Z_{v_2} ... Z_{v_V}` (row convention, `A[x,z] = sum_y Z_1[x,y] Z_2[y,z]`, composition in the order of the moves) as matrices, by direct inspection of (E1) (the intermediate boundary labels are summed and the weights multiply; this is the gluing rule, BK10 Thm 4.4(1)). By BK10 Thm 4.4(2) (and Thm 3.4: the two decompositions of T x I agree on the boundary and
are related by moves not touching it), `A(M_stack) = A(staircase)` **when the cited theorem applies**, which needs (C1) (BK10's theorem concerns the categorical amplitude, so it says nothing about (E1) until the two are identified) and applicability to the complexes in question (C2). For `Lx, Ly >= 3` the staircase and the tent stack of `torus_lattice(Lx, Ly)` are simplicial complexes (section `simplicial` of the results, for (3,3), (3,4), (4,4), (5,5); in general every
vertex pair then spans at most one edge of T), so they are triangulations and Thm 3.4/4.4 apply directly (given (C1)). For `T_min` and the lattices with `Lx <= 2` or `Ly <= 2` they are singular, and BK10 Def. 3.1 asks for more than a Delta-complex: each decomposition must
be reachable from a triangulation by the moves M1-M3. **That reachability has not been shown here.** *(2026-12-26.)* `singular-complexes.md` Theorem A now verifies it, and its Theorem B gives `A(M_stack) = A(staircase)` for the (E1) sum on every size, singular or not, without (C1) or BK10's theorems (reviewed draft; conditions in the update at the head of this note). BW Thm 5.1 does not apply as it stands: the oriented singular manifolds of BW Def. 4.10 (p. 19: the link of every edge a circle, of every face two points) are closed, whereas `T x I` has boundary. At most the relative local equality (BW p. 21) could give an alternative route; this has not been checked.

**Proposition IV (one global gauge; proved, algebra).** Let T be as in Proposition II at every vertex (every star triangle has three distinct vertices; `T_min` and lattices with a side equal to 1 have no `P_v`, and `vertex_projectors` raises for them). Let `E(x) = (-1)^{sum_{all edges e of T} floor(x_e/2)}` and `E = diag(E(x))`. Then `P_v = E Z_v E` for every v, and therefore `prod_v P_v = E (prod_v Z_v) E = E A(M_stack) E`, products taken in the same order.
*Proof.* `Z_v[x,y] = 0` unless x and y agree off the edges at v. For such x, y the factors of `E(x) E(y)` belonging to edges not at v are squares of signs and cancel, so `E(x) E(y) = eps_v(x) eps_v(y)`; now use Proposition II and Proposition III, and `E^2 = 1` between consecutive factors. ∎
Hence, for such T, `prod P_v = E A(M_stack) E` is an identity between (E1) amplitudes that needs neither (C1) nor (C2), and `prod P_v = E A E`, with A the staircase amplitude, holds as soon as `A(M_stack) = A` (by `singular-complexes.md` Theorem B, a reviewed draft, under the conditions at the head of this note; or by citation of BK10 Thm 4.4(2): conditional on (C1) for `Lx, Ly >= 3`, and on (C1) and (C2) when a side equals 2; verified numerically in the computed cases). This replaces the former open item (C3): the tent gauges `E_v` need not commute with anything, because they can be chosen to be the same matrix E.

No parity condition enters Propositions II and IV. At a vertex of odd degree the tents still multiply to `E A E`, but (b) fails and `P_T` need not be gauge-equivalent to A nor idempotent.

*Computed confirmation (exact, no gauge).* `max |Z_{v_1}...Z_{v_V} - A_staircase|` = 2.1e-16 (`T_{2x2}`, k = 1), 5.9e-17 (`T_{2x2}`, k = 2, N = 528), 6.9e-17 (`T_{3x2}`, k = 1). The `Z_v` are idempotent
(<= 6.1e-16) and pairwise commute (<= 2.8e-16), so their product is a projector with rank = trace = (k+1)^2 (9.0000000000 at k = 2). For the repository's own product `Pi = prod P_v` (principal branch): trace 4.0000000000, 9.0000000000, 4.0000000000, and, confirming Proposition IV with E,
`max |P_v - E Z_v E|`, `max |Pi - E (prod Z_v) E|` and `max |Pi - E A E|` below 1e-12 (`max_Pv_minus_E_Zv_E`, `max_Pi_minus_E_Zproduct_E`, `max_Pi_minus_E_A_E`).

## 6. The rank

Let T be a triangulated torus satisfying (b) (hence (a)). Then `P_T = G A G` (Theorem I), where `A` is `A_N = Z_TV(N x I)` of BK10 Def. 4.2 / Thm 4.4(3) in the basis of labellings (BK10 `H(N) = sum_l H(N,l)`, with `H(C,l)` one-dimensional
for multiplicity-free SU(2)_k; a change of basis vector in each `H(C,l)` conjugates the matrix by a diagonal matrix and does not change the rank). Hence
`rank P_T = rank A = dim Im A_N = dim Z_TV(T^2)` (Thm 4.4(4); DG (4.22)), which is `(k+1)^2` by the chain recorded in `M-004-sources.md` (Turaev-Virelizier Lemma 11.3, Müger Thm 7.10: `Z(C_k) = C_k boxtimes C_k^rev`).
This is the identification that the rank claims of #16-#18, #24 were waiting for; by this route it is conditional on (C1), and also on (C2) whenever the staircase or tent stack is not simplicial; among the lattices, those with a side <= 2, and `T_min`.

*(2026-12-26.)* The count `(k+1)^2` now also has a route in reviewed drafts that uses neither (C1) nor this chain (update at the head of this note).

**Which spherical structure.** (E1) uses the signed quantum dimensions `v_j^2 = (-1)^{2j} d_j` (BW p. 24), whereas step 1 of `M-004-sources.md` takes the unitary spherical structure, `d_j > 0`. These are two spherical structures on one fusion category, differing by the
character `(-1)^{2j}` of its Z_2-grading; the state sum (E1) is that of the former. The count is unaffected: `dim C = sum d_j^2 = D^2` is the same, and the simple objects of the centre Z(C) (simple objects of C with half-braidings) depend only on the monoidal structure,
not on the spherical one. So `dim Z_TV(T^2) = card Irr(Z(C))` ([TV10] Lemma 11.3, for either structure) is the number `(k+1)^2` computed in M-004 with the unitary one.
*(2026-12-26.)* `skein-normalisation.md` Section 8 adds that C is modular with its signed spherical structure (reviewed draft).

For the product of tents (T as in Proposition IV; same conditions (C1), (C2), or `singular-complexes.md` Theorem B in their place for `prod P_v = E A E`), `prod P_v = E A E` (Proposition IV) has rank `rank A = (k+1)^2`; that this is the dimension of the ground space of `H = sum_v (1 - P_v)` also uses that the `P_v` are commuting projectors (`M-005-commuting-tents.md`, reviewed draft). The numerical agreement `trace P_T = (k+1)^2` for all computed torus cases is in Section 4, "Computed confirmation", and in `results/minimal_k2_12.json`.

## 7. What is cited, proved, checked, open

| link | status |
|---|---|
| BK10 Def. 4.2, Thm 4.4 (gluing, invariance, projector, image) | cited (read) |
| DG (E1), (3.5), (A8), (4.22), (4.25) | cited (read) |
| `G = tau` (Lemma 1), the weight dictionary, the unsigned/branch relations | proved here (algebra), exact to 5.6e-16 on all symbols, k <= 6 |
| (4.2) `A = D-003 sum x S_0`, Lemma 2, Lemma 3, Theorem I (`A = G P_T G`) | proved here for closed, connected, orientable T with (b) (`h = g`: argument of review r2); exact checks on 5 triangulations (combinatorics), the `gauge_proof` surfaces and 8 torus + 4 genus-0/2 full-matrix cases |
| Prop. II (D-004 = ball amplitude) | proved here (algebra) for three distinct vertices per star triangle; checked on 3 cases |
| Prop. III (stack = product of tents; stack = staircase) | product: direct from (E1); invariance: `singular-complexes.md` Theorem B (reviewed draft, conditions above), or cited (4.4(2)) subject to (C1) and (C2); checked exactly on 3 cases |
| Prop. IV (`prod P_v = E A(M_stack) E`) | proved here (algebra) under the hypothesis of Prop. II at every vertex; checked on 3 cases |
| S^3 value `1/D^2` with G (not with plain 6j) | checked, k = 1, 2, 3; does not test the interior sign or the branch of `v_j` |
| (k+1)^2 | M-004 chain (cited, class unchanged); or `skein-normalisation.md` Theorem E, section 8.6 and `singular-complexes.md` 3.5 (reviewed drafts, conditions above; no (C1)) |
| **(C1)** there is one choice of basis vector `e_C` in every `H(C,l)` (each oriented triangle with labelling) such that all tetrahedra, in all orientations, have amplitude G **simultaneously**, and the pairing `H(c') x H(c'') -> k` of BK10 Def. 4.2 equals 1 on the chosen pair | asserted by DG (E1), remarked by BK10 p. 16 and BW pp. 23-24 (BW: amplitudes equal under permutations, which does not fix the pairing); **not re-derived**. Supporting, not sufficient: (S), (O), (BE) for `tau` with weights `v^2` (M-005 section 2), the stack/staircase agreement and the S^3 value. *2026-12-26:* reviewed draft for the category C, `skein-normalisation.md` Theorem D |
| **(C2)** whenever the staircase or tent stack is not simplicial; among the lattices, those with a side <= 2, and `T_min`: the staircase and tent stack are polytope decompositions in the sense of BK10 Def. 3.1 (reachable from a triangulation by M1-M3), so that Thm 3.4/4.4 apply | not shown in this note (D-010 already flags the issue). *2026-12-26:* for the (E1) sum, reviewed draft in `singular-complexes.md` Theorem B (conditions above); stack = staircase verified numerically where the stack exists (sides equal to 2). Not needed for `Lx, Ly >= 3` (simplicial) |
| T not closed, connected and orientable, or not satisfying (b) | not treated; D-003 need not be the TV amplitude or a projector there (Section 4) |

## 8. Option for the author: record it as a modelling input

*(2026-12-26.)* (C1) and (C2) now have reviewed drafts, and the projector and rank statements need not rest on (C1) at all (update at the head of this note). The option remains open to the author; the text below is as written before those drafts.

If the author prefers not to rest the rank claims on (C1)-(C2), the identification can be recorded as a **modelling input**: "the TV cylinder operator of the model is defined by (4.1) (equivalently by D-003 / D-004 in the
normalisation fixed above); this is the Dittrich-Geiller (E1) state sum, which is the Turaev-Viro/Barrett-Westbury/Balsam-Kirillov construction for SU(2)_k". Support for the input that is independent of the sources: the exact identities (S), (O), (BE) of
`tau` with weights `v^2` (M-005), Lemma 1, Theorem I and Propositions II and IV, the numerically exact stack = staircase equality, the S^3 value, idempotence and rank `(k+1)^2` of `A` for all computed torus cases. This is the author's choice;
nothing here changes a class.

## 9. Reproduction

    export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
    PYTHONPATH=src python scripts/verify_projector_identification.py configs/projector_identification.json results/projector_identification.json   # a few minutes
    PYTHONPATH=src python -m pytest -q tests/test_projector_identification.py

## Changes after review r1 (2026-12-24)

Review: `Math/reviews/PROJID-r1.md` (branch `review-39-projid`, PR #51). No errors were found. No evidence class or frozen statement is changed.

| finding | change |
|---|---|
| G1 (cylinder checks blind to the phases) | Section 4 says so and names the discriminating checks; S^3 check added to the script, results and tests |
| G2 ((C3) provable) | Proposition IV with proof; C3 removed from the open lists; checked (`max_Pv_minus_E_Zv_E` etc.). Commutation of the `P_v`, needed to call the rank that of the ground space, is attributed to M-005 (draft) |
| G3 (spherical structure) | Section 6, paragraph "Which spherical structure". M-004-sources.md not edited |
| G4 ((C2) scope; Def. 3.1; BW) | (C2) restricted to `T_min` and sides <= 2; Def. 3.1 quoted and reachability stated as not shown; BW singular manifolds mentioned (corrected after r2, C-1); simpliciality of staircase and tent stack computed |
| G5 (hypotheses of Lemma 3) | stated in Section 0; Section 4 records the failures without them; precondition added to the `cylinder_projector` docstring (no code change) |
| G6 (`h = g`, components) | Theorem I proof states the normalisation per component of the term-wise support; `h = g` was listed as open (closed after r2, below) |
| G7 (stronger (C1)) | (C1) restated: simultaneous basis choice and face pairing 1 |
| Citations (BK10 `sqrt(d_X)`) | added to Sections 1 and 2 |
| N1 | Section 0 item 2 states (a), (b) |
| N2 | identifier written out |
| N3 | BW's statement separated from the inference; DG (3.5) named as source |
| N4 | "divisibility of U(1)" |
| N5 | gluing step described as direct from (E1) |
| N6 | no change needed |

## Changes after review r2 (2026-12-24)

Review: `Math/reviews/PROJID-r2.md` (PR #57). No evidence class or frozen statement is changed.

| finding | change |
|---|---|
| E1 (Theorem I false for non-orientable T) | "closed, connected, orientable" added to Section 0 item 2, Lemma 3, Theorem I, Section 7 and the `cylinder_projector` docstring (no code change); Lemma 3(ii) now uses `14F + 2 chi(T)`; projective-plane counterexample recorded and reproduced (section `rp2`). Section 6 restricted to the torus, which the count `(k+1)^2` needs (not raised by the review) |
| E2 (item 4 asserted conjugacy) | true as now written, since `h = g` is proved; (C1), (C2) stated in item 4 |
| G1 ((C1) omitted where invariance is applied) | added to Section 0 item 3, Proposition III, Proposition IV and the Section 7 row |
| G2 (`h = g` provable) | proof included in Theorem I with attribution; removed from the open lists; (a) shown to follow from (b) and orientability; checked (sections `gauge_proof`, `other_genus`) |
| G3 (scope of the S^3 and tent checks) | Section 4 says they discriminate the tetrahedron phase only; five further conventions added to the S^3 check; test renamed |
| G4 (Proposition IV hypothesis) | stated; "holds unconditionally" replaced |
| C-1 (BW Thm 5.1) | Section 5 says it does not apply to a manifold with boundary |
| N1 (PR body, EVIDENCE_LOG) | PR #46 description updated; dated line appended to the log |
| N2 (date of the r1 changes) | heading corrected to 2026-12-24 |
| N3 (degrees (2,10)) | added |
| r1 G4, G6 (partly resolved) | covered by G1, C-1 and E2/G2 |

## Changes after review r3 (2026-12-25)

Review: `Math/reviews/PROJID-r3.md` (branch `review-39r3-projid`, PR #64). Wording only; no evidence class or frozen statement is changed, and these fixes have not been re-reviewed.

| finding | change |
|---|---|
| W1 (rank `(k+1)^2` "for all computed cases") | Sections 6 and 8 say "for all computed torus cases"; Section 6 points to Section 4, "Computed confirmation" |
| W2 (odd degree) | sentence added after Proposition IV |
| W3 ((C2) defined too narrowly) | Sections 0, 6, 7: whenever the staircase or tent stack is not simplicial; among the lattices, those with a side <= 2, and `T_min` |
| W4 (support remark; "cycle") | Theorem I, step 3 gives the reason the 6j are non-zero; step 1 says "a closed walk" |
| W5 (`ambient-space-sources.md`) | not changed here: outside this note, handled on branch `fix-39-r2` |

## Changes of 2026-12-26 (synchronisation with later drafts; these edits are not reviewed)

Applied from "Proposed consequences" of `skein-normalisation.md` and section 7 of `singular-complexes.md`: status line, a dated update, and notes on Sections 0-2, 4-8 where (C1), (C2), the rank or Turaev-Viro 1992 are mentioned. No theorem or proof of this note is changed, and no evidence class.

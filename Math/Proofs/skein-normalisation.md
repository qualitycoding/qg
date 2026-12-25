# The Temperley-Lieb normalisation: Biedenharn-Elliott for all k, and point (C1), at once (issues #38 and #37)

**Status: DRAFT. Reviewed in round 1** (`Math/reviews/SKEIN-r1.md`, PR #68: accept with minor fixes); **the fixes and the reading of
Masbaum-Vogel added on 2026-12-25 have not been re-reviewed.** No evidence class, frozen statement, notation entry, manuscript sentence or
Lean file is changed. Nothing here is to be read as `proved`.

## 0. Result

Let k >= 1, q = exp(i pi/(k+2)), A a square root of q, and C = C_k the Temperley-Lieb (Kauffman bracket) category at A, loop value
`delta = -A^2 - A^-2 = -(q + 1/q)`, modulo negligible morphisms (Section 2). Labels are twice-spins 0..k.

* **Proposition 2.** C is a spherical fusion category with simple objects f_0, ..., f_k (Jones-Wenzl), the fusion rules of the repository,
  and `dim f_n = Delta_n = (-1)^n [n+1] = w_n^2`.
* **Theorem A.** With `sqrt(theta(abc)) := i^{(a+b+c)/2} |theta(abc)|^{1/2}` and each trivalent vertex divided by it, the tetrahedron
  network is `G = Tet / prod_{4 faces} sqrt(theta) = i^{-(sum of six labels)} {6j} = tau`, the repository's symbol and DG's G.
* **Theorems B, C (all k).** (TV-BE) and (BE-R) of `BE-gauge.md` section 0 hold for **every** label tuple and every k >= 1. The recoupling
  identity holds for all a, b, c, d; orthogonality ((TV-O) of `M-005-commuting-tents.md`) holds for all a, b, c, d, j, j' with (a,d,j),
  (b,c,j), (a,d,j'), (b,c,j') level-admissible. It is false without that restriction (j = j' with an inadmissible triple gives 0, not 1).
* **Theorem D ((C1) of `projector-identification.md`).** In C, in the sense of Balsam-Kirillov, one vector per oriented labelled triangle
  makes every tetrahedron, in either orientation, have amplitude G, and every face pairing equal 1. So their Def. 4.2 is DG (E1) for C.

Cited inputs: the Jones-Wenzl recursion, the closed formulae for the theta and tetrahedron networks over Q(A) (Masbaum-Vogel, Theorems 1
and 2), and, for the application to TQFT, the theorems of Balsam-Kirillov and Mueger. **No 6j formula, gauge or pentagon identity is taken
from the literature**: the pentagon holds because C is a monoidal category.

## 1. Sources and how they were read

| key | source | how read | used for |
|---|---|---|---|
| MV | G. Masbaum, P. Vogel, *3-valent graphs and the Kauffman bracket*, Pacific J. Math. 164 (1994) 361-381, https://msp.org/pjm/1994/164-2/pjm-v164-n2-p07-p.pdf | **READ** 2026-12-25: rendered pages 361-379 of the publisher's PDF, as images. Loop value p. 361; Wenzl recursion, [n], vertex, admissibility p. 362; theta and tetrahedron networks p. 363; **Theorem 1 and Theorem 2, p. 364**; evaluation of graphs and recoupling formula pp. 366-368; proofs pp. 370-379 | **primary source of (F2), (F3)** |
| Cos | F. Costantino, *Integrality of Kauffman brackets of trivalent graphs*, arXiv:0908.0542v2 | PDF text: Section 2 (loop value -[2], Prop. 2.10), eq. (15) p. 12 (theta), the renormalisation at the start of Section 3 (p. 12), Examples 3.5-3.7 pp. 14 (renormalised unknot, theta, tetrahedron; he obtains them from the standard formulae, without re-proof) | secondary source for (F2), (F3) |
| FNWW | M. Freedman, C. Nayak, K. Walker, Z. Wang, *On picture (2+1)-TQFTs*, arXiv:0806.1926 | PDF text: Theorem 2.15 p. 9 (Jones-Wenzl), Lemma 3.4, (3.5), Lemma 3.6, Lemma 3.7, Theorem 3.9 (pp. 19-24) | Jones-Wenzl; Hopf link; modularity |
| Chen | J. Chen, *The Temperley-Lieb categories and skein modules* (thesis), arXiv:1502.06845 | PDF text: Lemma 5.2.2 p. 40 (negligible morphisms form a tensor ideal). Note that his loop value is +[2]; only the loop-value-independent lemma is used | the quotient |
| BK10 | B. Balsam, A. Kirillov Jr., arXiv:1004.1533v3 | PDF text: Section 1 (pp. 2-5: sqrt(d_X), (1.2)-(1.7), Theorem 1.4), (4.1) p. 15, pp. 16-18 (definition of Z(F,l), Def. 4.2, Theorem 4.4); Theorem 2.1 p. 6, Theorem 7.3 p. 26, Theorem 8.5 p. 31, Example 8.6 pp. 33-34 | Sections 7, 8 |
| DG | B. Dittrich, M. Geiller, arXiv:1604.05195 | as recorded in `projector-identification.md` section 1; not re-read here | (E1), v_j, G |
| TV10 | arXiv:1006.3501 | PDF text: Theorem 11.1 and Lemma 11.3 | cross-reference only (Section 8) |
| Mue | arXiv:math/0111205v1 | PDF text: Theorem 7.10, Corollary 7.11 | Z(C) |
| ILZ | K. Iohara, G. Lehrer, R. Zhang, arXiv:1707.01196 | PDF text: Section 8 opening, Prop. 8.1 | relation to U_q sl2 (not used in any proof) |

Not accessed: Kauffman-Lins (book); Lickorish; BHMV; Turaev-Wenzl; Turaev's book.

## 2. The category

TL(A) has objects n = 0, 1, 2, ...; Hom(m,n) is spanned by crossingless matchings of m bottom and n top points; a closed loop is delta;
composition stacks, tensor juxtaposes. `tr` closes an endomorphism up. Cups and caps are isotopy invariant with **no signs**, so TL is strict
pivotal with every object its own dual, and left trace = right trace because closed diagrams are isotopic on the sphere. A morphism
f: m -> n is *negligible* if tr(gf) = 0 for all g: n -> m; these form a tensor ideal N (Chen, Lemma 5.2.2). Let
**C := (TL(A)/N), completed by idempotents and direct sums**, over the complex numbers.

**Which A.** q = A^2 is a primitive 2(k+2)-th root of unity, so A is a primitive 4(k+2)-th root of unity, for either choice of square
root (an element of odd order cannot have a square of even order, and an even order is twice the order of the square). `[n] = sin(n pi/(k+2))/sin(pi/(k+2)) > 0` for 1 <= n <= k+1 and [k+2] = 0. Everything in Sections 3-7
involves only planar diagrams, hence only delta, hence only q + 1/q; the choice of A matters only for the braiding (Section 8).

**(F1) Jones-Wenzl** (FNWW Thm 2.15; MV section 1). Set Delta_n = (-1)^n [n+1]. Over Q(A), and at our A for n <= k+1, the recursion
`f_{n+1} = f_n x 1 - (Delta_{n-1}/Delta_n) (f_n x 1) U_n (f_n x 1)` (x = tensor, U_n = cup-cap on the last two strands) gives idempotents
with f_n = id + (other diagrams), f_n U_i = U_i f_n = 0, tr f_n = Delta_n, f_n unique with these properties. Its denominators are
[1], ..., [n] up to sign. Uniqueness implies that f_n is invariant under reflection in a horizontal or vertical line and under rotation by pi.

**(F2), (F3)** (MV Theorems 1 and 2, p. 364.) For admissible (a,b,c) (triangle inequality and a+b+c even) let Y_{abc} be the vertex: the disc with three clusters of a, b, c
points on its boundary, f_a, f_b, f_c inserted, joined by the only crossingless matching with no arc from a cluster to itself. It may be read
as a morphism c -> a x b or 0 -> a x b x c; bending it is an isotopy. It is MV's 3-valent vertex (p. 362), and their [n] (pp. 362, 364) is
[n] at q = A^2. Put s = (a+b+c)/2, so MV's internal colours are s-a, s-b, s-c. Over Q(A) (MV Theorem 1 for (F2), Theorem 2 for (F3); the
same forms follow from Cos (15) and Ex. 3.7 with the renormalisation of his Section 3):

    theta(abc) = (-1)^s [s+1]! [s-a]! [s-b]! [s-c]! / ([a]! [b]! [c]!)                                        (F2)

    Tet = (I!/E!) sum_{max a_i <= z <= min b_j} (-1)^z [z+1]! / ( prod_{i=1}^4 [z-a_i]! prod_{j=1}^3 [b_j-z]! )   (F3)

Here Tet is the planar network on the complete graph on four vertices whose edges carry six labels and whose vertices are four admissible
triples; a_i are the half-sums of those triples, b_j the half-sums of the labels of two of the three pairs of opposite edges,
I! = prod_{i,j} [b_j - a_i]!, E! = the product of [e]! over the six labels e. MV write the six labels as an array (A B E; D C F) with
vertex triples (A,B,E), (B,D,F), (E,D,C), (A,C,F) (figure p. 363), opposite pairs (A,D), (E,F), (B,C), and a_1, ..., a_4, b_1, b_2, b_3 as
printed on p. 364; (F3) is their Theorem 2 term by term.

**What was checked in MV's proofs** (section 3, pp. 370-379). They use Wenzl's recursion, the augmentation property of f_n, and the loop
values <k> = (-1)^k [k+1], which p. 366 quotes from BHMV (they are tr f_k = Delta_k of (F1)). Theorem 1 is an induction on one internal
colour (Lemmas 1-3). Theorem 2: a Wenzl expansion gives a recursion for the normalised coefficient (Lemmas 2, 4); the case
max a_i = min b_j reduces to Theorem 1; the recursion gives an S_4 x S_3 symmetry (implicitly by induction on sum a_i), then a simpler
recursion, and a double induction on sum a_i and min b_j - max a_i finishes. No step was found to be wrong. Limits of this check:
(i) the diagram identities (Lemmas 1, 2, 4 and the expansion on pp. 375-376) were followed by reading the figures, not re-derived;
(ii) the printed proofs leave some verifications to the reader. `scripts/check_mv_proof.py` checks the algebra (Lemma 3, both recursions for
the sum, the boundary cases, the passage from diagram coefficients to the recursion in a_i, b_j) in exact arithmetic at q = 3 and q = 5/7 on
a finite range (`results/mv_proof_check.json`, `tests/test_mv_proof.py`): evidence, not a proof. (F2), (F3) remain **cited** from MV.

## 3. Specialisation from generic A to the root of unity

**Lemma 1.** For labels <= k and level-admissible vertices (a+b+c <= 2k) the identities (F2), (F3) hold at our A. (F2) holds at A for all
admissible a, b, c <= k.

MV state Theorems 1 and 2 only over Q(A), with A an indeterminate (p. 361), for colours admissible by parity and triangle inequality;
they say nothing about roots of unity or a level. The specialisation is therefore this note's own step.

*Proof.* A network with all edge labels <= k is obtained by inserting f_n, n <= k, into a planar graph and evaluating loops. By (F1) the
coefficients of these f_n are rational functions of A with no pole at our A, and loops give polynomials in delta. So the network value over
Q(A) is a rational function regular at our A, and its value there is the value of the network in TL(A). It remains to see that the right
sides are regular. In (F2) the denominators are [a]!, [b]!, [c]! with a, b, c <= k, non-zero. In (F3) E! is non-zero for the same reason;
for z in the range, 0 <= z - a_i <= b_j - a_i and 0 <= b_j - z <= b_j - a_i, and each of the twelve numbers b_j - a_i is one of the numbers
s_f - e (f a vertex, e a label at f; see Theorem A), an *internal* label (x+y-e)/2 <= min(x,y) <= k. So every denominator is a product of
[m] with 1 <= m <= k. Two rational functions equal in Q(A) and both regular at a point agree there. ∎

No truncation of the z-sum is assumed: terms with z >= k+1 vanish because of the factor [z+1]!.

## 4. C is a spherical fusion category

**Proposition 2.** (a) f_{k+1} is negligible and f_n is non-zero in C for n <= k. (b) C is semisimple with simple objects f_0, ..., f_k,
pairwise non-isomorphic, and End(f_0) = C. (c) For a, b, c <= k, Hom_C(c, a x b) (objects f) has dimension 1, spanned by Y, if (a,b,c) is
admissible with a+b+c <= 2k, and is 0 otherwise. (d) C is a spherical fusion category, f_n* = f_n strictly, dim f_n = Delta_n.

*Proof.* (a) End(f_{k+1}) in TL is f_{k+1} TL f_{k+1}, spanned by f_{k+1} (all diagrams other than id are killed). So
tr(g f_{k+1}) = tr(f_{k+1} g f_{k+1}) = eps(g) Delta_{k+1} = 0, eps(g) the coefficient of id, since [k+2] = 0. For n <= k, tr f_n = Delta_n != 0.

(b) For m != n every diagram between m and n points has an arc from the larger side to itself, so Hom(f_m, f_n) = 0; End(f_n) = C f_n. It
remains to decompose every object. For 1 <= n <= k put pi = f_{n-1} (1 x cap) (f_n x 1) : f_n x 1 -> f_{n-1} and
iota = (f_n x 1)(1 x cup) f_{n-1} (cap and cup on the last strands). Then pi iota is the partial trace of the last strand of f_n, which lies
in f_{n-1} TL f_{n-1} = C f_{n-1} and has trace Delta_n: pi iota = (Delta_n/Delta_{n-1}) f_{n-1}. Since f_n absorbs f_{n-1} x 1,
iota pi = (f_n x 1) U_n (f_n x 1). So by (F1), f_n x 1 = f_{n+1} + e, with e = (Delta_{n-1}/Delta_n) iota pi an idempotent isomorphic to
f_{n-1}, and f_{n+1} = f_n x 1 - e an idempotent orthogonal to e. Hence in C: f_n x f_1 = f_{n+1} + f_{n-1} for n < k and
f_k x f_1 = f_{k-1} (by (a)); also f_0 x f_1 = f_1. By induction each object m = f_1^{x m} is a direct sum of f_n, n <= k, and therefore so is
every idempotent image.

(c) f_a x f_b TL f_c contains only diagrams with no arc within the a, b or c cluster: none if (a,b,c) is inadmissible, else exactly Y. In
TL(A)/N, Y is non-zero iff tr(gY) != 0 for some g; g may be taken in f_c TL (f_a x f_b), spanned by the mirror image Y*, and
tr(Y* Y) = theta(abc). By (F2) and Lemma 1 this is non-zero iff s <= k (for s >= k+1 the factor [s+1]! vanishes and the denominator does not).

(d) Finitely many simples, semisimple, End(1) = C, strict pivotal with duals inherited from TL (f_n* = f_n by (F1)), spherical by Section 2. ∎

## 5. Theorem A: the normalised vertex gives tau

By (F2), at our A and s <= k, the sign of theta(abc) is (-1)^s and theta != 0. Define `sqrt(theta) = i^s |theta|^{1/2}`; it is a square root
of theta and symmetric in (a,b,c), so one and the same number serves every rotation and reflection of the vertex.

**Theorem A.** For every level-admissible tetrahedral network with labels (a b i; c d j), vertex triples (abi), (icd), (bcj), (adj):

    G{a b i; c d j} := Tet / prod_{4 vertices} sqrt(theta) = i^{-(a+b+c+d+i+j)} {a b i; c d j} = tau(a,b,i,c,d,j),

{..} the repository's Racah-Wigner symbol (`SU2k.sixj`). G is invariant under all 24 symmetries. Set G = 0 if a triple is not level-admissible.

*Proof.* In MV's array take (A,B,E;D,C,F) = (a,b,i;c,d,j): its four admissible triples are those of {abi; cdj} and its opposite pairs
(a,c), (b,d), (i,j) are the columns. So (F3) has exactly the limits and the sum of the repository's q-Racah formula,
{..} = prod_f Delta(f) Sigma, Delta(f) = ( prod_{e in f} [s_f - e]! / [s_f+1]! )^{1/2}.
By (F2), |theta(f)|^{1/2} Delta(f) = prod_{e in f} [s_f - e]! / (prod_{e in f} [e]!)^{1/2}. Every edge lies on two of the four triples, so

    prod_f |theta(f)|^{1/2} Delta(f) = prod_{(f, e in f)} [s_f - e]! / E!.

The twelve numbers s_f - e are the twelve numbers b_j - a_i: let b_j omit the pair of opposite edges of the j-th column, let f be a triple, and
write e_j, e_k, e_l for its edges in columns j, k, l (primes denote opposite edges). Then b_j - a_f = (e_k' + e_l' - e_j)/2, and (e_j, e_k', e_l') is the triple g obtained from f by exchanging e_k, e_l with their
opposites; so b_j - a_f = s_g - e_j. For fixed j the map f -> g permutes the four triples preserving the edge of the j-th column, so
(f, j) -> (g, e_j) is a bijection onto the twelve incidences. Hence prod_f |theta(f)|^{1/2} Delta(f) = I!/E!, i.e.
Tet = prod_f |theta(f)|^{1/2} {..}. Finally prod_f sqrt(theta(f)) = i^{sum_f s_f} prod_f |theta(f)|^{1/2}, and sum_f s_f = a+b+c+d+i+j
because every edge lies on two triples. The 24-fold symmetry: every automorphism of the planar graph K_4 is an isotopy of the sphere,
possibly composed with a reflection, and both preserve evaluations (F1). ∎

**Signs that would be wrong.** With `i^{-s}` in place of i^s one gets (-1)^{sum of labels} tau = i^{+sum}{6j}, which differs from tau on
tetrahedra with odd label sum (it is the gauge e -> (-1)^s e on each triangle). With |theta|^{1/2} the face pairing is (-1)^s, not 1. Both are
negative controls in Section 9.

## 6. Theorems B and C: recoupling, orthogonality, Biedenharn-Elliott for all k

Let v_{ab}^c : c -> a x b be Y/sqrt(theta) and v*: a x b -> c its mirror image divided by the same number. Then tr(v* v) = 1, so
v* v' = delta_{cc'} id_c / Delta_c. For fixed a, b, c, d set L_i = (v_{ab}^i x 1_c) v_{ic}^d and R_j = (1_a x v_{bc}^j) v_{aj}^d, over the i, j
for which both vertices exist. By Proposition 2 each family is a basis of Hom(d, a x b x c).

**Theorem B.** `R_j = sum_i Delta_i G{a b i; c d j} L_i`, and `sum_i Delta_i Delta_j G{a b i; c d j} G{a b i; c d j'} = delta_{jj'}`.

*Proof.* L_i* L_{i'} = delta_{ii'} id_d/(Delta_i Delta_d). If R_j = sum_i M_{ij} L_i, then L_i* R_j = M_{ij} id_d/(Delta_i Delta_d), and taking
traces M_{ij}/Delta_i = tr(L_i* R_j). That closed diagram is the planar tetrahedron with vertex triples (abi), (icd), (bcj), (adj) (edges a, b,
c, d, i, j, opposite pairs (a,c), (b,d), (i,j)), each vertex divided by its sqrt(theta): it is G{abi; cdj} by Theorem A. Likewise
L_i = sum_j N_{ji} R_j with N_{ji}/Delta_j = tr(R_j* L_i), the mirror image of the same diagram, hence the same G. M N = 1 is the second identity,
for j, j' among those for which the vertices of R_j, R_j' exist. ∎

*Comparison with MV.* The recoupling formula of MV p. 368 (with a graphical proof cited there to Kauffman, not given) has coefficient
<i> Tet / (<i,a,d><i,b,c>) in their labelling, summed over the i with both new triples admissible (range as stated on p. 367). After
relabelling the four legs it is Theorem B with the vertex normalisation removed. It is an identity over Q(A); at the root of unity the range
is level-admissible i, which Theorem B gets from Proposition 2 and does not take from MV.

**Theorem C.** For all labels a, b, c, d, e, x, y, p, q in 0..k:

    (*)  G{a b p; y e x} G{p c q; d e y} = sum_z Delta_z G{b c z; d x y} G{a z q; d e x} G{a b p; c q z}.

*Proof.* Let the three vertices of R = (1_a x (1_b x v_{cd}^y) v_{by}^x) v_{ax}^e exist, and expand R in the basis of left-bracketed trees
(v_{ab}^p x 1_c x 1_d)(v_{pc}^q x 1_d) v_{qd}^e of Hom(e, a x b x c x d) in the two ways of the pentagon, using Theorem B at each step.
Path 1: (a,b,y) then (p,c,d). The coefficient of the tree (p,q) is Delta_p Delta_q G{abp; yex} G{pcq; dey}.
Path 2: (b,c,d) giving a sum over z, then (a,z,d), then (a,b,c). The coefficient is
sum_z Delta_z Delta_q Delta_p G{bcz; dxy} G{azq; dex} G{abp; cqz}.
The trees are a basis and Delta_p Delta_q != 0: this is (*) when the three vertices of the tree (p,q) exist. If one of the six vertices of the
two trees does not exist, the corresponding triple occurs in a factor of the left side and, for every z, of the right side, so both sides
are 0. ∎

**(TV-BE).** Put a, b, c, d, e, x, y, p, q = the labels of the edges 03, 13, 14, 24, 02, 23, 12, 01, 04 of the 4-simplex 01234, and z = 34.
Then the five G of (*) are, up to the symmetry of Theorem A, the tetrahedra 0123, 0124 (left) and 1234, 0234, 0134 (right), Delta_z = w_z^2,
and G = tau: (*) is exactly

    tau[0123] tau[0124] = sum_r w_r^2 tau[0134] tau[1234] tau[0234],   r = label of 34,

the identity (TV-BE) of `BE-gauge.md` section 0 (points a,b,c,d,e = 0..4). The six common faces are the six tree vertices. So **(TV-BE) holds
for every label tuple and every k >= 1.**

**(BE-R).** Label (BE-R) by a,b,p,c,d,e,f,q,r = 03, 04, 01, 14, 13, 23, 24, 12, 02 and x = 34 (letters here are those of `BE-gauge.md`). Its
two right-hand 6j have the faces of the tetrahedra 0123, 0124, its three summed ones those of 0134, 1234, 0234. Multiply (TV-BE) by
i^{S_L}, S_L the sum of the twelve labels on the left, and write S_R for the sum of the eighteen on the right. With T = 01+02+12,
U = 03+13+23, V = 04+14+24 (labels), S_L = 2T+U+V, S_R = T+2U+2V+3r. In a non-zero term the six faces with exactly two of the points 0, 1, 2
and the three faces containing the edge 34 are admissible, so T is even and U+V+r is even; hence S9 + r = T+U+V+r = 2m is even, and
S_L - S_R = 2m - 2(U+V) - 4r, so (-1)^r i^{S_L - S_R} = (-1)^m. Thus **(BE-R)** holds:

    sum_x (-1)^{(S9+x)/2} [x+1] {abx;cdp}{cdx;efq}{efx;bar} = {qpr;aed}{qpr;bfc}     for all labels and all k.

(This is the computation of `BE-gauge.md` section 4, re-done; its draft status is not relied on.) Consequently, by the equivalences of
`BE-gauge.md` section 2 (draft), DG (3.9f) with (A8) and Taylor-Woodward (5) with their (6)-(7) as printed also hold for all k. The
"gap" of its section 5 is not filled but **bypassed**: nothing here identifies an associator of U_q sl2 with a printed 6j.

## 7. Theorem D: point (C1)

**Theorem D.** Take C, k-linear over the complex numbers, and in BK10 take sqrt(d_{f_n}) := v_n = i^n [n+1]^{1/2} (DG's branch; allowed since
v_n^2 = Delta_n and every f_n is self-dual). For each oriented triangle C whose edges, anticlockwise, carry (a,b,c), let
e_C := Y_{abc}/sqrt(theta(abc)) in H(C,l) = Hom(1, a x b x c). Then (i) e_C does not depend on the starting edge; (ii) the pairing of BK10
(1.6) between H(C,l) and H(C-bar,l) gives (e_C, e_{C-bar}) = 1; (iii) for every tetrahedron F, with either orientation,
Z(F,l) = G(F,l) times the tensor product of e_C over its faces; (iv) hence for a triangulated M

    Z_TV(M) = D^{-2 v(M)} sum_l prod_{tets} G prod_{interior e} v_{l(e)}^2 prod_{boundary e} v_{l(e)}  (x)_{boundary faces} e_C,

which is DG (E1) term by term, D^2 = sum Delta_n^2.

*Proof.* BK10's standing assumptions: an algebraically closed field of characteristic 0 and a spherical fusion category (Proposition 2(d));
strict pivotality (Section 2); d_X != 0 ([n+1] != 0 for n <= k); choices sqrt(d_1) = 1, sqrt(d_X) = sqrt(d_{X*}) (X = X*); a choice of
D. H(C,l) is one-dimensional when (a,b,c) is level-admissible and 0 otherwise (Proposition 2(c), bent), so the simple labellings with
non-zero state space are exactly the admissible ones.
(i) The isomorphism z of BK10 (1.3) is rotation of the diagram. Y_{abc} is a disc with three marked clusters, so z Y_{abc} = Y_{cab} by
isotopy, with no scalar, and sqrt(theta) is symmetric. In particular no cube root of unity appears on a triangle labelled (a,a,a).
(ii) H(C-bar,l) = <c*, b*, a*> = <c,b,a>. The pairing (1.6) is the nested evaluation applied to e_{abc} x e_{cba}: the closed diagram is the
theta network (e_{cba} is the mirror image of e_{abc}), so the value is theta/sqrt(theta)^2 = 1. Every f_n has Frobenius-Schur indicator +1
in this pivotal structure (rotation by pi fixes f_n and the cup is symmetric), the sign having been absorbed into Delta_n: reversing an edge of
a graph changes nothing.
(iii) BK10 define (Z(F,l), x phi_C) = Z_RT(Gamma, l, phi) for phi_C in H(C,l)* = H(C-bar,l), Gamma the dual graph on the boundary sphere. By
(ii) {e_C} and {e_{C-bar}} are dual bases, so the coefficient of x e_C is Z_RT(Gamma) with e_{C-bar} at the vertex dual to C. A vertex of
Gamma with its planar cyclic order *is* the diagram Y (whatever side the sphere is seen from), so Z_RT(Gamma) is the tetrahedron network with
vertex triples the faces of F, edge labels those of F, opposite edges corresponding to opposite edges, divided by prod sqrt(theta): by Theorem
A it is G of F. Reversing the orientation of F replaces Gamma by its mirror image, of equal value.
(iv) The contraction of e_{c'} x e_{c''} over an interior face is 1 by (ii). Insert (iii) into BK10 Def. 4.2: interior edges have weight
d = v^2, boundary edges sqrt(d) = v, and D^{-2v(M)} is D^{-2} per interior and D^{-1} per boundary vertex. ∎

So **(C1) is established (in draft) for C** (in BK10's formulation; `projector-identification.md` states (C1) for BK10/BW, and BK10 p. 16
says its number for a tetrahedron is BW's; BW's text was not used here): all tetrahedra, all orientations, amplitude G, pairing 1, simultaneously. BK10 Thm 4.4 then
applies to the matrices (4.1) of `projector-identification.md` in the basis (x) e_C. **(C2) (singular complexes) is untouched.** DG's own F is
recovered by rescaling the trees: with R'_j = v_j R_j, L'_i = v_i L_i, Theorem B reads R'_j = sum_i (v_i v_j G) L'_i.

## 8. Is this the project's SU(2)_k? The torus dimension

* **Data.** C has labels 0..k, the repository's fusion rules, 6j symbols G = tau, loop values w_n^2 = (-1)^n d_n, dim C = sum d_n^2 = D^2: all the
  data of the repository's state sum and of DG, with DG's signed dimensions. In this sense C *is* "SU(2)_k with the spherical structure of DG".
* **Relation to M-004-sources.md.** Its step 1 takes a category with simples 0..k and dim f_n = [n+1] > 0, and does not say that it is a
  Temperley-Lieb category. **Granting that identification, which is cited (next bullet) and not shown here**, it is the monoidal category C
  with the pivotal structure twisted by the parity character (-1)^n (parity is a grading of C, as diagrams need an even number of points).
* **Relation to Rep U_q(sl2).** It is standard that TL with loop value -[2] is the monoidal category of U_q sl2-tensor powers of the
  2-dimensional module with a sign-twisted pivotal structure (compare Cos Prop. 2.10, which says that operators can be chosen so that closed
  diagrams evaluate to Kauffman brackets), and that the quotient at a root of unity is Andersen's fusion category of tilting modules (ILZ
  section 8). This is **cited only and used nowhere in Theorems A-D or the torus count below**, which concern C.
* **Torus.** Give C the braiding c = A id + A^{-1} (cup cap). The Hopf link is S~_{mn} = (-1)^{m+n} [(m+1)(n+1)] (FNWW (3.5)). Since
  sum_{l=0}^{k} sin((m+1)(l+1)pi/(k+2)) sin((l+1)(n+1)pi/(k+2)) = delta_{mn} (k+2)/2, S~^2 = D^2 I: S~ is invertible (FNWW Lemma 3.6(1),
  Thm 3.9, for A a primitive 4r-th root, which is our case). So C is modular, for either A, **with its signed spherical structure**, and
  Mueger Thm 7.10 gives Z(C) = C x C^rev, with (k+1)^2 simple objects.
* **Torus dimension, inside BK10** (argument added 2026-12-25; not re-reviewed). BK10's extended theory gives the count for BK10's own state
  space, from four of its statements: (1) Theorem 2.1 (from Mueger): Z(C) is modular, in particular semisimple with finitely many simples.
  (2) Example 8.6: for the sphere with n embedded disks coloured Y_1, ..., Y_n in Z(C), the state space is Hom_{Z(C)}(1, Y_1 x ... x Y_n).
  (3) Theorem 8.5: if N' is obtained from N by removing two disks D_a, D_b and joining the boundary circles by a cylinder, then
  Z(N') = (+)_{Z in Irr Z(C)} Z(N, Z, Z*). (4) Theorem 4.4(4): the state space does not depend on the polytope decomposition.
  Take N the sphere with two disks, so N' is the torus. For simple Z, Hom_{Z(C)}(1, Z x Z*) has dimension 1, so
  **dim Z_TV(T^2) = card Irr Z(C) = (k+1)^2.** No statement from Turaev's book and no comparison of the TV10 and BK10 state spaces is used.
  What is cited is BK10's Sections 6-9, which were not re-proved (their Theorem 8.4, on which the extended theory rests, leaves details to
  the reader, and BK10 calls its own programme a partial proof of the TV = RT of Z(C) conjecture).
* **The TV10 route, not needed.** TV10 Lemma 11.3 (spherical fusion, algebraically closed field, dim C = D^2 != 0: all hold) gives only
  dim |T^2|_C = dim tau_{Z(C)}(T^2). The further step dim tau_{Z(C)}(T^2) = card Irr Z(C) is quoted by TV10, in the proof of Lemma 13.3,
  from Turaev's book (**not read**; `M-004-sources.md` step 4). So **the M-004 count holds for exactly the category of Theorem D**, by the BK10
  route above.
* **Caveat on roots.** For k+2 = r odd and A a primitive 2r-th or r-th root (so A^2 a primitive r-th root), S~ is singular (FNWW Lemma
  3.6(3)). That is excluded by A^2 = q = exp(i pi/r). "A^2 = q up to convention" must not be read as allowing A^4 = q or A^2 = -q without
  re-checking.

## 9. Independent checks (numerical, not part of the proofs)

`scripts/check_skein_tl.py KMAX OUT` builds TL diagrams from scratch (Jones-Wenzl by recursion, vertices, trees, loop counting) and compares with
`SU2k.sixj`; results in `results/skein_tl_check.json`; test `tests/test_skein_tl.py` (k <= 3). Checked: tr f_n (n <= k+1); (F2); pairing 1;
rotation of the vertex; Tet/prod sqrt(theta) = tau computed from the diagrams **without (F3)**, and its mirror image; the difference
R_j - sum Delta_i G L_i against every diagram of the dual Hom space (i.e. zero in C); for k <= 3 the Hopf link and S~^2 = D^2; (*) on every
label tuple and (BE-R) on every tuple for k <= 3. Negative controls, which fail at every k: |theta|^{1/2} (tetrahedron and pairing), and i^{-s}.
The result file covers k <= 5 (about 10 minutes on one core; k = 6
exceeded the per-job budget and was not completed). The errors grow with k through floating-point cancellation, up to 8e-10 at k = 5
against the tolerance 1e-9, so the script is not suitable for larger k in double precision.

    export OMP_NUM_THREADS=1
    PYTHONPATH=src python scripts/check_skein_tl.py 5 results/skein_tl_check.json
    PYTHONPATH=src python -m pytest -q tests/test_skein_tl.py

## 10. Open / not shown

1. **Reviewed in round 1 only**; the changes of 2026-12-25 are not re-reviewed.
2. (F2), (F3) are cited from MV Theorems 1 and 2 (read; Section 2 records what was checked in their proofs and what was not: the diagram
   identities of section 3 were not re-derived). Kauffman-Lins, Lickorish, BHMV were not accessed.
3. (C2), the application of BK10 to `T_min` and lattices with a side <= 2, is untouched.
4. BK10 Theorems 1.4, 4.4, 7.3, 8.5 and Example 8.6, and Mueger 7.10, are cited. The repository's M-004 is phrased through TV10; identifying
   TV10's state space with BK10's remains cited there, but the torus count of Section 8 does not use it.
5. No statement about the U_q sl2 associator is proved (Section 8).
6. The D-003 cylinder to `Z_TV(T x I)` link (Theorem I of `projector-identification.md`) is not re-checked here.

## Proposed consequences (author to decide)

* (BE)/(TV-BE), and orthogonality (TV-O), hold for all k by Theorems B, C: M-005's conditional step on the cited (BE-R) for k >= 18 and cited
  orthogonality for k >= 19 (`BE-gauge.md` section 7) could be replaced by a reference to this note **after review**. No class is changed here.
* (C1) could be struck from the conditions on the rank claims **after review**; (C2) remains.
* Edits that the notes merged from PR #46 and PR #47 would need (not made here):
  * `projector-identification.md`: status line and Section 0 ("(C1), (C2) are open"), item 4, the sentence in Section 1 on the missing
    categorical definition, Section 2 "Face and theta normalisation" (the statement that theta factors enter only through G should cite Theorem
    A), Sections 3-6 wherever "conditional on (C1)" appears, the (C1) row of Section 7, and Section 8. Section 6 "Which spherical structure" can
    add that C is modular with the signed structure.
  * `BE-gauge.md`: status line, scope, (B), sections 5.3 and 5.4 (the open points (a)-(d) are no longer needed for (TV-BE)), section 7.
  * `M-004-sources.md` gap 2 (identification of the repository's 6j gauge with the category): could cite Theorem A.
  * `M-004-sources.md` step 4 (Turaev's book, unread): the BK10 route of Section 8 gives the torus count without it, for BK10's state space.

## Changes after review r1 (2026-12-25)

| finding | change |
|---|---|
| E1 (orthogonality over-stated) | Section 0: restricted to level-admissible (a,d,j), (b,c,j), (a,d,j'), (b,c,j'), called (TV-O) of M-005; BE-gauge section 0 cited for (TV-BE), (BE-R) only; same restriction stated in the proof of Theorem B |
| G1 (torus count step through Turaev's book) | Section 8: new direct argument from BK10 (Theorem 2.1, Example 8.6, Theorem 8.5, Theorem 4.4(4)); the TV10 route and its unread step are named and not relied on |
| G2 (identification with M-004's category) | Section 8: now stated as granted from a cited fact, not shown |
| C1, final list item 2 (primary proof unread) | MV read as rendered pages; now primary for (F2), (F3), with locators, a record of the check of its proofs, the comparison of its recoupling formula with Theorem B, and `scripts/check_mv_proof.py` |
| N1 | Section 6 cites BE-gauge section 2 only |
| N2 | Section 8: Cos Prop. 2.10 parenthesis reworded |
| N3 | Section 7: says that only BK10's formulation is treated |
| N4 | (15) is on p. 12 |

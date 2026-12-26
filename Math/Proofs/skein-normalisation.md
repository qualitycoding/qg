# The Temperley-Lieb normalisation: Biedenharn-Elliott for all k, and point (C1), at once (issues #38 and #37)

**Current status (2026-12-26): merged. The evidence classes that rest on this note were approved by the author (PRs #85, #88, #90) and are listed in `Math/EVIDENCE_LOG.md`. Remarks below such as "draft", "not reviewed" or "nothing is marked proved" are dated history; reviews are in `Math/reviews/`.**

**Status: DRAFT for the author's decision. Reviewed in rounds 1-5** (`Math/reviews/SKEIN-r1.md` to `SKEIN-r5.md`).
Round 3 reviewed Section 8 (the torus count) as a new proof: accept with minor fixes, no error found, idempotence proved without circularity. Round 4 reviewed 8.8 (passage from A
to `P_{T_min}`) and the other edits made after round 3: accept with minor fixes, no error found. Round 5 (PR #83)
reviewed the source replacements and the short proofs of Lemmas N, R and H: accept with wording fixes, no error; Corollary E' rests only on
published sources that were read and on proofs in this repository. **The wording fixes of rounds 4 and 5 have not been re-reviewed.** No
evidence class, frozen statement, notation entry, manuscript sentence or Lean file is changed. Nothing here is to be read as `proved`.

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

* **Theorem E (torus count; reviewed in round 3; Section 8).** The (E1) matrix A of the cylinder over `T_min` satisfies A^2 = A and
  rank A = trace A = (k+1)^2 for every k >= 1. Consequently the original Turaev-Viro space Q(T^2) has dimension (k+1)^2 (Section 8.6,
  which cites Turaev-Viro). Neither (C1), nor Balsam-Kirillov, nor Mueger is used.
* **Corollary E' (Section 8.8; reviewed in round 4).** The repository's `P_{T_min}` is a real symmetric idempotent of rank (k+1)^2 for every
  k >= 1.

Cited inputs (published sources; locators in Section 1): the Jones-Wenzl idempotents and Wenzl's recursion (MV p. 362; Li93 pp. 338-339, which
treats our roots of unity), the closed formulae for the theta and tetrahedron networks over Q(A) (MV Theorems 1 and 2), for Section 8 the
half-twist coefficient (MV Theorem 3) and the fusion identity (MV p. 367), invariance of the Kauffman bracket under Reidemeister II and III
(Li91 p. 338), for Section 8.6 the theorems of Turaev-Viro, and, for Theorem D's application, the definitions of Balsam-Kirillov. The
tensor-ideal property of negligible morphisms is **proved here** (Lemma N, Section 2; cf. BW99 Theorem 2.9), and the coloured Hopf link is
**derived here** from MV (Lemma H, Section 8). **No 6j formula, gauge or pentagon identity is taken from the literature**: the pentagon holds
because C is a monoidal category.

## 1. Sources and how they were read

| key | source | how read | used for |
|---|---|---|---|
| MV | G. Masbaum, P. Vogel, *3-valent graphs and the Kauffman bracket*, Pacific J. Math. 164 (1994) 361-381, https://msp.org/pjm/1994/164-2/pjm-v164-n2-p07-p.pdf | **READ** 2026-12-25: rendered pages 361-379 of the publisher's PDF, as images. Loop value p. 361; Wenzl recursion, [n], vertex, admissibility p. 362; theta and tetrahedron networks p. 363; **Theorem 1 and Theorem 2, p. 364**; Theorem 3 (half-twist), pp. 364-365; evaluation of graphs, fusion identity p. 367 and recoupling formula pp. 366-368; proofs pp. 370-379; proof of Theorem 3, pp. 379-380 (PDF text) | **primary source of (F2), (F3)**; (F1); Lemma H |
| Li91 | W. B. R. Lickorish, *Invariants for 3-manifolds from the combinatorics of the Jones polynomial*, Pacific J. Math. 149 (1991) 337-347, https://msp.org/pjm/1991/149-2/pjm-v149-n2-p08-p.pdf | **READ** 2026-12-26: rendered pages 337-339 of the publisher's PDF | Reidemeister II, III (p. 338) |
| Li93 | W. B. R. Lickorish, *Skeins and handlebodies*, Pacific J. Math. 159 (1993) 337-349, https://msp.org/pjm/1993/159-2/pjm-v159-n2-p06-p.pdf | **READ** 2026-12-26: rendered pages 338, 339, 346 of the publisher's PDF; rest only skimmed as PDF text | (F1) at a primitive 4r-th root of unity |
| BW99 | J. Barrett, B. Westbury, *Spherical categories*, Adv. Math. 143 (1999) (DOI 10.1006/aima.1998.1800), arXiv:hep-th/9310164v2 | **READ** (arXiv v2, PDF text: Definitions 2.4-2.8, Theorem 2.9 and proof; the arXiv page records the DOI). Published text not compared | corroborates Lemma N |
| Cos | F. Costantino, *Integrality of Kauffman brackets of trivalent graphs*, arXiv:0908.0542v2 | PDF text: Section 2 (loop value -[2], Prop. 2.10), eq. (15) p. 12 (theta), the renormalisation at the start of Section 3 (p. 12), Examples 3.5-3.7 pp. 14 (renormalised unknot, theta, tetrahedron; he obtains them from the standard formulae, without re-proof) | secondary source for (F2), (F3) |
| FNWW | M. Freedman, C. Nayak, K. Walker, Z. Wang, *On picture (2+1)-TQFTs*, arXiv:0806.1926; published in *Topology and Physics*, Nankai Tracts in Math. 12, World Scientific 2008, pp. 19-106 (bibliography entry at celebratio.org; published text not accessed; the arXiv page shows no journal reference or DOI) | PDF text: Theorem 2.15 p. 9 (Jones-Wenzl), Lemma 3.4, (3.5), Lemma 3.6, Lemma 3.7, Theorem 3.9 (pp. 19-24) | **secondary only**: Jones-Wenzl; Hopf link; modularity |
| Chen | J. Chen, *The Temperley-Lieb categories and skein modules* (thesis), arXiv:1502.06845 | PDF text: Lemma 5.2.2 p. 40 (negligible morphisms form a tensor ideal). Note that his loop value is +[2]. A thesis; no published version found, and the arXiv page shows no journal reference or DOI | **secondary only**: the quotient (now Lemma N) |
| TV92 | V. Turaev, O. Viro, *State sum invariants of 3-manifolds and quantum 6j-symbols*, Topology 31 (1992) 865-902 | **READ** 2026-12-25 as rendered pages (copy supplied by the author, not in the repository): journal pp. 867-872, 877-885, 888-889. Not read: the rest, including Section 6.4 and the appendices | Section 8.6 |
| BK10 | B. Balsam, A. Kirillov Jr., arXiv:1004.1533v3 | PDF text: Section 1 (pp. 2-5: sqrt(d_X), (1.2)-(1.7), Theorem 1.4), (4.1) p. 15, pp. 16-18 (definition of Z(F,l), Def. 4.2, Theorem 4.4); Theorem 2.1 p. 6, Theorem 7.3 p. 26, Theorem 8.5 p. 31, Example 8.6 pp. 33-34 | Section 7 |
| DG | B. Dittrich, M. Geiller, arXiv:1604.05195 | as recorded in `projector-identification.md` section 1; not re-read here | (E1), v_j, G |
| TV10 | arXiv:1006.3501 | PDF text: Theorem 11.1 and Lemma 11.3 | cross-reference only (Section 8) |
| Mue | arXiv:math/0111205v1 | PDF text: Theorem 7.10, Corollary 7.11 | Z(C), for information only |
| ILZ | K. Iohara, G. Lehrer, R. Zhang, arXiv:1707.01196 | PDF text: Section 8 opening, Prop. 8.1 | relation to U_q sl2 (not used in any proof) |

Not accessed: Kauffman-Lins (book); L. Kauffman, *State models and the Jones polynomial*, Topology 26 (1987) (pages 395-401 as listed by MV) (NOT READ; cited by Li91 and MV for the bracket); Lickorish's other papers; BHMV; Turaev-Wenzl; Turaev's book; Goodman-Wenzl.

## 2. The category

TL(A) has objects n = 0, 1, 2, ...; Hom(m,n) is spanned by crossingless matchings of m bottom and n top points; a closed loop is delta;
composition stacks, tensor juxtaposes. `tr` closes an endomorphism up. Cups and caps are isotopy invariant with **no signs**, so TL is strict
pivotal with every object its own dual, and left trace = right trace because closed diagrams are isotopic on the sphere. A morphism
f: m -> n is *negligible* if tr(gf) = 0 for all g: n -> m.

**Lemma N** (new write-up, reviewed in round 5; the statement and argument are those of BW99 Theorem 2.9, whose standing hypothesis, "each Hom set is
a finitely generated abelian group", does not literally cover complex coefficients, so it is proved here; the published text of BW99 was read on 2026-12-26 and has the same theorem number; its argument for the tensor product, corrected there from BW96, is the one below; also Chen Lemma 5.2.2). The negligible
morphisms N are closed under linear combinations, under composition with any morphism on either side, and under tensor product with any
morphism on either side.

*Proof.* Linearity is that of tr. Let f: m -> n be negligible. For a: n -> n' and g: n' -> m, tr(g(af)) = tr((ga)f) = 0. For b: m' -> m and
g: n -> m', tr(g(fb)) = tr((bg)f) = 0 by cyclicity of tr. Let h: p -> r and G: n x r -> m x p. Then tr(G(f x h)) = tr(g' f), where
g' := ptr_R[G(1_n x h)] : n -> m closes up the last p strands (inside the closed diagram this is only a regrouping of the picture), so it is 0.
For h x f do the same with the left partial trace; the closure of a left partial trace is the left trace, which equals the right trace
(sphericity). ∎

Let
**C := (TL(A)/N), completed by idempotents and direct sums**, over the complex numbers.

**Which A.** q = A^2 is a primitive 2(k+2)-th root of unity, so A is a primitive 4(k+2)-th root of unity, for either choice of square
root (an element of odd order cannot have a square of even order, and an even order is twice the order of the square). `[n] = sin(n pi/(k+2))/sin(pi/(k+2)) > 0` for 1 <= n <= k+1 and [k+2] = 0. Everything in Sections 3-7
involves only planar diagrams, hence only delta, hence only q + 1/q; the choice of A matters only for the braiding (Section 8).

**(F1) Jones-Wenzl** (MV p. 362; Li93 pp. 338-339; secondary FNWW Thm 2.15). Set Delta_n = (-1)^n [n+1]. Over Q(A), and at our A for n <= k+1, the recursion
`f_{n+1} = f_n x 1 - (Delta_{n-1}/Delta_n) (f_n x 1) U_n (f_n x 1)` (x = tensor, U_n = cup-cap on the last two strands) gives idempotents
with f_n = id + (other diagrams), f_n U_i = U_i f_n = 0, tr f_n = Delta_n, f_n unique with these properties. Its denominators are
[1], ..., [n] up to sign. Uniqueness implies that f_n is invariant under reflection in a horizontal or vertical line and under rotation by pi.

*Sources and specialisation.* MV state the recursion over Q(A) and refer to Wenzl and Lickorish for its proof. Li93 p. 339 gives the same recursion
(Figure 1), the trace and partial trace (Figure 2, "immediately deducible"), and states that for A a primitive 4r-th root of unity Delta_n != 0 for
n <= r-2, Delta_{r-1} = 0 and f_n is not defined for n >= r; with r = k+2 this is our A and f_n exists for n <= k+1. The same follows from the
identities over Q(A): up to n = k+1 the recursion only divides by [1], ..., [k+1], which are non-zero at A, so the coefficients of f_n are
regular there and the polynomial identities f_n f_n = f_n, f_n U_i = 0 = U_i f_n and tr f_n = Delta_n pass to the value. Uniqueness, at any A: if
f and f' are both of the form id + (other diagrams) and are killed by every U_i on both sides, then f' = f f' = f.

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
applies to the matrices (4.1) of `projector-identification.md` in the basis (x) e_C. **A caveat on that theorem** (review SKEIN-r2, G1): the
printed proofs of its parts (2)-(4) go through BK10 Theorem 3.4, hence Lemmas 3.5 and 3.6, and are incomplete (Lemma 3.5 is one line citing
relative Pachner moves for triangulations; Lemma 3.6 is proved in one case). I know no reason to think the lemmas false. Theorem D itself and
Section 8 do not use them. **(C2) (singular complexes) is not treated in this note.** DG's own F is
recovered by rescaling the trees: with R'_j = v_j R_j, L'_i = v_i L_i, Theorem B reads R'_j = sum_i (v_i v_j G) L'_i.

## 8. The torus dimension, and whether this is the project's SU(2)_k

* **Data.** C has labels 0..k, the repository's fusion rules, 6j symbols G = tau, loop values w_n^2 = (-1)^n d_n, dim C = sum d_n^2 = D^2: all the
  data of the repository's state sum and of DG, with DG's signed dimensions. In this sense C *is* "SU(2)_k with the spherical structure of DG".
* **Relation to M-004-sources.md.** Its step 1 takes a category with simples 0..k and dim f_n = [n+1] > 0, and does not say that it is a
  Temperley-Lieb category. **Granting that identification, which is cited (next bullet) and not shown here**, it is the monoidal category C
  with the pivotal structure twisted by the parity character (-1)^n (parity is a grading of C, as diagrams need an even number of points).
* **Relation to Rep U_q(sl2).** It is standard that TL with loop value -[2] is the monoidal category of U_q sl2-tensor powers of the
  2-dimensional module with a sign-twisted pivotal structure (compare Cos Prop. 2.10, which says that operators can be chosen so that closed
  diagrams evaluate to Kauffman brackets), and that the quotient at a root of unity is Andersen's fusion category of tilting modules (ILZ
  section 8). This is **cited only and used nowhere in Theorems A-D or the torus count below**, which concern C.
* **Modularity.** Give C the braiding c = A id + A^{-1} (cup cap) (on two strands; cabled for more); it is natural for morphisms of TL (Lemma R),
  hence on C. The Hopf link is S_{mn} = (-1)^{m+n} [(m+1)(n+1)] (Lemma H; also FNWW (3.5); real, so the same for the mirror link), S_{0n} = Delta_n, and
  since sum_{l=0}^{k} sin((m+1)(l+1)pi/(k+2)) sin((l+1)(n+1)pi/(k+2)) = delta_{mn} (k+2)/2, S^2 = D^2 I. So C is modular **with its signed
  spherical structure**, for either A (and by Mueger Thm 7.10 Z(C) = C x C^rev; not used below).

**Lemma R** (Reidemeister II, III; Li91 p. 338, which refers to Kauffman; proof written out here, reviewed in round 5). With a crossing read as
A (one smoothing) + A^{-1} (the other) and a loop as delta = -A^2 - A^{-2}, the value of a diagram is unchanged by Reidemeister II and III.

*Proof.* II: smooth both crossings. One of the four terms is the two original strands without crossings, with coefficient A A^{-1} = 1. The other
three are all the same cup-cap picture, with coefficients A^2, A^{-2} and (one extra loop) delta; their sum vanishes. III: smooth, on both sides of
the move, the crossing of the two strands other than the one being moved. For one smoothing the two sides are the same diagram up to planar
isotopy; for the other they are related by two Reidemeister II moves. ∎ (Sliding a strand past a cup, cap or crossing is a planar isotopy or one of
these moves, which gives naturality of c.)

**Lemma H** (coloured Hopf link; derived from MV, reviewed in round 5). Over Q(A), hence at our A for m, n <= k, the zero-framed Hopf link with f_m
and f_n inserted has value (-1)^{m+n} [(m+1)(n+1)].

*Proof.* Over Q(A), f_m x f_n = sum_c (Delta_c/theta(mnc)) Y Y*, over the admissible c (stated at MV p. 367, "it follows easily"; argument, review r5: the
algebra on m+n points is semisimple over Q(A) (MV p. 361) and Hom(f_c, f_m x f_n) is spanned by Y for admissible c, as in Proposition 2(c), so
f_m x f_n = sum_c l_c Y_c Y_c*; composing with Y_c* and Y_c, and using Y_c* Y_c = (theta/Delta_c) f_c, gives l_c = Delta_c/theta). The link is the trace of the double braiding of
f_m and f_n, and by MV Theorem 3 (pp. 364-365) the half-twist multiplies the vertex by delta(c;m,n) = (-1)^{k'} A^{ij - k'(i+j+k'+2)}, with
i = (n+c-m)/2, j = (m+c-n)/2, k' = (m+n-c)/2. This is symmetric in m, n, and delta(c;m,n)^2 = A^{c(c+2) - m(m+2) - n(n+2)}. Hence, as
tr(Y Y*) = theta(mnc), the value is sum_c delta(c;m,n)^2 Delta_c. Put M = m+1, N = n+1, x = c+1; x runs from |M-N|+1 to M+N-1 in steps of 2,
(-1)^c = (-1)^{m+n}, and A^{c(c+2) - m(m+2) - n(n+2)} = A^{x^2 - M^2 - N^2 + 1}. Therefore

    (A^2 - A^{-2}) (-1)^{m+n} value = sum_x ( A^{(x+1)^2 - M^2 - N^2} - A^{(x-1)^2 - M^2 - N^2} ) = A^{2MN} - A^{-2MN}

(the sum telescopes). Reversing all crossings replaces A by A^{-1} and leaves the result unchanged. Both sides are regular at our A when
m, n <= k (f_m, f_n are; (F1)), so the identity holds there, although the sum over c passes through labels above k over Q(A). ∎

**Subsections 8.1-8.7 were written on 2026-12-25 and reviewed in round 3; 8.8 was added after that review.**

### 8.1 What is to be computed

`T_min` is the torus with one vertex, three edges and two triangles, both with sides (e_1, e_2, e_3). A labelling is (y, a, p) admissible. Let A
be the (E1) matrix (formula (4.1) of `projector-identification.md`) of the staircase `T_min` x I: six tetrahedra, two boundary vertices
(weight D^-1 each), bottom edges labelled y a p, top edges y' a' p', one vertical edge x and three diagonals u, z, r. **Claim (Theorem E):
A^2 = A and rank A = trace A = (k+1)^2.**

### 8.2 The tube algebra

For (x,a,u) and (a',x,u) admissible let E^{x,u}_{a'a} := v_{a'x}^u v_{xa}^{u*} : x X a -> u -> a' X x (here X is the tensor product and v, v* are
the normalised vertices of Section 6). These form a basis of Hom(x X a, a' X x). Let T be the direct sum over a, a', x of Hom(x X a, a' X x),
with the product, for t : x X a -> a' X x and t' : y X a' -> a'' X y (and t'.t = 0 if the middle labels a' differ; the tube algebra T is not
to be confused with a triangulation T),

    M := (t' X 1_x)(1_y X t),      t' . t := sum_z Delta_z (1_{a''} X v_{yx}^{z*}) M (v_{yx}^z X 1_a),   the z-th term in Hom(z X a, a'' X z).

**Lemma E1.** E^{y,w}_{a''a'} . E^{x,u}_{a'a} = sum_{z,r} Delta_z Delta_r G1 G2 G3 E^{z,r}_{a''a}, with

    G1 = G{y x z; a r u},   G2 = G{y a' w; x r u},   G3 = G{a'' y w; x r z}.

*Proof.* Three uses of Theorem B, in the form R_j = sum_i Delta_i G L_i or L_i = sum_j Delta_j G R_j (the two are inverse with the same G).
First, (v_{yx}^z X 1_a) v_{za}^r = sum_j Delta_j G{y x z; a r j} (1_y X v_{xa}^j) v_{yj}^r; applying 1_y X v_{xa}^{u*} keeps j = u and leaves
G1 v_{yu}^r. Second, (1_y X v_{a'x}^u) v_{yu}^r = sum_i Delta_i G{y a' i; x r u} (v_{ya'}^i X 1_x) v_{ix}^r; applying v_{ya'}^{w*} X 1_x keeps
i = w and leaves G2 v_{wx}^r, then v_{a''y}^w X 1_x. Third, (v_{a''y}^w X 1_x) v_{wx}^r = sum_j Delta_j G{a'' y w; x r j} (1_{a''} X v_{yx}^j)
v_{a''j}^r; applying 1 X v_{yx}^{z*} keeps j = z and leaves G3 v_{a''z}^r. So the z-th term of the product, before the factor Delta_z, sends
v_{za}^r to G1 G2 G3 v_{a''z}^r; since v_{za}^{r*} v_{za}^r = id_r/Delta_r, its coefficient on E^{z,r} is Delta_r G1 G2 G3. ∎

Put e_a = id_a in Hom(0 X a, a X 0). Since v_{0a}^a = v_{a0}^a = id/v_a, e_a = Delta_a E^{0,a}_{aa}, and e_{a'} . t = t = t . e_a.

### 8.3 T is the sum of the matrix algebras End(V_ij)

For i, j in 0..k let V_ij := sum over a of Hom(i X j, a), with basis xi_a = v_{ij}^{a*} ((i,j,a) admissible), and eta_a = v_{ij}^a, so
tr(xi_a eta_a) = 1 and xi_a eta_a = id_a/Delta_a. Let beta_x := (1_i X c^{-1}_{j,x})(c_{x,i} X 1_j) : x X i X j -> i X j X x (x passes on one
side of i and on the other side of j). It is natural in x and beta_{y X x} = (beta_y X 1_x)(1_y X beta_x). For t : x X a -> a' X x set
rho_ij(t) xi_a := ptr_x [ t (1_x X xi_a) beta_x^{-1} ] in Hom(i X j, a') (partial trace over the x strand), and 0 on the other xi_b.

**rho_ij is multiplicative.** By naturality of the partial trace and the hexagon, rho(t') rho(t) xi = ptr_{y X x}[ M (1_{yx} X xi) beta_{yx}^{-1} ].
Insert id_{y X x} = sum_z Delta_z v_{yx}^z v_{yx}^{z*}, move v_{yx}^z round the partial trace, and use beta_{yx}^{-1}(1 X v) = (v X 1) beta_z^{-1}:
the result is rho(t' . t) xi. ∎ Also rho(e_a) xi_a = xi_a.

**Lemma E2.** Fix a, a' and let P(a,a') = {(i,j) : (i,j,a) and (i,j,a') admissible}. For (i,j), (k,l) in P(a,a') put

    g^{kl}_x = (xi^{kl}_{a'} X 1_x) beta^{kl}_x (1_x X eta^{kl}_a) : x X a -> a' X x,
    K^{ij}_x = (1_x X xi^{ij}_a) (beta^{ij}_x)^{-1} (eta^{ij}_{a'} X 1_x) : a' X x -> x X a.

Then sum_x Delta_x tr(g^{kl}_x K^{ij}_x) = delta_{ik} delta_{jl} D^2 / (Delta_i Delta_j).

*Proof.* By cyclicity the sum is tr(Omega(P) Q), where P = eta^{kl}_a xi^{ij}_a : i X j -> k X l, Q = eta^{ij}_{a'} xi^{kl}_{a'} : k X l -> i X j,
and Omega(P) := sum_x Delta_x ptr_x [ beta^{kl}_x (1_x X P) (beta^{ij}_x)^{-1} ].
Bending k and decomposing k X i into simples, P = sum_m (1_k X Y_m)(Z_m X 1_j) with Z_m : i -> k X m and Y_m : m X j -> l. Put this in, pull x
through Z_m and Y_m by naturality of c (with c_{x, k X m} = (1_k X c_{x,m})(c_{x,k} X 1_m) and the same identity for m X j). What remains on the
x strand is, between Y_m and Z_m, the monodromy M_{m,x} = c^{-1}_{m,x} c^{-1}_{x,m} of m and x, conjugated by the crossing c_{j,x}:

    beta'_x (1_x X P) beta_x^{-1} = sum_m (1_k X Y_m X 1_x) (1_k X [ (1_m X c^{-1}_{j,x}) (M_{m,x} X 1_j) (1_m X c_{j,x}) ]) (Z_m X 1_j X 1_x).

In the partial trace over x the loop slides off the j strand (it passes on one side of j both times), leaving ptr_x M_{m,x} = S_{mx}/Delta_m
(Hopf link). And sum_x Delta_x S_{mx} / Delta_m = (S^2)_{0m}/Delta_m = D^2 delta_{m0}. So Omega(P) = D^2 (1_k X Y_0)(Z_0 X 1_j), which is zero
unless k = i and l = j, and then a multiple of id_{i X j}. In that case tr Omega(P) = sum_x Delta_x tr(1_x X P) = D^2 tr P, so
Omega(P) = D^2 tr(P) id_{i X j} / (Delta_i Delta_j). Finally tr P = tr(xi_a eta_a) = 1 and tr Q = 1. ∎

**Proposition E3.** (rho_ij) : T -> (+)_{i,j} End(V_ij) is an isomorphism of algebras.

*Proof.* The coefficient m of rho_ij(t) xi_a = m xi_{a'} is tr((rho_ij(t) xi_a) eta_{a'}) = tr(t K^{ij}_x). So by Lemma E2 the element
t^{kl}_{a'a} := (Delta_x g^{kl}_x)_x has rho_ij(t^{kl}_{a'a}) xi_a = delta_{(ij),(kl)} D^2/(Delta_i Delta_j) xi_{a'}: the image contains every
matrix unit of every block. And dim Hom(x X a, a' X x) counts the u with (x,a,u), (a',x,u) admissible, so the part of T from a to a' has
dimension card P(a,a'). Hence dim T = sum_{a,a'} card P(a,a') = sum_{i,j} (dim V_ij)^2. A surjection between spaces of equal dimension is
injective. ∎ (So T is associative and semisimple with exactly (k+1)^2 blocks; every V_ij is non-zero.)

### 8.4 A symmetric trace form and its Casimir

Let tau0(t) be the sum over a of tr of the x = 0 part of t in End(a). Then tau0(e_a) = Delta_a. (Written tau0 to keep tau for the symbol.)

**Dual basis.** In Lemma E1 the z = 0 term needs y = x and r = a'' = a, and a G with a label 0 is 1/(v v) of its two other pairs of labels
(Theorem A: the network is a theta network). Hence tau0(E^{x',w}_{aa'} . E^{x,u}_{a'a}) = delta_{xx'} G{x a' w; x a u}/Delta_x. The right
side is unchanged under (a <-> a', u <-> w) (tetrahedral symmetry), so tau0 is symmetric. By orthogonality (Theorem B) the elements

    Ě^{x,u}_{a'a} := Delta_x Delta_u sum_w Delta_w G{x a' w; x a u} E^{x,w}_{aa'}

satisfy tau0(Ě^{x,u}_{a'a} . E^{x,u'}_{a'a}) = delta_{uu'}: they are the dual basis, and tau0 is non-degenerate.

So tau0 = sum_{ij} lambda_ij Tr_{V_ij} with lambda_ij != 0, and the Casimir map Pi(f) := sum over the basis of E . f . Ě is, by the matrix-unit
computation, Pi(f) = sum_{ij} lambda_ij^{-1} Tr_{V_ij}(f) 1_ij, with 1_ij the block identities. **lambda_ij = Delta_i Delta_j / D^2:** take
t = t^{ij}_{aa}. Then tau0(t) = tr(xi_a eta_a) = 1 (its x = 0 part is id_a/Delta_a), while t is D^2/(Delta_i Delta_j) times a matrix unit in
the block (i,j), so tau0(t) = lambda_ij D^2/(Delta_i Delta_j).

### 8.5 A is the Casimir map; Theorem E

Let H = (+)_a e_a . T . e_a, with basis E^{y,p}_{aa}, (y,a,p) admissible: the labellings of `T_min`. Pi maps H to H.

**Matrix of Pi.** Expand Ě in Pi(E^{y,p}_{aa}) = sum_{x,u,a'} E^{x,u}_{a'a} . E^{y,p}_{aa} . Ě^{x,u}_{a'a} and use Lemma E1 twice. The
coefficient on E^{y',p'}_{a'a'} is

    Delta_{y'} Delta_{p'} sum_{x,u,w,z,r} Delta_x Delta_u Delta_w Delta_z Delta_r  G0 H1 H2 H3 K1 K2 K3,
    G0 = G{x a' w; x a u},   H1 = G{y x z; a' r w},   H2 = G{y a p; x r w},   H3 = G{a y p; x r z},
    K1 = G{x z y'; a' p' r},   K2 = G{x a u; z p' r},   K3 = G{a' x u; z p' y'}.

The label w occurs in G0, H1, H2 only. These are three tetrahedra round an edge w, and (TV-BE) (Theorem C) sums them to two:

    sum_w Delta_w G0 H1 H2 = M1 M2,   M1 with faces (uzp), (xau), (yxz), (yap);   M2 with faces (uzp), (a'xu), (za'r), (pxr).

(In (TV-BE) call the points P, Q, R, S, T in place of a..e: the triangle PQR has PQ = u, QR = z, RP = p; SP, SQ, SR carry the labels a, x, y;
TP, TQ, TR carry x, a', r; and ST = w.) So the coefficient is Delta_{y'} Delta_{p'} times
sum_{x,u,z,r} Delta_x Delta_u Delta_z Delta_r M1 M2 H3 K1 K2 K3: six tetrahedra and four summed labels.

**These are the six tetrahedra of the staircase.** Under the renaming of the repository's edge keys ('t',v0) -> x, ('x',e0), ('x',e1),
('x',e2) -> a, p, y, the same for the top ('y',e) with a', p', y', and ('d',e0), ('d',e1), ('d',e2) -> u, r, z, the face triples of the six
tetrahedra of `tv_state_sum.staircase_complex(minimal_torus())` are exactly those of M1, M2, H3, K1, K2, K3. By hand: `T_min`
has the triangles U = (0,0,0; e0,e1,e2) and L = (0,0,0; e1,e0,e2), sides listed as 01, 12, 02. The prism over a triangle with sides (s, t, y) at the
bottom, (s', t', y') at the top and diagonals (d_s, d_t, z) over them consists of

    [0 1 2 2']   with faces (s t y), (s d_t z), (y x z), (t x d_t),
    [0 1 1' 2']  with faces (s x d_s), (d_s t' z), (s d_t z), (x t' d_t),
    [0 0' 1' 2'] with faces (x s' d_s), (s' t' y'), (d_s t' z), (x y' z).

U has s = a, t = p, d_s = u, d_t = r; L has s = p, t = a, d_s = r, d_t = u. Reading off the faces of G{a b i; c d j}, namely (abi), (icd), (bcj), (adj):

| tetrahedron | faces from the prism | equals |
|---|---|---|
| U [0 1 2 2'] | (a p y), (a r z), (y x z), (p x r) | H3 = G{a y p; x r z} |
| U [0 1 1' 2'] | (a x u), (u p' z), (a r z), (x p' r) | K2 = G{x a u; z p' r} |
| U [0 0' 1' 2'] | (x a' u), (a' p' y'), (u p' z), (x y' z) | K3 = G{a' x u; z p' y'} |
| L [0 1 2 2'] | (p a y), (p u z), (y x z), (a x u) | M1 |
| L [0 1 1' 2'] | (p x r), (r a' z), (p u z), (x a' u) | M2 |
| L [0 0' 1' 2'] | (x p' r), (p' a' y'), (r a' z), (x y' z) | K1 = G{x z y'; a' p' r} |

So no computer comparison is needed; `match_staircase` in `scripts/check_torus_rank.py` (output in `results/torus_rank_check.json`) confirms the table. Hence, by (E1),
where the interior weights are v^2 = Delta, the boundary edges carry v and D^-2 comes from the two boundary vertices,

    A = D^-2 L Pi R,   L = diag( v_{y'} v_{a'} v_{p'} / (Delta_{y'} Delta_{p'}) ),   R = diag( v_y v_a v_p ).

Since R L = diag(Delta_a), A is conjugate (by L) to M := D^-2 Pi W, where W f = Delta_a f on e_a . T . e_a.

**Theorem E.** A^2 = A and rank A = trace A = (k+1)^2, for every k >= 1.

*Proof.* The image of M lies in the span of the 1_ij, which lie in H (central idempotents) and are linearly independent. And
Tr_{V_kl}(1_ij . e_a) = delta_{(ij),(kl)} N_ij^a, N_ij^a = dim e_a V_ij, so by 8.4
M(1_ij) = D^-2 sum_a Delta_a N_ij^a (D^2/(Delta_i Delta_j)) 1_ij = 1_ij, because sum_a N_ij^a Delta_a = dim(i X j) = Delta_i Delta_j. So M is
a projection onto a space of dimension (k+1)^2. ∎

### 8.6 The original Turaev-Viro theory (cited: TV92)

**The data agree.** TV92 Section 7.1 (p. 888), at q_0 = e^{i pi/r}, r = k+2, with spins i = n/2: their admissibility is level-admissibility;
their symbol (15), (sqrt -1)^{-2(sum)} {..}^{RW}, has the same Delta factors and the same sum as Theorem A, so it is tau = G; w_i =
(sqrt -1)^{2i} [2i+1]^{1/2} is v_n; w^2 = 2r/|q_0 - q_0^{-1}|^2 = D^2. Their state sums (3)-(5) (pp. 869-870) are (E1). (`w_i` is DG's branch
`dg_v`; the repository's `edge_weight` is the principal root and differs by a sign for some n, which only w^2 sees on interior edges.
Numerically: `scripts/check_tv92_data.py`, `results/tv92_data_check.json`.) TV92 Theorem 7.2 takes (*), (**) (pp. 867-868) from
Kirillov-Reshetikhin; here they are Theorems B, C. (***) is proved in TV92 itself ((17)-(18), with Lemma 1.1.A); it is also (FUS) of M-005.

**The space.** For a triangulated closed surface F, TV92 (pp. 870-872) let Phi_{id_F} : C(F) -> C(F) be the state sum of F x [0,1] and define
Q(F) = C(F)/Ker Phi_{id_F}. So on a triangulated torus K (e.g. the lattices with Lx, Ly >= 3, whose staircase is simplicial) **the
repository's A_K = Z(K x I) in (E1) is literally Phi_{id_K}, and dim Q(K) = rank A_K.** No category, (C1) or Balsam-Kirillov enters. (C1)
matters only for comparison with Balsam-Kirillov's formulation. By TV92 1.4.A and 2.2.A, Phi_{id_K} is well defined and idempotent, and
(p. 872) Q(F) does not depend on the triangulation.

**Corollary (dim Q(T^2) = (k+1)^2).** Phi_{id_K} is idempotent, so its rank is its trace, which by the gluing rule is the state sum of the
closed complex W obtained from K x I by identifying its ends. W is a Delta-complex structure on T^3, not necessarily a triangulation. So is
the complex W_min obtained in the same way from the staircase of `T_min`, whose state sum is trace A = (k+1)^2 (Theorem E). The union of the
barycentric stars of the edges of either complex is a simple 2-polyhedron X, a simple 2-skeleton of T^3 in the sense of TV92 6.1 (p. 884);
the complement of X is the disjoint union of the open stars of the vertices, each an open cone on a 2-sphere because W is a closed manifold, so X
is a simple spine of T^3 with open balls removed, as that definition asks; its strata are open cells, so TV92's formula (6) (p. 879) for |X| is the state sum of the
complex term by term (the count of Lemma 5.1.A, p. 883). The initial data are irreducible, as Lemma 4.4.C requires (TV92 Theorem 7.2, p. 889).
By TV92 4.4.A-C with 6.2.A (pp. 880-885), |X| is the same for all simple
2-skeletons. Hence both state sums are |T^3|, and **dim Q(T^2) = |T^3| = (k+1)^2.** ∎

So the count for triangulated tori uses TV92 and Theorem E; it does not use `singular-complexes.md`. The Matveev-Piergallini theorem (TV92
6.2.B) is cited.

### 8.7 The other singular tori, and what each statement rests on

* **`T_min`:** A^2 = A and rank A = (k+1)^2 rest on: Jones-Wenzl / Wenzl's recursion (MV p. 362; Li93 pp. 338-339), MV Theorems 1, 2
  (through Theorems A-C), Reidemeister II, III (Li91 p. 338; Lemma R), MV Theorem 3 and p. 367 (through Lemma H), Lemma N, and Sections 8.2-8.5. No topological invariance theorem.
* **Triangulated tori:** rank A_K = dim Q(T^2) = (k+1)^2 rests in addition on TV92 (1.4.A, 2.1.A, 2.2.A, 4.2, 4.4.A-C, 5.1.A, 6.2.A, 7.2) and Matveev-Piergallini.
* **Other Delta-complex tori N** (lattices with a side <= 2): the argument of 8.6 gives trace A_N = |T^3| = (k+1)^2 for any structure of N x I
  with both ends N. rank = trace needs A_N idempotent, for which this note has no argument of its own: it is `singular-complexes.md` section
  3.5 (reviewed draft, merged from PR #66; SINGULAR-r3: accept with fixes; it rests on the relative Alexander theorem, TV92 Theorem 3.2.A). TV92 Section 6.4 on collar spines may give it directly; not read, not claimed.
* The repository's projector P_T is related to A by Theorem I of `projector-identification.md` (A = G P_T G, G diagonal +-1; a reviewed
  draft). `T_min` and the lattices satisfy its hypotheses (closed, connected, orientable, (b)); for `T_min` see 8.8.

### 8.8 The repository's projector at `T_min`, for every k

(Added after review r3, G1; the argument is that reviewer's. Reviewed in round 4.) Theorem E is about the (E1) matrix A. The operator of D-003, `P = P_{T_min}`, has
positive dimensions and plain 6j symbols.

**Corollary E'.** For every k >= 1, `P_{T_min}` is a real symmetric idempotent of rank (k+1)^2.

*Proof.* `T_min` is closed, connected and orientable, and satisfies (b) of `projector-identification.md`: the edge c = e_3 is the long edge of both
triangles, a = e_1 and b = e_2 of neither. So Theorem I of that note gives A = J P J with J diagonal, entries +-1. Since A^2 = A (Theorem E), P^2 = P, and rank P =
rank A = (k+1)^2 by Theorem E. P is real, as its entries are sums of products of real numbers. *Symmetry.* Take the triangles as U = (a,b,c) and L = (b,a,c)
in the order (e_{01}, e_{12}, e_{02}). The map (vertex i, level l) -> (2-i, 1-l), exchanging U and L, sends the edge ij of U to the edge
(2-j)(2-i) of L, which has the same name (a = U_{01} -> L_{12} = a, b = U_{12} -> L_{01} = b, c -> c). So it exchanges the bottom and the top copy of each edge.
A diagonal runs from level 0 at i to level 1 at j with i < j, and is sent to the diagonal from 2-j to 2-i, of the same name; the vertical
edge goes to itself. It is therefore an automorphism of the staircase, permuting its six tetrahedra. The symbol tau = G of Theorem A is invariant under all 24 symmetries of the
tetrahedron and the interior labels keep their weights, so A(x,y) = A(y,x), and P = J A J is symmetric. ∎

**The gauge at `T_min`, explicitly** (review r4; it makes the use of Theorem I unnecessary here). Write x_e, y_e for the bottom and top labels,
t for the vertical and delta_e for the diagonal ones, with e in {a, b, c}. The ratio of a term of A in (4.1) to the corresponding term of P is
S = i^{sum x + sum y} (-1)^{t + sum delta} i^{-(sum of the 36 tetrahedron labels)}. Over the six tetrahedra the label multiplicities are: t 6;
delta_a, delta_b 4; delta_c 6; x_a, x_b, y_a, y_b 3; x_c, y_c 2. So S = (-1)^{delta_a + delta_b + x_a + x_b + y_a + y_b} i^{-x_c - y_c}. The faces
(x_a, delta_c, delta_b) and (x_b, delta_c, delta_a) give delta_a + delta_b = x_a + x_b mod 2, and the top face gives y_a + y_b = y_c mod 2, hence
S = i^{y_c - x_c}. The faces (delta_a, delta_c, y_b) and (delta_b, delta_c, y_a), with the former pair, give x_a = y_a and x_b = y_b mod 2, hence
x_c = y_c mod 2. Therefore S = g(x) g(y), term by term, with **g(x) = (-1)^{floor(x_c/2)}**: that is, J = diag(g).

**The number of labellings.** Both triangles of `T_min` impose the same condition, so N = C(k+3,3) (M-003: a = y+z, b = x+z, c = x+y with integers
x, y, z >= 0 and x+y+z <= k, uniquely). And C(k+3,3) - (k+1)^2 = (k+1)[(k+3)(k+2) - 6(k+1)]/6 = (k+1)k(k-1)/6 = C(k+1,3), which is zero for
k = 1 and positive for k >= 2. So (k+1)^2 < N exactly when k >= 2.

With M-001 (Lean), spec(1 - P_{T_min}) = {0, 1} for k >= 2, with multiplicities (k+1)^2 and C(k+1,3); for k = 1, N = 4 = (k+1)^2 and
P is the identity. This is M-007 for every k >= 2, not only the certified range, **subject to the author's decision** on the cited inputs: Jones-Wenzl (MV p. 362; Li93 pp. 338-339), MV Theorems 1, 2, 3 and
p. 367, and Reidemeister II and III (Li91 p. 338); (Lemmas N, R and H were reviewed in round 5). The frozen
statement of M-007 (k = 2..12) is not changed. Numerical checks of A = J P J, A = A^T, A^2 = A and the rank for k = 1..6, and an exact check of the
automorphism, are in the review's `A_check.py` (PR #74, `review/checks/skein-r3/`).

## 9. Independent checks (numerical, not part of the proofs)

`scripts/check_skein_tl.py KMAX OUT` builds TL diagrams from scratch (Jones-Wenzl by recursion, vertices, trees, loop counting) and compares with
`SU2k.sixj`; results in `results/skein_tl_check.json`; test `tests/test_skein_tl.py` (k <= 3). Checked: tr f_n (n <= k+1); (F2); pairing 1;
rotation of the vertex; Tet/prod sqrt(theta) = tau computed from the diagrams **without (F3)**, and its mirror image; the difference
R_j - sum Delta_i G L_i against every diagram of the dual Hom space (i.e. zero in C); for k <= 3 the Hopf link and S~^2 = D^2; (*) on every
label tuple and (BE-R) on every tuple for k <= 3. Negative controls, which fail at every k: |theta|^{1/2} (tetrahedron and pairing), and i^{-s}.
The result file covers k <= 5 (about 10 minutes on one core; k = 6
exceeded the per-job budget and was not completed). The errors grow with k through floating-point cancellation, up to 8e-10 at k = 5
against the tolerance 1e-9, so the script is not suitable for larger k in double precision.

**Section 8** (all floating point except the first item). `scripts/check_torus_rank.py 5 3` (`results/torus_rank_check.json`,
`tests/test_torus_rank.py`): the exact matching of the six tetrahedra with the staircase of `T_min`; for k <= 5, associativity of T (all
triples for k <= 2, a seeded sample of 2000 above), the dual basis, Pi = the six-symbol sum, A = D^-2 L Pi R entry by entry on the
repository's complex, A^2 = A, rank A = trace A = (k+1)^2, dim T = sum (dim V_ij)^2; for k <= 3, from Temperley-Lieb diagrams with
crossings, Lemma E2 and the multiplicativity of rho_ij with the constants of Lemma E1. Negative controls: the plain 6j destroys the dual
basis; Ě without its change of basis gives rank below (k+1)^2; the wrong crossing in g^{kl} destroys Lemma E2.

    export OMP_NUM_THREADS=1
    PYTHONPATH=src python scripts/check_torus_rank.py 5 3 results/torus_rank_check.json
    PYTHONPATH=src python scripts/check_tv92_data.py 5 results/tv92_data_check.json
    PYTHONPATH=src python -m pytest -q tests/test_torus_rank.py
    PYTHONPATH=src python scripts/check_skein_tl.py 5 results/skein_tl_check.json
    PYTHONPATH=src python -m pytest -q tests/test_skein_tl.py

## 10. Open / not shown

1. **Sections 2-7 reviewed in rounds 1 and 2, Section 8.1-8.7 in round 3, 8.8 and the round-3 fixes in round 4, Lemmas N, R, H and the
   new sources in round 5; the wording fixes of rounds 4 and 5 are not re-reviewed.**
2. (F2), (F3) are cited from MV Theorems 1 and 2 (read; Section 2 records what was checked in their proofs and what was not: the diagram
   identities of section 3 were not re-derived). Kauffman-Lins and BHMV were not accessed; of Lickorish only Li91, Li93 (Section 1).
3. (C2), the application of **BK10** to `T_min` and lattices with a side <= 2, is untouched. The rank at `T_min` no longer needs it (Theorem
   E). For the other non-simplicial lattices Section 8.7 uses `singular-complexes.md` (a reviewed draft, merged from PR #66).
4. Cited inputs that remain: Jones-Wenzl / Wenzl's recursion (MV p. 362; Li93 pp. 338-339); MV Theorems 1, 2, 3 and the fusion identity of p. 367; invariance of the Kauffman bracket under Reidemeister II and III (Li91 p. 338); for Section 8.6, TV92 1.4.A, 2.1.A, 2.2.A, 4.2, 4.4.A-C, 5.1.A, 6.2.A, 7.2 (6.2.A resting on Matveev-Piergallini, TV92
   6.2.B); for Theorem D's consequences in BK10's formulation, BK10 Theorem 1.4 and, for BK10 Theorem 4.4(2)-(4), Theorem 3.4 with Lemmas 3.5,
   3.6 (incomplete as printed, Section 7). The torus count uses no statement of BK10, Mueger, TV10 or Turaev's book.
5. No statement about the U_q sl2 associator is proved (Section 8).
6. The D-003 cylinder to `Z_TV(T x I)` link (Theorem I of `projector-identification.md`) is not re-checked here.

## Proposed consequences (author to decide)

* (BE)/(TV-BE), and orthogonality (TV-O), hold for all k by Theorems B, C: M-005's conditional step on the cited (BE-R) for k >= 18 and cited
  orthogonality for k >= 19 (`BE-gauge.md` section 7) could be replaced by a reference to this note **after review**. No class is changed here.
* The rank claim dim = (k+1)^2 for `T_min` (Theorem E) and for triangulated tori (Section 8.6) could be rested on this note **after review**,
  without (C1) or M-004's chain.
* Edits that the notes merged from PR #46 and PR #47 would need (not made here):
  * `projector-identification.md`: status line and Section 0 ("(C1), (C2) are open"), item 4, the sentence in Section 1 on the missing
    categorical definition, Section 2 "Face and theta normalisation" (the statement that theta factors enter only through G should cite Theorem
    A), Sections 3-6 wherever "conditional on (C1)" appears, the (C1) row of Section 7, and Section 8. Section 6 "Which spherical structure" can
    add that C is modular with the signed structure.
  * `BE-gauge.md`: status line, scope, (B), sections 5.3 and 5.4 (the open points (a)-(d) are no longer needed for (TV-BE)), section 7.
  * `M-004-sources.md` gap 2 (identification of the repository's 6j gauge with the category): could cite Theorem A.
  * `M-004-sources.md` step 4 (Turaev's book, unread): Section 8 gives the torus count without it, for TV92's state space.
  * `projector-identification.md` could cite TV92 2.1, 2.3 for the identification of A on triangulated tori with the original theory.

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

## Changes after review r2 (2026-12-25)

| finding | change |
|---|---|
| G1 (torus count rested on BK10 Lemmas 3.5, 3.6 without saying so) | the BK10 argument is removed. New Section 8: a direct computation (the tube algebra of C), giving A^2 = A and rank A = (k+1)^2 at `T_min` from Theorems A-C and the braiding, then dim Q(T^2) through Turaev-Viro 1992. The reviewer's proposed route (trace = Z(T^3), evaluated through BK10 4.3 and 8.5) was not needed and is not written up. The dependence of BK10 4.4(2)-(4) on the two lemmas is now stated in Section 7 and Section 10 item 4. **New mathematics, not reviewed** |
| N1 ("the M-004 count holds for exactly the category of Theorem D") | sentence removed; the count is now stated for TV92's space Q(T^2) and for the matrix A, which involve no category |
| N2 (Theorem 2.1, Theorem 3.4 missing from the cited inputs) | Section 10 item 4 rewritten; Theorem 2.1 is no longer an input of anything here, Theorem 3.4 is listed |

## Changes after review r3 (2026-12-25)

Verdict accept with minor fixes; no error found.

| finding | change |
|---|---|
| G1 (A versus the repository's `P_{T_min}`, symmetry) | New 8.8, from the review's argument. Not re-reviewed. |
| G2 (hypotheses of TV92 6.1 and 4.4.C) | 8.6: complement of X is a union of open balls; irreducibility cited from Theorem 7.2. |
| N1 | 8.2: product zero for different middle labels; T named. |
| N2 | 8.6: (***) credited to TV92. |
| N3 | Section 10 item 4. |
| N4 | 8.7, last bullet. |
| N5 | Status line, Section 8 header, Section 10 item 1. |

## Changes of 2026-12-26 (not reviewed)

Stale references only: Section 0 said Theorem E was not reviewed (it was, in round 3); 8.7 and Section 10 item 3 described `singular-complexes.md` as an unmerged draft. The edits under "Proposed consequences" have been applied to the other notes. No argument is changed.

## Changes after review r4 (2026-12-26)

`Math/reviews/SKEIN-r4.md` (PR #76): accept with minor fixes, no error. These fixes are not re-reviewed; no evidence class is changed.

| finding | change |
|---|---|
| G1 ((k+1)^2 < N asserted, N not given) | 8.8: N = C(k+3,3) and N - (k+1)^2 = C(k+1,3), with proof. |
| N1 (Section 0: Theorem E status; E' missing) | Section 0. |
| N2 (G used for two things; P^2 = P) | 8.8: the diagonal gauge is now J; A^2 = A cited. |
| N3 (TV92 lists differ) | 8.7 now agrees with Section 10 item 4. |
| N4 (Chen Lemma 5.2.2 omitted) | Sections 0, 8.7, 8.8, 10. |
| Re-derivation of the sign at `T_min` | 8.8: explicit gauge g(x) = (-1)^{floor(x_c/2)}. |

## Changes of 2026-12-26: published sources (D-010). Reviewed in round 5

No claim or evidence class is changed. FNWW and Chen are kept as secondary references only.

| input | before | now |
|---|---|---|
| Jones-Wenzl idempotents, recursion | FNWW Thm 2.15 | MV p. 362; Li93 pp. 338-339; short specialisation and uniqueness argument (Section 2) |
| negligible morphisms form a tensor ideal | Chen Lemma 5.2.2 | Lemma N, proved here (cf. BW99 Theorem 2.9) |
| Reidemeister II, III | stated without source | Li91 p. 338; Lemma R |
| coloured Hopf link | FNWW (3.5) | Lemma H, from MV Theorem 3 and p. 367 (both **new** cited inputs) and a telescoping sum |

## Changes after review r5 (2026-12-26)

Verdict accept with wording fixes; no error. (1) the fusion identity of MV p. 367 is argued in Lemma H; (2) the uniqueness in (F1) uses that every
non-identity diagram lies in the ideal generated by the U_i (Li93 p. 338); (3) Li91 refers for the bracket to its [2] (Kauffman) or [7] (Lickorish), and gives
Kauffman's pages as 395-407 where MV gives 395-401; (4) status lines; (5) `projector-identification.md` and the decision brief no longer list FNWW and
Chen as inputs; (6) what Corollary E' rests on includes the finite exact comparison `match_staircase` (8.5).

## Change of 2026-12-26: 8.5 table (not reviewed)

The comparison of the staircase with the six tetrahedra M1, M2, H3, K1, K2, K3, so far cited to a script, is written out by hand (raised in PL-INPUTS-r1). It agrees with the script.

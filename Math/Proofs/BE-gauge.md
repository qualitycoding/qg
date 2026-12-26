# BE-gauge: the Biedenharn-Elliott identity in the repository's 6j normalisation and in the TV gauge (draft, issue #38)

**Status: DRAFT; reviewed in adversarial rounds 1-3 (`Math/reviews/BE-GAUGE-r1.md`, `Math/reviews/BE-GAUGE-r2.md`, a second round-2 report posted as a comment on PR #59, and `Math/reviews/BE-GAUGE-r3.md` on branch `review-39r3-be-gauge`, PR #62), verdict accept-with-fixes; the round-3 fixes of 2026-12-25 are applied here but were not re-reviewed; not marked `proved`.**

**Update (2026-12-26): sections 5.3 and 5.4 are superseded, not wrong.** `BE-specialisation.md` (reviewed draft, BE-SPEC-r2: accept; cites Sears' transformation) proves (BE-R), hence by sections 2 and 4 (TV-BE), for every k >= 1; `skein-normalisation.md` Theorems B, C (reviewed draft; cite Masbaum-Vogel and Wenzl's recursion) do so independently. Neither derives the associator of U_q sl2 in a printed gauge, so the questions (a)-(d) of section 5.3 stay unanswered as questions about that associator; (TV-BE) no longer depends on them. The statements below about k > 17 record the position before these drafts. These edits are not reviewed.
Scope: (A) and (C) below; the gauge argument of section 5 is open, so (TV-BE) for k > 17 rests on the cited statement. Nothing here changes an evidence class (M-005 stays
numerically-supported; Math/STATEMENTS.md is untouched; the branch adds one dated entry to Math/EVIDENCE_LOG.md, without a change of class). This note closes the two gaps recorded in issue #38 for the
2-3 identity (TV-BE) used in `M-005-commuting-tents.md` section 2: (i) the conversion from the literature form to the repository's 6j and to
the TV-gauge amplitude tau was not written out; (ii) the exact check stopped at k = 12. What it establishes:

* **(A) Conversion, by hand (sections 2-4).** (TV-BE) for all k is *equivalent*, label tuple by label tuple, by elementary phase algebra, to the
  statement (BE-R) below. (BE-R) is Dittrich-Geiller (3.9f) with (A8), and it is Taylor-Woodward eq. (5). The only input is the cited
  statement; the 24-fold tetrahedral symmetry (S) is proved for all k in section 2. The earlier "Lemma S" of M-005 (exhaustive mod-4 check) is replaced by a three-line proof (section 4).
* **(B) What remains cited (section 5).** That (3.9f), respectively TW (5), holds for the repository's 6j at level k is the pentagon axiom of the
  fusion category Rep U_q(sl_2) at q = exp(i pi/(k+2)) in a specific gauge. I could read the two sources that state it, but not the sources
  (Kirillov-Reshetikhin, Carter-Flath-Saito) that derive the gauge. This is the one remaining gap and it is not closed here (section 5.4 offers a narrower formulation of it).
* **(C) Exact computation (section 6).** (TV-BE) verified in Q(2cos(pi/(k+2))) for **every** label tuple for k <= 17, using a rigorous symmetry reduction.

## 0. Conventions

Labels are twice-spins n in {0..k}; (a,b,c) admissible iff |a-b| <= c <= a+b, a+b+c even, a+b+c <= 2k (NOTATION.md; equals the quantum
Clebsch-Gordan condition (1) of Taylor-Woodward, p. 1, with r = k+2: j3 <= r-2-j1-j2). d_n = [n+1], [n] = sin(n pi/(k+2))/sin(pi/(k+2)); sixj = the
repository's `SU2k.sixj`, zero unless its four triads are admissible; tau(j1..j6) = i^{-(j1+...+j6)} sixj; w_n^2 = (-1)^n d_n.
A 6j {j1 j2 j3; j4 j5 j6} has the four faces (j1 j2 j3), (j1 j5 j6), (j4 j2 j6), (j4 j5 j3); columns are pairs of opposite edges. "Face set" below means this set of four label-triples.

The three forms of the identity (S9 = sum of the nine labels other than the summed one, S10 = S9 + summed label; twice-spin units):

* **(BE-R)** sum_x (-1)^{(S9+x)/2} d_x {a b x; c d p}{c d x; e f q}{e f x; b a r} = {q p r; a e d}{q p r; b f c}.
* **(TV-BE)** tau[abcd] tau[abce] = sum_r w_r^2 tau[abde] tau[bcde] tau[acde], with
  tau[abcd] = tau(ab,ac,bc; cd,bd,ad) etc., i.e. (ab ac bc; cd bd ad), (ab ac bc; ce be ae), and on the right (ab ad bd; r be ae), (bc bd cd; r ce be), (ac ad cd; r ce ae).
* Both are identities for **all** labels in 0..k, both sides being 0 unless faces are admissible.

## 1. Sources read (PDFs from arxiv.org/pdf, this session)

**Dittrich-Geiller, arXiv:1604.05195** ("Quantum gravity kinematics from extended TQFTs"; 81 pp.). PDF p. 16 (printed page 16): relations (3.9a)-(3.9f) of the F-symbols of SU(2)_k,
including *Pentagon identity (3.9f): sum_n F^{ijm}_{kln} F^{pql}_{nir} F^{rqn}_{kjs} = F^{ijm}_{spr} F^{pql}_{kms}*, followed by "In the geometrical setting where F-symbols are attached to
tetrahedra, the pentagon identity is often referred to as the Biedenharn-Elliot identity". PDF p. 58 (appendix A): (A3) [n] = sin(n pi/(k+2))/sin(pi/(k+2)), d_j = [2j+1], v_j^2 = (-1)^{2j} d_j;
(A5) Delta; (A6)-(A7) the Racah-Wigner formula; **(A8) F^{ijm}_{kln} = (-1)^{i+j+k+l} sqrt([2m+1][2n+1]) {i j m; k l n}**. (A6)-(A7) are term by term the repository's 6j (M-008 section 1). The index placement of (3.9f) above is
that of the pdftotext `-raw` extraction; I checked it is the right reading by evaluating it (section 3, `results/be_sources_check.json`: 0 failures, k <= 5, nonzero instances) -- a mis-reading would not pass.
*The statement (3.9f) contains no v_j*: the branch problem of v_j (the (3.9e) sign mismatch with (A8), noted in M-008 section 1, 16 of 56 cases at k = 5) does not enter the conversion below. v_j^2 = (-1)^{2j} d_j enters only through w_r^2 in the TV gauge (section 4).

**Taylor-Woodward, "6j symbols for U_q(sl_2) and non-Euclidean tetrahedra", arXiv:math/0305113v3 (Selecta Math. 11 (2005)).** Intro (p. 1): q = exp(pi i/r), r > 2, fusion category F(U_q(sl_2)) with simple objects V_j, j in {0,1/2,..,(r-2)/2}, tensor product
V_{j1} x V_{j2} = sum V_{j3} over the quantum Clebsch-Gordan inequalities (1) (multiplicity free). Section 2.2 (pp. 7-9): the 6j symbol is defined as the change-of-basis coefficient between the two parenthesisations of Hom(V_{j14}, V_{j12} x V_{j23} x V_{j34}) and
renormalised to have tetrahedral symmetry, with the sign (-1)^{j12+j23+j34+j14} and the face factors theta(abc). Eq. (6)-(7) (p. 10), introduced only as the generalisation to arbitrary q of a formula of Racah, with no derivation: the Racah formula with Delta(abc) = ([a+b-c]![a-b+c]![-a+b+c]!/[a+b+c+1]!)^{1/2} and
f(z) as in the repository's (A6) (I compared the seven factorials and the sum range term by term: columns = opposite edges, same four faces). **Eq. (5) (p. 9):** "The 6j symbols satisfy the pentagon or Biedenharn-Elliot relation
{j23 j34 j24; j14 j12 j13}{j23 j34 j24; j45 j25 j35} = sum_{j15} (-1)^z [2 j15 + 1] {j13 j34 j14; j45 j15 j35}{j12 j24 j14; j45 j15 j25}{j12 j23 j13; j35 j15 j25}, z = j12+j13+j14+j15+j23+j24+j25+j34+j35+j45" (spins; the paper says it is "obtained by applying the definition of the 6j symbols to Figure 4"; no proof is given and the book of Carter-Flath-Saito is cited for the material).
**Not accessed:** Kirillov-Reshetikhin 1989; Carter-Flath-Saito 1995; Kauffman-Lins; Turaev-Viro equations (garbled, M-008). Barrett-Westbury (spherical categories) was not mapped. Searches for an open paper with the BE identity *in the TV (phase) gauge* found none beyond TW/DG; the Roberts survey (arXiv:math/0201177, p. 248) only states that the TV state sum is invariant under 2-3 "because of the Elliott-Biedenharn identity".

## 2. Conversion of Dittrich-Geiller (3.9f) to the repository's 6j (hand proof)

**(S), for all k.** A tetrahedral relabelling of {j1 j2 j3; j4 j5 j6} permutes its four faces and its three pairs of opposite edges. In (A6), Delta is symmetric in its triple, so the prefactor (the product over the faces) is unchanged; the lower limits of the z-sum (the face sums) are permuted among themselves, as are the upper limits (the sums over two of the three pairs of opposite edges); the summand is built from these limits and (-1)^z [z+1]!. Admissibility of the set of faces is preserved. Hence the 6j is invariant under all 24 symmetries for every k; so is tau, whose phase depends only on the sum of the six labels. This is (S). ∎

Put F^{ijm}_{kln} = (-1)^{(I+J+K+L)/2} sqrt(d_m d_n) {I J M; K L N} (capitals = twice-spins; (A8)). A nonzero F forces faces (ijm),(klm) admissible, hence I+J+K+L even.

*Radicals.* Term n of the left side of (3.9f) contains sqrt(d_m d_n) sqrt(d_l d_r) sqrt(d_n d_s) = d_n R, R := sqrt(d_m d_l d_r d_s) > 0, the right side sqrt(d_m d_r) sqrt(d_l d_s) = R. So R cancels, and d_n survives on the left only.

*Signs.* Left term n: exponent e_L = (I+J+K+L)/2 + (P+Q+N+I)/2 + (R+Q+K+J)/2; right: e_R = (I+J+S+P)/2 + (P+Q+K+M)/2. Then
e_L - e_R = (I+J+K+Q+L-P+N+R-S-M)/2 = S10/2 - (M+P+S), S10 := I+J+K+L+M+N+P+Q+R+S (all ten twice-spins). M+P+S is the sum of the face (s p m) of {I J M; S P R}, hence even when the right side is nonzero, so (-1)^{e_L-e_R} = (-1)^{S10/2}. Therefore, as an identity for all nine non-summed labels,

**(DG6)**  sum_n (-1)^{S10/2} d_n {i j m; k l n}{p q l; n i r}{r q n; k j s} = {i j m; s p r}{p q l; k m s}.

*Case of a vanishing right-hand side.* Whenever some left term is nonzero, the faces (ijm), (pir), (rjs) give M+P+S = 2(I+J+R) = 0 (mod 2), so the sign identity holds whether or not (s p m) is admissible. Explicitly, put c := e_L - S10/2 = e_R - (M+P+S) = (I+J+K+Q-M-S)/2, which does not depend on n. If some left term is nonzero, its faces (ijm) and (kqs) are admissible, so c is an integer, and every nonzero left term of (3.9f) is R (-1)^c times the corresponding term of (DG6). With both right sides zero, the statements "left side of (3.9f) = 0" and "left side of (DG6) = 0" therefore coincide. (If no left term is nonzero, both left sides are 0 and both identities assert that the right side vanishes.)

Terms with a zero 6j vanish on both sides. For a nonzero term e_L and e_R are integers (each F carries the sign exponent (I+J+K+L)/2 etc., an integer by physicality), so S10/2 = e_L - e_R + (M+P+S) is an integer.

*Relabelling.* The face sets of the five 6j in (DG6) and in (BE-R) are matched by a bijection of the nine free labels plus n <-> x (found by exhaustive search over the 9! bijections in `scripts/check_be_sources.py`; 12 solutions, the 12 = |S3 x Z2| automorphisms; one of them:
i->a, j->d, k->c, l->b, m->p, p->r, q->f, r->e, s->q, n->x). This map can be checked directly, without the search (the script asserts it, `maps_faces`): in order, the left-hand factors {i j m; k l n}, {p q l; n i r}, {r q n; k j s} of (DG6) become 6j's with the face sets of {a d p; c b x}, {r f b; x a e}, {e f x; c d q}, which are those of {a b x; c d p}, {e f x; b a r}, {c d x; e f q}; the right-hand {i j m; s p r}, {p q l; k m s} become {a d p; q r e}, {r f b; c p q}, with the face sets of {q p r; a e d}, {q p r; b f c}. By (S) a 6j depends only on its face set, and S10 (symmetric), d_n are invariant, so (DG6) = (BE-R). The same search matches TW (5) with (BE-R) (j12->a, j13->d, j14->e, j23->p, j24->r, j25->b, j34->q, j35->c, j45->f, j15->x) and **TW (5) with (TV-BE)**
under the dictionary points (d,a,b,c,e) = (1,2,3,4,5), i.e. ab=j23, ac=j24, bc=j34, ad=j12, bd=j13, cd=j14, ae=j25, be=j35, ce=j45, de=j15; the sign (-1)^z of TW is the (-1)^{(S9+x)/2} of (BE-R): z is the sum of the ten spins, i.e. half the sum of the ten twice-spins, and the bijection carries these to the nine labels of S9 and x. (The explicit TW map is also asserted by the script.)
What this comparison covers: the face sets and the explicit factors of eq. (5) ((-1)^z and [2 j15 + 1]), read with the 6j of (6)-(7) as printed, which is the repository's. It does **not** verify TW's own sign convention for the symbol, i.e. that the symbol *defined* on p. 8 (sign (-1)^{j12+j23+j34+j14}, theta factors) equals the right side of (6)-(7); TW state this without derivation (open point (c) of section 5.3; section 3 records numerical evidence on it).

Conclusion of section 2: **(3.9f) with (A8) <=> (DG6) <=> (BE-R) <=> TW (5)**, all as identities of the repository's sixj; checked numerically on every instance in section 3.

## 3. Numerical confirmation of every converted form

`scripts/check_be_sources.py 5 results/be_sources_check.json` (float64, repository `SU2k.sixj`): for k = 1..5 and **all** label tuples whose six common faces are admissible (16, 136, 800, 3611, 13328 tuples, the same counts as the exact enumeration; if a common face is inadmissible both sides vanish)
the forms (DG) [(3.9f) with (A8)], (DG6), (TW) [eq. (5) transported by the bijection], (BER) and (TV) [tau with complex phases, w_r^2 = (-1)^r d_r] agree to <= 3e-15 (file: `max_abs_diff`). Non-vacuity: max |rhs| = 1 (field `nonvacuity`). Three negative controls fail, each by up to 2, for every k = 1..5: (TV-BE) with no phase (tau = sixj); (TV-BE) without the (-1)^r in w_r^2; (BE-R) without the sign (-1)^{(S9+x)/2}. The script requires all three to fail. Replacing i^{-Sum} by i^{+Sum} is **not** a failing control: it conjugates both sides, whose relative phase is +-1, and the identity still holds (the script records this too).
The script exits with status 1 if any check or control fails.

**TW (5) with (6)-(7) as printed (evidence on 5.3(c), not a proof).** `scripts/check_tw5_printed.py results/tw5_printed_check.json` evaluates eq. (5) with a Racah formula written in that script from TW p. 10 (no repository 6j code): every tuple for k = 3 and 6 (800 and 42,048), and 20,000 random admissible tuples each for k = 11 and 16 (fixed seed). With (6)-(7) as printed the two sides agree to < 2e-15; with the symbol multiplied by (-1)^{sum of its six spins} (the difference TW p. 9 gives for the convention without absolute values) the identity fails, by at least 0.75 at worst for each k (fields `max_abs_diff_printed`, `max_abs_diff_other_phase`).

This is floating point and is not part of the proof; it checks the index and sign bookkeeping of sections 2 and 4. The exact verification is section 6.

## 4. From (BE-R) to the TV gauge (replaces M-005 "Lemma S")

Write the labels of (TV-BE) as above and T = ab+ac+bc, U = ad+bd+cd, V = ae+be+ce (twice-spins), S9 = T+U+V, S_L = sum of the twelve labels of the two left tau's, S_R(r) = sum of the eighteen labels of the three right tau's.

**Proposition S.** For every label tuple and every r for which the product Pi_r of the three right 6j's is nonzero, (-1)^r i^{S_L - S_R(r)} = (-1)^{(S9+r)/2}, and both exponents are integers. Hence (TV-BE) multiplied by i^{S_L} is exactly (BE-R) (with the right-hand 6j's of (TV-BE) as the three-fold product).

*Proof.* The nine faces abd, acd, bcd, abe, ace, bce, (r ad ae), (r bd be), (r cd ce) are admissible, so each has even sum. Adding abd+acd+bcd gives T + 2U even, so T is even; adding the last three gives 3r + U + V even, so U+V+r is even. Hence S9 + r = T + (U+V+r) = 2m is even.
Counting multiplicities, S_L = 2T + U + V and S_R(r) = T + 2U + 2V + 3r, so S_L - S_R(r) = T - U - V - 3r = (S9 + r) - 2(U+V) - 4r = 2m - 2(U+V) - 4r. Thus i^{S_L-S_R} = (-1)^{m+U+V} and (-1)^r i^{S_L-S_R} = (-1)^{m + U+V+r} = (-1)^m. For the identity: (TV-BE) says i^{-S_L} Lambda = sum_r (-1)^r d_r i^{-S_R(r)} Pi_r (Lambda = product of the two left 6j's); multiplying by i^{S_L} gives Lambda = sum_r (-1)^r i^{S_L-S_R(r)} d_r Pi_r = sum_r (-1)^{(S9+r)/2} d_r Pi_r. Terms with Pi_r = 0 are zero on both sides. If no r contributes, (BE-R) reads Lambda = 0, which is the same statement. ∎

This is the Frobenius-Schur bookkeeping that M-005 section 7 and M-008 flagged: the sign (-1)^r of w_r^2 = (-1)^{2j}d_j and the phases i^{-sum j} combine to (-1)^{(S9+r)/2}, the sign of TW (5) and of DG (3.9f) after (A8); omitting either makes the identity fail (the controls of section 3). No branch of v_j is used.

## 5. What the cited statement is, and the gauge argument (deliverable 2; open gap flagged)

**5.1 The categorical statement.** C_k := the fusion category of Rep U_q(sl_2), q = exp(pi i/(k+2)) (TW p. 1, citing [4, section 3.3] there; I did not check that reference), is multiplicity free with the fusion rules N of M-005. Choosing a basis vector of each one-dimensional Hom(V_m, V_i x V_j), the associator
gives numbers F^{ijm}_{kln} (D-G (3.8), TW section 2.2) and the pentagon axiom of a monoidal category, written in these bases, is (3.9f) (for the D-G gauge).

**5.2 Lemma G (gauge covariance of the pentagon; proved here).** Let F be any solution of (3.9f) (all admissible labels) and gamma(a,b,c) != 0 a function on admissible triples which is **symmetric under all permutations of its three arguments** (values may be complex; one value per unordered triple). Then F'^{ijm}_{kln} := F^{ijm}_{kln} gamma(i,j,m)gamma(k,l,m) / (gamma(i,l,n)gamma(k,j,n)) also satisfies (3.9f).
*Proof.* The gauge factors of the five F's are (numerator/denominator): F^{ijm}_{kln}: (ijm)(klm)/(iln)(kjn); F^{pql}_{nir}: (pql)(nil)/(pir)(nqr); F^{rqn}_{kjs}: (rqn)(kjn)/(rjs)(kqs); on the right F^{ijm}_{spr}: (ijm)(spm)/(ipr)(sjr); F^{pql}_{kms}: (pql)(kml)/(pms)(kqs). By symmetry (iln) = (nil), (rqn) = (nqr), (spm) = (pms), (klm) = (kml), (pir) = (ipr), (rjs) = (sjr). On the left, (kjn), (iln), (rqn) then cancel; what remains is (ijm)(klm)(pql)/(pir)(rjs)(kqs), independent of n. On the right (spm) cancels against (pms), leaving (ijm)(pql)(kml)/(ipr)(sjr)(kqs), the same. So every term of the pentagon is multiplied by one common factor. ∎
The hypothesis cannot be dropped: for non-symmetric gamma the n-dependence does not cancel (numerical counterexample in `review/checks/be-d2/lemG.py`, PR #49). Lemma G therefore says that the form (3.9f) is invariant under *symmetric* vertex rescalings only. (3.9f) records no orientation or ordering of the vertices, so the lemma does not cover a general change of basis of the spaces Hom(V_m, V_i x V_j), where the factor may depend on the order of i, j.
The additional sign (-1)^{i+j+k+l} of (A8) is **not** of this form (it produces the n-dependent sign (-1)^{S10/2} of section 2); that is why TW's symmetric 6j satisfies (BE-R) with a sign while D-G's F satisfies (3.9f) without one.

**5.3 The gap.** *(Superseded on 2026-12-26, not wrong: see the update at the head.)* "(BE-R) for all k" would follow from the open claim: *in the vertex bases of some gauge, (i) the associator F of C_k satisfies (3.9f) in the index form of section 1, and (ii) F is related to (A8), with the Racah-Wigner symbol (A6) at q = exp(pi i/(k+2)), by a vertex rescaling to which Lemma G applies (symmetric gamma), or equals it outright*. Only under that claim is an F obtained from the associator, brought to the D-G gauge by Lemma G, known to satisfy (3.9f) in the (A8) form; Lemma G by itself does not give this. D-G assert this by *defining* F via (A8) ("we give the explicit definition of these F-symbols in terms of the quantum 6j-symbols", p. 16); TW define their symmetrised 6j by
(-1)^{j12+j23+j34+j14} * (face factor sqrt|theta(123) theta(134) / (theta(234) theta(124))|, with the **absolute value** of the ratio under the root) / [2 j13 + 1] times the raw change-of-basis coefficient 6j_0 (p. 8). Read with Lemma G this is consistent: with m = j13, n = j24, the factor sqrt(theta(ijm)theta(klm)/(theta(iln)theta(kjn))) is of gauge type, so is d_n^{1/2} d_m^{-1/2} (take gamma(abc) = (d_a d_b d_c)^{-1/4}; this gamma, and the theta-factor one, gamma(abc) = |theta(abc)|^{1/2}, are symmetric, so Lemma G's hypothesis holds for both),
and the sign (-1)^{j12+j23+j34+j14} = (-1)^{i+j+k+l} cancels the sign of (A8); so (A8) applied to the TW symbol is *formally* a gauge transform of the raw coefficient 6j_0, whose pentagon is the associahedron relation (TW Fig. 4). (The absolute value matters: theta(abc) has sign (-1)^{a+b+c}, and theta^{1/2} in place of |theta|^{1/2} would give a factor differing from TW's by +-i^{M-N} in twice-spins, which depends on the summed label.) I did not carry this out in detail (the generators fixed in [10, p. 96] were not accessed), so it is a plausibility argument and **not** a proof. Moreover, the raw pentagon does **not** literally take the index form of (3.9f): in the round-3 review's exhaustive search (`review/checks/be-gauge-r3/r3_check.py`, `index_form`, branch `review-39r3-be-gauge`) no uniform permutation of the six slots together with a relabelling turns (3.9f) into the raw pentagon. (3.9f) with F = M does hold when S is (6)-(7), but that uses the symmetry of S, and it fails under a random ordered gauge (floating point, `r3_extra.py`, same directory). This is consistent with claim (i) being open ("in some gauge") and favours the route of section 5.4.
Open for the author/reviewer: (a) a source with a derivation of the Racah formula for the associator at roots of unity (Kirillov-Reshetikhin 1989, Carter-Flath-Saito 1995, Kauffman-Lins ch. 9); (b) the hypotheses to check there: q a primitive 2(k+2)-th root of unity, semisimple quotient (negligible morphisms removed), labels <= k. (c) TW's sign convention and normalisation: that the symbol defined on TW p. 8 equals (6)-(7) as printed (not derived there; not proved here). TW p. 9 says that its convention agrees with the classical 6j and that the convention without absolute values differs by (-1)^{sum j_ab}; the numerical evidence of section 3 is consistent with the printed phase only. (d) Whether the relevant change of basis is a symmetric rescaling at all, given that vertices of the associator are ordered (5.2).
Evidence that the identity itself holds for k <= 17: section 6 (exactly, for every label tuple). This says nothing about larger k.

**5.4 A shorter route (hand algebra, added 2026-12-24; suggested by the round-2 review; reviewed in round 3 as a reduction: it proves neither (b) nor (c) below).** *(Superseded on 2026-12-26, not wrong: see the update at the head. "Neither is proved here" at the end of this section is still true of this note.)* The D-G gauge, Lemma G, open claim (i)-(ii) and point (d) can be avoided. Choose any nonzero generator for each (ordered) vertex and let M(a b x; c t y) = 6j_0 be the raw coefficient of TW p. 8 (M = 0 when one of its four vertices is inadmissible), {j1 j2 j3; j4 j5 j6}_0 with (a, b, x, c, t, y) = (j12, j23, j13, j34, j14, j24) in spins: the right-bracketed tree with inner label y is the sum over x of M(a b x; c t y) times the left-bracketed tree with inner label x. Comparing the two paths of TW Fig. 4 between the trees 12(23(34 45)) and ((12 23)34)45 (labels j_ab written ab) gives, for any choice of generators,

M(12,23,13;35,15,25) M(13,34,14;45,15,35) = sum_24 M(23,34,24;45,25,35) M(12,24,14;45,15,25) M(12,23,13;34,14,24).

Define S by TW's p. 8 formula, S{a b x; c t y} = (-1)^{a+b+c+t} sqrt|th(abx) th(xct) / (th(bcy) th(ayt))| M(a b x; c t y) / d_x, with th = theta and d_x = [2x+1]; theta is nonzero on admissible triples. Substitute M = (-1)^{a+b+c+t} d_x sqrt|th(bcy) th(ayt) / (th(abx) th(xct))| S. Every term of both sides then carries the same theta factor (that of the six vertices of the two end trees), d_13 d_14 cancels and leaves d_24, and the signs combine to (-1)^z, z the sum of the ten spins (the two exponents differ from z by twice the face sum j13+j35+j15):

S(12,23,13;35,15,25) S(13,34,14;45,15,35) = sum_24 (-1)^z d_24 S(23,34,24;45,25,35) S(12,24,14;45,15,25) S(12,23,13;34,14,24).

In particular, when (13,35,15) is inadmissible the left side is zero and the three-factor sum on the right must cancel; this case does occur and is covered by the identity. No symmetry of S has been used. If S equals (6)-(7) then, by (S), this is (BE-R) after the relabelling j12->a, j13->p, j14->b, j15->r, j23->d, j25->e, j34->c, j35->q, j45->f, j24->x. `scripts/check_be_sources.py` checks that this map carries the face sets to those of (BE-R), verifies the factor, d and sign bookkeeping exactly (`raw_pentagon_bookkeeping`) and finds the face-set bijections (field `raw_pentagon_section_5.4_to_BER`). So, if this argument stands, "(BE-R) for all k" needs only (b), that the fusion category at this q is semisimple and monoidal with the stated multiplicity-free rules (so that the trees are bases and the pentagon holds), and (c), that for some choice of generators the p. 8 symbol equals (6)-(7) in sign **and** normalisation. Neither is proved here, so the status of (TV-BE) for k > 17 is unchanged.

## 6. Exact verification beyond k = 12

**Reduction (rigorous; uses (S), proved in section 2).** Write x = (ab, ac, bc, ad, bd, cd, ae, be, ce). By (S) tau depends only on the labelled tetrahedron (section 2; also checked exactly for k <= 18, `results/m008_exact.json`). The left side of (TV-BE) is a product of the tetrahedra on {a,b,c}+d and {a,b,c}+e, the right side a sum over the label r of de of the product of the tetrahedra on de + {ab,bc,ac}.
For sigma in S3 (permuting a,b,c) x Z2 (swapping d,e) renaming the points maps the left side (right side) of the instance x to the left (right) side of the instance sigma.x, with the same value, because each factor is the same labelled tetrahedron. So both sides are invariant under the 12-element group, and (TV-BE) at x holds iff it holds at every element of the orbit of x; it suffices to check a representative per orbit.
`src/tvtorus/exact_be.py` enumerates the same label tuples as `scripts/verify_m005_local_exact.py::check_BE` (those with the six faces abd, abe, bcd, bce, acd, ace admissible; if one is not, every term of both sides vanishes), keeps the lexicographically smallest element of each orbit and records the orbit size; **the sum of orbit sizes equals the full tuple count** (equal to `results/m005_local_identities_exact.json` for k <= 12, a check of the group action and of the enumeration; `tests/test_be_orbits.py` also checks the closure of the group, disjointness of orbits and that the identity holds on every element for k = 3).
Arithmetic as in M-005 (python-flint, K_k = Q(2cos(pi/(k+2))), radical parts compared as multisets of faces, no square root evaluated; negative control: dropping the sign of w_n^2 is detected, `test_negative_control_wrong_weight_is_detected`).

| k | field degree | orbit representatives | tuples covered | failures | seconds (orbit-reduced) | seconds (full enumeration, M-005) |
|---|---|---|---|---|---|---|
| 1 | 1 | 6 | 16 | 0 | 0.0 | 0.0 |
| 2 | 2 | 31 | 136 | 0 | 0.0 | 0.0 |
| 3 | 2 | 129 | 800 | 0 | 0.0 | 0.1 |
| 4 | 2 | 472 | 3,611 | 0 | 0.1 | 0.2 |
| 5 | 3 | 1,515 | 13,328 | 0 | 0.2 | 0.9 |
| 6 | 4 | 4,374 | 42,048 | 0 | 0.7 | 3.5 |
| 7 | 3 | 11,467 | 117,072 | 0 | 1.9 | 10.2 |
| 8 | 4 | 27,705 | 294,525 | 0 | 5.4 | 40.2 |
| 9 | 5 | 62,295 | 681,472 | 0 | 12.0 | 95.5 |
| 10 | 4 | 131,681 | 1,470,040 | 0 | 28.3 | 199.9 |
| 11 | 6 | 263,670 | 2,987,920 | 0 | 56.6 | 510.4 |
| 12 | 6 | 503,608 | 5,770,583 | 0 | 107.2 | 953.0 |
| 13 | 4 | 922,594 | 10,661,600 | 0 | 181.3 | - |
| 14 | 8 | 1,629,052 | 18,948,608 | 0 | 356.7 | - |
| 15 | 8 | 2,783,530 | 32,543,712 | 0 | 610.0 | - |
| 16 | 6 | 4,618,633 | 54,218,457 | 0 | 1013.2 | - |
| 17 | 9 | 7,463,764 | 87,904,944 | 0 | 1826.4 | - |

Files: `results/be_orbits_exact_k01-12.json`, `results/be_orbits_exact_k13.json` ... `results/be_orbits_exact_k17.json` (each with provenance; `tuples_covered` equals `tuples_with_six_common_faces` of `results/m005_local_identities_exact.json` for every k <= 12). The k = 17 file records `git_commit` be5d425: that run predates the commit (48dac28) which added this note. The round-1 review reproduced the full tuple counts for k = 13..17 by an independent tensor contraction, its own orbit counts for k = 2..5, and the tuple count for k = 5 (PR #49). One core, peak resident memory < 100 MB (k = 10: 26 MB). k = 18 was not run: extrapolated at about 1 h, over the per-job budget.

**Reproduce.** `PYTHONPATH=src python scripts/verify_be_orbits.py K K results/be_orbits_exact_kKK.json` (K = 13..17: single core, < 100 MB; k = 17 took 1826 s); tests: `pytest tests/test_be_orbits.py`. The orbit reduction speeds the k = 12 case from 953 s (full enumeration, M-005) to 107 s.

## 7. Consequences for M-005 (for the author; no class is changed here)

*(2026-12-26.)* In the reviewed drafts named at the head, (BE-R), (TV-BE) and (TV-O) are available for every k >= 1 (BE-specialisation Theorem B and section 5a, resting on Sears; or skein-normalisation Theorems B, C, resting on Masbaum-Vogel and Wenzl). M-005 Theorems A, B therefore no longer need the limits k <= 17 or the cited statements below, **if the author accepts one of those drafts**. The bullets record the earlier position.

* (TV-BE) for k <= 17 is verified exactly on every label tuple; the conditional step of M-005 section 9 point 1 is now: (BE-R) = D-G (3.9f)+(A8) = TW (5), cited, plus section 4 (proved above, hand algebra) and the gap of section 5.3, or, by the shorter route of section 5.4, points 5.3(b) and 5.3(c).
* M-005 Theorems A, B are then complete computer-assisted proofs for k <= 17 ((FUS) is proved for all k in M-005 section 2, (S) here in section 2, and (TV-O) is exact to k <= 18). For k = 18 they are conditional on the cited form of (BE-R); for k >= 19 on the cited (BE-R) **and** the cited orthogonality relation (D-G (3.9c)) behind (TV-O).
* To close the gap one needs the reviewer's decision on whether TW (5) (a refereed statement, derivation not given) and D-G (3.9f) (preprint) suffice for `cited`, or a source with the derivation of the gauge of section 5.3; the shorter route is to establish 5.3(c) (with 5.3(b)) and use section 5.4.

## Changes after review r1 (2026-12-24)

Review: `Math/reviews/BE-GAUGE-r1.md` (branch `review-39-be-d2`, PR #49; reviewed commit 48dac28).

| finding | change |
|---|---|
| E1 (Lemma G false as stated) | 5.2: hypothesis "gamma symmetric in its three arguments" added; the symmetries used are listed; "every rescaling" narrowed to symmetric ones; ordered-vertex caveat added (also open point 5.3(d)). The two later gammas are symmetric (stated in 5.3). This narrows Lemma G. |
| G1 (placement of "Consequently ...") | Removed from 5.2; now stated in 5.3 as holding only under the open claim. |
| G2 (right-hand side zero) | Case added in section 2. |
| G3 (TW (5) vs (6)-(7)) | Recorded in sections 1 and 2 and as open point 5.3(c); not closed. |
| Section 3 citations | Confirmed by the reviewer; no change. |
| Provenance nit (k = 17 commit) | Stated in section 6. |
| Section 4 (verified items) | No change. |
| Nit: bijections found by search | Explicit verification written out in section 2 and asserted in `scripts/check_be_sources.py`. |
| Nit: flipped phase is not a failing control | Sections 3 and 4 reworded; the script now runs and requires the three failing controls and records the conjugate-phase one as non-failing; `results/be_sources_check.json` regenerated; test `tests/test_be_sources.py`. |
| Nit: tuple counts from the repository's own enumeration | Section 6 now records which counts the reviewer reproduced. |
| Further point in the fix request: TW's own sign convention | Not checked: open (5.3(c)). The explicit factors of eq. (5) are matched and tested; the definition-to-formula step is TW's. |

## Changes after review r2 (2026-12-24)

Reviews: `Math/reviews/BE-GAUGE-r2.md` (rows E1-N5) and the second round-2 report, a comment on PR #59 (rows C1-C5 and C-exit); both of head ea1e9a4.

| finding | change |
|---|---|
| E1 (M+P+S "need not be even") | Wrong statement removed (section 2): M+P+S is even whenever a left term is nonzero. |
| G1 ((S) for all k) | Proof added at the start of section 2; (A) and section 6 updated. |
| G2 (what is conditional for k >= 19) | Section 7: orthogonality as well as (BE-R). |
| Observation (direct pentagon) | Checked and recorded as section 5.4 (new, unreviewed; no status change). |
| N1 ("gap is only one of citation") | 5.3 now claims evidence for k <= 17 only. |
| N2, C3 (theta^{1/2}; absolute value) | 5.3: TW's factor has the absolute value of the ratio; gamma = |theta|^{1/2}; the claim that the convention was not accessible removed. |
| N3, C-exit (script exits 0 on failure) | Both check scripts exit 1 on failure. |
| N4 (negative controls described in M-005 section 2) | Outside this note; not changed here. |
| N5 (status line) | Updated. |
| C1 (EVIDENCE_LOG "untouched") | Header corrected; the #38 log entry now records the two reviews. |
| C2 (date of the r1 heading) | Corrected to 2026-12-24. |
| C4 (open claim also needs (3.9f) for the associator) | Added as part (i) of the claim in 5.3. |
| C5 (TW (5) with the printed phase) | `scripts/check_tw5_printed.py`, `results/tw5_printed_check.json`, test; recorded in section 3 and 5.3(c) as evidence, not proof. |

## Changes after review r3 (2026-12-25)

Review: `Math/reviews/BE-GAUGE-r3.md` (branch `review-39r3-be-gauge`, PR #62; reviewed head 1f80042). These changes were not re-reviewed.

| finding | change |
|---|---|
| N1 (status line, 5.4 heading) | Round 3 recorded in both. |
| N2 (vanishing left side; relabelling) | 5.4: M = 0 at an inadmissible vertex and the case of (13,35,15) stated; the relabelling written out, and checked by `scripts/check_be_sources.py`. |
| N3 (raw pentagon and the index form of (3.9f)) | 5.3: "was not checked" replaced by the review's finding that it does not literally take that form. |
| N4 (section 7 names only the gauge route) | First and last bullets now also name 5.3(c) via 5.4. |
| N5 (`assert` skipped under `python -O`) | `scripts/check_be_sources.py` raises explicitly and stores the result of the bookkeeping check; the two `assert`s of `src/tvtorus/exact_be.py` replaced likewise. |

## Changes of 2026-12-26 (not reviewed)

Update at the head and dated notes at 5.3, 5.4 and 7: superseded by `BE-specialisation.md` and `skein-normalisation.md`. No argument of this note is changed, and no evidence class.

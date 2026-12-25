# Review BE-SPEC, round 2 — fresh Sonnet reviewer (issue #39)

**Item.** `Math/Proofs/BE-specialisation.md` on branch `research-be-specialisation` (PR #65), head
**4c6b6e5591a8c116741d945194882cd845864681**, read with `git show` (CI `test`, `build`: success). Round 1: `BE-SPEC-r1.md`, at 62905c6.
Reviewer model: Claude Sonnet 5.6.

**Verdict: accept.** No error and no gap found, in the new section 5a or elsewhere. Four optional wording points (N1-N4); one misprint in another note (O1).

## Round-1 findings

| finding | status | check |
|---|---|---|
| errors, gaps | none were reported | |
| C1 second source for Sears | resolved | Koekoek-Swarttouw (0.6.29) read as a rendered page (below) |
| N1 coincident points | resolved | q3 >= s, q1 >= s, so s-1 is distinct; q1 = q3+1 iff a+c = e+g+2; the example is admissible with n = 1; the indeterminate argument is correct |
| N2 hypothesis of Lemma T | resolved | see "Lemma T" |
| N3 face sets | resolved; round-1 reason **disputed, and the fixer is right** | see "N3" |
| N4 PR #47 references | resolved | |
| N5 k = 0 | resolved | |

## Section 5a (new)

* **Special value.** For {abx; ba0} the faces are (abx), (aa0), (bb0), (bax); the half-sums are s, a, b, s and the Q_i are a+b, s, s, with s = (a+b+x)/2. The only
  term is z = s and equals (-1)^s [s+1]!/([s-a]![s-b]![a+b-s]!) = (-1)^s/D(abx). D(aa0) = 1/[a+1]. D(abx) > 0 since s+1 <= k+1. So the value is
  (-1)^{(a+b+x)/2}/sqrt([a+1][b+1]). Correct.
* **r = 0.** (ea0) and (bf0) force e = a and f = b. The common faces become (adp), (cbp), (cbq), (adq), (aa0), (bb0). {cdx; abq} = {abx; cdq} is the exchange of
  upper and lower entries in the first two columns. The third factor is {abx; ba0}. (qp0) forces q = p.
* **Signs.** S9 = 2a+2b+c+d+p+q; the combined exponent (3a+3b+c+d+p+q)/2 + x has x = a+b (mod 2), so it leaves the sum. For q = p,
  {pp0; aad} = {pad; ap0} and {pp0; bbc} = {pbc; bp0} by symmetry, and the two sides' exponents differ by 2a+2b. The delta and the weights [x+1][p+1] are right.
* **q != p.** (BE-R) then has a middle face that is not classically admissible: third case of section 5, via Lemma P with rho = 0.
* **Label 0.** Theorem B covers it: r occurs only in the common faces (ear), (bfr) and the middle face. The x-faces X and Z coincide as label triples here, but
  V(x) counts the three positions and Lemmas O4, RF and Pair use nothing about distinctness.
* **Admissibility conditions.** The four faces in the statement are exactly those of (O) in M-008 with (f,g) = (p,q), and of (TV-O). If one fails, every term
  vanishes, so the delta form needs them.
* **What M-005 and M-008 use.** (O) is M-008 (O) verbatim. M-005 uses (TV-O) in Theorem A with (a,b,x;c,d,f,g) = (t,a_j,b_j;c_j,u,r_{j-1},r_j) and in (LC)
  on the tetrahedron E with opposite edges y, m. Both are covered for all labels: admissible data by (TV-O), otherwise both sides of the sum vanish.
  The phase step from (O) to (TV-O) is valid for every k (but see O1).
* **Circularity.** None. Section 1 gets the decomposition of V_a x V_b from highest-weight vectors and a dimension count; Theorem R uses the pentagon of the
  coupling vectors and Lemma T; sections 3-5 use orders at v0, the reflection and Sears. Orthogonality appears nowhere before 5a.

## N3: who is right

The fixer. With T_1 = (j1+j2+j3)/2 one has Q1 - T_1 = (j4+j5-j3)/2, a triangle difference of the face (j4 j5 j3); Q2 - T_1 = (j4+j6-j2)/2 belongs to (j4 j2 j6)
and Q3 - T_1 = (j5+j6-j1)/2 to (j1 j5 j6). In general Q_i - T_j run over one difference of each of the **other three** faces (`generic.out`). Round 1's sentence
"the three triangle differences of that face" is wrong. Its conclusion (the face set determines the Q_i) holds in an exhaustive check to label 8
(`faceset.out`), but the note no longer needs it. The new symmetry argument is correct: a tetrahedral symmetry permutes the four faces and the three pairs of
pairs of opposite edges. The parenthesis "the numbers Q_i - T are the triangle differences" is also correct for the twelve numbers taken together.

## Lemma T as reworded

The hypothesis is the right one and matches its use in 2.5. n >= 1 and (agd) give a >= n >= 1. For b = 0 the minus symbol has the label b-1 = -1; its faces fail
the triangle inequality and its sum is empty (some Q_i - T_j = -1), so the recursion holds with R = 0 there: 315 such cases tested, and 6698 with q1 = q3+1.
See N2.

## Logical skeleton: every external input

| input | used in | assessment |
|---|---|---|
| the three U_q(sl_2) relations and Delta on V_a (checked directly, not cited) | 1, 2 | correct for transcendental v |
| highest-weight theory: E^N F^N u != 0 multiple of u for negative weight; simple V_e with distinct highest weights have a direct sum | 1 | standard; the argument given is complete (with the dimension count) |
| elementary q-integer identities; Vandermonde; a finitely supported telescoping sum | 2 | correct |
| zeros of [n] at v0 = exp(i pi/(k+2)): simple, exactly when (k+2) divides n | 3-5 | correct |
| **Sears' transformation**, first equality | 4 (Lemma RF) | the only substantial cited theorem. Balance d+e+f = a+b+c-N0+1 is met; no denominator vanishes; correct as used |
| the repository's 6j formula (`qgroup.py`), a definition | 0, 5 | section 0 matches the code |
| the statement (BE-R) of `BE-gauge.md` | 5 | a target, not an input; same formula |
| M-005's phase step (O) to (TV-O) | 5a | elementary; re-derived |

Sources. **READ**: Koekoek-Swarttouw, arXiv:math/9602214, (0.6.29)-(0.6.30), printed page 18 (PDF page 20), rendered; PDF sha256 matches the note's
`eb03e2b5...c31a71`. **NOT READ** by me: DLMF 17.9.14 (the host is refused here); it is now a second source only. **NOT READ**, attribution only and not
load-bearing: Kirillov-Reshetikhin, Turaev-Viro.

## Nits (optional)

* **N1 ("Proposed consequences", third bullet).** "The dependence for k >= 19 on the cited (BE-R) and ... orthogonality": `BE-gauge.md` section 7 also has
  k = 18 conditional on the cited (BE-R). Write "for k >= 18 on the cited (BE-R), and for k >= 19 also on orthogonality".
* **N2 (2.4).** Say that for b = 0 the minus symbol has a label -1 and is 0.
* **N3 (5a, "(TV-O)").** The step is one line: w_x^2 i^{-2x} = d_x and (-1)^{a+b+c+d} = 1. Writing it out avoids leaning on the sentence in O1.
* **N4 (5a, optional gain).** The special value is, after a tetrahedral symmetry ({abc; 0cb} = {cba; ba0}), statement (V) of M-008, so 5a also proves (V) for
  every k >= 1. With (S), (O), and M-008's proof of (D), that would cover all four parts of M-008. Whether to say so is the author's choice.

## Outside this item

* **O1.** `M-005-commuting-tents.md` section 2 writes "with i^{-2x} (-1)^x d_x = w_x^2". The left side equals d_x. It should read i^{-2x} w_x^2 = d_x. The
  conclusion (TV-O) there is correct.

## Independent checks

In `review/checks/be-spec-r2/`, all my own code; only `repo_float.py` imports repository code.

* `orth_exact.py` (exact in F_p, p about 2^61, p = 1 mod 2(k+2)): (O) on every admissible (a,b,c,d,p,q) for k = 1..12; 800 samples each at
  k = 13, 17, 18, 19, 20, 25, 30, 41, 64; the special value on all 46375 admissible triples, k <= 30. 0 failures. Control (weight [x+1] replaced by 1) fails.
* `repo_float.py` (`SU2k`): (TV-O) on **all** label 6-tuples, admissible or not, k = 1..8 (978404); the r = 0 form of (BE-R), the symmetry used on the second
  factor and the right-hand value, k = 1..6 (2957); the (LC) form of the bubble (9172 samples). Largest error 1.8e-15. Control (delta without the
  admissibility conditions) fails.
* `generic.py` (random v in F_p): Lemma T on all admissible data to label 10 (37514; a flipped sign fails); identity (C) on 4000 random tuples (1356 with
  r = 0, 1160 with an inadmissible middle face); Sears as used in section 4 (15625 parameter sets); the Q_i - T_j bookkeeping. 0 failures.
* The author's `tests/test_be_specialisation.py`: 5 passed. `scripts/check_be_orthogonality.py` rerun: payload identical to
  `results/be_orthogonality_check.json`, 0 failures.

The checks are finite; they are not part of the proof. Sections 2.3, 2.5 and 4 are unchanged since round 1 apart from the added source line; I did not
re-derive all of 2.3 and 2.5 by hand again.

## What would still be needed before the author could consider `proved`

No mathematical step, in my judgement. The text reviewed here has a complete proof of (BE-R) and of orthogonality for k >= 1, resting on one cited classical
theorem (Sears). For the author to decide: that such a citation is acceptable for `proved`, and what follows for M-005 and M-008 (whose notes and classes this
note does not change).

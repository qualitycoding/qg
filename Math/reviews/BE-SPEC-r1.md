# Review BE-SPEC, round 1 — fresh Sonnet reviewer (issue #39)

**Item.** `Math/Proofs/BE-specialisation.md` on branch `research-be-specialisation` (draft PR #65), head
**62905c6c4e4b5e3e70b9cd32abccb59ff35b03a5**, read with `git show`. CI (`test`, `build`) on that commit: success.
Reviewer model: Claude Sonnet 5.6.

**Verdict: accept-with-fixes (wording).** I found no error and no gap. Every formula of sections 2.3 and 2.5 and every step of section 4
re-derived by hand, and the independent exact tests below found no mismatch. The findings are presentational.

## Errors

None found.

## Gaps

None found. The points attacked, with the outcome:

1. **Sections 2.3, 2.5.** E1, E2±, E3±, the v-exponents and signs, the m = 0 and absent-channel cases, both ratios P_{b±1}/P and the
   assembled recursion all re-derived; each also tested against coupling coefficients obtained by linear algebra, not from the note's
   formulas. A division by [m] in P_{b-1}/P or by [a-n1] in P_{b+1}/P only occurs when the corresponding term is present.
2. **Lemma T.** The three terms, G_z, the cancellation of t^{±4} and the three evaluations are right. See N1 for the degenerate case.
3. **Sears.** Balance of both series, cancellation of all powers of v, and termination are right. With d = A+1, e = m2+1, f = m3+1 >= 1
   and the new denominators -B2-B3-m2, -B2-B3-m3 (no zero within n <= B2), no degenerate choice (B2 = 0, B3 = 0, M = 0, B3 > B2, ...)
   breaks it. The bounds under "No zero denominators" all hold.
4. **Section 1 and Lemma P.** The relations, E Phi = 0, F^{e+1} Phi = 0, the direct sum and both pentagon paths are correct. In 2.6 the vertex
   factors telescope, the five renamed symbols are images of those of (C) under genuine tetrahedral symmetries (checked column by column),
   and (S9+x)/2 - eps = p+s+rho.
5. **Sections 3-5.** All q-integer arguments in denominators are <= k and z+1 <= 2k+1 < 2h; the orders in Lemma O hold for all eight
   violation patterns; Lemma I, D, RF, Pair (including sig_X+sig_Y = Q1+x mod 2, eta = x+N, [x'+1] = -[x+1], fixed point x = k+1) are right.
   A violated middle face gives order >= -1+1+1 on the right, matching the repository's zero. Inadmissible common faces give 0 = 0
   term by term.
6. **Square roots.** Each sqrt(D(x-face)) and sqrt(D(qpr)) occurs exactly twice, and every D restored in (BE-R) has arguments <= k+1, so is
   positive at v0. No branch choice enters. The limit is (BE-R) with the zero conventions of `SU2k.sixj`.

## Citations

C1. **Sears, DLMF 17.9.14, first equality.** The statement used is correct.
  * DLMF https://dlmf.nist.gov/17.9#iii: **EXTRACT** (WebFetch; a direct download was refused by the session's network policy). It gives the
    formula with def = abc q^{1-n}.
  * Second source, **READ** (rendered page): Koekoek-Swarttouw, arXiv:math/9602214, formula (0.6.29), printed page 18 (PDF page 20), same
    formula with the same balance condition on (0.6.30). PDF sha256 `eb03e2b52815b63eb65d3de0865a898380f7e7ce393ac7371ba11a22f3c31a71`.
  * The exact F(...) identity of section 4 was also tested at generic v (4096 parameter sets).
  Proposed fix: add the second locator and soften the second bullet of "Open / not shown" accordingly.

## Nits

* **N1 (2.4, coincident points).** "read the argument with v^a, ..., v^g as independent variables" is correct in substance but loose: n, x, y
  are half-integer combinations, so the indeterminates must be square roots (v^{a/2}, ...), or take indeterminates for v^n, v^x and so on.
  Also, s-1 never coincides with the other two points (q1 - s = (c+d-e)/2 >= 0 and q3 - s = (d+g-a)/2 >= 0); the only possible coincidence
  is q1 = q3+1, i.e. a+c = e+g+2 (it does occur, e.g. (a,b,e,c,d,g) = (3,2,1,3,2,3)). Saying so would make the step easier to check.
* **N2 (2.4).** Lemma T states only n >= 1. Add the intended hypothesis (the four faces of {abe; cdg} admissible).
* **N3 (section 0).** "Each Q_i - T being a triangle difference also gives: R depends only on the set of four faces" is true but terse. The
  reason: for any one face T_j, the three numbers Q_i - T_j are the three triangle differences of that face, so the Q_i are recovered from
  the faces. (Brute force to label 10: no face set with two different multisets of Q_i.)
* **N4 (stale references).** PR #47 was merged on 2026-12-25; `BE-gauge.md` is on `main`. "(branch of PR #47)" in the second paragraph and
  "Edits needed on the PR #47 branch" should be updated (merge `main` into the branch).
* **N5 (k = 0).** The claim includes k = 0, but `SU2k(0)` raises `ValueError`, so there is no repository 6j there. The case is trivial (all
  labels 0); say so or state k >= 1.

## Independent checks

All code is my own, in `Math/reviews/checks/be-spec/`. Nothing from the author's script is reused. Only the end-to-end float comparison imports
repository code (`SU2k.sixj`, `SU2k.qint`).

* `generic_v.py` (exact arithmetic: a random point of F_p, p = 2^61-1; also the rational point v = 7/3): section 1 relations; Theorem R
  against M_ge solved by linear algebra from the coupling vectors; 2.1, 2.2; E1, E2±, E3±; Lemma P (labels <= 3); the P ratios and both
  assembled terms; Lemma T, br+h = 0 and T_z h(z) = G_z - G_{z+1}; (C) on 1500 random tuples (labels up to 2 x LMAX); Sears as used.
  Runs `mod 5 1` (`generic_mod5.out`), `mod 8 7` (`generic_mod8.out`, e.g. Theorem R 21165, Lemma T 29488), `frac 4`
  (`generic_frac4.out`): 0 mismatches. Negative controls (no vertex factors nu; flipped sign in Lemma T; Sears without kappa) fail as they should.
* `root_of_unity.py` (order at v0 by truncated series in eps, v = v0+eps, in F_p with p = 1 mod 2(k+2), which is the Phi_{2(k+2)}-adic
  valuation). `2 1500 9,10,11,12,13,16,21,30 4` (`root_of_unity.out`): all tuples for k <= 2, 20000 draws each for k = 3, 4, and 1500 draws for
  each larger k, weighted to labels 0, 1, 2, k-2, k-1, k and the middle. 52153 tuples with admissible common faces; all eight violation
  patterns (each > 5000 times); 8951 fixed points; 489 violated middle faces; 2031 inadmissible ones. Lemma O1-O5, I, D, Pair, RF (all three
  sums, including cases where the third face is not violated), the limit of (C), (BE-R) with radicals cleared, and (BE-R) with
  `SU2k.sixj` in float64 (2482 tuples, k = 1..4 and 9..30): 0 mismatches. Negative controls (T(x') = +T(x), RF without Dbar, dropped sign
  (-1)^{(S9+x)/2}, only half of the doubly counted terms) fail as they should.
* `faceset.py 10` (`faceset.out`): N3.
* The author's quick test (`tests/test_be_specialisation.py`, on an archive of the reviewed commit): 3 passed. The counts in the table of
  section 6 that I compared agree with `results/be_specialisation_check.json`. I did not rerun the author's full script.

The numerical checks are finite; they are not part of the proof.

## What would still be needed before the author could consider `proved`

No mathematical step, in my judgement. HANDOFF asks for a complete written proof that has passed adversarial review: this round passes it, with
the wording fixes N1-N5 and C1 recommended. For the author to decide: (i) that a proof using one classical cited theorem (Sears, in Theorem B
only; Theorem A uses none) counts as complete; (ii) the class of anything downstream. In particular this note does not prove the orthogonality
relation (TV-O), which M-005 still takes as cited for k >= 19, and I did not re-review the consequences claimed for M-005 beyond comparing them
with `BE-gauge.md` section 7.

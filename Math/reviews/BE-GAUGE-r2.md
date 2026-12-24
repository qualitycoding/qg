# Review BE-GAUGE, round 2 — fresh Sonnet reviewer (issue #39)

**Item.** `Math/Proofs/BE-gauge.md` on branch `issue-38-biedenharn-elliott` (draft PR #47, not merged), head
**ea1e9a40952bcb8836de4c72de819e1eac8467d6** (round 1 reviewed 48dac2809c88a834962b2a5de0d9ee60935e8c4f). Changed since
then: the note, `scripts/check_be_sources.py`, `tests/test_be_sources.py`, `results/be_sources_check.json`. CI (`test`, `build`) on the head: success.

**Verdict: accept-with-fixes (minor, wording)** for (A), the conversion (sections 2-4), and (C), the exact check to k = 17
(section 6). Section 5 is correctly labelled open and is not a proof. As in round 1, this supports "cited statement +
conversion + exact check to k = 17", not `proved` for (TV-BE) at k > 17. No error affects a mathematical conclusion.

## Round-1 findings

| round-1 finding | status | remark |
|---|---|---|
| E1 Lemma G false for non-symmetric gamma | resolved | Hypothesis added; the six symmetries listed are the ones used. Only later uses are the two gammas of 5.3 (`(d_a d_b d_c)^{-1/4}` and the theta-face factor), both symmetric (see N2 for the latter's formula). No other file in the repository uses the lemma. Ordered-vertex caveat is correct: gamma symmetric only in its first two arguments, or fully ordered, breaks the pentagon numerically (k = 2, 3, 4); cyclic symmetry alone also fails (k = 3, 4). |
| G1 "Consequently ..." placed as a consequence of Lemma G | resolved | Now under 5.3, conditional on the open claim. |
| G2 right-hand side zero | resolved | The argument (c independent of n, integer) is correct; its stated motivation is not (E1 below). |
| G3 TW (5) against (6)-(7) | honestly recorded as open | 5.3(c), and sections 1, 2. |
| Citations | confirmed again | TW pp. 8-10 read from the PDF, pp. 8-9 also rendered as images. DG: only the p. 16 sentence quoted in 5.3 re-checked. |
| Nit: bijections found by search | resolved | Explicit maps written out; `maps_faces` asserts them. |
| Nit: flipped phase is not a failing control | resolved in this note | See "Controls". A related sentence remains in M-005 (N4). |
| Nit: tuple counts from the repository's enumeration | resolved | Section 6 reports what round 1 reproduced, accurately. |
| Provenance nit (k = 17 commit) | resolved | The JSON records be5d425, as now stated. |
| TW's own sign convention (fix request) | honestly recorded as open | 5.3(c). |

## 1. Errors

**E1 (wording). Section 2, "Case of a vanishing right-hand side".** "(for instance (s p m) inadmissible, so that M+P+S need
not be even). The parity step above is then not available". M+P+S is even whenever the six common faces hold: (ijm), (pir),
(rjs) give M = I+J, P = I+R, S = R+J (mod 2), so M+P+S = 2(I+J+R). Those three faces belong to factors of every left term,
so whenever some left term is nonzero the parity step *is* available; (s p m) can fail only by a triangle or level
inequality. The paragraph's argument is valid but unnecessary as motivated. (Round 1's G2 suggested the same, wrongly.)
Fix: replace the parenthesis by "M+P+S = 2(I+J+R) = 0 mod 2 by the faces (ijm), (pir), (rjs), so the sign identity holds
whether or not (s p m) is admissible" and drop the case distinction, or keep it without the parity remark.

## 2. Gaps

**G1 (minor). (S) for all k.** (A) claims equivalence for every k with inputs "the cited statement and ... (S)", and section
2 uses (S) at every k. The note gives only "exact for k <= 18" (section 6), and M-008 section 4 says (S) is not proved there
for general k. M-005 section 2 cites Dittrich-Geiller (3.9b). It is in fact immediate from (A6) for all k: a tetrahedral
relabelling permutes the four faces (each Delta is symmetric in its triple) and the three pairs of opposite edges, so the
prefactor, the lower summation bounds (face sums) and the upper bounds (sums of two opposite pairs) are permuted among
themselves; tau's phase is the sum of all six labels. Fix: add these lines.

**G2 (minor). Section 7, what is conditional for k >= 19.** "FUS and TV-O are exact to k <= 18, so BE is the binding limit
... and conditional on the cited form of (BE-R) beyond." FUS is proved for all k in M-005 section 2, but (TV-O) there rests
on (O), which beyond k = 18 is the cited D-G (3.9c) (and (S) likewise, unless G1 is done). Fix: say "conditional on the
cited (BE-R) and orthogonality (3.9c)".

## 3. Scope of open point 5.3

Honestly scoped: it states the open claim, says "plausibility argument and not a proof", and lists what is missing. I found
no step of (A) or (C) that uses it. TW p. 8 (definition) and pp. 9-10 ((5)-(7)) are as the note describes, except N2.

**Observation (not a defect; a possible strengthening, itself unreviewed).** The D-G gauge, Lemma G and point (d) can be
bypassed. Write TW's p. 8 definition as M(abx; c t y) = (-1)^{a+b+c+t} d_x sqrt|th(bcy) th(ayt) / (th(abx) th(xct))| S{abx; cty},
where M is the raw coefficient 6j_0 (spins in the sign, x the j13 slot, y the j24 slot). Figure 4 for M reads

M(12,23,13;35,15,25) M(13,34,14;45,15,35) = sum_24 M(23,34,24;45,25,35) M(12,24,14;45,15,25) M(12,23,13;34,14,24)

(labels are j_ab). Substituting, the theta factors on both sides are the same multiset, d_13 d_14 cancels leaving d_24, and
the signs combine to (-1)^z, z the sum of the ten spins (the difference is twice the face sum j13+j15+j35). The result is a
Biedenharn-Elliott identity for S with exactly TW's sign, for any choice of the basis maps, with no tetrahedral symmetry of
S assumed. So the remaining gap is precisely 5.3(c) (the p. 8 symbol in those bases equals (6)-(7), sign *and*
normalisation), plus the hypotheses (b) under which the trees are bases. `r2_check.py: raw_pentagon` checks the algebra for
all admissible labels, k = 1..5 (worst residual 1.6e-15).

## 4. Nits

* **N1.** 5.3, "Independent evidence that the gap is only one of citation, not of truth": finite k cannot establish this.
  Say "evidence that ... for k <= 17".
* **N2.** 5.3 quotes TW's face factor as sqrt(theta theta/theta theta) and takes gamma = theta^{1/2}. TW p. 8 has the
  **absolute value** of the ratio under the root (bars are lost in text extraction), and theta has sign (-1)^{sum of spins}.
  Use gamma = |theta(abc)|^{1/2}, still symmetric. TW p. 9 also says the convention without absolute values differs by
  (-1)^{sum j_ab}; worth quoting under 5.3(c).
* **N3.** `scripts/check_be_sources.py` records `ok` / `all_ok` = False when a check fails but exits 0. `sys.exit(1)` would
  make "the script requires all three to fail" enforceable from a shell. The test does assert `all_ok`.
* **N4 (outside this item).** `M-005-commuting-tents.md` section 2 says negative controls "a wrong weight or a flipped
  phase are rejected" in `tests/test_m005_exact.py`; I found only wrong-weight controls there.
* **N5.** The status line ("fixes applied here but not re-reviewed") needs updating.

## Controls (run by me)

* `scripts/check_be_sources.py 5` at the head: exit 0, `all_ok True`; every field other than provenance equals the
  committed `results/be_sources_check.json`. `tests/test_be_sources.py`: passed.
* Mutation test at k <= 2: replacing, one at a time, each of the three controls by the correct identity makes `all_ok`
  False. So each of "no phase", "no (-1)^r in w_r^2" and "no (-1)^{(S9+x)/2}" is really required to fail.

## Independent checks

`review/checks/be-gauge-r2/r2_check.py` (own float64 Racah formula, no repository code; output `r2_check.out`; agreement
with `SU2k.sixj` to 2.4e-15 at k = 3, 8, 18, 30 recorded separately in `cross.out`).

* All tuples with six admissible common faces, k = 1..5: (3.9f)+(A8), (BE-R) under the stated map and (TV-BE) under the
  stated points hold to <= 1.4e-15; the three controls fail by 1.5-2.0; the conjugate phase does not fail.
* 400 random tuples each at k = 12, 18, 19, 25, 30, 40: residuals <= 6e-15; controls still fail; S4 symmetry to 2e-16.
  Floating-point samples, not proof.
* Vanishing right-hand side: occurs with nonzero left terms from k = 2 (4 tuples; 1360 at k = 5); c is integer and
  e_L - S10/2 = c on every such term.
* Lemma G with random complex rescalings, k = 2, 3, 4: symmetric gamma preserves (3.9f) to 2e-15; see table above.

Not done: no re-run of the exact k <= 17 enumeration (code and results unchanged since round 1). No access to
Kirillov-Reshetikhin, Carter-Flath-Saito or Kauffman-Lins.

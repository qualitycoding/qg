# Review BE-GAUGE, round 3 — fresh Sonnet reviewer (issue #39)

**Item.** `Math/Proofs/BE-gauge.md` on branch `issue-38-biedenharn-elliott` (draft PR #47, not merged), head
**1f800425e6786773e4bfef864be8419b38a0646d** (round 2 reviewed ea1e9a40952bcb8836de4c72de819e1eac8467d6). Changed for this item: the note,
`scripts/check_be_sources.py`, the new `scripts/check_tw5_printed.py` and its JSON, `tests/test_be_sources.py`, `results/be_sources_check.json`,
the #38 entry of `Math/EVIDENCE_LOG.md`. CI (`test`, `build`) on the head: success.

**Verdict: accept-with-fixes (wording).** No error or gap found. The new proof of (S) is complete for all k. Section 5.4 is correct as a
*reduction*: it turns "(BE-R) for all k" into 5.3(b) plus 5.3(c), and proves neither. So (TV-BE) for k > 17 still rests on a cited or
unproved input, as the note says; this is not `proved` for k > 17.

## Round-2 findings

| finding | status | remark |
|---|---|---|
| E1 (M+P+S "need not be even") | resolved | The new parity line is right: (ijm), (pir), (rjs) are faces of every left term and give M+P+S = 2(I+J+R) mod 2. The formulae for c, e_L, e_R re-derived. |
| G1 ((S) for all k) | resolved | Proof re-derived; see "Independent checks". |
| G2 (what is conditional for k >= 19) | resolved | Matches `M-005` section 2 ((FUS) proved there; (TV-O) from D-G (3.9c)) and the exact results (BE to 12 in `m005_local_identities_exact.json`, to 17 orbit-reduced; O, FUS to 18). |
| Observation (direct pentagon) | resolved | Now section 5.4; reviewed below. |
| N1 (evidence for k <= 17 only) | resolved | |
| N2, C3 (absolute value, gamma = |theta|^{1/2}) | resolved | TW pp. 8-9 read from page images: the bars are there. Both gauge factors and the "+-i^{M-N}" remark re-derived. |
| N3, C-exit (exit status) | resolved | Seven mutations, each exits 1 (`mutate.out`). |
| N4 (M-005 section 2 describes a flipped-phase control) | honestly recorded as not changed | Outside this item; the sentence is still on main. |
| N5 (status line) | resolved | Needs updating again after this round (N1 below). |
| C1 (EVIDENCE_LOG) | resolved | |
| C2 (heading date) | resolved | |
| C4 (associator must also satisfy (3.9f)) | resolved | Claim (i) added; see N3 below. |
| C5 (TW (5) with printed phase) | resolved | Script read; rerun gives a payload equal to the committed JSON. Correctly labelled floating-point evidence, not proof. |

## The new material

**(S), section 2.** Correct. In the layout used, the faces are the vertex triples and the three upper limits are the 4-cycles (sums of two
opposite pairs), so S4 permutes each set; Delta is symmetric in its triple; admissibility (including the level bound) is a property of
each face as a set. Nothing depends on parity of individual labels or on distinctness. The later use "a 6j depends only on its face set" is
made for letter-distinct symbols, where the face set does fix the symbol up to S4.

**5.4.** Checked line by line.
* Conventions: (a b x; c t y) = (j12, j23, j13; j34, j14, j24) is TW p. 8's layout, and the direction of M (right tree = sum of left trees) is as printed.
* Both paths from 12(23(34 45)) to ((12 23)34)45 re-derived: two moves give M(12,23,13;35,15,25) M(13,34,14;45,15,35); three give the
  sum over 24 of the three factors, in the order and with the arguments written.
* Substitution: theta factors on both sides reduce to those of the six end-tree vertices; d_13 d_14 cancels leaving d_24; (right sign exponent) -
  (left sign exponent) = z - 2(j13+j35+j15). The face sum is an integer by parity of the end trees even when (13,35,15) is inadmissible.
* theta and d_x are nonzero at labels <= k. No symmetry of S is used before the last step.
* Index placement tested independently of any symmetry: the raw pentagon survives random complex rescalings of **ordered** vertices with no
  symmetry at all, as a change of basis must (k = 1..6, all tuples, residual <= 1.6e-14).

## Errors, gaps, citations

None found. Citations used by the new text (TW pp. 8-10, D-G p. 16 (3.9a)-(3.9f) and p. 58 (A3)-(A8)) were read from the arXiv PDFs and agree.
Not accessed: Kirillov-Reshetikhin, Carter-Flath-Saito, Kauffman-Lins.

## Nits (all wording)

* **N1.** Status line and the 5.4 heading ("not yet reviewed") should record this round.
* **N2.** 5.4: say that M = 0 when a vertex is inadmissible. In particular, when (13,35,15) is inadmissible the left side is zero and the
  three-factor sum must cancel (4 of 136 tuples at k = 2, 4840 of 42,048 at k = 6). The argument covers this, but silently. Also write out the
  relabelling instead of pointing to the JSON: j12->a, j13->p, j14->b, j15->r, j23->d, j25->e, j34->c, j35->q, j45->f, j24->x (checked by hand on the two left-hand symbols).
* **N3.** 5.3 says that whether the raw pentagon takes the index form of (3.9f) "was not checked". It does not, literally: no uniform permutation
  of the six slots and relabelling turns (3.9f) into the raw pentagon (exhaustive search, `r3_check.py: index_form`; `sanity.py` shows the search
  can succeed). (3.9f) with F = M holds when S is (6)-(7), but uses the symmetry of S, and fails under a random ordered gauge (`r3_extra.py`).
  This is consistent with claim (i) being open ("in some gauge") and favours 5.4. Fix: replace "was not checked" by that statement.
* **N4.** Section 7, first and last bullets, still name only the 5.3 gauge route; mention 5.3(c) via 5.4 as the shorter one.
* **N5.** `scripts/check_be_sources.py` enforces the bijections and the 5.4 bookkeeping with `assert`, and then writes `"bookkeeping_verified": True`
  as a constant. Under `python -O` the checks are skipped and the field is still written. Fix: raise explicitly, or store the function's result.

## Independent checks

All in `review/checks/be-gauge-r3/`; own Racah code (mpmath at 40 digits for (S), float64 for 5.4), no repository code except `cross.py`.

* (S): every admissible sextuple for k = 1..9 under all 24 vertex permutations (spread <= 2.3e-41); all sextuples at k = 3, 6 for the
  zero/nonzero pattern; 300 nonzero samples each at k = 19, 30, 61 biased to labels 0, 1, k/2, k-1, k (odd labels included). Control: exchanging
  upper and lower entries in one column only changes the value by up to 1. This corroborates the proof; the proof itself is the hand argument.
* 5.4: raw pentagon and displayed S identity for all tuples with admissible end trees, k = 1..6 (tuple counts 16 to 42,048, equal to the
  repository's six-common-face counts). Controls (drop (-1)^z; swap two slots in one factor) fail by 1-2.
* `cross.py`: own symbol agrees with `SU2k.sixj` to <= 1.4e-15 at k = 3, 8, 18, 30; 24-fold spread of the repository symbol <= 2.2e-16.
* Head: both check scripts exit 0 and reproduce the committed payloads (`check_be_sources.py 5`); `tests/test_be_sources.py` and
  `tests/test_be_orbits.py` 18 passed; frozen manifest all OK.
* `mutate.sh`: each of the three BE controls neutered, the TW control neutered, a corrupted identity in each script and corrupted 5.4
  bookkeeping: all exit 1.

Not done: no rerun of the exact k <= 17 enumeration (its code and results are unchanged since round 1). No attempt to prove 5.3(c).

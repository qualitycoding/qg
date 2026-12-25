# Review SKEIN, round 2 — fresh Sonnet reviewer (issue #39)

Reviewer model: Claude Sonnet 5.6, 2026-12-25. Item: `Math/Proofs/skein-normalisation.md`, branch `research-skein-c1-be` (draft PR #67),
commit `ba6830e2dc29d7ae437df650f284c997d6c3db04` (CI `build` and `test`: success). Round 1 (`SKEIN-r1.md`) reviewed `3ed201c`.
The other research notes of this round are not used as support.

## Verdict

**accept-with-fixes (minor).** Sections 2-7 (Lemma 1, Proposition 2, Theorems A-D) stand: I found no error and no gap in them. The new
torus count in Section 8 does **not** stand as written: its step (4) rests on BK10 Lemma 3.5 and Lemma 3.6, whose printed proofs are
incomplete, and the note does not say so (G1). The dependence can be removed with statements about closed manifolds only (proposed
below; it is my argument and has not been reviewed).

**Is (C1) closed? Yes**, in Balsam-Kirillov's formulation, conditional on exactly: (i) MV Theorems 1 and 2 and the Wenzl recursion;
(ii) BK10's definitions (Section 1, (4.4), Def. 4.2) with their Theorem 1.4 (well-definedness of `Z_RT` of a graph on the sphere, quoted
from Barrett-Westbury); (iii) DG's (E1) and (A8), for the identification of the right-hand side with the repository's data; (iv) the
choice of C (Temperley-Lieb at A, signed dimensions, `sqrt(d_n) = v_n`). It does **not** depend on BK10 Theorem 4.4 or Lemma 3.5, on
Mueger, or on modularity. Closing (C1) does not by itself give the rank statement, which needs the torus count (G1) and, for singular
complexes, (C2).

## Round-1 findings

| finding | status | check |
|---|---|---|
| E1 (orthogonality over-stated) | resolved | Section 0 and the end of the proof of Theorem B carry the level-admissibility restriction; with it, `NM = 1` and `MN = 1` give the stated identity |
| G1 (torus count through Turaev's book) | partly | the unread step is no longer used, but the replacement has a new unstated dependence (G1 below) |
| G2 (identification with M-004's category) | resolved | now "granting ... cited ... not shown here" |
| C1 / list item 2 (primary proof of (F2), (F3) unread) | resolved | MV read; I read the rendered pages too (below) |
| N1-N4 | resolved | |

## Errors

None found.

## Gaps

**G1 (Section 8, "Torus dimension, inside BK10", step (4); also Section 7 last paragraph, Section 10 item 4, the G1 row of the change
table and the 2026-12-25 entry of `EVIDENCE_LOG.md`).** Quoted: "(4) Theorem 4.4(4): the state space does not depend on the polytope
decomposition." The proof of 4.4(4) takes a decomposition of `N x I` restricting to `N'` and `N''` on the two ends (Theorem 3.4(1)) and
uses 4.4(2) (invariance relative to the boundary), which Section 5 derives from Theorem 3.4(2). BK10 prove Theorem 3.4 by Lemma 3.5,
whose whole proof is "Follows from the relative version of Pachner moves [Cas1995]", and Lemma 3.6, proved in one case with the rest
"left to the reader". Here the boundary decomposition is not a triangulation, so both are used. Casali's theorem concerns triangulations,
while the moves linking a triangulation to a polytope decomposition may change the boundary (`SINGULAR-r1.md` G1; I re-read BK10 pp.
12-14 and agree). The step is needed: `N'` (the glued sphere-with-two-disks) is not the repository's triangulated torus. So the count, and
"BK10 Thm 4.4 then applies to the matrices (4.1)", are only as good as that proof. I know of no reason to think the lemmas false.

Steps (1)-(3) do **not** have this problem. Example 8.6 shows directly that `Z(N x I)` is a projector onto `Hom(1, Y_1 x ... x Y_n)` for
its own decomposition, and the proof of Theorem 8.5 intertwines the two cylinder operators by the isomorphism of Theorem 7.3; neither
uses invariance relative to the boundary. (The *statements* about general decompositions, Theorem 8.4(2)-(4), do, via Theorems 3.7 and
8.2, again "details left to the reader".)

*Proposed fix* (bypasses 3.4-3.6 and 4.4(2), (4); uses only Theorem 4.4(1), which is immediate from Def. 4.2, and Theorem 4.3, closed
manifolds, which rests on Theorem 3.3 and not on Casali). Let `N'` be the decomposition of Theorem 8.5 and `N''` the triangulated torus,
and `A_N'`, `A_N''` their product-cylinder operators. By gluing, `tr(A_N^m) = Z(N x S^1)` with m layers; both are decompositions of
T^3, so Theorem 4.3 gives `tr(A_N''^m) = tr(A_N'^m) = rank A_N'` = sum over Z in Irr Z(C) of dim Hom(1, Z x Z*) = (k+1)^2 (m large enough
that the product decomposition is one in the sense of Def. 3.1). Hence `A_N''` has eigenvalue 1 with multiplicity exactly (k+1)^2 and
all other eigenvalues 0. Its rank is therefore (k+1)^2 as soon as it is diagonalisable: because the repository's matrix is Hermitian
(check this for the object used), or idempotent (commuting projectors, M-005 with Theorem C; or Turaev-Viro's relative invariance for
triangulations, NOT READ). To be written and checked: that `N' x S^1` is a polytope decomposition (Def. 3.1); BK10 assume the
corresponding fact for `N' x I` without comment.

An alternative is to go back to TV10 (Theorem 11.1) and cite `dim tau(T^2) = card Irr` from a standard text that has actually been read.

## Citations

| source | how read by me | finding |
|---|---|---|
| MV, `pjm-v164-n2-p07` | **READ** as rendered pages 361-379 | Theorems 1, 2 (p. 364) agree with (F2), (F3) term by term; the array (A B E; D C F), its vertex triples and opposite pairs, `a_i`, `b_j`, the loop value, `[n]`, Wenzl's formula (its `+[n-1]/[n]` is `-Delta_{n-2}/Delta_{n-1}`) and the vertex are as the note says; recoupling formula p. 368 as quoted. Coefficients in Q(A) only (p. 361) |
| BK10, arXiv:1004.1533v3 | **READ** (PDF text) | Theorem 2.1, Def. 3.1, Theorems 3.3, 3.4, Lemmas 3.5, 3.6, Section 4, Theorem 4.3, 4.4, Section 5, Theorems 7.3, 8.5, Example 8.6, Section 9 (the pictures in 8.5, 9 only as text: I did not re-derive their computations). Hypotheses (spherical fusion, algebraically closed field of characteristic 0, any choice of `sqrt(d_X)` with the two stated conditions, no positivity) are met by C with signed dimensions |
| Mueger, arXiv:math/0111205 | **READ** (text) | Theorem 1.2, Theorem 7.10, Cor. 7.11: modular semisimple spherical over an algebraically closed field, dim C != 0; signed dimensions allowed |
| FNWW, arXiv:0806.1926 | **READ** (text) | (3.5), Lemma 3.6(1), (3), Theorem 3.9(1) as used |
| DG, arXiv:1604.05195 | **READ** (text: (3.5), Appendix E) | `v_j = (-1)^j sqrt(d_j)`, (E1) and `G = F/(v v)` as used |
| Barrett-Westbury (BK10 Theorem 1.4), Casali, Kauffman-Lins, Turaev's book | NOT READ | |

**MV section 3.** Followed line by line. I re-derived by hand: Lemma 2 (from the expansion `f_n = (f_{n-1} x 1) sum_m ([m]/[n]) U_{n-1}...U_m`,
which follows from Wenzl's formula by induction on n; only the term m = i survives, giving `[i]/[i+j-1]`); Lemma 4 (Wenzl, then Lemma 1
on one term and Lemma 2 twice on the other, then Lemma 3); and the two coefficients of the recursion on p. 376. Lemma 4 and the expansion
were also checked as diagram identities at a generic A (`run_diag.py`). The induction for Theorem 2 closes. One point is left implicit in
MV: the final formula needs `a_2 >= 1` after `a_3 = max` has been chosen; such a labelling exists (if every `a_j` other than `a_3`
vanished, `sum a_j = sum b_i >= 3 a_3` would force sum = 0). No problem found.

## Other points attacked (sound)

- **Lemma 1.** `f_n` is used for n <= k+1 only, and its denominators [2]..[n] do not vanish there; evaluation of a network is a finite sum
  of products of these coefficients and powers of delta, so specialisation at A is a ring homomorphism on functions regular at A. In (F2)
  the denominators have arguments <= k; in (F3) every `[z-a_i]!`, `[b_j-z]!` has argument <= `b_j - a_i`, an internal colour <= k, and `E!`
  arguments <= k; numerators are regular. No `f_n` with n >= k+2 is needed anywhere in the note.
- **Theorem D.** One vector `e_C = Y/sqrt(theta)` per cyclically ordered triple: rotation is an isotopy of the three-cluster disc, the
  reversed triangle gets the mirror image, the pairing (1.6) of the two is the theta network, hence 1, and `f_n* = f_n` strictly, so no
  Frobenius-Schur sign enters. BK10 (4.4) puts `H(C-bar)` vectors at the dual vertices in clockwise order; either orientation of the
  tetrahedron gives a plane drawing of the same labelled K4. Confirmed numerically for both embeddings.
- **Modularity.** With `S_mn = (-1)^{m+n}[(m+1)(n+1)]` the sine orthogonality gives `S^2 = D^2 I` directly, since `D^2 = (k+2)/(2 sin^2(pi/(k+2)))`.
  So C is modular with its signed structure, and Z(C) has (k+1)^2 simples.

## Nits

- **N1** (Section 8, last bullet). "So the M-004 count holds for exactly the category of Theorem D": M-004's state space is TV10's, the BK10
  route counts BK10's, and Section 10 item 4 now says the identification is not used. Say "BK10's state space", or compare through the
  closed-manifold invariant of T^3.
- **N2** (Section 10, item 4). Add Theorem 2.1 and, until G1 is repaired, Theorem 3.4 (Lemmas 3.5, 3.6) to the list of cited inputs.

## Independent checks

Scripts and outputs in `review/checks/skein-r2/`. `net.py` is my own Temperley-Lieb network evaluator (floating point, no repository code).

| script | repo code | result |
|---|---|---|
| `run_c1.py` (k <= 4, both square roots A of q) | `SU2k.sixj` | all level-admissible tetrahedra (8, 36, 120, 329): diagram = (F3) for both embeddings; diagram / prod sqrt(theta) = i^{-sum} {6j}; (F2); pairing 1; max error 2.4e-12. Controls: `abs(theta)^{1/2}` fails at every k; a non-planar cyclic order fails for k >= 2 |
| `run_diag.py` | none | Lemma 4 of MV as a diagram identity, 26 cases, error 2e-14 (sign-flipped control fails); the clasp expansion, n <= 5 |
| `run_t3.py` (k <= 6) | `SU2k.sixj` | state sum on the one-vertex, six-tetrahedron Delta-complex of T^3 equals (k+1)^2 (not a triangulation: evidence only) |

At `ba6830e`: `tests/test_mv_proof.py`, `tests/test_skein_tl.py` 5 passed; `scripts/check_mv_proof.py 8` reproduces
`results/mv_proof_check.json` byte for byte; `tests/FROZEN_MANIFEST.sha256` all OK; PR #67 merges cleanly with main.

## What would still be needed before the author could consider `proved`

1. For (C1) and (BE)/(TV-BE): nothing further in the mathematics that I can find. The author must decide what `proved` may mean with MV's
   theorems and BK10's definitions as cited inputs.
2. For the torus count: repair G1 (the closed-manifold argument above, or another), and have the repair reviewed.
3. N1, N2.
4. For the rank statement: (C2) remains; this note does not address it.

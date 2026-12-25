# Review SKEIN, round 1 — fresh Sonnet reviewer (issue #39)

Reviewer model: Claude Sonnet 5.6. Item: `Math/Proofs/skein-normalisation.md`, branch `research-skein-c1-be` (draft PR #67),
commit `3ed201c6c01e803531e371bb7c9cf4ea049d2294` (CI `build` and `test`: success). The other two research notes of this round were not used.

## Verdict

**accept-with-fixes (minor).** I found no error in Lemma 1, Proposition 2 or Theorems A-D. The findings are one over-claim in Section 0, one
omitted cited step and one unhedged identification in Section 8, and wording. The one external input that carries the result, (F2) and (F3), I
read in Costantino (who does not prove them) and confirmed by my own diagram evaluation in a finite range; the primary proof was not read.

## Errors

**E1 (minor; Section 0, "Theorems B, C").** "The recoupling identity, orthogonality, (TV-BE) and (BE-R) of `BE-gauge.md` section 0 hold for
**every** label tuple". (i) `BE-gauge.md` section 0 states no orthogonality relation. (ii) Orthogonality is false for every tuple: if
j = j' and (b,c,j) or (a,d,j) is not level-admissible, the left side is 0 and delta_{jj'} = 1 (`run_BE.py`: 24, 209, 920, 2866 such cases for
k = 1..4). Theorem B itself, "for fixed a, b, c, d ... over the i, j for which both vertices exist", is correct and is exactly (TV-O) of
`M-005-commuting-tents.md`. *Fix:* "orthogonality (TV-O of M-005), for all a, b, c, d, j, j' with (a,d,j), (b,c,j), (a,d,j'), (b,c,j')
level-admissible".

## Gaps (true, not fully argued or hedged as written)

**G1 (minor; Section 8, "Torus").** "TV10 Lemma 11.3 ... gives dim |T^2|_C = (k+1)^2". Lemma 11.3 only gives dim |Sigma|_C = dim tau_{Z(C)}(Sigma).
The step dim tau_{Z(C)}(T^2) = card Irr Z(C) is quoted by TV10, in the proof of Lemma 13.3, from Turaev's book (not read; recorded in
`M-004-sources.md` step 4). *Fix:* name that step and its status. The category and spherical structure are otherwise the right ones: TV10's
hypotheses (spherical fusion, algebraically closed, dim C = sum Delta_n^2 != 0) and Mueger 7.10's (modular, semisimple, spherical; no
positivity assumed in the statement) hold for C with its signed dimensions, and I re-checked S^2 = D^2 I for k <= 25.

**G2 (wording; Section 8, second bullet).** "Its step 1 takes the pivotal structure with dim f_n = [n+1] > 0. That is the same monoidal category
with the pivotal structure twisted by ... (-1)^n". Step 1 of M-004 does not say its category is TL; the identification of the TL quotient with
(the semisimplification of) Rep U_q(sl2) is what the next bullet calls "cited only". *Fix:* "Granting the cited equivalence, ...". Nothing in
Theorems A-D depends on it, and I found no other unproved claim about Rep U_q(sl2) that a result rests on.

## Citations

**C1. (F2), (F3).** READ (rendered pages): Costantino arXiv:0908.0542v2, (15) p. 12 (the note says p. 11) and Section 3 renormalisation,
Examples 3.6, 3.7 p. 14. His conventions: loop -[2], q = A^2, [n] = (q^n - q^-n)/(q - q^-1), vertex = unique planar connection of the cabled
projectors, labels as spins. These agree with the note, and undoing the renormalisation gives (F2), (F3) exactly (four vertices give the
twelve factorials I!, six edges give E!). Costantino states that the examples "can be proved by re-normalizing the formulas provided in [10]";
he does not prove (F3). Second open source, READ (pdftotext): Coquereaux, arXiv:2209.15247v2, eqs. (10), (25)-(26) with q-factorials: the same
theta and TET = (I!/E!) x (the sum in (F3)), again taken from Kauffman-Lins without proof.
**Masbaum-Vogel: displayed formulae NOT READ** (msp.org is blocked for download; WebFetch extract garbled, as the author found). Kauffman-Lins,
Lickorish, BHMV: not read.
**Independent confirmation** (`run_formulae.py`, exact in F_p, own Temperley-Lieb evaluator): (F2) at generic A for all admissible labels <= 7;
(F3) at generic A for **all** tetrahedra with labels <= 5 (1479) and a few with a label 7; at both square roots A of q: (F2) for k <= 7 on all
labels (theta vanishes exactly when s > k), (F3) on all level-admissible tetrahedra for k <= 5 and a sample for k = 6, 7. This is evidence, not
a proof for all labels.

**C2. BK10** arXiv:1004.1533v3, READ (text; pp. 4, 17 rendered). Section 1 asks only for a choice of sqrt(d_X) with sqrt(d_1) = 1 and
sqrt(d_X) = sqrt(d_{X*}); no positivity, so negative d_X is allowed (k = algebraically closed, characteristic 0). H(C,l) lists edges
anticlockwise; the dual-graph vertex takes phi in H(C,l)* = <X_n*,...,X_1*> in clockwise order; (4.4), Def. 4.2, pairing (1.6) and weights
d^{1/2}, d are as the note uses them.
**C3.** READ (text): FNWW (3.5), Lemma 3.6, Theorem 3.9(1); Chen Lemma 5.2.2 (composition and tensor; independent of the loop value); Mueger
Theorem 7.10, Cor. 7.11; TV10 Theorem 11.1, Lemma 11.3; DG (E1) (text extraction; layout partly garbled, agrees with the reading recorded in
`projector-identification.md`). ILZ Section 8 opening and Prop. 8.1 seen; used in no proof.

## Nits

- **N1** (Section 6, end): "by the equivalences of `BE-gauge.md` sections 2 and 3": section 3 is numerical; the equivalences are in section 2.
- **N2** (Section 8): Costantino Prop. 2.10 says operators can be chosen so that they evaluate to Kauffman brackets; it does not itself state a
  "sign-twisted pivotal structure". Reword the parenthesis.
- **N3** (Section 7): (C1) in `projector-identification.md` speaks of BK10/BW; the note treats BK10 only. Say so (BK10 p. 16 states that for a
  tetrahedron its number is BW's).
- **N4** (Section 1, row Cos): (15) is on p. 12 of v2.

## What I attacked and found sound

- **Theorem A, all k.** |theta|^{1/2} Delta(f) = prod_{e in f}[s_f - e]! / (prod [e]!)^{1/2}; each edge is on two faces; b_j - a_f = s_g - e_j with
  g = f after exchanging the other two columns, a bijection onto the twelve incidences; sum_f s_f = sum of the six labels. Signs: theta has sign
  (-1)^s for s <= k since all quantum integers involved are in [1, k+1]; sqrt(theta)^2 = theta exactly.
- **Negative controls.** i^{-s}: pairing still 1, but G = (-1)^{sum} tau, which fails (odd sums exist, e.g. (a,b,i,c,d,j) = (1,0,1,0,1,0)).
  |theta|^{1/2}: pairing (-1)^s and G = {6j}, both fail. So the note's description is right.
- **Specialisation.** q = exp(i pi/(k+2)) has order 2(k+2), so both square roots A have order 4(k+2). f_n exists for n <= k+1; no pole in (F3)
  since every denominator is [m], m <= k; terms with z >= k+1 vanish. f_{k+1} is negligible; the decomposition f_n x f_1 = f_{n+1} + f_{n-1} and
  e^2 = e check; Hom(c, a x b) != 0 iff level-admissible; semisimple, strict pivotal, spherical.
- **Theorem B.** v*v' = delta id_c/Delta_c, hence L_i*L_i' = delta id_d/(Delta_i Delta_d), M_ij = Delta_i G, MN = 1. The four vertex triples of
  tr(L_i* R_j) form a planar K4 with the stated faces.
- **Theorem C.** Both paths re-derived with the index substitutions; all six tree vertices occur among the faces of the two left factors and of
  the three right factors for every z, so the zero cases are right.
- **(TV-BE), (BE-R).** Face sets of the five factors match the stated tetrahedra (`run_BE.py`, asserted); parity of T and U+V+r and the phase
  i^{S_L - S_R} re-derived.
- **Theorem D.** e_C is rotation invariant with no scalar (also on (a,a,a)); (1.6) on e_C, e_{C-bar} is theta/sqrt(theta)^2 = 1; the cyclic order
  at a dual vertex is that of BK10 Fig. 17; reversing orientation mirrors the network; boundary sqrt(d) = v_n = i^n [n+1]^{1/2}, interior d = v_n^2,
  D^-1 per boundary and D^-2 per interior vertex: DG (E1). Frobenius-Schur sign: in this pivotal structure the cup is rotation invariant and
  f_n* = f_n strictly, so the indicator is +1; the sign (-1)^n that Rep sl2 carries there sits in dim f_n = Delta_n.
- **Modularity.** Hopf link (-1)^{m+n}[(m+1)(n+1)]; S^2 = D^2 I for A^2 = q. The caveat on other roots is correct (FNWW Lemma 3.6(2),(3)).

## Independent checks

Scripts and outputs: `review/checks/skein/` (run from the repository root or that directory; `ulimit -v 1200000`, one core).

| script | uses repo code | result |
|---|---|---|
| `tl.py`, `run_formulae.py generic 7 5 90`, `root 8 4 30` | none | (F2), (F3) as in C1; `formulae.out`. The root run was stopped by my 500 s limit after k = 7; k = 8 was not reached |
| `run_G.py 9` | `SU2k.sixj` | F3/prod sqrt(theta) = tau to 4e-15, all level-admissible tetrahedra, k <= 9, both A; pairing 1; controls fail; `G.out` |
| `run_BE.py 4` | `SU2k.sixj` | (*) and (BE-R) on every label tuple, k <= 4; orthogonality for admissible j; label maps; `BE.out` |
| `run_S.py` | none | Hopf link from the cited twist (-1)^l A^{l^2+2l} and fusion rules; S^2 = D^2 I, k <= 25; `S.out` |

Also: `tests/test_skein_tl.py` 4 passed; `tests/FROZEN_MANIFEST.sha256` all OK at the reviewed commit. I did not re-run the author's k <= 5
result file.

## What would still be needed before the author could consider `proved`

1. Fix E1, G1, G2 (and the nits).
2. Settle the status of (F2), (F3): either read a rendered primary proof (Masbaum-Vogel Theorems 1, 2, or Kauffman-Lins) and confirm that the
   printed forms match, or accept them explicitly as cited from Costantino, or add a proof. I recommend the first.
3. A short round-2 check of the changes.
4. The author's decision on what `proved` may mean with cited inputs: the rank statement still rests on BK10 Theorem 4.4, Mueger 7.10, TV10
   Lemma 11.3, Turaev's torus formula and the cited identification of the TV10 and BK10 state spaces; (C2) is untouched.

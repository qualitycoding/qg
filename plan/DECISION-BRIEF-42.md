# Decision brief for issue #42: evidence classes and wording (refreshed)

Refreshed 2026-12-26 against `main` at 83ee34e (everything up to PR #75 merged). It replaces the version of 2026-12-19, written before the new proofs. It also uses review SKEIN-r4 of section 8.8 (`Math/reviews/SKEIN-r4.md`, PR #76, branch `review-39n4-skein`; **not yet merged**).

**This file proposes; it decides and changes nothing.** No evidence class, `Math/STATEMENTS.md`, `Math/EVIDENCE_LOG.md`, `Math/NOTATION.md`, manuscript or Lean file is altered. Draft rows and draft text are quotations to paste (or to have an agent apply) after you decide. Every "recommend" is an agent's recommendation.

**Decided 2026-12-26 (author):** Q13: yes, option B (D-027). Agent reviews meet Rule 7's adversarial review (D-028). Q14: yes, the rank argument is to be written out and reviewed. Q1 follow-up: yes, published sources are to be found for the FNWW and Chen citations. DLMF accepted as Tier 1 (D-029). Q2: yes, *proved (computer-assisted)* for finite statements (D-030). All other steps are still open.

## Summary: what to decide, in order

The `Q` numbers are identifiers, not the order: Q1-Q12 are those of the earlier brief and of #42; Q13-Q17 are new.

| Step | Question | Recommendation (mine) and reason | Unlocks | Needs first |
|---|---|---|---|---|
| 1 | **Q13.** May a `proved` proof cite published theorems? | **Yes**, if Tier 1, located exactly, hypotheses checked. M-003 is already `proved` this way (Verlinde). | steps 4-7 | nothing |
| 2 | **Q1.** Change D-010 (arXiv-only sources)? | **No change.** Ask for the two arXiv inputs of the torus count to be replaced. | a clean citation list | nothing |
| 3 | **Q14.** Re-review what no reviewer has seen? | **Yes: write out and review the M-005 rank argument.** Section 8.8 is now reviewed (SKEIN-r4). | step 6 (rank) | nothing |
| 4 | **Q9.** M-007 (minimal-torus gap) | **`proved` as frozen (k = 2..12), and add a new row for every k >= 2.** The frozen target stays auditable. | main result as Proposition | Q13; Q1 follow-up; gap G1 of SKEIN-r4 written in |
| 5 | **Q3, Q4.** M-004 (rank (k+1)^2) and ambient space | **M-004 `proved` through Turaev-Viro 1992; ambient space `cited` from TV92.** No Turaev book, no arXiv chain. | rank wording | Q13; Q1 follow-up |
| 6 | **Q10.** M-005 (lattices) | **Tent idempotence and commutation `proved` now; rank and gauge clauses after the Q14 review.** | Lemma 2 without "checked numerically" | Q13; Q9, Q3, Q14 for the rank |
| 7 | **Q7.** M-008 (6j identities) | **`proved`, all four parts.** Only (O) cites a theorem (Sears, or Masbaum-Vogel). | Methods wording | Q13 |
| 8 | **Q2, then Q8.** Certificates; M-006 | **Allow `proved (computer-assisted)` for finite statements; apply to M-006.** It has no other route. | erratum E1 as Proposition | nothing |
| 9 | **Q5, Q6.** Lean: fusion rules, torus model | **Record as formally-checked, with the stated limits.** Additive precision only. | two log rows | nothing |
| 10 | **Q15.** Three residuals (L-41, #41) | **Accept all three.** Each is stated precisely and affects no class. | closes #41 | nothing |
| 11 | **Q16.** Allow "every k >= 2" in the manuscript? | **Yes, for `proved` statements only, by amending D-023/D-026 in writing.** | all-k wording | step 4 (new row) |
| 12 | **Q12.** X-001 label | **Change `Observation` to `Conjecture`.** Your G-001 ruling says Conjecture. | manuscript matches the ruling | nothing |
| 13 | **Q17, Q11.** Manuscript wording, Frobenius-Schur sentence | **Apply the drafts that match your classes; add the FS sentence citing TV92 p. 888.** | release bundle (G-002) | the steps above |

**Two things to know before upgrading anything.** (1) The reviews in `Math/reviews/` were made by fresh Claude Sonnet instances; whether that meets "adversarial proof review (2A.4)" is your call. (2) Several post-review fixes have not been re-reviewed, and the M-005 rank argument has not been reviewed as a whole (Q14).

---

## Q13 (step 1). Published theorems inside a `proved` proof

**Rule 7, verbatim (HANDOFF.md, "Evidence classes").**

> * `proved`: a complete written proof exists in `Math/Proofs/` and has passed adversarial proof review (2A.4). May be stated as Theorem, Lemma, or Proposition.
> * `cited`: established in a Tier 1 source, recorded with the exact theorem, equation, or page number, and with its hypotheses checked. May be stated with the citation.

The rule does not say whether a "complete written proof" may use a cited theorem. In-project precedent: `Math/STATEMENTS.md` has M-003 `proved`, depending on "C-009 (Verlinde formula for SU(2)_k, cited Ver88)", and D-010 says "M-003 keeps `proved` status with the Verlinde formula stated as a cited input".

**Theorems at stake.**

| Cited theorem | Where used | Carries | How it was read |
|---|---|---|---|
| Sears' 4phi3 transformation: DLMF 17.9.14 (first equality); Koekoek-Swarttouw arXiv:math/9602214 (0.6.29) | `BE-specialisation.md` section 4 | (BE-R) and orthogonality for every k | read: DLMF version 1.2.9 (2026-12-15), page saved by the author on 2026-12-26; Koekoek-Swarttouw: rendered page |
| Masbaum-Vogel, Pacific J. Math. 164 (1994), Theorems 1 and 2 (p. 364); Wenzl recursion (MV p. 362; FNWW Thm 2.15) | `skein-normalisation.md` sections 3-8 | Theorem E and Corollary E' (M-007, M-004); a second route to (BE) and orthogonality | rendered pages of the publisher's PDF; reviewer read pp. 363-364 in round 3 |
| Turaev-Viro 1992 (TV92) 1.4.A (p. 870), 2.2.A (p. 871), 4.4, 5.1.A, 6.2.A (p. 885) | `skein-normalisation.md` section 8.6 | torus count on triangulated tori | rendered pages |
| TV92 3.2.A (relative Alexander theorem, p. 873; proof pp. 896-897) | `singular-complexes.md` section 3 | small lattices (side <= 2) | statement and proof read; the two theorems it quotes located in Alexander, Ann. of Math. 31 (1930), pp. 313, 319-320 |
| Matveev-Piergallini (TV92 6.2.B), used by TV92 to prove 6.2.A | behind 6.2.A | triangulated-torus count | **not read by anyone in the project** |

**Options.** A: yes, any published theorem with an exact locator. **B (recommended):** yes, if (i) Tier 1 under D-010, (ii) statement read at the locator, (iii) hypotheses checked in the note, (iv) named in the log row. A theorem that a cited source relies on internally (Newman, Matveev-Piergallini) is covered by citing the source's own theorem. C: no, self-contained proofs only; then M-007 falls back to the certificate (Q2), and Q3, Q7(O) and the all-k parts of Q10 stay where they are.

Under B, confirm that you accept DLMF as Tier 1: the repository does not classify it, and the other copy read is arXiv-only.

**Draft (D-027 in plan/DECISIONS.md; D-027 is unused).**

> *"Cited inputs in proofs (author decision, <date>). A proof in Math/Proofs/ may be `proved` while citing theorems of Tier 1 sources, provided each is recorded with its exact locator, was read at that locator, has its hypotheses checked in the note, and is named in the EVIDENCE_LOG row."*

**Depends on:** nothing.

## Q1 (step 2). D-010: which arXiv-only sources still matter?

D-010: "The arXiv version of a peer-reviewed paper counts as the Tier-1 source if its journal-ref/DOI matches the published version (record both)." TV92 and Masbaum-Vogel are published and have now been read, so most of the earlier exposure is gone.

| Source | Still carries | Needed for a recommended upgrade? |
|---|---|---|
| FNWW arXiv:0806.1926, (3.5) Hopf link (and Thm 2.15, also in MV p. 362); no journal reference recorded in the repository | braiding step of Theorem E | no longer: replaced by Lemma H and published sources (SKEIN-r5) |
| J. Chen arXiv:1502.06845 (thesis), Lemma 5.2.2 (negligible morphisms form a tensor ideal) | the category in Theorems A-E | no longer: replaced by Lemma N (SKEIN-r5) |
| Lickorish arXiv:math/9911256, Thm 5.9. **Published:** Geom. Topol. Monogr. 2 (1999) 299-320, DOI 10.2140/gtm.1999.2.299 (msp.org, open access; publisher PDF text read 2026-12-26, Theorem 5.9 has that number there) | `singular-complexes.md` 3.5.4: rank independent of the torus triangulation | only for small lattices |
| Barrett-Westbury hep-th/9311155, Lemmas 4.8, 4.9. **Published:** Trans. Amer. Math. Soc. (1996) 3997-4022, as listed in the authors' hep-th/9310164v2 (volume 348 recalled, not checked). The arXiv page shows no journal reference or DOI; published text not read | move decomposition in `singular-complexes.md` 3.2 (the move sequences are written out there) | only for small lattices |
| Koekoek-Swarttouw arXiv:math/9602214 | second source for Sears | no (DLMF is primary) |
| TV10 arXiv:1006.3501 | the alternative `cited` chain for M-004 | no |
| Dittrich-Geiller arXiv:1604.05195 (DOI on the arXiv page; published text not compared) | name of the state sum (E1), which is TV92 (3)-(5) with (15); old `cited` routes for M-008 and (BE) | no |
| Balsam-Kirillov arXiv:1004.1533 | (C1) in their formulation; their Thm 4.4 | no |
| Kirillov arXiv:1106.6033 | Levin-Wen / string-net comparison (M-005 sections 6, 7) | no |
| Vidal arXiv:2108.13425 (published PRB text unobtained) | heuristic for X-001 | no |

**Options.** **A/B (recommended): keep D-010 as written**, and have an agent replace FNWW (3.5) and Chen 5.2.2 by a published source or a short proof in the note (not done; then re-reviewed). C: a named exception for FNWW and Chen, which is quicker: *"D-010 exception (author decision, <date>): FNWW arXiv:0806.1926 (3.5) and Chen arXiv:1502.06845 Lemma 5.2.2 are accepted as cited inputs."*

*Note, 2026-12-26:* replacements for the FNWW and Chen inputs (published sources and short proofs) are in `skein-normalisation.md`, reviewed in SKEIN-r5 (accept with wording fixes). FNWW is published (Nankai Tracts in Math. 12, 2008, pp. 19-106), but its arXiv page shows no journal reference or DOI; no published version of the Chen thesis was found.

**Depends on:** nothing. **Affects:** Q9, Q3 and the Masbaum-Vogel route of Q10 (under Q13 = B).

## Q14 (step 3). What has not been re-reviewed

| Text | Status recorded in the file |
|---|---|
| `skein-normalisation.md` section 8.8 and the other round-3 fixes | **now reviewed** (SKEIN-r4, PR #76: accept-with-fixes, minor; no error). One step asserted and not proved (G1: (k+1)^2 < N for k >= 2; the review supplies N - (k+1)^2 = C(k+1,3)). It is to be written in on branch `sync-notes` (not there at 979a7cf); that text and the r4 nits are not re-reviewed |
| `singular-complexes.md`, `projector-identification.md`, `BE-gauge.md`, `M-005-commuting-tents.md`, `M-006-certificate.md`, `ambient-space-sources.md`: round-3 fixes | recorded as not re-reviewed |
| The M-005 rank and gauge argument assembled in Q10 below | **assembled in this brief from several notes; never written or reviewed as one argument** |

**Options.** **A (recommended):** write the Q10 chain into the M-005 note and have it reviewed. B: leave the rank and gauge clauses of M-005 at their present class.

**Depends on:** nothing.

## Q9 (step 4). M-007: the minimal-torus gap

**Frozen statement.** For k = 2..12: spec(H_min) = {0 (mult (k+1)^2), 1 (mult C(k+3,3) - (k+1)^2)} within tau_num; hence the gap is exactly 1. **Current class:** `numerically-supported`.

**What is new.** `skein-normalisation.md` 8.8 (Corollary E'): for every k >= 1, P_{T_min} is real symmetric idempotent of rank (k+1)^2. With M-001 (Lean), spec(H_min) is exactly the frozen one for every k >= 2 (at k = 1, P is the identity). The note says this is "subject to the author's decision" on its cited inputs. SKEIN-r4 reviewed 8.8: accept-with-fixes (minor), and "Is issue #16 answered? Yes", as a written proof and not a Lean formalisation of the 6j machinery.

**Exactly what it rests on (the list of SKEIN-r4).** Cited:

(List as given in round 4. Since SKEIN-r5, items 1, 2, 4 and 5 rest on Masbaum-Vogel, Lickorish and Lemmas N, R, H instead of FNWW and Chen.)

1. Jones-Wenzl idempotents / Wenzl's recursion (FNWW Theorem 2.15);
2. negligible morphisms form a tensor ideal (Chen, Lemma 5.2.2);
3. Masbaum-Vogel Theorems 1 and 2 (theta and tetrahedron networks);
4. invariance of the Kauffman bracket under Reidemeister II and III;
5. the coloured Hopf link value (FNWW (3.5)).

From the repository: Theorem I of `projector-identification.md` (A = G P_T G; reviewed draft) and, for the spectrum, Lean `lemma1_idempotent_gap` (M-001). For `T_min` the review gives a short direct computation that can replace Theorem I (gauge g(x) = (-1)^{floor(x_c/2)}); it is in the review, not in the note.

No TV92, Balsam-Kirillov, Mueger, (C1), (C2), literature 6j formula beyond item 3, or literature pentagon identity is used. The reviewer did not re-read FNWW, Chen or MV in round 4 (inputs rest on rounds 1-3), and did not re-review sections 2-7 and 8.2-8.5.

**The one gap (G1).** The multiplicity needs N = C(k+3,3) and (k+1)^2 < N for k >= 2: N - (k+1)^2 = C(k+1,3). The review proves it by an elementary change of variables (no Verlinde formula); M-003 (`proved`) also gives N. It is to be written in on branch `sync-notes`.

**Independent second route for k = 2..12 only:** the exact certificate `results/pmin_exact_certificate.json` (k = 2..15; `M-007-exact-certificate.md`, reviewed r1-r3, r2 and r3 accept) with M-001. It needs Q2; its trusted base is python-flint and the transcription of D-003, and it cites the irreducibility of cyclotomic polynomials.

**Options.** A: keep. B: promote as frozen (k = 2..12). **C (recommended): B, and add a new row for every k >= 2.** D: promote only by certificate (if Q13 = C).

`Math/STATEMENTS.md` is in the frozen manifest, so the new row needs your explicit authorisation and a manifest update; do not reword M-007 itself.

**Draft rows.**

> `| M-007 | proved (k = 2..12) | <date> (author decision) | Math/Proofs/skein-normalisation.md s8, Cor. E'; review Math/reviews/SKEIN-r4.md; projector-identification.md Thm I; M-001. Cited: FNWW Thm 2.15 and (3.5), Chen Lemma 5.2.2, Masbaum-Vogel Thms 1, 2, Reidemeister II/III invariance of the bracket (or their replacements under Q1). Corroboration: results/pmin_exact_certificate.json (k = 2..15). |`

> New statement: `| M-010 | For every integer k >= 2: spec(I - P_{T_min}) = {0 (mult (k+1)^2), 1 (mult C(k+3,3) - (k+1)^2)}. | ... | proved | M-001, M-003 |`

**Depends on:** Q13; the Q1 follow-up (or exception); G1 written into the note; PR #76 merged, so that the review cited in the row is on `main`.

## Q3 (step 5). M-004: dim of the torus state space = (k+1)^2

**Frozen target:** `cited (TV92/Rob95/BK10 locators)`. **Current:** `numerically-supported (k=2..4)` in the log table (addendum: k = 2..12). I know of no TV92 statement of the formula; the note derives it, so the upgrade on offer is `proved`, not `cited`.

The three cases need separate conditions.

| Case | Claim | Conditional on |
|---|---|---|
| (a) `T_min` | rank im P_{T_min} = (k+1)^2 | the Q9 list (cited inputs 1-5 and Theorem I). No topological theorem. |
| (b) triangulated tori (the lattices with Lx, Ly >= 3) | dim Q(T^2) = (k+1)^2 for TV92's own theory, and rank P_T likewise | (a)'s Theorem E and Theorem I; TV92 1.4.A, 2.1.A, 2.2.A, 4.2, 4.4.A-C, 5.1.A, 6.2.A, 7.2 (skein 8.6, section 10 item 4); Matveev-Piergallini. TV92's initial data of section 7 (pp. 888-889) are the project's |
| (c) lattices with a side <= 2 (Delta-complexes) | rank P_T = (k+1)^2 | (a); `singular-complexes.md` 3.5 (Theorem B): TV92 3.2.A, standard PL facts (subdividing a PL map, collar absorption, Lickorish Thm 5.9), and symmetry, orthogonality, 2-3 identity at level k (all k via `BE-specialisation.md`, Sears, or via skein Theorems B, C, MV) |

M-004 as frozen is the abstract dimension, which (b) delivers: TV92's Q(F) does not depend on the triangulation (p. 872).

**Options.** A: keep. **B (recommended): `proved` for TV92's Q(T^2)**, via Theorem E and section 8.6. C: `cited` via TV10 Thm 11.1-11.2, Lemma 11.3 and Mueger Thm 7.10 (published numbering now checked: pp. 206-207). C needs a D-010 exception for TV10, a modularity locator (only a partial one found: Rowell's survey, arXiv) and relies on TV10's appeal to Turaev's book, for which no locator was found.

**Draft row (B).**

> `| M-004 | proved | <date> | Math/Proofs/skein-normalisation.md s8.1-8.6: dim Q(T^2) = (k+1)^2 for Turaev-Viro 1992 with its s7 data. Cited: TV92 1.4.A, 2.2.A, 4.4, 5.1.A, 6.2.A (with Matveev-Piergallini), Masbaum-Vogel Thms 1, 2, <Q1 inputs>. |`

**Depends on:** Q13; Q1 follow-up.

## Q4 (step 5). Ambient space (sub-claims A1, A2 of `ambient-space-sources.md`)

TV92 itself, now read, defines C(F) as the module freely generated by the admissible colourings of a triangulated surface F (section 2.1, p. 870) and Q(F) = C(F)/Ker Phi_id (section 2.3, p. 871). That is A1 and A2 (as coimage) from a published Tier 1 source. The note's own TV92 quotations came from a WebFetch extract.

| Claim | Holds for | Conditional on |
|---|---|---|
| A1, A2 for TV92's theory | triangulated surfaces | the TV92 locators only |
| P_T realises Phi_id up to a diagonal sign | tori with Lx, Ly >= 3 | Theorem I |
| the same operator for `T_min` and small lattices | Delta-complexes | `singular-complexes.md` 3.5 (TV92 3.2.A etc., Q3(c)) |
| Step 4 (restricting from all labellings loses nothing) | only needed to compare with Koenig-Kuperberg-Reichardt | the note's own argument |

**Options.** A: keep. **B (recommended): A1 and A2 `cited` from TV92**, Balsam-Kirillov and Kirillov kept as comparison only; Step 4 unclassed.

> `| M-004-ambient (A1, A2) | cited | <date> | TV92 s2.1 (p. 870), s2.3 (p. 871); triangulated surfaces. |`

**Depends on:** nothing beyond the locators.

## Q10 (step 6). M-005: lattice projectors

**Frozen statement:** numerical, within tau_num, for P_T on `T_min` (k = 2..12), T_{2x1} (k = 1, 2), T_{2x2} (k = 1); for the tent product on T_{2x2} (k = 1, 2, 3) and T_{3x3} (k = 1); gauge agreement on T_{2x2} (k = 1); optional T_{2x2} k = 4, T_{3x2} k = 3. **Current:** `numerically-supported`.

| Clause | Route now available | Conditional on | Reviewed as a whole? |
|---|---|---|---|
| tents are symmetric idempotents and commute | `M-005-commuting-tents.md` Theorems A, B: every closed Delta surface with three distinct vertices per triangle, **every vertex degree** (the even-degree hypothesis is gone) | (FUS) proved; symmetry `BE-gauge.md` section 2; 2-3 identity and orthogonality **computer-assisted for k <= 17** (`BE-gauge.md` section 6 for the 2-3 identity, orthogonality to k = 18; the M-005 note's own check reached 12); all k via skein Theorems B, C (MV, Chen, Wenzl) or `BE-specialisation.md` (Sears) | yes (M-005-r3), apart from the all-k inputs, reviewed in their own notes |
| P_T on `T_min` | Corollary E' | Q9 | yes (SKEIN-r4 for 8.8) |
| P_T on T_{2x1}, T_{2x2} | `singular-complexes.md` 3.5.5 with E' | Q3(c) | no |
| tent product: rank (k+1)^2 | `projector-identification.md` Prop. IV (product = E A(stack) E), then A(stack) = A(staircase) by Theorem B of `singular-complexes.md` (or TV92 1.4.A when both are triangulations), then the rank above | Q3(c), or Q3(b) | **no: assembled here** |
| gauge agreement | Prop. IV with Theorem I | as the line above | **no** |
| optional cases | computed: `results/m005_tents_blocked.json` has symmetry, idempotence, commutators and trace for both (25 and 16); exact idempotence at k = 4 in `results/m005_tents_exact_k4.json` | floating point | n/a |

**Not covered:** tents on `T_min`, T_{Lx x 1} (repeated vertices). The D-003 P_T is not a projector at odd-degree vertices (Theorem I needs its condition (b)).

**Options.** A: keep. **B (recommended):** tent idempotence and commutation `proved` (all k with Q13 = B; else computer-assisted, k <= 17, under Q2); rank and gauge agreement stay until Q14; then M-005 as a whole `proved`. C: everything now (I advise against: unreviewed assembly). Mark the optional cases computed in every option.

> `| M-005 (idempotence, commutation of tents) | proved | <date> | M-005-commuting-tents.md Thm A, B; BE-gauge.md s2; skein-normalisation.md Thm B, C (or BE-specialisation.md Thm B, O). Closed Delta surfaces, three distinct vertices per triangle. |`
> `| M-005 (optional extensions) | computed | <date> | results/m005_tents_blocked.json, results/m005_tents_exact_k4.json; results/lattice_tents_optional.json is the historical "not computed" record. |`

**Depends on:** Q13; Q9, Q3 and Q14 for the rank.

## Q7 (step 7). M-008: the four 6j identities

The earlier split (D proved, S and O cited, V numerical) is superseded: there is now a written proof of each part for every k.

| Part | Proof | Conditional on |
|---|---|---|
| (S) tetrahedral symmetry | `BE-gauge.md` section 2 (BE-GAUGE-r3) | nothing cited |
| (O) orthogonality | `BE-specialisation.md` section 5a, Theorem O (BE-SPEC-r2 accept); also skein Theorem B | Sears (or Masbaum-Vogel) |
| (V) special value, including its sign | `BE-specialisation.md` section 5a: special value (one-term sum) plus a symmetry | nothing cited |
| (D) D^2 | `M-008-sources-and-exact-check.md` section 3 (M-008-r1, r2 accept) | nothing cited |

The `M-008` note still says (S), (O), (V) are not proved for general k; that predates these proofs. The old sign mismatch with Dittrich-Geiller no longer matters, since (V) needs no source.

**Options.** A: keep. **B (recommended): `proved`.** C: (S), (V), (D) `proved`, (O) left (only if Q13 = C).

> `| M-008 | proved | <date> | (S) BE-gauge.md s2; (O), (V) BE-specialisation.md s5a (cites Sears, DLMF 17.9.14); (D) M-008-sources-and-exact-check.md s3. Exact check k <= 18: results/m008_exact.json. |`

**Depends on:** Q13.

## Q2 (step 8). May a computer-assisted certificate count as `proved`?

**Who still needs it.**

| Item | Needs a certificate as proof? |
|---|---|
| M-006 | **yes**: the statement is about specific legacy matrices, k = 3..12 |
| M-007 | no (Corollary E'); yes only if Q13 = C |
| M-005 tents | no under Q13 = B; yes for k <= 17 if Q13 = C |
| M-008, M-004 | no |

**Options.** A: keep certificates inside `numerically-supported`, with a sub-label "(exact certificate, k = a..b)". **B (recommended):** allow `proved (computer-assisted, k = a..b)` for finite statements. C: no special treatment.

> D-028 (option B): *"A finite statement may be `proved` when a note in Math/Proofs/ reduces it to a finite computation in exact or rigorous interval arithmetic; script, result with provenance and a negative control are committed; the note has passed adversarial review with the trusted base (arithmetic library, transcription of the formulae) named; and the range is part of the claim. Written `proved (computer-assisted, k = a..b)`; stated as Proposition; never extended beyond the range."*

**Depends on:** nothing.

## Q8 (step 8). M-006: the legacy operator

**Statement:** for k = 3..12, P_leg is not idempotent and H_leg has a negative eigenvalue and none in [-1e-8, 1e-8]. Certificate `results/legacy_certificate.json`, note `M-006-certificate.md` (M-006-r1 to r3, last **accept**).

**Conditional on:** python-flint 0.9.0 (arb, 192 bits); the transcription in `src/tvtorus/legacy_cert.py`; for object (A), the float64 matrix bytes recorded by SHA-256 (Q15 item 2); object (B), the real-arithmetic operator, has no platform condition.

**Options.** A: keep. **B (recommended under Q2 = B): `proved (computer-assisted, k = 3..12)`.** C: sub-label under Q2 = A.

> `| M-006 | proved (computer-assisted, k = 3..12) | <date> | Math/Proofs/M-006-certificate.md; results/legacy_certificate.json; reviews M-006-r1..r3. Trusted: python-flint 0.9.0, the transcription. (A) refers to the recorded float64 bytes. |`

**Depends on:** Q2.

## Q5 and Q6 (step 9). What the Lean files establish

**Q5, M-003 hypotheses H1, H2.** `SU2kFusionRules.lean` proves that the Lean `N` is the truncated Clebsch-Gordan rule, is associative, and is determined by unit, associativity and the spin-1/2 recursion. Conditional on: that this rule is the SU(2)_k fusion rule (cited; locators partial, `SU2k-fusion-identification.md`). Separately, skein Proposition 2(c) (draft) proves the Hom dimensions for the Temperley-Lieb category. **Recommend:** record "formally-checked relative to the truncated CG rule". M-003 stays `proved`.

> `| M-003 (H1, H2) | formally-checked relative to the truncated Clebsch-Gordan rule | <date> | Math/Proofs/SU2kFusionRules.lean. Identification with SU(2)_k multiplicities cited. |`

**Q6, torus model.** `TorusMap.lean` checks connected, triangular faces, chi = 0 for the four maps `Tmin`, `T11`, `T22`, `T32` only. Conditional on: the classification of surfaces for "is the torus" (now read: Putman, *The classification of surfaces*, Thm 4.12 and Lemma 4.10; Gallier-Xu Thm 1.2; `torus-model.md`). Larger lattices have no Lean map. **Recommend:** record exactly that.

> `| M-003 (torus model) | formally-checked: connected, triangular, chi = 0 for Tmin, T11, T22, T32; cited: that such a map is the torus | <date> | Math/Proofs/TorusMap.lean; torus-model.md. |`

**Depends on:** nothing.

## Q15 (step 10). The three residuals "proposed accepted residual (author to confirm)" (DEVIATIONS L-41, #41)

| # | What would be accepted | Conditional on | Recommendation |
|---|---|---|---|
| 1 | Eigenvalue enclosures treat only object (A), not the real-arithmetic operator (B); the two zero-amplitude Table III rows have no certifiable sign; enclosure widths are not optimal | `results/legacy_eig_certificate.json` | accept: M-006 itself is certified for both (A) and (B) |
| 2 | "(A) is exact for the recorded float64 bytes"; reproduced on platforms meeting the stated sin / square conditions (verified on glibc 2.39, NumPy 2.4.4 only); that your original platform gave the same bytes is not verified | `results/legacy_libm_check.json`, `M-006-certificate.md` condition (c) | accept, and keep the sentence wherever (A) is claimed |
| 3 | Lean-to-Python correspondence for the lattice tables stays syntactic, backed by generated checks (sizes <= 8) and a mirror test | `LatticeGeneralChecks.lean`, `tests/test_lean_lattice_general.py` | accept: no claim is made about Python beyond this |

If accepted, append a dated "confirmed by author" line under L-41. **Depends on:** nothing.

## Q16 (step 11). May the manuscript say "every k >= 2"?

D-026: "Claims are restricted to computed cases". D-023 forbids "phrasings that generalise beyond computed cases ... outside cited statements". The frozen test T-090 rejects "for all/every/any/arbitrary k". Every current manuscript statement is about k = 2..12.

**Options.** A: keep k = 2..12, mention the general result nowhere. **B (recommended, if M-010 is added):** amend D-023/D-026 so that a `proved` statement may be stated for its full range, phrased "Let $k\ge2$ be an integer" (T-090 stays unchanged). This phrasing would pass the test even without an amendment; it should not be used without one. C: change the frozen test (planning-only).

**Depends on:** Q9 option C.

## Q12 (step 12). X-001: `Observation` or conjecture

G-001 Q2 (2026-09-22): "Q2 - conjecture"; #42 (2026-12-19): "kept as a labelled conjecture". `manuscript/main.tex` still has `\begin{observation}[the six computed cases]\label{conj:x001}` and calls it "a numerically-supported observation". The `conjecture` environment already exists in `preamble.tex`. Class stays `numerically-supported`. The neighbouring sentence that (4,2,2) and (3,3,2) "ran out of memory" is also out of date: both were computed later (EVIDENCE_LOG, #21; results files `explore_x001_k4.json`, `x001_traces_*.json`, `m005_tents_blocked.json`).

**Options.** **A (recommended):** apply the ruling. B: keep `observation` and record a new ruling.

> Replace the environment by `\begin{conjecture}[integer gap, six computed cases]\label{conj:x001} ... \end{conjecture}`, keeping the statement; follow it with *"This is stated as a conjecture on the cases listed and not as a theorem; we did not find it in a search of the literature."*; change `Observation~\ref{conj:x001}` to `Conjecture~\ref{conj:x001}` (two places); delete the clause on running out of memory.

The ruling covers these cases only. A conjecture for all k and all lattices would be new wording and needs Q16-style permission.

**Depends on:** nothing.

## Q17 (step 13). Manuscript wording that becomes possible

Drafts only. Each still describes **k = 2..12** unless marked. New bibliography key `MV94` (G. Masbaum, P. Vogel, Pacific J. Math. 164 (1994) 361-381). After applying: `make_values.py` if macros change, `latexmk`, `chktex`, manuscript tests.

**W1, main result** (needs Q9 B or C). Replace "lies within the measured deviation ... exactly 1 ... not merely close to 1" by:

> `\begin{proposition}\label{prop:gap} For each $k=2,\dots,12$, $\operatorname{spec}(\Hmin)=\{0,1\}$, with multiplicities ${(k+1)}^2$ and $\binom{k+3}{3}-{(k+1)}^2$. \end{proposition}`
> `\begin{proof} $P_{T_{\min}}$ is a real symmetric idempotent of rank ${(k+1)}^2$: it differs by a diagonal $\pm1$ change of basis from the Turaev--Viro state sum of the cylinder, whose idempotence and trace follow from Temperley--Lieb recoupling theory, using the network formulae of~\cite{MV94}, and the braiding (\texttt{Math/Proofs/skein-normalisation.md}, \S8). Apply Lemma~\ref{lem:idempotent-gap}. \end{proof}`
> All-k variant (Q16 = B only): replace "For each $k=2,\dots,12$" by "Let $k\ge2$ be an integer. Then".

**W2, identification** (section 2, replacing "taken to realise ... not derived from first principles here (...)"):

> *"The Turaev--Viro state space of a triangulated surface $F$ is $C(F)/\ker\Phi_{\mathrm{id}_F}$, where $C(F)$ is freely generated by the admissible colourings~\cite[\S2.1, \S2.3]{TV92}. Up to a diagonal $\pm1$ change of basis, $P_T$ is the state sum of $T\times[0,1]$ (\texttt{Math/Proofs/projector-identification.md}, Theorem~I). For $L_x,L_y\ge3$ this is $\Phi_{\mathrm{id}_T}$, idempotent by~\cite[Thm.~1.4.A, Thm.~2.2.A]{TV92}; for $T_{\min}$ and the smaller lattices, which are not simplicial, see \texttt{Math/Proofs/singular-complexes.md}."*

The present citation "[TV92, Thm. 1.3.A, s2.3]" is for closed manifolds; 1.4.A and 2.2.A are the statements used for a cylinder.

**W3, ground-space dimension** (needs Q3 B):

> *"For the Turaev--Viro theory of~\cite[\S7]{TV92} at $q=e^{i\pi/(k+2)}$ the state space of the torus has dimension ${(k+1)}^2$ (\texttt{Math/Proofs/skein-normalisation.md}, \S8)."* Add "at each $k=2,\dots,12$" unless Q16 = B.

**W4, caveat (i):** delete the sentences saying the identification rests on idempotence, rank and one gauge check at k = 1; replace by W2 and keep "the mapping-class-group action is not computed".

**W5, tents** (needs Q10 B):

> `\begin{proposition}\label{prop:tents} On a closed $\Delta$-complex surface whose triangles have three distinct vertices, at each $k=2,\dots,12$, the $P_v$ are symmetric idempotents and commute pairwise. \end{proposition}` and, in the proof of Lemma~\ref{lem:commuting} and in the Conclusions, "checked numerically" becomes "proved in Proposition~\ref{prop:tents} and confirmed numerically".

Also touch, for consistency: Abstract ("to within numerical error, an exact idempotent"), Introduction ("observed ground-space dimension ... is consistent with"), Observation 1 (now a numerical check of proved facts for `T_min`).

## Q11 (step 13). The Frobenius-Schur sentence, redrafted

TV92 p. 888 shows that the signed weights and the tetrahedron phase are Turaev and Viro's own initial data: w_i = (sqrt -1)^{2i} [2i+1]^{1/2}, and the symbol (15) carries (sqrt -1)^{-2(i+j+k+l+m+n)}. So the sentence should present them as such, not as a correction of ours.

**Where:** section 2, "Projectors and Hamiltonians", after "... is \emph{not} a projector (...)".

> *"These signed weights and this phase are not an adjustment of ours: they are Turaev and Viro's initial data for $\mathrm{SU}{(2)}_k$~\cite[\S7, (15)--(16), p.~888]{TV92}, in which $w_i={(\sqrt{-1})}^{2i}{[2i+1]}^{1/2}$. They matter in comparing with Levin and Wen~\cite{LW05}, who take $v_j=\sqrt{d_j}>0$: a plaquette operator built with positive weights from the $6j$-derived $F$-symbols agrees with $P_v$ in modulus but is not idempotent on the lattices we tested."*

Conditional on: TV92 p. 888 (read, rendered page); the negative result on the three cases of `results/m005_lw_gauge_check.json` (T_{2x2} k = 2, 3; T_{3x2} k = 1); the reading of Levin-Wen Eq. (8) recorded in `M-005-commuting-tents.md` section 7.

**Options.** A: no sentence. **B (recommended):** the sentence above. C: also a caveat that P_v is not identified with Levin-Wen's B_p factor by factor.

**Depends on:** nothing.

---

## Dependency graph

```
Q13 (cited inputs) --> Q9 (M-007) --> Q16 (all-k wording) --> W1 all-k
                   --> Q3 (M-004) --> Q10 rank and gauge
                   --> Q10 tents (all k)
                   --> Q7 (M-008)
Q1 follow-up (replace FNWW, Chen) --> Q9, Q3, Q10 (MV route)
Q14 (re-review) --> Q10 rank
Q2 --> Q8 (M-006); fallback for Q9 and Q10 if Q13 = C
Q4, Q5, Q6, Q11, Q12, Q15: independent
```

## After you decide

1. Record policies as D-027, D-028, ... in plan/DECISIONS.md.
2. Add EVIDENCE_LOG rows in the D-013 form (`M-###: <old> -> <new>, evidence: <path/commit>`). Do not edit `Math/STATEMENTS.md` except for an explicitly authorised new row (Q9 C), with the manifest update.
3. Apply manuscript text, then build, `chktex`, manuscript tests; `sha256sum -c tests/FROZEN_MANIFEST.sha256`.
4. Release actions remain behind gate G-002.

Open issues that this brief does not settle: #39 (reviews), #40 (locators), #41 (residuals). Notes in `Math/Proofs/` whose status lines predate the merges are being synchronised separately; where they disagree with this brief, check the dates.

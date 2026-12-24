# Decision brief for issue #42: evidence-class and wording decisions only the author can make

Prepared 2026-12-19 against `main` at 33574f1 (PRs #26-#29, #31-#35 merged). **This file proposes; it changes no claim.** No evidence class, `Math/STATEMENTS.md`, `Math/EVIDENCE_LOG.md` row, or manuscript text has been altered. Every "Draft text" block below is a quotation to be pasted by the author (or by an agent on the author's instruction) after a decision.

Format follows plan/DECISIONS.md (numbered, rule quoted, then consequence) and D-013 (an evidence-log change is `M-###: <old> -> <new>, evidence: <path/commit>`; upgrades need the evidence named in Rule 7; downgrades also go to DEVIATIONS.md). Decision identifiers here are `Q1`-`Q12`, in the order of the checklist in #42. If an option is accepted, record it as a new `D-0xx` in plan/DECISIONS.md (the next free number is D-027).

## 0. Summary and suggested order

| Q | Item (issue / PR) | Statement | Today | Options in short | Depends on | Blocked or shifted by |
|---|---|---|---|---|---|---|
| Q1 | D-010: arXiv-only = Tier 1? (#18, #19, #24) | policy | open | A no / B yes if journal-ref or DOI matches / C yes, per source | none | #40 |
| Q2 | Certificate counts as `proved`? (#16, #20) | policy | open | A sub-label inside numerically-supported / B `proved` (computer-assisted) after review / C no label | none | #39 |
| Q3 | M-004 -> cited (#26) | M-004 | numerically-supported | A keep / B cited (whole chain) / C split: abstract dimension cited, identification stays | Q1 | #37, #40 |
| Q4 | Ambient space A1, A2 (#28) | M-004, M-005 input | numerically-supported | A keep / B A1, A2 cited, P_T identification stays | Q1 | #37, #39, #40 |
| Q5 | M-003 H1/H2 (#29) | M-003 input | cited (H1/H2) | A keep / B formally-checked relative to truncated CG | none | #40 |
| Q6 | Combinatorial torus (#27) | M-003 input | modelling choice | A keep / B formally-checked for connected, triangular, chi = 0 | none | #40 |
| Q7 | M-008 (#31) | M-008 | numerically-supported | A keep / B D2 proved, S and O cited, V stays / C B but S and O left | Q1, Q2 (D2: review) | #38, #39, #40, #19 comment |
| Q8 | M-006 (#32) | M-006 | numerically-supported | A keep / B computer-assisted `proved` / C certificate sub-label | Q2 | #39, #41 |
| Q9 | M-007 (#33) | M-007 | numerically-supported | A keep / B certificate sub-label k = 2..15 / C `proved` for k = 2..12 | Q2, Q8 | #37, #39 |
| Q10 | M-005 (#35) | M-005 | numerically-supported | A keep / B idempotence + commutation proved (k <= 12, computer-assisted) / C B plus all k conditional; optional clause | Q2, Q9, Q7 | #37, #38, #39 |
| Q11 | Frobenius-Schur sentence | manuscript | none | A none / B one sentence in section 2 / C sentence plus a caveat item | Q10 for wording of "proved" | #37 |
| Q12 | X-001 (#34) | X-001 | **decided 2026-12-19: labelled conjecture** | nothing to decide | - | - |

**Suggested order.** Decide the two policies first, because six items follow mechanically from them: **Q1, then Q2**. Then the items that need neither (Q5, Q6). Then Q4 and Q3 (both turn on Q1, and Q3 is only as strong as the unproved identification of P_T tracked in #37). Then Q7, Q8, Q9, Q10 (Q8 before Q9, since both use the Q2 policy; Q9 before Q10 because the rank statement of Q10 leans on M-004 and on the premise of M-007). Finally Q11 (its wording depends on how strong Q10 ends up).

**Nothing in this brief should be applied before the reviews in #39 are done** for any option that says `proved`. Rule 7: `proved` needs "a complete written proof ... in `Math/Proofs/` and has passed adversarial proof review (2A.4)". No review file exists for M-005, M-006, M-007, M-008 section 3, X-001 section 7 or ambient-space step 4 (Math/reviews/ holds only M-001, M-002, M-003, M-009 reviews).

### Rule text used throughout

HANDOFF.md, "Evidence classes (Rule 7, verbatim)":

> * `proved`: a complete written proof exists in `Math/Proofs/` and has passed adversarial proof review (2A.4). May be stated as Theorem, Lemma, or Proposition.
> * `formally-checked`: `proved`, and additionally checked in a proof assistant. May be stated as Theorem.
> * `cited`: established in a Tier 1 source, recorded with the exact theorem, equation, or page number, and with its hypotheses checked. May be stated with the citation.
> * `numerically-supported`: supported by verified computation only. May be stated only as Observation, Conjecture, or a numerical result with stated error bounds; **never** as a Theorem.
> * `heuristic`: a plausibility argument. May appear only as Remark or motivation.

plan/DECISIONS.md D-013: "math/STATEMENTS.md is frozen (targets). Evidence-class changes during implementation are recorded in `math/EVIDENCE_LOG.md` ... `M-###: <old> -> <new>, evidence: <path/commit>`. Upgrades require the evidence named in Rule 7; downgrades also go to DEVIATIONS.md with the wording change."

plan/DECISIONS.md D-010 (the clauses used below):

> "The arXiv version of a peer-reviewed paper counts as the Tier-1 source if its journal-ref/DOI matches the published version (record both)."
> "If the locator for M-004 cannot be pinned from a Tier-1 source: keep M-004 at `numerically-supported` ... and word the manuscript 'consistent with the Turaev-Viro state-space dimension (k+1)^2 (see [TV92, Rob95, BK10])' plus the numerical Observation -- never as a cited theorem. Same rule for M-008 (fall back to numerically-supported wording)."

plan/DECISIONS.md D-026 / D-023: claims are restricted to computed cases ("for k = 2, ..., 12"); "for all/every/any k" is forbidden outside cited statements (T-090). All manuscript drafts below respect that.

plan/GATES.md G-001 Q2 (already answered for X-001) and G-002 (any release): the manuscript text changed here would go to the G-002 bundle; no decision below is a release action.

Standing rules for agents (AGENT_BRIEF): do not upgrade a class or strengthen wording without the author; British English; only numbers from committed results (any number in a draft below is quoted from a committed note or JSON and should be wired through `scripts/make_values.py` as a `\val...` macro, not typed by hand, when applied).

---

## Q1. D-010: do arXiv-only sources count as Tier 1?

**Question.** Does a source known to the repository only as an arXiv preprint count as "Tier 1" for the `cited` class, for these sources: Turaev-Virelizier arXiv:1006.3501 (TV10), Dittrich-Geiller arXiv:1604.05195 (DG), Balsam-Kirillov arXiv:1004.1533 (BK10), Kirillov arXiv:1106.6033? Related sources in the notes: Mueger arXiv:math/0111205, Barrett-Westbury hep-th/9311155, Koenig-Kuperberg-Reichardt arXiv:1002.2816 (KKR10), Vidal arXiv:2108.13425.

**Rule text.** D-010 as quoted above: the arXiv version counts "if its journal-ref/DOI matches the published version (record both)". research/SOURCES.md already classes BK10 as "Tier 2, preprint only".

**Evidence on main.**

| Source | Where used | Journal status as recorded | READ |
|---|---|---|---|
| TV10 arXiv:1006.3501v5 | M-004 chain (Thm 11.1, 11.2, Lemma 11.3, Lemma 15.1, Thm 10.3, proof of Lemma 13.3), ambient-space Step 3 | no journal-ref on the arXiv page (M-004-sources.md; abstract page re-fetched for this brief, no journal-ref or DOI shown) | full text (M-004-sources.md) |
| Kirillov arXiv:1106.6033v1 | Eq. (4.1), Thm 5.1, Lemmas 5.3-5.4, Thm 3.9, Thm 7.3 | no journal-ref or DOI on the arXiv page (re-fetched) | read (ambient-space-sources.md; M-005 note) |
| BK10 arXiv:1004.1533v3 | Def. 4.1, Eq. (4.1)-(4.2), Thm 4.4(3)(4) | "preprint only" in research/SOURCES.md; no published version found in S-002 | read |
| DG arXiv:1604.05195 | M-008 (A3)-(A8), (3.9b), (3.9c); BE (3.9f) for M-005 | the arXiv abstract page shows DOI 10.1088/1367-2630/aa54e2 and no journal-ref field (cached page); manuscript/refs.bib already has it as `DG17`, New J. Phys. 19 (2017) 013003, same DOI. **The arXiv text has not been compared with the published text, so the matching condition of D-010 (and equation numbering) is unverified** | Appendix A read in full, (3.9a)-(3.9f) p. 16; (3.9e) and the third relation of (3.9b) did not reproduce under the PDF-extracted reading |
| Mueger math/0111205 | M-004 Thm 7.10, Cor 7.11, Thm 1.2 | published as J. Pure Appl. Algebra 180 (2003) 159-219 per M-004-sources.md; the published numbering was NOT checked | arXiv v1 only |
| Barrett-Westbury hep-th/9311155 | M-008 Prop. 5.2 | not recorded | Prop. 5.2 read |
| KKR10 arXiv:1002.2816 | ambient space Eq. (79)-(88) | refs.bib has an entry; journal match not recorded in the notes | read |
| Vidal arXiv:2108.13425 | X-001, section 6 | published as Phys. Rev. B 105, L041110 (refs.bib); the published version is NOT read (#40) | arXiv v2 only |

Weaknesses: only DG has a DOI on the arXiv page, and even there the published text has not been compared; TV10, Kirillov and BK10 have no recorded journal version; theorem numbers for Mueger and Vidal are arXiv-version numbers; the PDF extraction of DG garbled two relations (see Q7).

**Options.**

* **A. No.** arXiv-only means Tier 2. Consequence: Q3 (M-004), Q4 (A1, A2) and Q7 (S, O) cannot become `cited` on the sources named; the D-010 fall-back wording stays. Zero text change.
* **B. Yes, if D-010's own condition holds** (journal-ref or DOI recorded and matching), checked source by source. Consequence: DG (DOI exists; needs the one-time comparison), Mueger (published; needs the numbering check) qualify after small checks (#40); TV10, Kirillov, BK10 do not unless a journal version is found. This is the reading closest to the text of D-010.
* **C. Yes for all four arXiv sources named in #42**, as a named exception to D-010 (the author judges them standard and stable, TV10 being cited by the field and long public). Consequence: Q3, Q4, Q7 become available at once; the manuscript must say "arXiv version" next to each such citation so a referee sees the status.

**Draft text (D-010 amendment; to be added under D-010 in plan/DECISIONS.md if A is not chosen).**

> Option B: *"D-010 clarification (author decision, <date>). A source that exists only on arXiv is Tier 1 for the `cited` class if and only if its arXiv page gives a journal reference or DOI and the cited theorem/equation numbers were checked against that published version, both recorded in research/SOURCES.md. Sources without a published version stay Tier 2 and cannot support `cited`."*
>
> Option C: *"D-010 exception (author decision, <date>). Turaev-Virelizier arXiv:1006.3501, Dittrich-Geiller arXiv:1604.05195, Balsam-Kirillov arXiv:1004.1533 and Kirillov arXiv:1106.6033 are accepted as Tier 1 on the strength of the arXiv version (version numbers v5, v?, v3, v1 as read). Each manuscript citation to them is marked 'arXiv version'. Theorem numbers refer to those versions."*

Manuscript consequence under B or C: in manuscript/refs.bib the entry `TV10` currently reads `journal = {arXiv preprint}`; add `note = {arXiv version v5; theorem numbers as in that version}`. Every other manuscript sentence is decided in Q3, Q4, Q7.

**Dependencies.** Decides Q3, Q4, Q7 (S, O) at once; also the citations that Q10 uses for Kirillov Thm 5.1 and the BE conversion (DG (3.9f)).

**Pending work that may change this item.** #40 (read each source, check published numbering, Vidal's published PRB version, Mueger's published numbering, a modularity source for SU(2)_k). #38 (conversion from DG (3.9f) to the repository's gauge).

---

## Q2. May a computer-assisted certificate (exact or interval arithmetic) count as `proved`?

**Question.** For a finite statement (for example "for k = 3..12 ..."), is a committed certificate (exact arithmetic in Q(2cos(pi/(k+2))), or ball arithmetic at 192 bits) together with a written note describing its reductions a "complete written proof", so that after adversarial review the statement may be `proved` (computer-assisted)? Or is it recorded as an exact certificate inside `numerically-supported`?

**Rule text.** Rule 7 (above): `proved` = complete written proof in Math/Proofs/ that has passed adversarial proof review; `numerically-supported` = "supported by verified computation only ... never as a Theorem". Rule 7 does not mention computer-assisted proofs. Neither class is defined for a certificate; PR #32 says: "Under the HANDOFF classes this does not fit `proved` ... unless the author accepts a certificate-based proof; `numerically-supported` understates it." PR #33: a certificate "cannot be `proved`/`formally-checked` for general k, and the per-k certificate has not passed adversarial proof review."

**Evidence on main** (all committed, class unchanged):

* M-006: `results/legacy_certificate.json`, `Math/Proofs/M-006-certificate.md`, `src/tvtorus/legacy_cert.py`, `scripts/certify_legacy.py`, `tests/test_legacy_certificate.py`. Interval arithmetic (python-flint/arb, 192 bits), k = 3..12, certificates (A) for the float64 matrix bytes (SHA-256 recorded) and (B) for the real-arithmetic operator.
* M-007 premise: `results/pmin_exact_certificate.json`, `Math/Proofs/M-007-exact-certificate.md`, `src/tvtorus/exact_pmin.py`, `scripts/certify_pmin_exact.py`, `tests/test_exact_pmin.py`. Exact arithmetic, k = 2..15.
* M-008: `results/m008_exact.json`, `scripts/verify_m008_exact.py`, `tests/test_m008_exact.py`, exact for k = 1..18.
* M-005 local identities: `results/m005_local_identities_exact.json` (BE k <= 12, O k <= 18), `results/m005_tents_exact*.json`.

Weaknesses: python-flint/FLINT is trusted; the exact re-implementations are transcriptions of the repository formulae (cross-checked against the float code, not machine-verified); the symbolic square-root-freeness reduction of M-007 is asserted by code; none of these notes has been through adversarial review (#39 last bullet); none is formalised in Lean; each is per-k, not general-k. The certificates prove statements about the operators *as coded* (see #37 for whether those are the TV operators).

**Options.**

* **A. Keep inside `numerically-supported`, with a named sub-label** ("exact certificate" / "interval-arithmetic certificate"). Consequence: Rule 7 stays untouched; the manuscript may say "verified in exact arithmetic for each k = ...", as an Observation or numerical result, never as a Theorem. This is what PR #33 proposes for M-007 and is the least change.
* **B. Allow `proved (computer-assisted)`** once the note has passed adversarial review, for finite statements only (a stated k-range), with the verifying script, its SHA, and the trusted base (FLINT, transcription) named in the proof. Consequence: M-006, the premise of M-007, and the finite instances of M-008 and M-005 may then be stated as Proposition (not "Theorem", since Rule 7 reserves Theorem for `formally-checked`; the proposed text keeps "Proposition"). Requires the reviews of #39 first.
* **C. No special treatment**: numerically-supported only, no sub-label. Consequence: the certificates stay in the repository as supporting evidence, the manuscript says nothing new.

**Draft text (policy; to go into HANDOFF.md Rule 7 only if the author edits it, otherwise into plan/DECISIONS.md as D-027).**

> Option A, D-027: *"Evidence-class sub-label (author decision, <date>). A statement for which an exact-arithmetic or interval-arithmetic certificate is committed, with its method note and result file, remains `numerically-supported` and is recorded as `numerically-supported (exact certificate, k = a..b)`. The manuscript may state the certified range as a numerical result, never as a Theorem."*
>
> Option B, D-027: *"Computer-assisted proofs (author decision, <date>). A finite statement (explicit range of k) may be `proved` when (i) a written note in Math/Proofs/ reduces it to a finite computation in exact or rigorous interval arithmetic, (ii) the script, result file with provenance and a negative-control test are committed, (iii) the note has passed adversarial proof review under 2A.4 with the trusted base (the arithmetic library and the transcription of the formulae) named, and (iv) the range is stated in the claim. The class is written `proved (computer-assisted, k = a..b)` and may be stated as Proposition, not Theorem. It never extends to a k outside the certified range."*

**Dependencies.** Decides Q8 (M-006), Q9 (M-007), the finite parts of Q7 and Q10.

**Pending work that may change this item.** #39 (adversarial review of the certificate reductions, the precondition for B); #41 (E5, E_{k+1}, Table III values are not certified; the float64 matrix certificate depends on the platform libm); #38 (extending the exact checks beyond k = 12).

---

## Q3. M-004: numerically-supported -> cited (TV10 Thm 11.1-11.2 and Lemma 11.3; Mueger Thm 7.10)?

**Question.** Is the statement "dim H_TV(T^2) = (k+1)^2 for SU(2)_k with all spins" now `cited`, via the chain in Math/Proofs/M-004-sources.md? Frozen target (Math/STATEMENTS.md): `cited (TV92/Rob95/BK10 locators pinned in S-002)`; the target text says "Cited fact with reference; numerical confirmation reported as Observation".

**Rule text.** `cited` (Rule 7) needs a Tier 1 source, the exact locator, "and with its hypotheses checked". D-010 fall-back for M-004 (quoted in Q1).

**Evidence on main** (PR #26; Math/Proofs/M-004-sources.md; EVIDENCE_LOG addendum 2026-12-18, #18).

Chain (as recorded): (1) hypotheses of TV10 for C_k; (2) TV state space = |Sigma|_C, TV10 section 9.4; (3) TV10 Lemma 11.3 and Thm 11.2 (|T^2|_C has the dimension of tau_Z(C)(T^2), Lemma 15.1); (4) torus count, proof of Lemma 13.3, via "[Tu]", card Irr(Z(C)); (5) Mueger Thm 7.10: Z(C) = C boxtimes C-tilde for modular C, with Cor 7.11 for modularity; (6) card Irr = (k+1)^2. Numerics: `results/minimal_k2_12.json`, ker dim = (k+1)^2 for k = 2..12, test `tests/test_m004_dimension_chain.py`.

READ: TV10 full text (arXiv v5); Mueger Thm 1.2, 7.10, Cor 7.11 (arXiv v1 numbering); BK10 introduction. NOT READ: Turaev's book (used only through TV10's citations "By [Tu]"), Rob95 (paywalled), published Mueger numbering, any source that SU(2)_k is a modular spherical fusion category.

Known weaknesses (the notes' own list): (a) identification of the repository's P_T and 6j gauge with TV10's p(G,G) and the SU(2)_k fusion category is "standard but not checked from a source" (issue #37); (b) [Tu] locators missing; (c) Mueger numbering is arXiv v1; (d) the "hypotheses checked" clause of `cited` is not met for the modularity of SU(2)_k (no locator, #40); (e) D-010 status of TV10 (Q1).

**Options.**

* **A. Keep `numerically-supported`** (status quo; D-010 fall-back wording). No text change. Consequence: M-005 rank and M-007's rank claims stay at this class too.
* **B. `cited` for M-004 as stated**, now. Needs Q1 = B or C, and an explicit acceptance of gaps (a)-(d) as modelling inputs. I cannot recommend this while (a) and (d) are open: the `cited` clause "hypotheses checked" is the one not met.
* **C. Split in the log.** Record M-004(a), the abstract statement "the TV state space of the torus for the spherical fusion category C_k has dimension (k+1)^2", as `cited` (TV10 + Mueger, needing Q1 and the modularity locator of #40), and M-004(b), "the repository's `im P_T` is that state space", as `numerically-supported` (#37). STATEMENTS.md stays frozen; the split lives in EVIDENCE_LOG only. This is also what the notes of #28 recommend for the ambient-space input.

**Draft text.**

EVIDENCE_LOG row, option B:
> `| M-004 | cited | <date> (author decision, PR #26) | TV10 (arXiv:1006.3501v5) Thm 11.1, 11.2, Lemma 11.3, Lemma 15.1, Thm 10.3, proof of Lemma 13.3; Mueger (arXiv:math/0111205v1) Thm 7.10, Cor 7.11. Hypotheses: spherical fusion, dim C = D^2 > 0 (T-003). Accepted as inputs, not checked from a source: identification of P_T with p(G,G) (#37), modularity of SU(2)_k (#40), [Tu]. Numerics: results/minimal_k2_12.json, k = 2..12. Chain: Math/Proofs/M-004-sources.md. |`

EVIDENCE_LOG rows, option C:
> `| M-004(a) | cited | <date> | as above, for the abstract TV state space of the torus. |`
> `| M-004(b) | numerically-supported | <date> | im P_T = ker H_min has dimension (k+1)^2 for k = 2..12 (results/minimal_k2_12.json); identification with the cited operator open (#37). |`

Manuscript. Current text (section 3, "Ground-space dimension"): "... is consistent with the Turaev-Viro state-space dimension of the torus expected from TV = |RT|^2 for the modular SU(2)_k category [TV92, Rob95, BK10, TV10]". Intro sentence (line ~59): "the observed ground-space dimension (k+1)^2 is consistent with the Turaev-Viro state-space dimension of the torus (see [TV92, Rob95, BK10])".

> Option B/C(a) replacement: *"For the modular category SU(2)_k the Turaev-Viro state space of the torus has dimension (k+1)^2: it equals the number of simple objects of the Drinfeld centre, $\mathrm{SU}(2)_k \boxtimes \overline{\mathrm{SU}(2)_k}$, by \cite[Thm.~11.1, 11.2, Lemma~11.3]{TV10} and \cite[Thm.~7.10]{Mueger03}. We find $\dim\ker\Hmin=(k+1)^2$ at each computed $k=2,\dots,12$ (Table~\ref{tab:minimal}); that $\operatorname{im}P_{T_{\min}}$ is this state space is the identification discussed in \S\ref{sec:setup-caveats}(i)."* (new bib entry `Mueger03` needed; arXiv:math/0111205, JPAA 180 (2003); numbering to be checked per #40 before use.)
> Option A: no change.

**Dependencies.** Q1 (TV10 and Mueger as Tier 1), Q4 (the same sources), Q10 (rank of the tent product is "M-004's class").

**Pending work that may change this item.** #37 (identification P_T = p(G,G)), #40 (modularity source, Mueger published numbering, Turaev's book), #39 not directly.

---

## Q4. Ambient space (#28): record sub-claims A1 and A2 as cited; keep the P_T identification numerically-supported?

**Question.** Record (A1) "the ambient space on which the cylinder acts is the span of admissible edge colourings" and (A2) "the TV state space is the image (equivalently coimage) of that operator" as `cited`, with Step 4 (restriction to admissible labellings loses nothing) `proved` modulo the 6j triad property, while the identification of the repository's P_T with the cited operator stays `numerically-supported`?

**Rule text.** `cited` and Q1; Step 4 is the agent's own derivation, so for `proved` Rule 7 needs the review in #39.

**Evidence on main** (PR #28; Math/Proofs/ambient-space-sources.md; `tests/test_ambient_space.py`, 10 tests).

READ: BK10 Def. 4.1, Eq. (4.1)-(4.2), Thm 4.4(3)(4); Kirillov Eq. (4.1), Thm 5.1, Lemmas 5.3-5.4, Thm 3.9; KKR10 section 6.6 Eq. (79)-(80), 7.2 Eq. (84), 7.3 Eq. (86); TV10 sections 3.1 and 9.4; TV92 sections 2.1 (p. 870), 2.3 (p. 871) -- **TV92 text was obtained through WebFetch, a model-mediated extract, so those quotations are second-hand**; Levin-Wen Eq. (10)-(11) (limited). NOT READ: Turaev's book ch. VII; Barrett-Westbury 1996 (cited by BK10 for the coincidence of definitions); Robert 1995; a source that SU(2)_k is spherical fusion; TV92's applicability to one-vertex Delta-complexes.

Weaknesses: (i) Step 4 (vanishing of the D-003 amplitude on inadmissible labellings) is the agent's own derivation from the 6j triad condition plus a numerical test, unreviewed (#39 bullet 4); (ii) the conventions differ (KKR work on all labellings; TV92, BK10, Kirillov on admissible ones); (iii) the term-by-term identification of D-003 with the cited operator is not derived (#37); (iv) BK10 is Tier 2 (Q1).

**Options.**

* **A. Keep everything `numerically-supported`.** Text unchanged.
* **B. A1 and A2 `cited` (Q1 = B or C), Step 4 `proved` only after review in #39, identification stays `numerically-supported`.** Consequence: the manuscript can say that the ambient space is the admissible-labelling space "by [BK10, Def. 4.1; Kirillov, Thm 5.1]", which removes one unstated assumption from section 2; the weakness shifts openly to the identification.
* **C. B for A1 and A2 only; leave Step 4 as "derived here, numerically checked"** (no class), which avoids waiting for #39 and costs nothing in the manuscript.

**Draft text.**

EVIDENCE_LOG rows, option B (C omits the Step 4 row):
> `| M-004-ambient (A1) | cited | <date> (author decision, PR #28) | BK10 (arXiv:1004.1533v3) Def. 4.1, Eq. (4.1)-(4.2); Kirillov (arXiv:1106.6033v1) Eq. (4.1), Thm 5.1; KKR10 s7.2. Hypothesis: spherical fusion category, SU(2)_k over C with dim D^2 > 0. |`
> `| M-004-ambient (A2) | cited | <date> | BK10 Thm 4.4(3)(4) (Z_TV(N) = Im A_N); TV10 s9.4 (p(G,G) projector onto |G;Sigma|). |`
> `| M-004-ambient (Step 4) | proved (after review) | <date of review> | Math/Proofs/ambient-space-sources.md Step 4, test tests/test_ambient_space.py; review Math/reviews/ambient-r1.md. |`
> `| identification of P_T with the cited operator | numerically-supported | unchanged | #37. |`

Manuscript, in section 2 "Projectors and Hamiltonians" after "...taken to realise the TV state space ... [TV92, Thm. 1.3.A, s2.3];":
> *"The ambient space $\mathcal{H}_T$ is the span of admissible edge colourings, as in~\cite[Def.~4.1]{BK10} and~\cite[Eq.~(4.1), Thm.~5.1]{Kir11}; the state space is the image of the cylinder operator~\cite[Thm.~4.4]{BK10}. That our explicitly coded $P_T$ is that operator is not derived here; it is supported by the checks of \S\ref{sec:setup-caveats}(i)."* (new bib entry `Kir11`, arXiv:1106.6033.)

**Dependencies.** Q1; shares sources with Q3 and Q10.

**Pending work that may change this item.** #37 (the identification), #39 (Step 4), #40 (TV92 equations garbled, BW1996 and Turaev's book unread).

---

## Q5. M-003 H1/H2 (#29): formally checked relative to the standard truncated Clebsch-Gordan rule?

**Question.** Hypotheses H1 (N_{ab}^c = 1 iff (a,b,c) admissible) and H2 (total symmetry) of Math/Proofs/M-003.md are currently "cited: SU(2)_k fusion rules". May they be recorded as `formally-checked` *as statements about the Lean `N`, relative to the truncated CG rule*, with the identification of that rule with Hom dimensions in the SU(2)_k fusion category remaining `cited`?

**Rule text.** `formally-checked` = `proved` plus checked in a proof assistant, "May be stated as Theorem"; `cited` needs a Tier 1 locator. M-003 itself is `proved` (current class unchanged by either option).

**Evidence on main** (PR #29; Math/Proofs/SU2kFusionRules.lean, Math/Proofs/SU2k-fusion-identification.md). Lean (CI-built; `sorry` scan clean): `TruncatedCG` with `N k a b c = 1 <-> TruncatedCG`; unit, self-duality, Frobenius reciprocity; associativity of the fusion ring for all k (from `verlinde_all` and `S_ortho`); spin-1/2 recursion; uniqueness `fusion_unique`, `N_unique` (unit + associativity + spin-1/2 recursion determine N). NOT done: identification with Hom dimensions in the fusion category (no such category in Mathlib v4.15.0). Locators read: Kirillov-Ostrik math/0101219 section 6 (simple objects generated by V_1; no explicit CG equation) and Greiter-Haldane-Thomale arXiv:1905.09728 Eq. (64), (67) (a physics paper). No Tier 1 equation-numbered locator for the CG rule.

Weakness: "formally-checked relative to the standard truncated CG rule" is only as meaningful as the claim that this rule is the SU(2)_k fusion rule; the notes give no equation-numbered Tier 1 source for that (#40 bullet 2: candidates Bakalov-Kirillov, Di Francesco-Mathieu-Senechal).

**Options.**

* **A. Keep H1/H2 as `cited`.** No change.
* **B. Record H1/H2 `formally-checked` relative to the truncated CG rule; the categorical identification remains `cited`** (with the weak locator noted). M-003's class (`proved`) is unchanged, but its input list becomes more precise.

**Draft text.**

EVIDENCE_LOG row, option B:
> `| M-003 (H1, H2) | formally-checked relative to the truncated Clebsch-Gordan rule | <date> (author decision, PR #29) | Math/Proofs/SU2kFusionRules.lean: N = TruncatedCG (N_eq_one_iff), N total symmetric, unital, associative, uniqueness (fusion_unique); CI green. Identification of the rule with SU(2)_k fusion multiplicities stays cited (Math/Proofs/SU2k-fusion-identification.md; locators incomplete, #40). |`

Manuscript, option B; section 2, proof sketch of Proposition 1, after "...inserting the Verlinde formula ...":
> *"We use the fusion multiplicities $N_{ab}^c\in\{0,1\}$ given by the truncated Clebsch--Gordan rule; that this rule is the fusion rule of $\mathrm{SU}(2)_k$ is a cited input. That it is unital, self-dual and associative for every $k$, and is the only family with these properties and the spin-$\tfrac12$ recursion, is formalised in \texttt{Math/Proofs/SU2kFusionRules.lean}."*

**Dependencies.** None.

**Pending work that may change this item.** #40 (textbook source for the CG rule and its categorical identification). PR #29 is merged, so no Lean change is pending.

---

## Q6. Combinatorial torus statements (#27): formally checked, with "is the torus" staying cited?

**Question.** Record "connected, all faces triangles, chi = 0 (genus 1)" as `formally-checked` for the triangulations that have Lean definitions, and "the combinatorial map is the triangulated topological torus" as a cited input (classification of closed oriented surfaces)?

**Rule text.** `formally-checked`, `cited` as above.

**Evidence on main** (PR #27 and #30; Math/Proofs/TorusMap.lean, torus-model.md, LatticeGeneral.lean).
Proved: `monodromy_transitive`, `allFacesTriangles`, `face_orbit_iff`, `IsTorusMap` and `isTorusMap_iff : IsTorusMap T <-> IsTorus T` (no new hypothesis, "an honest restatement"), `genus_eq_one`; instances `Tmin_isTorusMap`, `T11_isTorusMap`, `T22_isTorusMap`, `T32_isTorusMap` with (V,E,F) = (1,3,2), (1,3,2), (4,12,8), (6,18,12). `LatticeGeneral.lean` (EVIDENCE_LOG 2026-12-19, #25): for all Lx, Ly the closed-form index construction equals the geometry-derived tables; the step from the Lean transcription to the Python code is syntactic (generated checks for sizes <= 4, Python mirror <= 7; #41 bullet 3). Orientation: by construction for maps, `bdry_ccw` for all Lx, Ly, `LatticeOriented` for T11, T22, T32. None of the maps is a strict simplicial complex (loops, multiple edges): they are Delta-complex triangulations.

Weaknesses: only four maps have a Lean `IsTorusMap` instance; the manuscript also computes T_{2x1}, T_{3x3}, T_{4x2}, T_{4x4} etc., which have no Lean map ("T_{2x1} and T_{3x3} appear in the Python code only", torus-model.md). Classification of surfaces and the map/surface dictionary: no theorem locators verified (#40 bullet 1: Mohar-Thomassen gave no theorem numbers, Hatcher blocked, Lando-Zvonkin inaccessible).

**Options.**

* **A. Keep as is.** The manuscript already says the model is "a modelling choice and is not proved" (Proposition 1).
* **B. State formal checking for connected, triangular, chi = 0 on T_min, T_{1x1}, T_{2x2}, T_{3x2}; keep "is the topological torus" cited and the other lattices outside the claim.** No class of an M-### changes (M-003 is already `proved`); it is a precision of what the Lean files contribute.

**Draft text.**

EVIDENCE_LOG row, option B:
> `| M-003 (torus model) | formally-checked for: connected, triangular faces, chi = 0 (IsTorusMap) on T_min, T_{1x1}, T_{2x2}, T_{3x2}; cited (classification of closed oriented surfaces; no theorem locator, #40): that the map is the topological torus | <date> (author decision, PR #27) | Math/Proofs/TorusMap.lean; Math/Proofs/torus-model.md. |`

Manuscript, end of the Proposition 1 paragraph on the lattice triangulations (replace "...that each map is a torus (V - E + F = 0 with (V,E,F) = (4,12,8) and (6,18,12))" by):
> *"... that each of these maps is connected, has triangular faces and satisfies $V-E+F=0$ with $(V,E,F)=(4,12,8)$ and $(6,18,12)$, i.e. is a combinatorial torus (\texttt{Math/Proofs/TorusMap.lean}); that a combinatorial torus is the triangulated topological torus is the classification of closed oriented surfaces, which we cite and do not formalise. The other lattices we compute ($T_{2\times1}$, $T_{3\times3}$ and larger) have no Lean model."*

**Dependencies.** None.

**Pending work that may change this item.** #40 (surface classification locator), #41 (Lean-to-Python syntactic correspondence is an accepted residual or to be acted on).

---

## Q7. M-008 (#31): D^2 -> proved after review; S and O -> cited if arXiv is Tier 1; the special value stays numerically-supported?

**Question.** Statement M-008 has four parts: (S) tetrahedral symmetry, (O) orthogonality, (V) the special value {a b c; 0 c b} = (-1)^{a+b+c}/sqrt(d_b d_c), (D) D^2 = (k+2)/(2 sin^2(pi/(k+2))). Proposed split: D `proved` (elementary proof, all k), S and O `cited` (Dittrich-Geiller), V unchanged.

**Rule text.** Rule 7, D-010 fall-back "Same rule for M-008 (fall back to numerically-supported wording)". Frozen target: `cited (KR89/CFS95 locators, S-002) + numerically-supported`.

**Evidence on main** (PR #31; Math/Proofs/M-008-sources-and-exact-check.md; `results/m008_exact.json`, `results/m008_dg_F_check_k5.json`).

* (D): proof in section 3 (geometric sum of roots of unity), 7 lines. **Unreviewed** (#39 bullet 2). Also stated in DG (A4) without derivation.
* (S), (O): DG (A3)-(A8) match the repository's conventions term by term; (3.9b) first two relations (tetrahedral symmetry) reproduce 784/784 at k = 5; (3.9c) reproduces (784 cases, 0 failures at 1e-12); the 6j-level (O) follows from (3.9c) and (A8). Secondary: Barrett-Westbury Prop. 5.2 (categorical normalisation, mapping not carried out); KKR10 Eq. (59) (unitary gauge, not claimed equal). TV92 equations garbled in extraction (structural locators only).
* (V): **no source with matching sign convention.** Exact verification for k = 1..18 only. Issue #19 comment of 2026-12-19: DG (3.9e) "as extracted from the PDF, disagrees in sign with their (A6)/(A8) in 16 of 56 cases at k = 5, and the third relation of (3.9b) did not reproduce under that reading" (288 of 784 failures). So the sign of (V) rests on the exact check alone.
* Exact verification (S), (O), (V), (D) over Q(2cos(pi/(k+2))) for every k = 1..18, with negative controls; per-k, not a general proof.
* NOT obtained: KR89, CFS95 (cited in the manuscript for these conventions at section 2, "Admissibility, the q-Racah 6j symbol, tetrahedral symmetry and orthogonality follow the standard conventions [KR89, CFS95]"); Kauffman-Lins not open; Reshetikhin-Kirillov 1988 not checked.

Weaknesses: DG is arXiv (Q1); the garbled (3.9e) and third relation of (3.9b) are unresolved and sit in the same appendix as the cited (3.9c); the Biedenharn-Elliott identity used by the M-005 proof is not part of M-008 (#38); the whole (S)/(O) cited status depends on the extraction of a PDF.

**Options.**

* **A. Keep M-008 `numerically-supported` as a whole**, with the exact verification recorded as an exact certificate (Q2 = A). Manuscript: the existing sentence "[KR89, CFS95], verified numerically" is rephrased to say that the verification is exact for k <= 18 (see draft), still citing KR89 and CFS95 as the (unread) conventions.
* **B. Split.** (D) `proved` after review (needs #39 bullet 2); (S), (O) `cited` if Q1 = B or C (and the DG published-version check); (V) stays `numerically-supported (exact certificate k <= 18)`. This is the PR's proposal. Consequence: M-008 as stated is a conjunction, so its class is the weakest part, `numerically-supported`; the log records the parts.
* **C. As B but leave (S), (O) at exact-certificate level** (do not rely on an arXiv source whose appendix extraction was partly unreproducible); only (D) is upgraded.

**Draft text.**

EVIDENCE_LOG rows, option B:
> `| M-008(D) | proved | <date after review> | Math/Proofs/M-008-sources-and-exact-check.md s3; review Math/reviews/M-008-r1.md; also DG (A4). |`
> `| M-008(S), M-008(O) | cited | <date> | Dittrich-Geiller arXiv:1604.05195 (A3)-(A8), (3.9b) relations 1-2, (3.9c) via (A8); matching hypotheses checked term by term; exact check k <= 18 (results/m008_exact.json). Barrett-Westbury hep-th/9311155 Prop. 5.2 as secondary. |`
> `| M-008(V) | numerically-supported (exact certificate, k = 1..18) | unchanged | no source with the repository's sign convention; DG (3.9e) did not reproduce in sign (16 of 56 at k = 5). |`

Manuscript. Current (section 2): "Admissibility, the $q$-Racah $6j$ symbol, tetrahedral symmetry and orthogonality follow the standard conventions~\cite{KR89,CFS95}, verified numerically to better than $\valTolProj$ (research/spikes, archived with the code)."

> Option B replacement: *"The $q$-Racah $6j$ symbol is as in~\cite[(A6)--(A7)]{DG17}; tetrahedral symmetry and orthogonality are~\cite[(3.9b), (3.9c)]{DG17} with their $F$-symbols~(A8). The value $D^2=(k+2)/(2\sin^2(\pi/(k+2)))$ follows from a geometric sum (\texttt{Math/Proofs/M-008-sources-and-exact-check.md}, \S3). The special value $\{a\,b\,c;\,0\,c\,b\}=(-1)^{a+b+c}/\sqrt{d_bd_c}$, including its sign, we verified exactly in $\mathbb{Q}(2\cos\frac{\pi}{k+2})$ for $k=1,\dots,18$; we know of no source stating it in this convention."*
> Option A/C replacement: *"Admissibility and the $q$-Racah $6j$ symbol follow the conventions of~\cite{DG17} (their (A6)--(A8)); tetrahedral symmetry, orthogonality, the special value $\{a\,b\,c;\,0\,c\,b\}$ and the value of $D^2$ were verified exactly in $\mathbb{Q}(2\cos\frac{\pi}{k+2})$ for each $k=1,\dots,18$, beyond the float tolerance $\valTolProj$."* (`DG17` is the existing bibliography key; equation numbers must be checked against the published version first. Keep or drop `KR89, CFS95` at the author's choice: they are unobtained.)

**Dependencies.** Q1 (DG); Q2 for the exact-certificate label; the BE identity needed by Q10 is separate (#38).

**Pending work that may change this item.** #39 (review of D proof), #38 (BE conversion from DG (3.9f); same appendix), #40 (KR89, CFS95, TV92 equations), #19 comment (sign of the special value: needs a source or a proof).

---

## Q8. M-006 (#32): computer-assisted proof for k = 3..12?

**Question.** M-006 (frozen): for k = 3..12, P_leg is not idempotent (max|P^2 - P| >= 1) and H_leg has a negative eigenvalue and no eigenvalue in [-1e-8, 1e-8]. May this be recorded as a computer-assisted proof (interval arithmetic)?

**Rule text.** Rule 7 and Q2. Frozen target: `numerically-supported`. Manuscript wording target: "Erratum statement E1 (numerical)".

**Evidence on main** (PR #32; Math/Proofs/M-006-certificate.md; `results/legacy_certificate.json`; `src/tvtorus/legacy_cert.py`; `tests/test_legacy_certificate.py`).

Certified for k = 3..12, for both (A) the float64 matrix (bytes by SHA-256) and (B) the real-arithmetic operator, arb at 192 bits: a rigorous entry of P^2 - P of modulus >= 5.92 (k = 3) .. 254.76 (k = 12) (mirrored; raw 3.80 .. 142.41); a rigorous negative upper bound of lambda_min (Rayleigh witness), -2.44 (k = 3) .. -54.87 (k = 12); certified lower bound of min|E| between 3.8e-4 (k = 10) and 2.6e-2 (k = 4), hence > 1e-8 (norm-based, conservative). The raw formula is rigorously non-symmetric (0.973 .. 3.744).

Weaknesses: (A) holds for the matrix bytes of the recording platform (a different libm could round `sin` differently; the SHA-256 lets a reader check); (B) sets [k+2] = 0 exactly in the 6j numerators; the port of the legacy code is a transcription; not certified: E5, E_{k+1}, Table III values (#41); the certified min|E| is not the manuscript's `valLegacyMinAbsE`; note unreviewed (#39 bullet 5).

**Options.**

* **A. Keep `numerically-supported`, no label.** Text unchanged.
* **B. `proved (computer-assisted, k = 3..12)`** under Q2 = B, after the review of #39. The statement as frozen is finite, so the certificate proves it as stated for object (B), and for (A) conditional on the stated bytes. Manuscript states it as Proposition.
* **C. Sub-label `numerically-supported (interval-arithmetic certificate, k = 3..12)`** under Q2 = A. Manuscript says "rigorously verified in interval arithmetic" without Proposition.

**Draft text.**

EVIDENCE_LOG row:
> Option B: `| M-006 | proved (computer-assisted, k = 3..12) | <date> (author decision, PR #32) | Math/Proofs/M-006-certificate.md; results/legacy_certificate.json; review Math/reviews/M-006-r1.md. Trusted: python-flint 0.9.0 (arb), the transcription src/tvtorus/legacy_cert.py. (A) is exact for the float64 matrix with the recorded SHA-256; (B) for the real operator. Not covered: E5, E_{k+1}, Table III (#41). |`
> Option C: `| M-006 | numerically-supported (interval-arithmetic certificate, k = 3..12) | <date> | as above. |`

Manuscript, section 4 E1, after "...no eigenvalue in $[-\valTolNearZero,\valTolNearZero]$, so it has no zero modes at all (Table~\ref{tab:legacy});" add:
> Option B: *"These three facts are certified in interval arithmetic (192 bits) for each $k=3,\dots,12$, both for the matrix returned by the released code and for the real-arithmetic operator its formulae define: $\|P_{\mathrm{leg}}^2-P_{\mathrm{leg}}\|_{\max}\ge\valLegacyCertIdemMin$, $\lambda_{\min}(H_{\mathrm{leg}})\le\valLegacyCertLamMax<0$, and $\min|E|\ge\valLegacyCertMinAbsE$ (\texttt{Math/Proofs/M-006-certificate.md}); the matrix-level statement refers to the matrix bytes recorded by SHA-256 there."* (Macros are new and to be generated from `results/legacy_certificate.json` by scripts/make_values.py; none to be typed by hand.)
> Option C: the same sentence without "Proposition" status: *"We have also verified these facts rigorously in interval arithmetic for each ... ."*

**Dependencies.** Q2.

**Pending work that may change this item.** #39 (certificate reductions reviewed), #41 (E5, Table III, min|E| bound, libm dependence).

---

## Q9. M-007 (#33): exact certificate for k = 2..15?

**Question.** M-007 (frozen): for k = 2..12, spec(H_min) = {0 (mult (k+1)^2), 1 (mult C(k+3,3) - (k+1)^2)}, hence gap exactly 1. Current log: "numerically-supported (k=2..12), with M-001 giving exactness once P is a projector". May the log record the premise "P_{T_min} is a symmetric idempotent of rank (k+1)^2" as an exact certificate for k = 2..15?

**Rule text.** Rule 7, Q2; M-001 is `proved` and Lean-checked (`Lemma1IdempotentGap.lean`).

**Evidence on main** (PR #33; Math/Proofs/M-007-exact-certificate.md; `results/pmin_exact_certificate.json`; `src/tvtorus/exact_pmin.py`; `tests/test_exact_pmin.py`). For each k = 2..15: with P = S R S in K = Q(2cos(pi/(k+2))), R = R^T, R W R = R, tr(RW) = (k+1)^2 as identities in K, hence P^2 = P and rank P = (k+1)^2; negative control (perturbing one entry fails), cross-check against the float64 projector for k <= 8, R fingerprinted by SHA-256. With M-001 the gap is exactly 1 and the multiplicities follow from N = C(k+3,3).

Weaknesses (the note's own section 5): not a general-k proof; certifies the D-003 formula *as coded*, not that it is the TV amplitude (#37 and M-004/M-005 content); the square-root-freeness of section 2 is asserted by code (hand-checkable); not adversarially reviewed (#39 bullet 5); no Lean.

**Options.**

* **A. Keep.** Log unchanged; the manuscript Main Result (numerical + Lemma 1) unchanged.
* **B. Sub-label** `numerically-supported (exact certificate for the premise, k = 2..15)`; manuscript says "verified in exact arithmetic", range k = 2..15 is wider than the statement's k = 2..12 (so the extra k = 13..15 is mentioned only as an observation).
* **C. `proved (computer-assisted, k = 2..12)`** (Q2 = B and #39 review): M-001 (Lean) + certificate gives spec(H_min) exactly, so the Main Result may be stated as a Proposition for each k = 2..12 *for the operator defined by the D-003 formula*; the identification with the TV state space remains the numerically-supported/cited-axiom input of section 3 (#37).

**Draft text.**

EVIDENCE_LOG row:
> Option B: `| M-007 | numerically-supported (exact certificate for the premise, k = 2..15) | <date> (author decision, PR #33) | results/pmin_exact_certificate.json; Math/Proofs/M-007-exact-certificate.md; with M-001 (Lean), spec(H_min) = {0, 1} exactly with multiplicities (k+1)^2 and C(k+3,3) - (k+1)^2 for each certified k. Operator as coded (D-003); identification with TV: #37. |`
> Option C: `| M-007 | proved (computer-assisted, k = 2..12) | <date> | as above, plus review Math/reviews/M-007-r1.md. |`

Manuscript, "Main result" paragraph (current: "For each computed k = 2,...,12, spec(H_min) lies within the measured deviation \valMaxDevSpec of the set {0,1}, with multiplicities ... P_{T_min} is taken to be the TV cylinder amplitude, an idempotent by the TV gluing axioms (confirmed numerically to \valMaxIdemErrAll ...); given that, Lemma 1 makes the gap exactly 1 ..."):
> Option B: insert after the parenthesis "(confirmed numerically ...)": *"; in addition, for each $k=2,\dots,15$ we verified in exact arithmetic over $\mathbb{Q}(2\cos\frac{\pi}{k+2})$ that the matrix $P_{T_{\min}}$ defined by our formula is symmetric and idempotent of rank ${(k+1)}^2$ (\texttt{Math/Proofs/M-007-exact-certificate.md}), so that Lemma~\ref{lem:idempotent-gap} applies with no floating-point tolerance to the matrix as defined."*
> Option C: replace "lies within the measured deviation ... of the set $\{0,1\}$" by *"equals $\{0,1\}$"* with the sentence above, plus "(Proposition, computer-assisted)", and state it as `\begin{proposition}`. Do not extend to k outside 2..12 in the statement.

**Dependencies.** Q2, Q8 (same policy), and Q10 (the rank premise); M-004 for the TV meaning of "rank (k+1)^2".

**Pending work that may change this item.** #37 (identification; "blocks the rank (k+1)^2 claims in #16, #17, #18 and #24"), #39 (review of the reductions).

---

## Q10. M-005 (#35): idempotence and commutation proved (computer-assisted for k <= 12) after review; drop or mark computed the optional-extensions clause?

**Question.** (i) M-005 (frozen) is a numerical statement on T_min, T_{2x1}, T_{2x2}, T_{3x3}. May the finding "the D-004 tent projectors are symmetric idempotents and commute on every closed Delta-complex surface in which every vertex has even degree" (draft Theorems A, B) be recorded as `proved` for k <= 12 (computer-assisted) and for all k as "cited + proved" conditional on the cited form of the BE identity? (ii) Rank (k+1)^2 stays at M-004's class. (iii) What to do with the clause "(Optional extensions T_{2x2} k=4, T_{3x2} k=3 per D-006.)"?

**Rule text.** Rule 7, Q2, D-006 ("Optional ... Never report a spectral number for these cases without the full invariant checks"; `--mark-not-computed`).

**Evidence on main** (PR #35; Math/Proofs/M-005-commuting-tents.md, **self-labelled DRAFT, not adversarially reviewed**).

* Proof: sections 1-5 reduce Theorem A (single-label tents form a representation of the fusion algebra, so P_v is idempotent) and Theorem B (commutation, including multi-edge adjacency) to four local identities: tetrahedral symmetry, the 2-3 identity (Biedenharn-Elliott, BE), the bubble identity (orthogonality, O) and the fusion-dimension identity. Verified exactly in Q(2cos(pi/(k+2))): BE for every label tuple k <= 12 (5,770,583 instances at k = 12; `results/m005_local_identities_exact.json`), O for k <= 18. So for k <= 12 the argument is a complete computer-assisted proof; for k > 12 it is conditional on DG (3.9f) p. 16, "conversion from that form to the repository's 6j normalisation is not written out" (#38) and on a Lemma S (exhaustive mod-4 check).
* Operators exactly: T_{2x2} k <= 3 (idempotence also k = 4), T_{3x2} k <= 2, T_{3x3} k = 1 (`results/m005_tents_exact*.json`); floating point: `results/m005_tents_blocked*.json` (T_{2x2} k = 2..5, T_{3x2} k = 2, 3, T_{4x2} k = 2, T_{3x3} k = 1, 2, T_{4x4} k = 1), staircase `results/m005_staircase_fast*.json`, `m005_staircase_rows.json` (row sample, not the full matrix).
* Outside the proof: odd-degree vertices (H2: "take the real part" is an extra step); rank (section 6: needs M-004 and the identification Pi = Z(T x I), "TV invariance relative to the boundary (not verified here)"); where an error would hide: Lemma A(iii) and the face bookkeeping (section 9 item 4).
* The note's own "Open points for the reviewer" (section 9): 4 items.

Optional extensions clause: results/lattice_tents_optional.json records `computed: false` for T_{2x2} k = 4 and T_{3x2} k = 3 (EVIDENCE_LOG M-005: "not computed (out of memory ...)"), yet PR #35 computed T_{2x2} k = 4 (block-local tents, `results/m005_tents_blocked.json`: "T_{2x2} k=2..4"; exact idempotence at k = 4: `results/m005_tents_exact_k4.json`, dense class-wise commutators not run) and T_{3x2} k = 3 (T_{3x2} k = 2,3). Whether these runs satisfy D-006's "full invariant checks" for those two cases (symmetry, idempotence, commutation, trace) should be confirmed by whoever applies option C below; the note does not record it case by case.

Weaknesses: this is the unreviewed proof, and the first draft's Levin-Wen identification was found false (Q11); the BE conversion (#38); the identification with the TV cylinder operator (#37).

**Options.**

* **A. Keep `numerically-supported`.** Text unchanged.
* **B. Idempotence and commutation: `proved (computer-assisted, k <= 12)`** for all closed Delta-complex surfaces with even vertex degrees and distinct triangle vertices, after the #39 review (Q2 = B). Rank stays `numerically-supported` (or Q3's class). The "(Optional extensions ...)" clause is marked computed for the cases verified (see above), citing the JSON files.
* **C. As B, plus "for all k: `proved` conditional on the cited BE form"**, recorded as `cited + proved`. Needs Q1 for DG and #38 (conversion written out). I do not recommend recording the all-k statement before #38.
* **D. Only drop** the optional-extensions clause (restate M-005's computed set as in the log) without any upgrade.

**Draft text.**

EVIDENCE_LOG rows:
> Option B: `| M-005 (idempotence, commutation) | proved (computer-assisted, k <= 12) | <date after review> (author decision, PR #35) | Math/Proofs/M-005-commuting-tents.md Thm A, B; local identities exact (results/m005_local_identities_exact.json: BE k <= 12, O k <= 18); operators exact for T_{2x2} k <= 3 (idempotence k = 4), T_{3x2} k <= 2, T_{3x3} k = 1. Hypotheses: closed Delta-complex surface, three distinct vertices per triangle, even vertex degrees. Review Math/reviews/M-005-r1.md. |`
> `| M-005 (rank (k+1)^2) | = class of M-004 (Q3) | unchanged | needs identification of the tent product with Z(T x I) (#37). |`
> Option C adds: `| M-005 (all k) | cited + proved, conditional | <date> | as B, with BE for k > 12 from Dittrich-Geiller arXiv:1604.05195 (3.9f) p. 16 after the conversion of #38. |`
> Optional extensions (B, C, D): *"M-005 `(Optional extensions T_{2x2} k=4, T_{3x2} k=3 per D-006.)`: computed, `results/m005_tents_blocked.json`, `results/m005_tents_exact_k4.json` (idempotence exact; class-wise commutators not run, covered by the proof); `results/lattice_tents_optional.json` is superseded for these two cases."*

Manuscript. Observation 1 (section 3) currently: "For H_min at each computed k = 2,...,12, and for H_loc (or I - P_T) on every lattice we computed, the corresponding operator P is a symmetric idempotent of rank (k+1)^2 to within ... Tables ... On T_{2x2}, k = 1 the staircase projector and the product of TV-normalised tent projectors agree up to a diagonal +-1 change of basis". Caveat (i) says the commutation of P_v is "checked numerically" (also Lemma 2 paragraph and Conclusions: "checked numerically on every case reported here").

> Option B, new Proposition after Observation 1: *"\begin{proposition}\label{prop:tents} Let $T$ be a closed $\Delta$-complex surface whose triangles have three distinct vertices and whose vertices all have even degree (every $T_{L_x\times L_y}$ with $L_x,L_y\ge2$ qualifies). For $k\le12$ the tent operators $P_v$ are symmetric idempotents and pairwise commute. \end{proposition} \begin{proof}[Computer-assisted proof] The statement reduces (\texttt{Math/Proofs/M-005-commuting-tents.md}, \S\S1--5) to four local identities of the $6j$ symbols (tetrahedral symmetry, the Biedenharn--Elliott identity, orthogonality and a fusion-dimension identity), each verified in exact arithmetic over $\mathbb{Q}(2\cos\frac{\pi}{k+2})$ for $k\le12$ (\texttt{results/m005\_local\_identities\_exact.json}). \end{proof} Lemma~\ref{lem:commuting} therefore applies to these $P_v$ for $k\le 12$; the rank ${(k+1)}^2$ of $\prod_vP_v$ remains the numerically-supported statement of Observation~\ref{obs:idempotent}."*
> Edit "checked numerically" in Conclusions to "checked numerically and, for $k\le12$, proved (Proposition~\ref{prop:tents})".
> Option C adds a sentence: *"For $k>12$ the same argument holds provided the Biedenharn--Elliott identity holds in our normalisation, which we have derived from~\cite[(3.9f)]{DG17} only in the cited form."* (only after #38).

**Dependencies.** Q2 (policy), Q9 (premise of rank), Q7 (O and S used), Q3 (rank), Q1 (DG for BE). Affects Q11 (how the FS sentence refers to the proof).

**Pending work that may change this item.** #38 (BE in the repository's gauge, k > 12), #37 (identification and the rank), #39 (review; the note itself lists where an error would hide).

---

## Q11. Manuscript: add a sentence on the Frobenius-Schur correction?

**Question.** Add a sentence stating that the tent is the Levin-Wen plaquette operator only with the TV phases and weights, i.e. the naive Levin-Wen operator built from the SU(2)_k 6j data without the Frobenius-Schur twist is not a projector?

**Rule text.** Rule 7 and D-023 (wording limits, British English). D-010: "For LW05, the Frobenius-Schur/half-integer caveat is handled by citing LLB21 or KKR10 alongside" (the manuscript does so already at the intro and Lemma 2 citations `[LW05, KKR10]`).

**Evidence on main** (PR #35; M-005 note section 7, `scripts/m005_lw_gauge_check.py`, `results/m005_lw_gauge_check.json`; M-005 section 1). Levin-Wen cond-mat/0404617 Eq. (8) takes v_i = sqrt(d_i) real; SU(2)_k has v_j^2 = (-1)^{2j} d_j (DG (A3)). Building the six-F-symbol operator B_p^s of LW Eq. (13) from DG's F (A8) gives entries equal in modulus to D-004's (<= 6.7e-16), but for degree 6 the signs cancel and the result is exactly the negative-control operator of T-038 (max difference 0.0 in the JSON), which is not idempotent: idempotence error 0.4999999999999994 for T_{2x2} k = 2, 0.9999999999999993 for T_{3x2} k = 1, 0.7236067977499789 for T_{2x2} k = 3 (committed JSON), whereas D-004's P_v has 1.1e-15, 6.7e-16, 3.1e-16. The sign ratio takes both values in near equal numbers and a diagonal +-1 gauge cannot fix a non-idempotent operator. The note says a factor-by-factor identification "needs an FS-corrected F; it is not needed for any statement above and is not carried out." The first draft's Levin-Wen identification (Identification I) was therefore false.

**Where it goes in manuscript/main.tex.** Section 2 ("Setup"), paragraph "Projectors and Hamiltonians", lines ~136-146: this paragraph already says that $P_v$ is built with $w_j^2=(-1)^{2j}d_j$ ("the sign is the Frobenius-Schur indicator of spin j") and the TV phase $i^{-2\sum_e j_e}$, and that "a construction with the same 6j data but positive weights and no TV phase is *not* a projector". The new sentence belongs immediately after that sentence (before "We define"), because the next sentence says "following the commuting-projector Hamiltonian construction of [LW05, KKR10]", which the new sentence qualifies. A second possible place is the scope-and-caveats list (section 2, `sec:setup-caveats`), as item (v), if the author prefers a caveat to a main-text remark.

**Options.**

* **A. No sentence.** The existing text already states the FS sign and the non-projector negative control; the finding is in the repository only.
* **B. One sentence in the "Projectors and Hamiltonians" paragraph** (draft 1 or 2).
* **C. Sentence plus a caveat item** (v) in `sec:setup-caveats` listing that the identification with Levin-Wen's $B_p$ is therefore not a direct one.

**Draft sentences (British English).**

> Candidate 1 (state the fact, cite the data): *"The vertex projector $P_v$ is the Levin--Wen plaquette operator of~\cite{LW05} only once the Frobenius--Schur twist of the half-integer spins is included: Levin and Wen take $v_j=\sqrt{d_j}$ real, whereas here $v_j^2={(-1)}^{2j}d_j$, and a plaquette operator assembled from the $6j$-derived $F$-symbols with real positive weights agrees with $P_v$ in modulus but is not idempotent (idempotence error $\valLWIdemErrA$ on $T_{2\times2}$ at $k=2$, $\valLWIdemErrB$ on $T_{3\times2}$ at $k=1$; \texttt{results/m005\_lw\_gauge\_check.json}); the Turaev--Viro phase and the signed weights are what restore it."*
>
> Candidate 2 (shorter, cautious): *"We stress that the Levin--Wen construction~\cite{LW05} must be read with the Frobenius--Schur sign for half-integer spins: with the positive weights $\sqrt{d_j}$ and the unmodified $6j$ data it yields a non-idempotent operator on the lattices tested, which is why $P_v$ carries the Turaev--Viro phases and the signed weights $w_j^2={(-1)}^{2j}d_j$; we do not derive $P_v$ from the plaquette operator term by term."*
>
> Caveat (v), option C: *"(v) We do not identify $P_v$ with the Levin--Wen operator factor by factor; the naive identification fails by the Frobenius--Schur sign, and the idempotence and commutation of $P_v$ are established directly (Observation~\ref{obs:idempotent}, and Proposition~\ref{prop:tents} if adopted)."*

The macros `\valLWIdemErrA`, `\valLWIdemErrB` are not yet defined; they would come from `results/m005_lw_gauge_check.json` via scripts/make_values.py (values 0.4999999999999994 and 0.9999999999999993 in the committed file; do not hand-type). The wording uses no class stronger than the one the manuscript already uses (it states a computed negative result and cites the committed script). It cites "Observation 1" rather than "Proposition" so it is valid under either Q10 outcome.

**Dependencies.** Q10 (whether "Proposition" may be cited), Q1 not needed.

**Pending work that may change this item.** #37 (a derivation with FS-corrected F would replace "we do not derive").

---

## Q12. X-001 (#34): kept as a labelled conjecture (decided 2026-12-19)

Decided; nothing to do here. Recorded: G-001 Q2 ruling of 2026-09-22 (EVIDENCE_LOG: "stated as a Conjecture in the manuscript") and the 2026-12-19 decision "kept as a labelled conjecture". The evidence class stays `numerically-supported`; the new single-flux count (Math/Proofs/X-001.md section 7, `X001FluxCount.lean`) is a separate formally-checked statement that is not a manuscript claim. One housekeeping point for the author: the manuscript still labels the six-case statement `\begin{observation}[the six computed cases]\label{conj:x001}` and the text says it is "reported only as a numerically-supported observation ... never as a general theorem"; if the decision was meant to change the environment to `conjecture` with the 17 cases now verified (EVIDENCE_LOG, #21), that is a separate manuscript edit, not drafted here because the decision text of 2026-12-19 does not specify the wording.

---

## Appendix A. Dependency graph

```
Q1 (arXiv Tier 1) --> Q3 (M-004)      --> Q10 rank
                  --> Q4 (A1, A2)
                  --> Q7 (S, O)       --> Q10 (S, O, BE source)
                  --> Q10 all-k (DG 3.9f)
Q2 (certificate)  --> Q8 (M-006)
                  --> Q9 (M-007)      --> Q10 rank premise
                  --> Q7 (finite parts)
                  --> Q10 (k <= 12)
Q5, Q6: independent
Q10 --> Q11 (wording)
```

## Appendix B. What is pending elsewhere, per issue

| Issue | Content | Items it may change |
|---|---|---|
| #37 | identify P_T and P_v with the TV cylinder operator (D-003/D-004, FS phases) | Q3, Q4, Q9, Q10, Q11 |
| #38 | BE identity in the repository gauge, k > 12 | Q7 (same appendix as S, O), Q10 |
| #39 | adversarial reviews: M-005, M-008 s3, X-001 s7, ambient Step 4, M-006/M-007 certificates | every `proved` option: Q2 B, Q4 B, Q7 B, Q8 B, Q9 C, Q10 B |
| #40 | source locators not read: surface classification, CG rule, modularity of SU(2)_k, Mueger numbering, Turaev's book, TV92 equations, Vidal published version, Rob95/KR89/CFS95 | Q1, Q3, Q4, Q5, Q6, Q7 |
| #41 | E5/E_{k+1}/Table III uncertified; libm dependence of certificate (A); Lean-to-Python syntactic step | Q6, Q8 |
| #19 comment | sign of the special value (V) has no matching source | Q7 |

## Appendix C. Checklist of the mechanical steps after a decision

1. Record the decision as `D-027...` in plan/DECISIONS.md (policies Q1, Q2) or in the item's EVIDENCE_LOG row (D-013 format).
2. Copy the chosen EVIDENCE_LOG row into `Math/EVIDENCE_LOG.md` (the table; do not edit `Math/STATEMENTS.md`).
3. Apply the chosen manuscript text; add new `\val...` macros only through `scripts/make_values.py` from `results/*.json`; add bibliography entries; run `cd manuscript && latexmk -pdf ...` and `chktex`, and the manuscript tests (`pytest -m manuscript`), since T-090 scans for forbidden phrases.
4. For a downgrade, also log in DEVIATIONS.md (D-013).
5. Re-run the frozen-suite check `sha256sum -c tests/FROZEN_MANIFEST.sha256` (this brief touches no frozen file).

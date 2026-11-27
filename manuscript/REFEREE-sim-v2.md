# REFEREE-sim-v2.md: simulated peer review of the combined paper (manuscript/build/main.pdf)

Step: S-REFEREE (plan/PLAN.md). Reviewer: fresh-context subagent (Claude, Opus tier), 2026-11-27. It did not write
the paper. This is an **AI-simulated** review, not peer review, and the manuscript's "Use of AI Tools" statement
already says so.

Inputs read: `manuscript/build/main.pdf` (byte-identical to `manuscript/main.pdf`) and its text layer;
`manuscript/main.tex` (687 lines, at HEAD `d391e05`), `manuscript/preamble.tex`, all `manuscript/generated/*.tex`;
`figures/F-00{1..4}.pdf` and `.meta.json` (the source sha256 values match the current `results/*.json` and
`tests/fixtures/tn_published.json`); every `results/*.json`; `tests/fixtures/{tn_published,zenodo_inputs}.json`;
`math/STATEMENTS.md`, `math/EVIDENCE_LOG.md`, `math/proofs/M-017.md`, `math/EXPLORATION.md`;
`research/GAP_REGISTER.md`; `plan/DECISIONS.md` (D-121); `GATE-G-001.md` (human response of 2026-11-27);
`src/tvtorus/{projectors,qgroup,legacy,edgeflip}.py`; `tests/test_edgeflip.py` and `tests/test_manuscript_v2.py`
(parametrisations only); the `legacy.bundle` history (six commits, `fceb833` to `3d5890d`); and the earlier
`manuscript/REFEREE-sim.md` and `RESPONSE-sim.md`.

Independent checks run (each under a minute; nothing was written to `results/`, `src/` or `tests/`):
- OLS fits for E6, recomputed from `tests/fixtures/tn_published.json` and `results/edgeflip_k1_20.json`.
- Every `three_point_continuum` reading quoted in E7.
- The two 6j values quoted in E4.
- `legacy_operator(k, symmetrise=False)` compared with formula (eq:Pleg) evaluated with the standard q-6j symbol
  (`SU2k.sixj`), at k = 3, 4, 6.

Point numbers are stable (R1.n, R2.n, Ed.n) so that `manuscript/RESPONSE-sim-v2.md` can cite them. Every point is
tagged **[Major]** or **[Minor]**. Every point asks for a change unless it says "no change required". "l." refers
to the line numbers of `manuscript/main.tex` at HEAD.

---

## Referee 1 report (TV/Levin–Wen TQFT, 2+1 quantum gravity; evidence-class wording)

### Summary of the submission

The paper corrects two Zenodo records: v1 (`10.5281/zenodo.20395773`) and its Edge-Flip technical note
(`10.5281/zenodo.20524252`).

- **v1 part.** The paper shows the following:
  - the v1 operator is not a projector (E1);
  - its Table I is not produced by the released code (E2);
  - its exponent is an algebraic image of β (Lemma 5, E3);
  - Table II, the q-integers and the 6j file are wrong (E4);
  - its three-point "continuum limit" is an exact interpolation with no residual freedom (Lemma 6, E7).

  The correctly normalised H_min = I − P_{T_min} has kernel dimension (k+1)² and spectrum {0,1} at k = 2..12.
- **Note part.** The paper shows the following about H_TN = 3I − F_a − F_b − F_c:
  - the F_x are symmetric involutions;
  - H_TN = 2ΣQ_x is positive semidefinite, but the Q_x do not commute;
  - z(k) = 2(k+1) holds only at k = 14 and 16 among k ≤ 20;
  - the kernel is not inside im P_min for 2 ≤ k ≤ 13;
  - only one of the five rows of the note's Table 1 is reproduced;
  - the note's exponent is again (1+β)/2.

I checked the following, and I agree with them.
- **Evidence classes match `math/STATEMENTS.md`.**
  - "Lemma" is used only for M-001, M-002, M-009, M-012 and M-017, all `proved`, each with a proof in S2.
  - Proposition 1 is M-003 (`proved`).
  - M-005, M-011, M-013, M-014, M-015, M-018 and M-019 are Observations.
  - M-016 is a Remark labelled heuristic.
  - X-001 is a Conjecture, per the G-001 ruling Q3.
  - M-011's written argument is correctly downgraded to an Observation, because M-008 is not `cited`.
- **The proofs in S2 are correct.** For Lemma 6 I re-derived d/dα ln r and the limits.
- **The macro values agree with `results/*.json`.** Details are under "Checks with no finding" below.

My concerns are about wording and scope, not about results. In several places, the title, abstract, figure legends
and one Observation state the numbers more strongly, or over a wider range, than the evidence or the human ruling
allows. Several sentences also point to evidence that the paper does not contain.

### Points

**R1.1 [Major]: The Turaev–Viro state-space dimension (k+1)² is asserted as fact. This breaks the G-001 Q4 ruling
(M-004: "consistent with" only), and at k = 16 it is asserted where the TV rank was never computed.**

M-004 is `numerically-supported` (EVIDENCE_LOG: no Tier-1 locator; G-001 Q4 = keep-fallback "consistent with").
The body follows this (l.21, l.59, l.190). The following places do not:
- **Title** (l.7): "…the Turaev–Viro state space, whose dimension is (k+1)² at every computed level". This states
  the TV dimension as a fact. "Every computed level" is also ambiguous: H_TN is computed to k = 20, but rank P_min
  only to k = 13 (`edgeflip_k1_20.json` `params.tv_k_max = 13`), and H_min only to k = 12.
- **Observation 5** (l.429–430): "against the Turaev–Viro dimension \valTVdimKsixteen" (289). Under D-121,
  `\valTVdimKsixteen` is "(16+1)² computed", i.e. the formula evaluated at k = 16. It is not a rank that was
  computed. So the sentence extends M-004 to a level where no TV projector was built.
- **Figure 4** caption (l.457–458) and legend ("Turaev–Viro torus dimension (k+1)²", drawn to k = 20).
- **Figure 2** legend ("TV prediction (k+1)²") and caption (l.200, "the Turaev–Viro state-space dimension").

Requested:
- (a) Reword the title so that the dimension is not stated as a fact. For example: "…neither published operator's
  kernel is the Turaev–Viro state space (computed dimension (k+1)², consistent with TV = |RT|²)". Note that frozen
  test T-140 requires the title to keep "technical note" and "(k+1)".
- (b) In Observation 5, write "against (k+1)² = 289, the value consistent with the TV state-space dimension (P_min
  was not computed at k = 16)".
- (c) Make the Figure 2 and Figure 4 legends and captions match: "(k+1)², consistent with the TV state-space
  dimension". In Figure 4, also say that the rank of P_min was computed only for k ≤ 13.

**R1.2 [Major]: The abstract (and the Conclusions) state the Edge-Flip findings without their range, and one of
them is false at k = 1.**

- l.23–24: "its zero-mode count equals 2(k+1) only at the levels 14 and 16". As written this is a statement about
  all k, but only k ≤ 20 was computed (M-014). Add "among k ≤ 20".
- l.24: "its kernel is neither contained in nor equal to the Turaev–Viro space". This is **false at k = 1**:
  `edgeflip_k1_20.json` at k = 1 has `ker_dim = 1` and `dim_kernel_in_tv = 1` in both conventions, so ker H_TN ⊂
  im P_min there. Non-containment is established only for 2 ≤ k ≤ 13 (Observation 6, M-015). Non-equality rests on
  z(k) ≠ (k+1)², which for k ≥ 14 uses the formula (see R1.1).
- The Conclusions (l.539) say "the kernel is not contained in the Turaev–Viro space" with no range. The Remark at
  l.451 says the same, but it does cite the Observations.

Requested: qualify all of these with the computed range. Suggested abstract wording: "…for 2 ≤ k ≤ 13 its kernel is
neither contained in nor equal to the Turaev–Viro space".

**R1.3 [Major]: The Introduction's scope sentence is false for the combined paper.**

l.62–63 says "every computation reported here is at k ≤ 12 on triangulations with at most 9 vertices". E5, E6,
Figures 3 and 4 and Table 6 go to k = 20 (on T_min), and the P_min comparisons go to k = 13. This sentence is left
over from the v1-only correction. The same paragraph (l.52–54) also lists only the H_min and H_loc cases as "every
case we computed".

Requested: restate the scope. For example: "k ≤ 12 for the TV projector Hamiltonians, k ≤ 13 for comparisons with
P_min, and k ≤ 20 for the technical note's operator on T_min; lattices with at most 9 vertices". The
semiclassical-regime disclaimer still holds a fortiori and can stay.

**R1.4 [Major]: E5 and E6 never say what the technical note claimed. Several withdrawals planned in the gap
register are missing.**

For v1, the paper quotes the claim it withdraws (the `legacyquote`, l.45–49). For the note it does not. A reader of
the correction cannot see, for example:
- that the note claimed "exactly 34 zero modes = 2(k+1), confirming the parity-doubled torus vacuum";
- that it claimed β = 1.88 ± 0.06 with R² = 0.999, and γ ≈ 1.44 ± 0.03;
- that it claimed a 3-fold "S₃ triplet";
- that it claimed positive semidefiniteness "ensured" by a 10⁻¹⁵ ground-state floor;
- that it claimed a "model reconciliation" of 0.90 against 1.44 by "stiffness";
- that it claimed a refinement "toward N_lat → ∞".

`research/GAP_REGISTER.md` plans E5/E6 sentences for the following, and none is in the text:
- G-T07 (model reconciliation);
- G-T09 (the triplet is 2-fold at odd k ≤ 15; Observation 7 gives the data but does not link it to the note's
  claim);
- G-T10 (exact PSD versus a numerical floor). l.408 says "Hence H_TN is exactly positive semidefinite" but does not
  say that this replaces the note's floor argument.
- G-T12 (no refinement is defined for the Edge-Flip construction);
- G-T14 (the note's basis dimensions N are correct, "stated in E6 for balance").

Requested:
- Add a short quotation of the note's claims at the start of E5, in the same style as v1's, with the printed values
  generated from `tests/fixtures/tn_published.json`, which holds `claimed_beta`, `claimed_r2`, `claimed_gamma` and
  so on. Put it inside a `legacyquote` environment: frozen test T-144 (Rule 9) allows the note's withdrawn phrases
  ("parity-doubled", "stiffness", "1.88", "1.44", …) only there.
- Add one sentence each for G-T07, G-T09, G-T10, G-T12 and G-T14, or record in RESPONSE why a sentence is not
  needed.

**R1.5 [Minor]: Observation 4b (D_c convention) and Observation 6 need four precisions.**

- (a) Observation 4b (l.417–419) is stated "for k ≤ 13", but the F_c part covers only 3 ≤ k ≤ 13. At k = 1 and 2,
  F_c commutes with P_min as built (`tv.commutator_F_P.c` = 0 and 1.1 × 10⁻¹⁶; T-202 asserts this). Say so.
- (b) "after the sign change D_c all three commute": add "with P_min". Also add that D_c commutes with F_a and F_b
  (both keep c fixed), so the convention changes only F_c (M-019). Setup l.122 ("replaces every F_x") hides this.
- (c) "The spectrum of H_TN is unchanged by D_c" holds for a trivial reason: D_c is orthogonal and D_c H D_c is a
  similarity. Say that. Then add the consequence that matters for Observation 6: the kernel *subspace* is
  conjugated by D_c, which is why dim(ker H_TN ∩ im P_min) depends on the convention.
- (d) Observation 6 (l.436–438) says the largest singular value of (I − P_min)K is "bounded away from zero", but
  gives no number and no convention. The data give a minimum of 0.727 (as built, k = 3) and ≈ 1 in the D_c
  convention (`max_kernel_residual`). Give the minimum through a macro generated from
  `results/edgeflip_k1_20.json`, and name the convention.

**R1.6 [Minor]: Lemma 6 (three-point model): the statement is loosely worded, part of what E7 uses is not in it, and
it does not match M-017.**

- (a) "For α > 0 the ratio (D₁−D₂)/(D₁−D₃) lies in (…) if and only if an exact solution exists": the data ratio
  does not depend on α. Write "An exact solution with α > 0 exists if and only if the data ratio lies in
  (ln(V₂/V₁)/ln(V₃/V₁), 1); it is then unique, and the model has no residual degrees of freedom."
- (b) E7 (l.506) uses "the only exact solution has α = −0.1273 and c < 0". That needs the α < 0 branch: strict
  monotonicity, and the exclusion of α = 0 and of c < 0 with α > 0. The S2 proof asserts this in one clause
  ("for α < 0 the ratio decreases strictly…") without an argument. The argument exists in `math/proofs/M-017.md`
  Remark 1. Either add the α < 0 case to the Lemma and give the two-line argument in S2, or soften E7 to "the
  unique solution with α < 0".
- (c) M-017 in `math/STATEMENTS.md` is stated for V = (1, 4, 6) only. The manuscript's Lemma is the general
  V₁ < V₂ < V₃ version, which comes from M-017.md Remark 3. Update the STATEMENTS row, or note the generalisation
  there, so that the evidence ID covers the statement.
- (d) The data ratio 0.7533 is close to the bound 0.7737, and v1's gaps are rounded to four decimals. M-017.md
  Remark 2 shows that the ratio stays in [0.7467, 0.7600] over the rounding box. That one sentence makes E7 robust
  and should be in the paper, with macros.

My own check: every E7 number matches `three_point_continuum`:
- 0.7533 and 0.7737;
- α = −0.1273, with c = −0.0585;
- D∞ = 0.3879 for V = (20, 5600, 288000), 0.3898 for V = (20, 1152, 39304), and 0.385 for V = (1, 2, 3).

**R1.7 [Minor]: The X-001 heuristic says the predicted multiplicities "all six match", but the predicted values are
nowhere in the paper or in `math/`.**

l.225–229: the anyon-counting argument "independently predicts the first-excited-level multiplicities; we checked
these predictions … and all six match (4, 6, 16 …; 24, 60, 144)". The macros `\valMult*` are the *observed* level
multiplicities from `results/*.json`. The predictions themselves were written down only in the earlier AI referee
report (`manuscript/REFEREE-sim.md` R1.5). They are not in the manuscript or in `math/EXPLORATION.md`. So the reader
cannot check the match. "Independently" also overstates a heuristic whose key identification the paper itself says
is unverified (l.230–231).

Requested: state the predicted counts in the text, and drop "independently". The predicted counts are:
- k = 1: 4·C(V,2) states at energy 2;
- k = 2: V states at energy 1;
- k = 3: 4V states at energy 1.

These reproduce 24, 60, 144, 4, 6 and 16 for V = 4, 6, 9, 4, 6, 4. Alternatively, drop "all six match".

**R1.8 [Minor]: The Conjecture misstates why (4,2,2) and (3,3,2) are missing.**

l.217–218: "(4,2,2) and (3,3,2) were attempted and ran out of memory before completion". The record
`results/lattice_tents_optional.json` says `"computed": false, "note": "not computed (budget)"` for both. It was
written with `--mark-not-computed` (PLAN S-108 action 4: "never attempt the sparse build"). The earlier run's
`history/run-tvrem-20260921T161309Z/DEVIATIONS.md` (S-009-D1) records a `MemoryError` for (4,2,2) only, and says
that (3,3,2) "was consequently never attempted at all".

Requested: "(4,2,2) exceeded the available memory during construction in an earlier run, and (3,3,2) was not
attempted; neither is computed here".

**R1.9 [Minor]: Balance in E6.**

The footnote on `get_6j` (l.483–486) should add that the missing parity check does not affect H_TN: the
construction never evaluates `get_6j` on inadmissible arguments, and the script's matrix agrees with this paper's
entrywise to 3.4 × 10⁻¹⁴ (R2.4). Without that sentence the footnote reads as a further defect of the operator
(G-T15 says "harmless for H_TN"). Also add the G-T14 sentence: the note's N = C(k+3,3) values are correct. A
correction that criticises another record should say where that record is right.

**R1.10 [Minor]: Figure 2 calls the lattices "refined", which caveat (iv) rules out.**

The F-002 legend reads "dim ker H_loc (refined lattices)". Caveat (iv) (l.278–280) says explicitly "we do not call
them 'refined'". The caption also lists `results/lattice_staircase.json` as a source and says "computed H_min and
H_loc values", but no I − P_T (staircase) series is plotted separately.

Requested:
- Fix the legend in `scripts/make_figures.py` and regenerate the figure.
- Either drop the staircase source or say how it is used.

**R1.11 [Minor]: Process language and broken internal pointers remain in the typeset text.** (These are the same
kind of items as the earlier Ed.1.)

- "within this run's budget" (l.267, l.582): name the reason instead. `results/gauge_t2x2_k2.json` estimates
  ≈ 9.6 × 10⁷ CPU-s against a 7200 CPU-s budget.
- "in the conventions examined during planning" (l.443): this is planning-stage evidence. Cite the archived spike,
  or drop the sentence.
- "(see Data availability)" (l.61) for the novelty search: the Data availability section says nothing about a
  search. Either add one sentence there, pointing to `research/NOVELTY.md`, or remove the pointer.
- Hard-coded "§ 3" (l.54): use `\ref`.
- "P_min" (E5 onwards) is never defined; Setup defines P_{T_min}.

**R1.12 [Minor]: E1's "growing roughly as k²" is an unsupported exponent in a paper whose point is that narrow-range
power laws carry little information.**

l.306–308. A log–log fit of |min eig H_leg| against k over k = 3..12 (`results/legacy.json`) gives slope 2.32, and
2.52 over k = 6..12. Either drop the exponent ("grows rapidly with k, Table 5") or generate it as a macro with its
range.

### Recommendation (Referee 1)

Major revision, but every change is text or a figure legend: no result changes.

- **The evidence-class rulings.** The title and figure wording must follow the G-001 Q4 ruling on M-004 (R1.1).
- **Ranges.** The abstract's Edge-Flip statements need their ranges, and one is false at k = 1 (R1.2).
- **Scope.** The Introduction's scope sentence is wrong for the combined paper (R1.3).
- **The note's claims.** E5 and E6 must state what is being withdrawn from the note (R1.4).

The mathematics is sound. Lemmas 1–6 are correctly classed and correctly proved, and X-001 is a Conjecture as ruled.

---

## Referee 2 report (numerical linear algebra, reproducibility, forensic claims about the legacy code)

### Summary of the submission

The numerical side combines several pieces:
- a reference implementation (`tvtorus`);
- a legacy-faithful re-implementation of the v1 operator;
- a harness that runs the note's own script with only `k_val` changed;
- generated macros and tables (D-121).

I checked:
- every macro in `manuscript/generated/values.tex` that the text uses, against `results/*.json`;
- the S1 formulas against `src/tvtorus/{projectors,qgroup,legacy,edgeflip}.py`;
- the E6 statistics, the E1–E4 forensic numbers and the gauge/availability statements.

Most of this checks out (see the end of this report). Three things do not:
- formula (eq:Pleg) and the E1 formula are not what the code computes (R2.1);
- "reproduced by its published script" is under-specified, in a way that matters at k = 16 (R2.2);
- the E6 statistics are given without the printed values they refute (R2.3).

### Points

**R2.1 [Major]: S1 formula (eq:Pleg) and the E1 display do not define the matrix that the legacy code computes, and
so they do not define the matrix whose E1 numbers are reported.**

Both displays write the v1 operator with the q-6j symbol {a b c; a′ b′ c′}, which the Setup defines through the
standard conventions. The legacy routine reproduced in `src/tvtorus/legacy.py` (`_delta_q`, used by `_q_6j`) checks
the triangle and level conditions but **not the integer-sum condition** of each triad. The module docstring calls
this "the buggy admissibility test in delta_q". So for mixed triads with a half-integer sum, such as (a, b′, c′),
it returns nonzero values where the q-6j symbol vanishes.

I evaluated `legacy_operator(k, symmetrise=False)` against the displayed formula, using `SU2k.sixj`:

| k | max \|P_code − P_formula\| | entries differing (> 10⁻¹²) | max \|P−Pᵀ\| of the displayed formula | reported `\valLegacyAsymRaw` range |
|---|---|---|---|---|
| 3 | 0.973 | 24 | 0.602 | 0.97 (k=3) … 3.74 (k=12) |
| 4 | 1.225 | 96 | 0.707 | |
| 6 | 1.876 | 768 | 0.777 | |

So "the matrix this formula itself defines is far from symmetric (… ranges from 0.97 to 3.74)" (l.293–294) is not
true of the displayed formula. It is true of the legacy routine's matrix. The same applies to
`\valLegacyIdemRaw{Min,Max}`. The conclusions of E1 are unaffected, because they concern the code's operator.

Requested:
- In E1 and in S1, say that {·} in (eq:Pleg) denotes the legacy routine (q-Racah sum without the integer-sum
  admissibility check), as the E6 footnote already does for `get_6j`.
- Alternatively, give that routine's definition.
- Add a sentence that the same formula with the standard q-6j symbol is a different matrix. The E1 "plausible
  explanation" paragraph should mention this third difference.

**R2.2 [Major]: "Reproduced by its published script" (abstract l.25; E6 l.464–466; Figure 3; Conclusions) is not
defined, and at k = 16 the construction script's own printed output does not give the printed gap.**

`results/legacy_edgeflip.json` `table_1_comparison` decides "reproduced" with two thresholds:
- zero modes are eigenvalues below 10⁻⁷;
- the gap is the first eigenvalue above 10⁻⁵.

Both thresholds are applied to the eigenvalues of `calc-for-k-16.py`. The second is the readout of the separate
post-processing script `calc-eig-k-16.py` (G-T04). The construction script's own stdout at k = 16
(`stdout_head`) prints "Numerical Spectral Gap: 0.0000000000". It reads the eigenvalue at index k+1, as E4 already
notes. At k = 3 it prints "Physical Gap (1/k scaling): 0.2546". Neither of these thresholds appears in the
manuscript, which instead defines z(k) with a 10⁻⁸ SVD threshold and a separation rule.

So the claim is true for the following procedure: the script's matrix, read with the post-processing script's rule.
It is not true of what the published construction script prints. The conclusion "four of five rows fail" holds
under every readout I tried, including the script's own printed values. But the one row that "passes" depends on
the readout.

Requested:
- State the reproduction criterion in E6: "eigenvalues of `calc-for-k-16.py` run with only `k_val` changed; zero
  modes below 10⁻⁷; gap = first eigenvalue above 10⁻⁵, the rule of `calc-eig-k-16.py`".
- Say "by its published scripts" in the abstract, E6, the Figure 3 caption and the Conclusions.
- Add that the construction script's own printout gives gap 0 at k = 16 (E4).

**R2.3 [Major]: The E6 statistics are correct but incomplete. The printed values being refuted are not given, and
the "uncertainty printed for β" sentence leaves out the identity that explains it.**

My recomputation agrees with every E6 macro:
- the note's printed table: β = 1.8731 ± 0.1190, R² = 0.98803, γ = 1.43657, SE(γ) = 0.05951;
- the reproduced gaps: β = 1.9636 ± 0.2678, R² = 0.94715.

But the reader is never told what the note printed:
- β = 1.88 ± 0.06;
- R² = 0.999;
- γ = 1.44 ± 0.03.

These values are in `tests/fixtures/tn_published.json`, so they can be generated as macros.

Requested:
- (a) Give the printed β, its error, R², γ and γ's error through macros, placed in the `legacyquote` of R1.4
  (T-144). State plainly that the printed R² = 0.999 is not obtained from the note's own Table 1 (OLS gives 0.988).
- (b) Under Lemma 5, γ = (1+β)/2 exactly, and the OLS standard errors satisfy SE(γ) = SE(β)/2 identically. So
  "the uncertainty printed for β equals the standard error of γ" is the same as "it is half the OLS standard error
  of β". The printed γ error, 0.03, is a further halving (G-T05). Say both; as written, the sentence reads as a
  coincidence.
- (c) Repeat E3's caveat that OLS standard errors on deterministic data are residual-scatter diagnostics.
- (d) Where the reproduced-gap fit is quoted, add that it mixes the two parity branches of Observation 7, so its β
  has no meaning either.

**R2.4 [Major]: The bridge sentence of E5 cites evidence that is not in the paper, through a wrong cross-reference.**

l.391–393: "Its code is the k = 16 script of the legacy repository, which the numerical checks below show to build
exactly this matrix (up to the precision stated in §3.1)". No check below shows this. §3.1 ("Scope and caveats")
states no such precision. Every E5/E6 claim about "the note's operator" depends on this identification (M-010).

The evidence exists: `results/legacy_edgeflip.json` `H_max_abs_diff_vs_tvtorus` is 5.6 × 10⁻¹⁶, 3.1 × 10⁻¹⁵,
2.7 × 10⁻¹⁵, 1.2 × 10⁻¹⁴ and 3.4 × 10⁻¹⁴ at k = 3, 4, 6, 12, 16 (T-203 tolerance 10⁻¹²). The comparison is direct,
in the same basis order, whereas M-010 in `math/STATEMENTS.md` says "up to basis permutation".

Requested:
- Replace the sentence with the actual check: "run with only `k_val` changed, the script's matrix equals H_TN
  entrywise to within \valX at k = 3, 4, 6, 12, 16". The macro should be a new D-121-style macro, rounded up, from
  `legacy_edgeflip.json`.
- Align M-010's wording.

**R2.5 [Minor]: Some Observations state ranges that have no generated values in `results/`.**

- Observation 4 (l.412): "for each k = 2..20 … [F_x, F_y] has an entry ≥ 1". `edgeflip_k1_20.json` records
  commutators only for k ≤ 13 (`tv_k_max = 13`; the minimum there is 1.163). k = 14..20 rests on the pass/fail
  test T-201.
- Observation 5 (l.432): "unchanged when the 6j symbols are evaluated at fifty digits for k ≤ 8". The production
  test T-210b covers k = 2..6 only. k ≤ 8 is the planning spike `research/spikes/sp03_kernel_robust/`.
- Setup (l.104–105): the positive-weight tents "is *not* a projector (verified numerically)". No result file holds
  this.

Requested: either record the values in a result file (a new frozen test needs `TEST_CHALLENGE.md`, PLAN S-REFEREE
action 2), or cite the test or spike and the exact range it covers.

**R2.6 [Minor]: Observation 1 and the "Lattice cases" paragraph over-cover the lattice evidence.**

- Observation 1 (l.148–150) says that, "on every lattice we computed", the operator is a symmetric idempotent with
  max(idem_err, sym_err) ≤ 1.7 × 10⁻¹⁵. The `explore_x001.json` records carry no `sym_err`, so for T_{3×2}
  (k = 1, 2) symmetry is not recorded. (Their tables also report max(idem, comm), not sym.)
- "Lattice cases" (l.208–210) says the tents rows of Table 3 confirm commutation "on every lattice triangulation we
  computed". But (1,3,2) and (2,3,2) appear only in Table 4.

Requested: narrow both sentences to the cases and quantities actually recorded, or cite Table 4 as well.

**R2.7 [Minor]: Supplemental S1 against the code.**

I checked each formula against `src/tvtorus/projectors.py`, `qgroup.py` and `edgeflip.py`:
- (eq:PT) matches `_cylinder_general` and `_cylinder_minimal`: the three 6j arguments of `prism`, the weights
  ∏d_t∏d_δ, √(w(x)w(y)) and D^{−2V} (`total_dim_sq()**V`).
- (eq:Fx) matches `flip_operators`: the kept pair (b,c), (a,c), (a,b) in that order, and √(d d′).
- (eq:Pv) matches `vertex_projectors`, including (−1)^{2t} d_t, `tet_phase` = i^{−Σ twice-spins} = i^{−2Σj}, and
  `edge_weight` = √((−1)^{2j} d_j).
- D_c = (−1)^{⌊c⌋} matches `(-1)**(c//2)` on twice-spins.

Two presentational gaps:
- (eq:Pv) omits the Kronecker factor ∏_{e∌v} δ_{x_e y_e}. The code changes only the edges incident to v.
- The symbol w is used twice: w(x) = ∏_e d_{x_e} for P_T, and w_j = √((−1)^{2j} d_j) for P_v. Rename one.

(Eq:Pleg) is covered by R2.1.

**R2.8 [Minor]: Data availability.**

- The two DOI macros typeset placeholders: "to be filled in from the existing Zenodo record before this version is
  published" and "(version DOI not assigned…)". This is expected before G-002 (G-R11), but it must not reach a
  published PDF. The concept DOI of the existing record is knowable now.
- "All figures and tables … are generated programmatically from `results/*.json`" is incomplete. Table 6, Figure 3
  and several macros (`\valLegacyTableI*`, `\valBetaPublished`, `\valGammaPublished*`, `\valLegacySixjFile*`) also
  read the transcribed inputs in `tests/fixtures/*.json`. Say so.
- The repository statements comply with the human ruling (archive-only, with no link to this project's repository;
  the legacy Codeberg repository is named). One clarification would help: the pinned commit `3d5890d`
  (2026-06-01) post-dates v1 (2026-05-26/27) and contains the note's script. As written, "at the time of v1's
  publication hosted on Codeberg … pinned at commit 3d5890d" can be read as saying that 3d5890d is the v1-time
  state.
- The two MD5 checksums and the commit hash are typed into the text. They match `tests/fixtures/zenodo_inputs.json`
  (T-147 checks the MD5s). No change is required, but generating them would follow D-121's "nothing is typed".

**R2.9 [Minor]: Typesetting.**

`manuscript/build/main.log` reports overfull boxes of up to 142.7 pt (Data availability, l.653–666), 99.8 pt (same
paragraph), 89.0 pt (eq:Fx, l.579), 82.3 pt and 39.7 pt (S2, l.615–622), 37.9 pt (E6, l.464–476) and 12.3 pt (the
Conjecture). Text runs into the margin. Break the long `\texttt` paths and the URL (`\url` or `\path`), and split
(eq:Fx) over two lines.

**R2.10 [Minor]: Gauge-check statements: correct, but quote the record.**

Caveat (i) (l.254–269) and S1 (l.580–583) agree with `results/gauge_t2x2_k2.json`:
- `computed: false`, `reason: budget`;
- the k = 1 check gives `max_residual` 4.6 × 10⁻¹⁶ over `components: 4`.

The paper nowhere claims the check beyond k = 1. That is correct, and no change is required to the substance.
Requested: quote the k = 1 residual and the number of components, either as macros or via
`\valGaugeMaxResidual`, which is generated but unused. Replace "this run's budget" with the estimated cost (see
R1.11).

### Checks with no finding (for the record)

- **Kernel dimensions and gaps.** z(k) list, the "14 and 16", N = 969, z(16) = 34, gap(16) = 0.010145, and the
  separation bound 9 × 10¹² (the minimum is 9.03 × 10¹² at k = 20, rounded down) all match the results.
- **Involution error.** The bound 3 × 10⁻¹⁴ holds (the maximum is 2.0 × 10⁻¹⁴, rounded up).
- **Gap structure.** The multiplicity pattern (3 for even k and k = 1, 2 for odd k ≥ 3) and "odd k exceeds both
  neighbours" hold for all 3 ≤ k ≤ 19.
- **Intersection dimensions.** The intersection lists, in both conventions, match `dim_kernel_in_tv` for k = 1..13.
- **Commutator bounds.** The bounds 0.24 (the minimum is 0.2442 at k = 13) and 2 × 10⁻¹⁵ (the maximum is
  1.44 × 10⁻¹⁵) match, as T-231 asserts.
- **Table 6.** Matches `edgeflip_k1_20.json` and `tn_published.json`. The note's zero-mode column equals 2(k+1) at
  all five printed levels, and four rows differ in both columns.
- **E1–E4 numbers.**
  - 0.97/3.74, 5.9/254.8 and 3.8/142.4 match `legacy.json` (but see R2.1 for which matrix they describe).
  - −2.443 and 1.0 × 10⁻³ match.
  - E₅(k = 4) = −0.4738 matches; the published 0.3412 matches.
  - β = 0.7902, γ = 0.8951 ± 0.009448, γ_{k+2} = 1.028 (13 quoted error bars) all match.
  - A = −0.2149 ± 0.03696 and b = 0.414 match.
  - Tr P_leg(k = 3) = −3.1495, recomputed from the eigenvalues.
  - Table II values 1152/39304 match; 5600/288000 match the counting formula.
  - The two 6j values check out: {0 0 0; 1 1 1} = 1/√2 and {1 1 1; 1 1 1} = 1.5 × 10⁻¹⁶ ≈ 0 at k = 4.
- **Main result and Table 2.** dim ker (k+1)², deviation 3.6 × 10⁻¹⁵, and idempotence 1.7 × 10⁻¹⁵ (rounded up) all
  match `minimal_k2_12.json`.
- **Lattice tables.** Tables 3 and 4 match the lattice and explore records. The `\valMult*` level multiplicities
  match the records.
- **Legacy history.** It has six commits. `calc-for-k-16.py` was added in `3d5890d` (2026-06-01).
  `figure_4_breathing_mode.py` was added in `e407c4a` and never changed afterwards.
- **Provenance.** The figure `.meta.json` sources' sha256 equal the current result files. Every production result
  shares `git_commit` 32dbdb77, except `gauge_t2x2_k2.json` (5a766f78, the S-109 step).

### Recommendation (Referee 2)

Major revision, text only. R2.1 is a genuine mismatch between a displayed formula and the computed object, and it
affects which matrix the E1 numbers describe. R2.2–R2.4 concern the precision of the paper's central claims about
the technical note. None requires new computation. R2.4 and R2.3 need new macros generated from data that already
exist.

---

## Editor's decision

**Decision: Major revision (text, macros and one figure legend; no new computation and no change to any reported
result).**

Both referees accept the substance. Their agreement covers both records:
- **v1.** The v1 operator is not a projector. Its exponent is an algebraic image of β. Its continuum
  extrapolation is an exact interpolation with no residual freedom.
- **Commuting-projector operator.** The correctly normalised operator has kernel dimension (k+1)² and spectrum
  {0,1} on every computed case.
- **The note's operator.** It is a positive-semidefinite sum of non-commuting involution-projectors. Its zero-mode
  count equals 2(k+1) only at two levels among k ≤ 20, and only the k = 16 row of its Table 1 is reproduced. The
  evidence-class bookkeeping (Lemmas only for `proved` statements, Observations for numerics, X-001 as a
  Conjecture) is correct in the body.

The revision is classed as major because several headline sentences are stronger than the evidence, or wrong for the
combined paper:
1. The title, a figure legend and Observation 5 state the TV dimension as a fact, against the G-001 Q4 ruling
   (R1.1).
2. The abstract's Edge-Flip statements lack their range, and one is false at k = 1 (R1.2). The Introduction's scope
   sentence ("k ≤ 12") is wrong (R1.3).
3. The v1 formula displayed in E1 and S1 is not the matrix that was computed (R2.1).
4. "Reproduced by its published script" needs its criterion. The E6 statistics need the printed values they refute,
   and the E5 bridge sentence needs its actual evidence (R2.2–R2.4).
5. E5/E6 must state what is withdrawn from the note (R1.4).

Editorial requirements, independent of the referees:

**Ed.1 [Major]: Before release, remove every placeholder and process phrase from the typeset PDF.** This covers:
- the DOI placeholders (R2.8);
- "this run's budget" and "during planning" (R1.11, R2.10);
- the dangling "(see Data availability)" pointer (R1.11).

The overfull boxes (R2.9) must also go.

**Ed.2 [Minor]: Authorship.** The byline still names no individual, while the AI-use statement refers to "the named
authors". This is a standing decision (A-006; frozen T-086), and the implementer cannot change it. It is listed so
that the human can confirm it at G-002. No change is required from the implementer.

**Ed.3 [Minor]: Frozen tests.** Any change to the title must keep "technical note" and "(k+1)" (T-140). The
note's claims and printed values may appear only inside `legacyquote` (T-144). The "consistent with the Turaev"
wording must stay (T-145). Any macro renamed or removed must keep T-142, T-157 and T-231 green. If a requested change (R2.5's option of recording more values)
needs a new or changed frozen test, follow PLAN S-REFEREE action 2: write `TEST_CHALLENGE.md` and halt.

The response (`manuscript/RESPONSE-sim-v2.md`) must address each numbered point: R1.1–R1.12, R2.1–R2.10 and
Ed.1–Ed.3. For each it gives the commit that fixes it, or a reason for rejecting it.

### Findings that require a change (summary)

| ID | Severity | One-line summary |
|---|---|---|
| R1.1 | Major | TV dimension (k+1)² stated as fact in the title, Obs. 5 (k = 16: formula, not computed) and the F-002/F-004 legends; must read "consistent with" (M-004, G-001 Q4). |
| R1.2 | Major | Abstract/Conclusions: "2(k+1) only at 14 and 16" needs "among k ≤ 20"; "kernel neither contained in…" is false at k = 1 and shown only for 2 ≤ k ≤ 13. |
| R1.3 | Major | Intro scope "every computation … k ≤ 12" is false (Edge-Flip to k = 20; P_min comparisons to k = 13). |
| R1.4 | Major | E5/E6 never state the note's claims (printed β, R², γ, "parity-doubled", triplet, PSD floor, reconciliation, refinement); GAP_REGISTER sentences G-T07/09/10/12/14 missing. |
| R2.1 | Major | (eq:Pleg)/E1 formula with the standard q-6j is not the computed legacy matrix (max entry difference 0.97 at k = 3); the E1 asymmetry/idempotence numbers describe the legacy routine (no parity check). |
| R2.2 | Major | "Reproduced by its published script" undefined; the thresholds 10⁻⁷/10⁻⁵ and the `calc-eig-k-16.py` readout are not stated; the construction script itself prints gap 0 at k = 16. |
| R2.3 | Major | E6 omits the printed β = 1.88 ± 0.06, R² = 0.999, γ = 1.44 ± 0.03; it should state SE(γ) ≡ SE(β)/2, that R² = 0.999 is not reproduced, and the OLS caveat. |
| R2.4 | Major | E5 bridge sentence cites "checks below" and §3.1 that do not exist; it should cite `H_max_abs_diff_vs_tvtorus` ≤ 3.4 × 10⁻¹⁴ (macro) and align M-010 ("same basis order"). |
| Ed.1 | Major | DOI placeholders and process phrases in the typeset PDF (before release). |
| R1.5 | Minor | Obs. 4b: F_c at k = 1, 2; "commute with P_min"; D_c changes only F_c; spectrum invariance is a similarity; Obs. 6 residual needs a number and a convention. |
| R1.6 | Minor | Lemma 6 wording; α < 0 uniqueness used in E7 but not stated or proved in the paper; M-017 scope (V = (1,4,6)) versus the general Lemma; add rounding robustness. |
| R1.7 | Minor | X-001 "all six match": predicted counts not given anywhere in the paper or `math/`; drop "independently". |
| R1.8 | Minor | "(4,2,2) and (3,3,2) attempted and ran out of memory" contradicts the record ((3,3,2) never attempted; the record says "budget"). |
| R1.9 | Minor | E6 footnote should say the `get_6j` defect does not affect H_TN; add the G-T14 balance sentence (N correct). |
| R1.10 | Minor | F-002 legend "refined lattices" contradicts caveat (iv); the caption names a staircase source that is not plotted. |
| R1.11 | Minor | Process language ("this run's budget", "during planning"), the dangling "(see Data availability)", hard-coded "§ 3", undefined P_min. |
| R1.12 | Minor | E1 "growing roughly as k²" is unsupported (the log–log slope is 2.3–2.5). |
| R2.5 | Minor | Obs. 4 (k = 14..20) and Obs. 5 (50 digits, k ≤ 8) and the positive-weight negative control have no values in `results/`; cite the test or spike with the exact range. |
| R2.6 | Minor | Obs. 1 claims symmetry for lattices whose records hold no `sym_err`; "Lattice cases" points only to Table 3 for commutation. |
| R2.7 | Minor | (eq:Pv) lacks the off-star Kronecker delta; the symbol w is used for two different weights. |
| R2.8 | Minor | Data availability: placeholders; "generated from results/*.json" omits `tests/fixtures`; clarify that 3d5890d post-dates v1. |
| R2.9 | Minor | Overfull boxes up to 143 pt. |
| R2.10 | Minor | Gauge text is correct; quote the k = 1 residual and the component count; replace "budget" wording. |
| Ed.3 | Minor | Keep frozen tests T-140/T-142/T-231 green; a new or changed frozen test needs `TEST_CHALLENGE.md`. |

Ed.2 (authorship) needs no change from the implementer. It is for the human at G-002.

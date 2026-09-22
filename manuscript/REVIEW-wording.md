# REVIEW-wording.md — adversarial wording / number-provenance review of manuscript/main.tex

Step: S-014 action 4 (and PLAN.md S-014 3b, the R-046 integer-literal check). Reviewer: independent subagent (Claude), 2026-09-22.
Inputs read in full: `manuscript/main.tex` (334 lines), `manuscript/OUTLINE.md`, `math/EVIDENCE_LOG.md`, `math/STATEMENTS.md`,
`math/EXPLORATION.md` (X-001), `manuscript/generated/values.tex`, all `manuscript/generated/table_*.tex`, `scripts/make_values.py`,
`src/tvtorus/spectrum.py`, `scripts/make_figures.py` (relevant parts), all `results/*.json`, and the relevant entries of
`research/claims.json` / `research/SOURCES.md`. main.tex was **not** edited.

## Verdict

**NOT CLEAN — changes needed before the gate.** No withdrawn v1 claim is asserted outside `legacyquote`, no "for all k"
generalisation appears, and every `\val…` macro matches its JSON source numerically. But the review found:

- **one wrong-valued macro** (`\valMaxDevSpec` understates the true spectral deviation by ~2.5×; the regex tests cannot see this),
- **one mislabelled set of numbers** (E3 calls this project's refit values "the published values"),
- **a Conjecture statement that is wider than the six computed cases** its own title restricts it to,
- **three places where M-004 (numerically-supported) is worded or attributed as established/proved**,
- **one table whose rows mix two different operators under one heading**, so it seems to contradict Conjecture 1,
- several "exactly" statements whose exactness depends on the (numerically-supported) projector property but is not stated as conditional,
- and hand-typed observed gap values (R-046) plus two hand-typed legacy numbers that the OUTLINE says should be macros.

Details below. Severity: **H** = factually wrong or evidence class overstated in a load-bearing place; **M** = overstatement/misattribution that a referee would flag; **L** = polish/robustness.

## 1. Claims checked against evidence class

| # | main.tex line(s) | Claim | Evidence ID / class | Result |
|---|---|---|---|---|
| 1 | 15–17, 38–45 | v1 claims withdrawn; 0.895, IR-regulated, curvature-induced, breathing mode, topological condensate, (k+1)-fold appear only inside `legacyquote` | D-023 | **PASS** (only other occurrence: the filename `\texttt{figure\_4\_breathing\_mode.py}`, l.233, which names a file and asserts nothing) |
| 2 | 17–18 | v1 operator not a projector, no zero modes, negative eigenvalues, k=3..12 | M-006 numerically-supported | PASS (explicit k-range; "we show" backed by table) |
| 3 | 19–21 | H_min "has spectrum **exactly** {0,1} … at each computed k=2..12" | M-007 numerically-supported (+M-001) | **FAIL (M)** — see Issue 6. The next sentence is correctly conditional ("whenever P is an exact projector"); this one is not |
| 4 | 31–36 | TV ↔ 3D gravity with Λ>0 | C-016 heuristic | PASS ("heuristic connection"; no Λ(k) formula stated) |
| 5 | 47–48 | "the correctly constructed operator has an exactly integer spectrum with no k-dependent gap at all" | M-007 (k=2..12), M-002 | **FAIL (M)** — no k-range and no condition; see Issue 6 |
| 6 | 49–51 | "(…; the TV torus state space has dimension (k+1)²) are established consequences of the cited literature" | **M-004 numerically-supported only** (EVIDENCE_LOG: no Tier-1 locator for (k+1)²) | **FAIL (H)** — Issue 3 |
| 7 | 56–61 | q-integers, 6j, symmetry, orthogonality per KR89/CFS95, "verified numerically" | M-008 numerically-supported | PASS (convention citation + numerical verification; not claimed as a cited theorem). L: the bound quoted is `\valTolProj` (projector tolerance) rather than the actual ~3e-15 of the 6j checks — true but loose |
| 8 | 68–82 | Proposition 1 (counting), incl. C(k+3,3), 5600, 288000 | M-003 proved | PASS |
| 9 | 92–94, 164, 226 | im P_T realises the TV state space, citing `\cite[Thm.~1.3.A, \S 2.3]{TV92}` | C-011 / SOURCES.md TV92 pinned locator (triangulation-independence of Q(F)) | PASS — this is the narrow claim the pinned locator supports; it is not used for (k+1)² |
| 10 | 110–122 | Lemma 1 | M-001 proved | PASS |
| 11 | 124–138 | Lemma 2 | M-002 proved | PASS |
| 12 | 140–147 | Observation 1: idempotent, symmetric, rank (k+1)² within `\valMaxIdemErrMin` | M-005 numerically-supported | PASS on class (Observation, error bound, "computed"). L: see Issue 9 (macro only covers T_min; T_{3×2} explore cases have no `sym_err` recorded) |
| 13 | 157–162 | Main result: spec within `\valMaxDevSpec` of {0,1}, multiplicities; "Lemma 1 makes the gap exactly 1 … not an approximation to 1" | M-007 numerically-supported + M-001 | **FAIL (H)** on the number (Issue 1); **FAIL (M)** on the exactness inference (Issue 6) |
| 14 | 176–178 | dim ker = (k+1)² "**agrees with** the TV state-space dimension …, consistent with TV=\|RT\|² … [TV92,Rob95,BK10]" | M-004 numerically-supported; D-010 wording "consistent with the TV state-space dimension (k+1)² (see [TV92, Rob95, BK10])" | **PARTIAL (M)** — "consistent with … \cite{TV92,Rob95,BK10}" is correct and uses no pinned theorem number (good); but "agrees with the TV state-space dimension" presupposes that dimension as known. Issue 3 |
| 15 | 178–180 | "v1 value k+1 is the RT (Chern–Simons) ground-state count for a single chiral half" | none recorded (no C-### for it) | **FAIL (L)** — uncited mathematical assertion; cite (e.g. the BK10 statement Z_TV = Z_RT·Z_RT-bar already in SOURCES.md) or soften to Remark |
| 16 | 185 | F-002 caption: "(k+1)² (solid line, **Proposition~\ref{prop:counting}**)" | Proposition 1 = M-003 (counts N_T = C(k+3,3), **not** (k+1)²) | **FAIL (H)** — Issue 2 |
| 17 | 192–195 | H_loc "exactly integer spectrum" on every lattice computed; observed gaps 2 (k=1), 1 (k=2,3) | M-002 + C-026/X-001 numerically-supported | class PASS; numbers hand-typed (Issue 7); "exactly" Issue 6 |
| 18 | 197–201 | Conjecture 1 "[restricted to the six computed cases]" | X-001 numerically-supported on 6 cases; G-001 Q2: Conjecture | **FAIL (M)** — statement covers 9 cases; Issue 4 |
| 19 | 202–204 | "numerically-supported observation … never as a general theorem"; no prior statement found | X-001, NOVELTY.md | PASS |
| 20 | 206–212 | Table 3 "H_loc on refined lattices, staircase and tents" | M-005 | **FAIL (M)** — Issue 5 |
| 21 | 222–229 | Scope and caveats | D-003/D-004, A-016 | PASS |
| 22 | 233–239 | E1 | M-006 numerically-supported | PASS (numerical, k-range explicit). `H_leg` is the symmetrised legacy operator per NOTATION.md — consistent with `eigenvalues_sym` used for the table |
| 23 | 249–254 | E2 | C-007, C-008 (verified) | PASS ("not produced by any code in the legacy repository" is C-007's own wording) |
| 24 | 257–268 | Lemma 3 | M-009 proved | PASS |
| 25 | 269–272 | "The **published** values β = `\valBetaLegacy`, γ = `\valGammaLegacy` ± `\valGammaLegacySE` satisfy this identity exactly" | M-009; legacy.json | **FAIL (H)** — Issue 8 |
| 26 | 272–276 | 3-param fit b, A ≠ 0 "an **equally good** fit" | C-013 (gives b, A only) | **FAIL (L)** — no goodness-of-fit comparison is recorded in legacy.json `fits` or C-013; either add residual/χ² values from JSON or drop "equally good" |
| 27 | 278–288 | E4 facts | C-010, C-005, C-015, C-021, addendum_k16.md | PASS on class; numbers see Issue 10 |
| 28 | 292–294 | Conclusions: minimal-torus gap equals 1 for each computed k (Lemma 1 + Observation 1) | M-007 + M-001 | k-range PASS; exactness Issue 6 |
| 29 | 294–297 | lattice observed gaps "e.g. 2 at k=1 and 1 at k=2,3"; Conjecture restricts to computed cases | X-001 | class PASS; hand-typed (Issue 7) |
| 30 | 297–301 | "No power-law or Λ-scaling gap can exist … whenever the P_v genuinely commute" (Lemma 2; commutation cited LW05/KKR10 + checked numerically) | M-002 proved + C-002 cited | PASS (properly conditional) |
| 31 | whole file | any "for all/every/any k", arbitrary-k, or beyond k=2..12 claims | — | PASS, except the unscoped sentence at l.47–48 (item 5) |

## 2. Numeric literals in §3–§5 (lines 107–303, `%BEGIN-RESULTS`…`%END-RESULTS`)

Method: stripped `\val…`, `\texttt{…}`, `\cite[..]{..}`, `\ref/\label/\input/\includegraphics{…}` and listed every remaining digit run.

- **No literal outside 0–20 remains** (T-085 is satisfied). All remaining literals are k-labels, lattice sizes, exponents, the ranges 2..12 / 3..12, set elements {0,1}, Lemma algebra (½, 2, 4), `6j`, `SO(3)`, `k=16`.
- **Hand-typed threshold** `$[-10^{-8},10^{-8}]$` (l.236) and "within `$10^{-8}$` of `$0$`" (l.245): not an observed value, and it matches the hard-coded `abs(x) < 1e-8` in `src/tvtorus/cli.py:192`, so correct; but it is not in `values.tex` or recorded in `results/legacy.json` provenance params. L: add a `\valTolNearZero` macro (or record the threshold in the JSON).
- **Hand-typed observed gap values (R-046)**: `$2$ for $k=1$ and $1$ for $k\in\{2,3\}$` (l.194–195), `\operatorname{gap}(\Hloc) = 2 … =1` (l.199–200), `$2$ at $k=1$ and $1$ at $k=2,3$` (l.295–296). Values are **correct** (they match `results/explore_x001.json`, round(gap) = 2,2,2,1,1,1). But PLAN.md S-014 action 3 / R-046 says *every* observed gap in §3–§5 comes from a macro or generated table; the OUTLINE exempts the §5 "e.g." values as illustrative, but not the §3 ones. See Issue 7.
- **`\texttt{1152}` and `\texttt{39304}`** (l.278–279): equal to `results/legacy.json` `payload.published.table_II[].N` (1152, 39304) — correct values, but hand-typed; OUTLINE E4 row says legacy numbers come via `\val…` macros from `payload.published`. Wrapping in `\texttt` evades T-085 rather than satisfying the rule. Issue 10.
- Everything else numeric is a `\val…` macro or a generated table.

### Cross-check of every `\val…` macro against the JSON (independently recomputed)

| Macro | values.tex | Independent recomputation from results/*.json | Match |
|---|---|---|---|
| `\valLegacyEfiveKfour` | −0.4738 | legacy.json k=4 `E5` = −0.47383703 | yes |
| `\valLegacyTableIKfour` | 0.3412 | `published.table_I_delta_num["4"]` = 0.3411561 | yes |
| `\valNtwoByTwoKthree` | 5600 | counts.json (3,2,2) `formula` = 5600 (= enumerated) | yes |
| `\valNthreeByTwoKthree` | 288000 | counts.json (3,3,2) `formula` = 288000 (= enumerated) | yes |
| `\valLegacyMinEigMax` | −2.443 | max over k of `min_eig` = −2.44321 (k=3) | yes |
| `\valLegacyMinAbsE` | 10^{-3} | min over k of min\|eigenvalues_sym\| = 1.0489e-3 (k=12) | yes (L: prints as a bare power of ten; "1.0×10^{-3}" would read less like an order of magnitude) |
| `\valBetaLegacy` | 0.7902 | `fits.beta` = 0.79020 | yes — but it's our refit, not the published value (Issue 8) |
| `\valGammaLegacy` / `SE` | 0.8951 / 0.009448 | `fits.gamma` / `gamma_se` | yes — same caveat |
| `\valLegacyThreeParamA/ASE/B` | −0.2149 / 0.03696 / 0.414 | `fits.three_param` A, A_se, b | yes |
| `\valMaxIdemErrMin` | 1.7e-15 | max `idem_err` over minimal records = 1.665e-15 | yes |
| `\valMaxSymErrMin` | 1.7e-16 | max `sym_err` = 1.665e-16 | yes (unused in main.tex) |
| `\valTolProj`, `\valTolSpec` | 10^{-10} | TAU_NUM = 1e-10 (NOTATION τ_num) | yes |
| **`\valMaxDevSpec`** | **1.4e-15** | max over k, over **individual eigenvalues**, of dist to {0,1} = **3.55e-15** (k=12); per-k: 1.7, 1.8, 2.3, 2.0, 1.8, 2.3, 3.2, 3.4, 3.0, 3.6 (×1e-15) for k=2..12 | **NO — Issue 1** |
| `\valGammaKplusTwo` | 1.028 | `fits.gamma_kplus2` | yes (unused) |

Generated tables (`table_minimal/lattice/legacy/counts/explore.tex`) were spot-checked row by row against the JSON: all N, ker_dim, error and gap entries match.

## 3. Issues (for the calling session to fix in main.tex or make_values.py)

**Issue 1 (H) — `\valMaxDevSpec` is computed from cluster means, so the Main result's error bound is wrong.**
`scripts/make_values.py` computes `max_dev_spec = max(max(abs(v - round(v)) for v, _ in r["levels"]) …)`, but `levels`
(`src/tvtorus/spectrum.py:levels`) stores the **mean** of each eigenvalue cluster. Averaging cancels errors. The raw
`eigenvalues` in `results/minimal_k2_12.json` deviate by up to 3.55e-15 (k=12); the stored `gap` field itself (0.9999999999999969,
i.e. 3.1e-15 off) already contradicts a 1.4e-15 bound. So l.157–158, "spec(H_min) lies within the measured deviation
`$\valMaxDevSpec$` of the set {0,1}", is **false as printed**. Fix: compute from `r["eigenvalues"]`
(`max(min(abs(e), abs(e-1)) for e in r["eigenvalues"])`), giving ≈3.6e-15; regenerate. Same bug in `scripts/make_figures.py:86`
(F-001a is labelled max_i|E_i − round(E_i)| but plots cluster means). The claim remains far inside τ_num = 1e-10, so no
conclusion changes; only the printed number and figure are wrong.

**Issue 2 (H) — F-002 caption attributes (k+1)² to Proposition 1.** l.185: `${(k+1)}^2$ (solid line, Proposition~\ref{prop:counting})`.
Proposition 1 (M-003) proves N_T = Σ S_{0j}^{-F}, i.e. dim of the *label space* C(k+3,3), not the ground-space dimension (k+1)²,
which is M-004 (numerically-supported). This upgrades M-004 to "proved" by misattribution. make_figures.py itself labels the line
"TV prediction (k+1)²". Fix: "(solid line: the TV state-space dimension (k+1)², see~\cite{TV92,Rob95,BK10})" or similar.

**Issue 3 (H/M) — M-004 worded as established in the Introduction (and presupposed in §3).**
l.49–51: "the underlying facts (commuting-projector Hamiltonians have integer spectra; the TV torus state space has dimension
${(k+1)}^2$) are established consequences of the cited literature". EVIDENCE_LOG M-004: numerically-supported; no Tier-1 source gives
the (k+1)² formula; D-010 mandates "consistent with". Fix, e.g.: "…integer spectra (Lemma 2), and the observed ground-space
dimension ${(k+1)}^2$ is consistent with the Turaev--Viro state-space dimension of the torus (see~\cite{TV92,Rob95,BK10})".
Also l.176: change "agrees with the TV state-space dimension for the torus, consistent with …" to "is consistent with the TV
state-space dimension ${(k+1)}^2$ of the torus expected from $\mathrm{TV}=|\mathrm{RT}|^2$ …" (the citation there is otherwise correct and
correctly cites no theorem number).

**Issue 4 (M) — Conjecture 1 is wider than the six computed cases.** l.198–200: "On $T_{2\times2}$, $T_{3\times2}$ and $T_{3\times3}$
…, gap = 2 if k=1 and gap = 1 if k∈{2,3}." Read literally that is 3 lattices × 3 levels = 9 cases; computed are only
(1,2,2), (1,3,3), (1,3,2), (2,2,2), (3,2,2), (2,3,2). Not computed: (2,3,3), (3,3,3) and (3,3,2) — the last was attempted and failed
out-of-memory (lattice_tents_optional.json, S-009-D1). This contradicts the environment's own title "[restricted to the six computed
cases]" and EVIDENCE_LOG ("numerically-supported on all 6 computed cases"). (The same looseness is in EXPLORATION.md l.8, which main.tex
copied.) Fix: enumerate the cases, e.g. "For $(k,L_x,L_y) \in \{(1,2,2),(1,3,2),(1,3,3)\}$, gap = 2; for $(k,L_x,L_y)\in\{(2,2,2),(2,3,2),(3,2,2)\}$,
gap = 1", or say explicitly "for the $(k, T)$ pairs of Table~\ref{tab:explore}". Note also that l.296 ("Conjecture 1 restricts this
pattern to the cases computed") is then accurate only after this fix.

**Issue 5 (M) — Table 3 (`tab:lattice`) labels two different operators as H_loc, so it appears to contradict Conjecture 1.**
The three "cylinder" rows are I − P_T (single staircase projector, gap 1 by Lemma 1); the "tents" rows are H_loc = Σ_v(I − P_v).
At (1,2,2) the table shows gap **1** (cylinder) and gap **2** (tents) under a caption "H_loc on refined lattices" and column
header dim ker H_loc, while Conjecture 1 states gap(H_loc) = 2 at k=1 on T_{2×2}. l.192–193 also cites this table for "H_loc …
exactly integer". Fix: caption should say the cylinder rows are $I-P_T$ (the staircase cross-check), not H_loc, and that gaps are
therefore not comparable across constructions (header change is in make_values.py's `table_lattice_tex`).

**Issue 6 (M) — "exactly" inferred from a numerical Observation.** Lemma 1 / Lemma 2 need P² = P (and commutation) exactly;
Observation 1 establishes them only to ~1e-15 (M-005, numerically-supported). Exactness actually rests on the TV gluing property of
the cylinder amplitude (cited, TV92 §2.3) / the LW commuting-projector construction (C-002). The abstract (l.21–22) and Conclusions l.297–300
state this condition correctly; these places do not:
- l.20: "has spectrum exactly $\{0,1\}$" → "has spectrum $\{0,1\}$ (to within `\valMaxDevSpec`)" or move "exactly" behind the "whenever" clause.
- l.47–48: "the correctly constructed operator has an exactly integer spectrum with no $k$-dependent gap at all" — also lacks the k-range; add "at every computed $k$" and the projector condition.
- l.160–162: "Since $P_{T_{\min}}$ is, to this same numerical precision, an exact symmetric idempotent (Observation 1), Lemma 1 makes the gap exactly $1$ … not an approximation to $1$." Numerical precision cannot make a matrix exactly idempotent. Suggest: "Since $P_{T_{\min}}$ is the TV cylinder amplitude, an idempotent by the TV gluing axioms~\cite[\S 2.3]{TV92} (confirmed numerically to `\valMaxIdemErrMin`, Observation 1), Lemma 1 gives gap exactly 1 …".
- l.192–193, l.294–295 ("exactly integer" for H_loc): add "given exact commutation (verified to `…`)".
- l.172 (F-001 caption) "filled circles, exactly $0$": the plotted H_min minimum eigenvalue is ~1e-16, not exactly 0; say "zero to machine precision".
(EVIDENCE_LOG's M-007 rationale says "P is genuinely a projector, proved" — that is itself stronger than M-005's recorded class; recommend correcting it too.)

**Issue 7 (M, R-046) — hand-typed observed gap values in §3 and §5.** l.194–195, l.199–200, l.295–296 (quoted in §2 above). Values correct, but
R-046/PLAN S-014 action 3 require macros or generated tables. Options: add `\valGapXKone`/`\valGapXKtwoThree` macros computed from
`explore_x001.json` (asserting uniformity across cases in make_values.py), or rephrase §3 to "the gaps listed in Table~\ref{tab:explore}"
and keep the Conjecture's statement (a conjectured value, not an observation). The §5 "e.g." values are exempted by OUTLINE; the §3 ones are not.

**Issue 8 (H) — E3 calls this project's refit values "published".** l.269–270: "The published values $\beta = \valBetaLegacy$,
$\gamma = \valGammaLegacy \pm \valGammaLegacySE$ satisfy this identity exactly". These macros come from `legacy.json payload.fits` —
this project's re-analysis of Table I (0.7902, 0.8951 ± 0.0094). The published values are in `payload.published`: `claimed_beta` = 0.79,
`claimed_gamma` = 0.895 ± 0.01. Worse, refit γ equals (1+β)/2 by construction (that is Lemma 3), so "satisfy this identity exactly"
is circular for the refits; it is only informative for the published pair ((1+0.79)/2 = 0.895, which does hold). Fix: add macros
from `payload.published` (e.g. `\valBetaPublished`, `\valGammaPublished`, `\valGammaPublishedErr`) and state the identity for those;
if the refit is kept, label it "our refit of Table I".

**Issue 9 (L) — Observation 1's bound macro covers only T_min.** l.143 applies `\valMaxIdemErrMin` (max over `minimal_k2_12.json` only) to
"$\Hloc$ on every refined lattice we computed". It happens to hold (lattice max idem/sym = 1.28e-15 < 1.7e-15), but it isn't generated from the
lattice JSON, and the two T_{3×2} explore cases record no `sym_err`, so "symmetric" is unmeasured there. Also the reference is only
Table~\ref{tab:minimal}. Fix: a macro over all computed cases, cite tab:lattice/tab:explore too, and note that sym_err was not recorded for T_{3×2}.

**Issue 10 (L) — `\texttt{1152}`, `\texttt{39304}` (l.278–279) are hand-typed legacy numbers.** Correct against
`published.table_II`, but OUTLINE's E4 row requires `\val…` macros from `payload.published`; `\texttt` is meant for code/data output,
not a way around T-085. Fix: `\valLegacyTableIINtwoByTwo`, `\valLegacyTableIINthreeByTwo`.

**Issue 11 (L) — `10^{-8}` threshold** (l.236, 245) hand-typed; correct (matches cli.py) but unrecorded in JSON/macros.

**Issue 12 (L) — uncited assertions:** l.178–180 (k+1 is the RT/Chern–Simons single-chiral-half count) and l.275 ("an equally good fit") have no recorded evidence; cite/support or soften.

## 4. What passed cleanly

- No withdrawn phrase (0.895, IR-regulated, curvature-induced, breathing mode as a claim, topological condensate, (k+1)-fold) outside `legacyquote`.
- No "for all / every / any k" claim; M-007/M-006 ranges (2..12, 3..12) are stated explicitly everywhere except l.47–48.
- Lemmas 1–3 and Proposition 1 are exactly the proved statements M-001, M-002, M-009, M-003; numerically-supported statements use Observation/Conjecture.
- The TV92 pinned locator (Thm 1.3.A, §2.3) is used only for the triangulation-independence / state-space realisation claim, never for (k+1)²; no theorem number is claimed for (k+1)².
- X-001 appears only as a Conjecture with the novelty-search caveat and no "theorem" language (apart from its over-wide scope, Issue 4).
- All `\val…` macros except `\valMaxDevSpec` match their JSON sources; all generated tables match the JSON.

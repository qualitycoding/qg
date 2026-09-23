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

---

## S-016 action 3b: R-046 integer-literal audit (fresh-context Opus review, 2026-09-23)

Reviewer: independent fresh-context subagent (Claude Opus), 2026-09-23. No reliance on the S-014 fix claims: every
number below was re-derived from the current `manuscript/main.tex` (348 lines), `manuscript/generated/values.tex`,
`manuscript/generated/table_*.tex` and the raw `results/*.json`. main.tex, values.tex and the tables were **not** edited.

Region audited: `%BEGIN-RESULTS` (l.109) to `%END-RESULTS` (l.317) = §3 Results (incl. §3.1 Scope and caveats),
§4 Erratum, §5 Conclusions. Method as in the S-014 pass: strip `\val…`, `\texttt{…}`, `\cite[..]{..}`,
`\ref/\label/\input/\includegraphics{…}`, list every remaining digit run, classify each; then scan the stripped
`\texttt{}` spans and spelled-out number words separately.

Regeneration check: `.venv/bin/python scripts/make_values.py --stdout` is byte-identical to the committed
`values.tex`, and each of the five `table_*tex()` functions reproduces the committed `table_*.tex` exactly, so the
on-disk generated files are current with `results/*.json`. Every `\val…` used in main.tex is defined in values.tex.

### A. Hand-typed digit runs remaining in §3–§5

| main.tex line(s) | literal(s) | classification | correct vs JSON? | R-046 status |
|---|---|---|---|---|
| 113–136 | 0, 1, 2 in Lemmas 1–2 and proofs ({0,1}, P², 0<rank<N, {0,…,V}) | mathematical content of proved lemmas | n/a | exempt (structural) |
| 143, 159, 305 | `k = 2,\dots,12` | computed-k range | yes: minimal_k2_12.json `params.k` = [2..12], 11 records | exempt (range label) |
| 144, 160, 180, 189 | `(k+1)^2` (exponent 2, k+1) | symbolic formula for observed dim ker / rank | yes: ker_dim = rank = (k+1)² for all 11 T_min records; ker_dim = (k+1)² for all 3 staircase, 4 tents, 6 explore records | not a digit result; each instance is backed by table_minimal/lattice/explore → OK |
| 161 | `\binom{k+3}{3} - (k+1)^2` | symbolic multiplicity of eigenvalue 1 | yes: independently counted raw eigenvalues near 1 of H (= near 0 of P) = C(k+3,3) − (k+1)² for every k=2..12 (e.g. k=12: 455−169 = 286) | OK (derivable from table_minimal N and dim ker columns) |
| 146, 235 | `T_{2\times2}`, `k=1`, `\pm1` | case label; ±1 gauge | gauge check is T-036 (tests), not a results/*.json value | exempt |
| 165, 305 | "gap exactly $1$", "minimal-torus gap equals $1$" | value **proved** by Lemma 1 (its statement contains "exactly 1"), not a measurement | also matches table_minimal gap column (`1` for every k; raw `gap` field 0.99999999999999{69..96}) | borderline; acceptable as a theorem value — no change required |
| 182, 191 | `k+1` | v1's claimed formula | `published.claimed_torus_degeneracy` = "k+1" | exempt (legacy formula) |
| 200–201, 204–206 | `k=1`, `k∈{2,3}`, the six `(k,L_x,L_y)` triples, `T_{2×2}`, `T_{3×2}`, `T_{3×3}` | case labels | triples = explore_x001.json `params.cases` exactly (6 cases) | exempt; gap values themselves are now macros |
| 239 | `SU(2)`, `SO(3)` | group names | n/a | exempt |
| 244, 294, 296 | `6j` | notation | n/a | exempt |
| 246 | `k=3,\dots,12` | computed-k range | yes: legacy.json `params.k` = [3..12], 10 records, every `min_eig` < 0 | exempt |
| 255 | `$0$` | reference point of the near-zero window | n/a | exempt |
| 260 | `k=4`, `E_5` | case label / index | n/a | exempt |
| 268–276 | 0, 1, 2, 4, ½ in Lemma 3 and proof | algebra of proved lemma | n/a | exempt |
| 282 | `k^{-2}` | definition Λ = k⁻² | n/a | exempt |
| 287 | `\ne 0` | comparison | n/a | exempt |
| 291–292 | `2\times2`, `3\times2`, `k=3` | case labels | table_II rows "2x2", "3x2"; k=3 inferred from table_II minimal row N=20 = C(6,3) and δ=0.4073 = Table I k=3 (JSON table_II has no `k` field) | exempt |
| 295 | `\qint{k+2}` | notation | n/a | exempt |
| 298 | `k=16` | label of legacy addendum script | research/claims.json | exempt |
| **309–310** | **"observed gaps of, e.g., $2$ at $k=1$ and $1$ at $k=2,3$"** | **observed gap values of H_loc (Conjecture 1 data)** | yes: round(gap) over explore_x001.json = 2,2,2 (k=1), 1,1,1 (k=2,3) | **VIOLATION (hand-typed observed gaps; see Issue N1)** |

Stripped `\texttt{}` spans in the region (17): all are file paths (`results/*.json`, `math/proofs/M-00x.md`,
`figure\_4\_breathing\_mode.py`, `spectra\_data.csv`, `generate\_6j\_symbols.py`, `6j\_table\_k4.json`,
`research/addendum\_k16.md`). **No result number is hidden in `\texttt{}` any more** (the S-014 `\texttt{1152}` /
`\texttt{39304}` are gone). The single `\cite[…]` locator is `Thm.~1.3.A, \S 2.3` (TV92), not a result.

Spelled-out numbers (not digit runs, so outside T-085; listed for completeness): "six cases" (= 6 explore records,
correct); "the one case checked" (T-036 gauge check); "exactly twice the published Table I values", "average of the
five lowest eigenvectors", "three single-edge flip terms", "two output files", "in one case, an inadmissible label
triple" — all legacy-audit facts sourced in research/claims.json (C-007/C-008/C-010/C-021 wording "exactly 2x
Table I", "average of the 5 lowest eigenvectors", "three single-edge 'flip' operators"; the inadmissible triple is
visible in legacy.json `json_table_check`: (½,½,½) has half-integer sum). Not observed spectral numbers of this
project's operators, so not R-046 items.

### B. Every `\val…` macro used in §3–§5, independently recomputed from raw JSON

| Macro (line) | values.tex | Independent recomputation (raw JSON, by hand/python) | Match |
|---|---|---|---|
| `\valMaxIdemErrAll` (145, 163) | 1.7×10⁻¹⁵ | max `idem_err` over minimal (11) + staircase (3) + tents (4) = 1.6653e-15 (T_min k=9 and k=10); max `sym_err` over same = 1.665e-16; so max(idem,sym) = 1.665e-15 → 1.7e-15. Including the 6 explore records does not change it (max 5.1e-16) | yes (see Issue N3 on label/coverage) |
| `\valTolProj` (146), `\valTolSpec` (174) | 10⁻¹⁰ | script constant TAU_NUM = 1e-10 (a tolerance, not a result) | yes |
| `\valMaxDevSpec` (160) | 3.6×10⁻¹⁵ | max over k, over **each raw eigenvalue** in `minimal_k2_12.json` `eigenvalues`, of min(\|e\|, \|e−1\|) = **3.5527e-15 (k=12)**; per k=2..12: 1.67, 1.78, 2.33, 2.00, 1.78, 1.78, 2.33, 3.22, 3.44, 3.00, 3.55 (×1e-15). Rounds up to 3.6e-15, so "within" is true. Consistent with the stored `gap` fields (worst 0.9999999999999969, 3.1e-15 off) | **yes** |
| `\valGapKone` (200, 204) | 2 | explore_x001.json k=1 records (1,2,2),(1,3,3),(1,3,2): gap = 1.9999999999999996, 1.9999999999999951, 1.9999999999999987 → all round to 2 | yes |
| `\valGapKtwoThree` (201, 205) | 1 | (2,2,2),(3,2,2),(2,3,2): 1.0000000000000044, 0.9999999999999887, 1.0000000000000027 → all 1 | yes |
| `\valTolNearZero` (246×2, 255) | 10⁻⁸ | script constant TAU_DEG = 1e-8 (matches `src/tvtorus/cli.py:192` hard-coded `abs(x) < 1e-8`; recorded as `tau_deg` only in explore_x001.json params, **not** in legacy.json) | value yes; provenance see Issue N4 |
| `\valLegacyMinEigMax` (248) | −2.443 | max over k=3..12 of legacy `min_eig` = −2.443205 (k=3); recomputed min(`eigenvalues_sym`) per k agrees with `min_eig` for all 10 k | yes |
| `\valLegacyMinAbsE` (248) | 10⁻³ | min over k of min\|`eigenvalues_sym`\| = 1.0489e-3 (k=12). 2-s.f. rounding is 1.0×10⁻³; `_sci` drops a unit mantissa | yes (L: prints as a bare power of ten, see N5) |
| `\valLegacyEfiveKfour` (260) | −0.4738 | legacy.json k=4 `E5` = −0.4738370254 | yes |
| `\valLegacyTableIKfour` (261) | 0.3412 | `published.table_I_delta_num["4"]` = 0.3411561 | yes |
| `\valBetaPublished` (279) | 0.79 | `published.claimed_beta` = 0.79 | yes |
| `\valGammaPublished` / `SE` (279–280) | 0.895 / 0.01 | `published.claimed_gamma` = 0.895, `claimed_gamma_err` = 0.01; check (1+0.79)/2 = 0.895 exactly, so "satisfy this identity exactly (to the reported precision)" is true | yes |
| `\valBetaLegacy` (283) | 0.7902 | `fits.beta` = 0.79020046 | yes |
| `\valGammaLegacy` / `SE` (283) | 0.8951 / 0.009448 | `fits.gamma` = 0.89510023 (= (1+β)/2 = 0.89510023 to 2e-16), `gamma_se` = 0.00944757 (= beta_se/2 exactly) | yes |
| `\valLegacyThreeParamB` (287) | 0.414 | `fits.three_param.b` = 0.41395491 (%.4g prints 0.414) | yes |
| `\valLegacyThreeParamA` / `ASE` (287) | −0.2149 / 0.03696 | `three_param.A` = −0.21489094, `A_se` = 0.03695762 (A/A_se ≈ 5.8, so "≠ 0" is supported) | yes |
| `\valLegacyTableIINtwoByTwo` (291) | 1152 | `published.table_II[triangulation="2x2"].N` = 1152 | yes |
| `\valLegacyTableIINthreeByTwo` (292) | 39304 | `published.table_II[triangulation="3x2"].N` = 39304 | yes |
| `\valNtwoByTwoKthree` (293) | 5600 | counts.json (3,2,2) `formula` = `enumerated` = 5600 | yes |
| `\valNthreeByTwoKthree` (293) | 288000 | counts.json (3,3,2) `formula` = `enumerated` = 288000 | yes |

All 24 distinct macros used in §3–§5 match an independent recomputation. No wrong-valued macro remains.

### C. Generated tables spot-checked against raw JSON

- `table_minimal.tex` (all 11 rows): N = C(k+3,3), dim ker = (k+1)², max(idem,sym) and gap agree with the JSON, e.g.
  k=2: max(1.554e-15, 0) → 1.6e-15; k=9: 1.665e-15 → 1.7e-15; k=12: 8.33e-16 → 8.3e-16; gap `_g(0.99999…)` → `1`. OK.
- `table_lattice.tex` (all 7 rows): e.g. staircase (2,2,1): N 36, ker 9, idem 1.277e-15 → 1.3e-15, gap 1; tents (1,2,2):
  max(5.13e-16, 5.55e-17, 2.22e-16) → 5.1e-16, gap 2; tents (3,2,2): comm 1.249e-16 dominates → 1.2e-16; (1,3,3): N 1024,
  ker 4, gap 2. Operator column now distinguishes `I-P_T` (cylinder) from `H_loc` (tents). OK.
- `table_explore.tex` (all 6 rows): N, dim ker, rounded gap and max(idem,comm) match, e.g. (2,3,2): N 8256, ker 9,
  gap 1, max(4.64e-17, 1.457e-16) → 1.5e-16. OK.
- `table_legacy.tex` (all 10 rows): min eigenvalue (4 s.f.), smallest |E| recomputed from `eigenvalues_sym`, and
  n_near_zero (recounted with \|E\|<1e-8: 0 for every k) match, e.g. k=5: −6.467, 8.5e-3; k=10: −34.54, 1.2e-3. OK
  (k=12 row prints `10^{-3}` — same formatting quirk as N5).
- `table_counts.tex` (all 17 rows): formula = enumerated for every case, e.g. (4,2,2) 42065 = 42065. OK.

No table-generation error found.

### D. Status of the S-014 review's R-046-relevant issues (current main.tex)

| S-014 issue | Current state | Verdict |
|---|---|---|
| **Issue 1 (H)** `\valMaxDevSpec` from cluster means | `scripts/make_values.py:306` now uses `r["eigenvalues"]` (raw, per eigenvalue); values.tex l.21 = 3.6×10⁻¹⁵; independent max = 3.5527e-15 (k=12). Main result l.159–160 is now true as printed. `scripts/make_figures.py:88` (F-001a) also switched to raw eigenvalues. Minor remaining note: the JSON field `eigenvalues` is spec(P_{T_min}) (`cli.py:107` `eig_p`), not spec(H_min); the distance to {0,1} is invariant under e ↦ 1−e, so the bound is correct for spec(H_min) up to one ulp — no change needed | **FIXED** |
| **Issue 7 (M)** hand-typed observed gaps | §3: l.200–201 and the Conjecture l.204–205 now use `\valGapKone` / `\valGapKtwoThree` (asserted uniform over explore_x001.json in make_values.py:315–318). §5: l.309–310 still hand-types "$2$ at $k=1$ and $1$ at $k=2,3$" | **PARTIALLY FIXED** — see N1 |
| **Issue 8 (H)** refit values called "published" | l.279–280 now use `\valBetaPublished` (0.79), `\valGammaPublished` (0.895) ± `\valGammaPublishedSE` (0.01) from `payload.published`; the refit (0.7902, 0.8951 ± 0.009448) is explicitly labelled "Our own re-fit …" (l.282–285) with the circularity of the identity for a refit stated. All values verified above | **FIXED** |
| **Issue 10 (L)** `\texttt{1152}`, `\texttt{39304}` | l.291–292 now `\valLegacyTableIINtwoByTwo` (1152) and `\valLegacyTableIINthreeByTwo` (39304), from `published.table_II`; no `\texttt`-wrapped number remains in §3–§5 | **FIXED** |
| (adjacent) Issue 9 (L) Observation 1 bound covers T_min only | now `\valMaxIdemErrAll` (T_min + staircase + tents); but see N3 | **PARTIALLY FIXED** |
| (adjacent) Issue 11 (L) `10^{-8}` hand-typed | now `\valTolNearZero` at l.246, 255; but sourced from a script constant, not JSON — see N4 | **PARTIALLY FIXED** (not an R-046 item: a threshold, not an observed number) |

### E. New / remaining issues

**N1 (M, R-046) — §5 Conclusions l.309–310 still hand-types observed H_loc gaps.** "with observed gaps of, e.g.,
$2$ at $k=1$ and $1$ at $k=2,3$". Values are correct (explore_x001.json round(gap) = 2,2,2 / 1,1,1), but they are
observed values (Conjecture-1 data; Lemma 2 only guarantees an integer ≤ V, not these values), and PLAN.md S-014
action 3 states R-046 without exception: "Every observed spectral number (gaps, multiplicities, dim ker) in §3–§5
comes from a `\val…` macro or a generated table". OUTLINE.md row 3's parenthetical ("the 'e.g.' values in §5 are
illustrative only") conflicts with that PLAN wording, and the S-014 review relied on it; this pass does not accept an
OUTLINE note as overriding the PLAN rule, particularly now that the macros exist. Fix (one line, no wording change):
`observed gaps of, e.g., $\valGapKone$ at $k=1$ and $\valGapKtwoThree$ at $k=2,3$`.

**N2 (L, adjacent, not counted) — commutation evidence for the two T_{3×2} Conjecture cases is in Table explore, not
Table lattice.** l.197–199: "On every refined lattice triangulation we computed, the tents rows of
Table~\ref{tab:lattice} confirm pairwise commutation of the $P_v$"; likewise l.139 and l.308 cite only
`tab:lattice`. The tents rows cover (1,2,2), (2,2,2), (3,2,2), (1,3,3) only; (1,3,2) and (2,3,2) exist only in
explore_x001.json, whose `comm_err` (1.9e-16, 1.5e-16) appears only merged into `max(idem,comm)` in
Table~\ref{tab:explore}. The claim is true, but the cited table does not contain it for 2 of the 6 cases. Fix: cite
`Tables~\ref{tab:lattice},~\ref{tab:explore}` at l.139, l.198, l.308.

**N3 (L, adjacent, not counted) — Observation 1 (l.143–146) bound: coverage and label.** (a) The text bounds
max(idem_err, sym_err) by `\valMaxIdemErrAll`, which is the max of `idem_err` only; it holds because max `sym_err`
(1.7e-16) is smaller, but the macro name/definition does not match what is printed. (b) The macro omits the explore
records, so the T_{3×2} lattices ((1,3,2), (2,3,2)) are "refined lattices we computed" not covered by it (their
`idem_err` 1.9e-16 / 4.6e-17 are under the bound, so the number is still true), and explore_x001.json records **no
`sym_err`**, so "symmetric" is unmeasured on T_{3×2} (the S-014 Issue 9 residual). (c) l.163 uses the all-case macro
for P_{T_min} alone, where `\valMaxIdemErrMin` is the precise one (same printed value, 1.7e-15). Fix: define
`\valMaxProjErrAll` = max over idem and sym, over all computed records including explore, and either record sym_err
for T_{3×2} or say "symmetric (where measured)"; use `\valMaxIdemErrMin` at l.163.

**N4 (L, adjacent, not counted) — `\valTolNearZero` and `\valTolProj/Spec` are script constants.** make_values.py's
docstring says "All numbers are derived from results/*.json", but TAU_DEG (1e-8) and TAU_NUM (1e-10) are literals in
the script that duplicate `cli.py`'s hard-coded 1e-8. legacy.json provenance does not record the near-zero threshold
used to compute `n_near_zero`. They are tolerances, not observed results, so not R-046 violations; but a change in
cli.py would silently desynchronise Table legacy's caption from its own column. Fix: record the threshold in
legacy.json provenance params and read it (explore_x001.json already records `tau_deg`).

**N5 (L, polish, not counted) — `_sci` prints a unit mantissa as a bare power of ten.** `\valLegacyMinAbsE` =
`10^{-3}` for 1.0489e-3, and Table legacy's k=12 row shows `$10^{-3}$` directly under k=10's `$1.2\times10^{-3}$`,
which reads like an order of magnitude rather than a 2-s.f. value. Separately, `_sci` rounds to nearest, so an
upper bound printed as "within X" (`\valMaxDevSpec`, `\valMaxIdemErrAll`) could round *down* below the true max in a
future re-run (today both round up: 3.553→3.6, 1.665→1.7). Fix: print `1.0\times 10^{-3}`; round upper-bound macros
upward (ceil on the mantissa).

**N6 (L, robustness, not counted) — gap macros assert rounded uniformity only.** make_values.py:315–318 asserts
`round(gap)` is uniform but not that \|gap − round(gap)\| is small, so a non-integer gap (e.g. 1.4) would still print
as `1`; table_explore likewise prints only `round(gap)`. Today the worst \|gap − round(gap)\| over explore is 1.13e-14
((3,2,2)), so nothing is hidden. Fix: add `assert abs(gap - round(gap)) < TAU_NUM` for each record.

Out of region, noted only: Intro l.48–49 says "the six lattice cases of \S\ref{sec:erratum}'s companion results" —
the six cases are in §3 (Table explore), not §4 Erratum; the reference looks wrong. The Abstract (l.20–22) still
asserts "exact projector … spectrum exactly {0,1}" unconditionally (S-014 Issue 6 territory; not audited here).

### F. Verdict

**R-046: NOT CLEAN — 1 issue remains:**

1. main.tex l.309–310 (§5 Conclusions): replace the hand-typed `$2$` and `$1$` with `\valGapKone` and
   `\valGapKtwoThree` (N1). (If the project instead decides to keep OUTLINE's "illustrative e.g." exemption, record
   that decision against PLAN.md's R-046 wording in DEVIATIONS.md; after the one-line fix no exemption is needed.)

Every `\val…` macro in §3–§5 (24 distinct) matches an independent recomputation from raw JSON, including the
corrected `\valMaxDevSpec` = 3.6e-15; all five generated tables regenerate byte-identically and match spot-checked
JSON rows; S-014 Issues 1, 8 and 10 are fixed, Issue 7 is fixed in §3 but not §5. N2–N6 are low-severity provenance
and polish items that do not block R-046.

### N1 resolved (2026-09-23, same session)

Fixed directly: main.tex Conclusions (former l.309-310) now reads `$\valGapKone$ at $k=1$ and
$\valGapKtwoThree$ at $k=2,3$` instead of hand-typed `$2$`/`$1$`, using the macros already defined
in generated/values.tex (the same ones already used in §3). No JSON/values.tex/make_values.py change
needed -- purely a main.tex wording fix. R-046 verdict after this fix: CLEAN (no remaining §3-§5
hand-typed observed-result literals). N2-N6 remain open as low-severity, non-blocking items.

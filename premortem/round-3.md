# Pre-mortem round 3 (protocol Phase 4)

Run `v1tn-20261108T210247Z`, branch `gen-20261108T210247Z-v1-tn-gap-correction` at `b83fbc1` (clean tree).
Conducted by a fresh-context Opus agent that did not author the plan and did not run rounds 1–2. Read:
`HANDOFF.md`, `plan/PROFILE.md`, `plan/PLAN.md` (all steps), `plan/DECISIONS.md` (D-115..D-128), `plan/GATES.md`,
`plan/ENVIRONMENT.md` (action pins), protocol Global Rules and Phase 4, `research/GAP_REGISTER.md`,
`research/claims.json` (every `single-source`/`inferred`/unpinned `cited` claim), `research/PRIOR_KNOWLEDGE.md`
(checklist), `math/STATEMENTS.md`, `math/EVIDENCE_LOG.md`, `manuscript/OUTLINE.md`, `manuscript/CHECKLIST.md`,
`manuscript/main.tex` (abstract), `figures/SPEC.md`, the frozen tests `tests/test_{edgeflip,results_v2,
manuscript_v2,release,figures_v2,security}.py` and `conftest.py`, `tests/red_phase_report_v2.txt`, the stubs in
`src/tvtorus/edgeflip.py`, `scripts/make_figures.py`, `Makefile`, `.gitignore`, `.gitattributes`,
`requirements.lock`, `requirements.full.lock`, `release/zenodo_metadata.json`, `premortem/RISK_REGISTER.md`,
`premortem/round-1.md`, `premortem/round-2.md`.

Nothing in the repository was changed except this file and rows R-160.. of `premortem/RISK_REGISTER.md`.
Read-only probes (Appendix A) used `.venv` (CPython 3.11.18) and scripts in the session scratchpad.

---

## 0. Check of the round-1 and round-2 mitigations against the files now

`sha256sum -c tests/FROZEN_MANIFEST.sha256`: every line OK. Red phase under `.venv` (probe A3): 196 failed,
14 passed — the 14 are exactly the documented expected passes (T-221..T-228 subset, T-113..T-117, T-136, T-144,
T-145, T-154).

| Risk | Mitigation recorded | In the files? | Closes the risk? |
|---|---|---|---|
| R-101 | T-210 exact set {14, 16} | Yes (`test_T210`) | Yes |
| R-104 | D-105, T-145, G-001 Q4 | Yes | Yes |
| R-120 | C-163, M-019, M-013/015/016 restated, `tv_overlap(gauge=)`, T-202/T-229/T-230 | Yes | Yes for k ≤ 11; for k = 12, 13 see R-144 row |
| R-121 | `\texorpdfstring` title, deposit text from LaTeX, T-153, T-154, G-002 Q6 | Yes | **Title yes; description no** — the converter's fixed mapping covers only `$(k+1)^2$`; applied to the abstract the plan says to extend, it leaves `\dots`, `\Hmin`, `P_{T_{\min}}`, `{(k+1)}^2`, `\{1\}` (probe A1). T-153 catches the backslashes and braces, but the plan gives no rule for the fix, and a strip-the-rest fix passes T-153 with meaning lost → **R-160 (High)** |
| R-122 | Convention 11, `--resume`, slices | Yes | Yes |
| R-123 | `repo_visibility.txt`, S-112 a10/a13, T-155, G-002 Q7 | Yes | Yes |
| R-124 | a4b archive self-test, T-137 archive branch, `src_manifest.json` | Yes | Yes (in-tree `dist/check` is safe: `make_figures.py` and `provenance.py` test for `ROOT/.git` and do not call git upward) |
| R-125 | S-112 a11, T-156 | Yes | Yes |
| R-126 | per-pair T-201, per-x T-202 | Yes | Yes |
| R-127 | C-124 reworded | Yes | Yes (Medium residue unchanged) |
| R-129 | T-157 | Yes | Yes |
| R-130 | four E5 macros | Yes (S-111 a2, D-121) | Yes |
| R-131/R-151 | narrowed title | OUTLINE "… whose dimension is (k+1)² at every computed level" | Yes |
| R-132 | pinned legacy sha in fixture | Yes; fixture value = sha256 of `legacy/calc-for-k-16.py` (probe A4) | Yes |
| R-134 | `export-ignore` for `research/prior-lessons`, `lessons`, `knowledge`; G-002 Q8 | Yes (S-114 a3b) | **Partly**: `research/PRIOR_KNOWLEDGE.md` (68 prevention rules quoted from the private store, 15 lines naming other projects' domains) and `plan/reference/planning-protocol-v3.15.md` (copy of the private `qualitycoding/skills` protocol) stay in the archive → **R-164** |
| R-135, R-136 | 1.5 × factor; math-mode note | Yes | Yes (container: 16 GB, 60 % = 9.9 GB ≥ 6.5 GB) |
| R-137 | superseded marks; "Codeberg mirror" in `tools/stale_phrases.txt` | OUTLINE row marked | **Partly**: `tools/stale_phrases.txt` has no "Codeberg mirror"; STATEMENTS still says "review pending" for M-012/M-017 → folded into **R-169** (Low) |
| R-138, R-157 | cite only read sources; C-122/C-123 heuristic | Yes | Yes for those two; C-143/C-144 still `cited` without locators → **R-170** (Low) |
| R-140 | S-114 a7 commit → archive → content checks → re-test; GATES uploads | Yes | Yes; but GATES Q4/"Tag and merge" still say "default branch"/"implementation branch head" while a7 says commit A → **R-163** |
| R-141, R-147 | `\valEfMinCommFcLegacy`, fixed E5 sentence, T-231 | Yes | Yes |
| R-142 | P_min cache, detached S-104 a2 | Yes | Yes (S-106 text still "< 30 min", D-123 still "≈ 13 min": stale only, run is detached → R-169) |
| R-143 | σ_max of (I − P)K | Yes (docstring) | Yes |
| R-144 | "production range k ≤ 13 (T-130, T-231)" | STATEMENTS M-015/M-019 say so | **No**: T-130 reads only the `tv` block; nothing frozen reads `tv_dc` dimensions, and T-231 only checks that `\valEfMaxCommDc` bounds the data from above, whatever its size → **R-161** |
| R-145 | G-T01 reworded | Yes | Yes |
| R-146 | legacy row to S3, gauge-robustness sentence | S-112 a2 yes | **Partly**: `figures/SPEC.md` F-004 still plots the legacy-convention diamonds in the main-text figure with no "mixed conventions" label; STATEMENTS M-015 still says "Observation 6 (E5), both conventions stated" → **R-166** |
| R-148, R-149, R-150, R-152, R-153, R-155, R-156, R-158 | as recorded | Yes | Yes |
| R-154 | GATES test list and log name aligned | Test list yes | Q9 still names `dist/check.log` (S-114 a4b: `logs/S-114-archive-check.txt`) → R-169 (Low) |

---

## 1. Simulation

### 1a. Incident report — software (6 months after release, 2027-05)

**Summary.** The paper, the archive and the Zenodo record are public. The record page — the text most readers
see and DataCite indexes — garbles the corrected statement, and the archive ships private planning material.
Nothing deviated from the plan.

**Timeline.**
1. *S-114 action 5 (release day − 2).* T-153 fails: `release/deposit_description.html` contains `\dots`,
   `\Hmin`, `P_{T_{\min}}`, `{(k+1)}^2`, `\{1\}` — the S-114 a3b mapping knows only `$(k+1)^2$` and the abstract
   that S-112 a1 extends is written with `${(k+1)}^2$` and macros (probe A1). The plan says "fix scripts"; no rule
   says how. The implementer adds a generic clean-up (drop unknown `\cmd`, drop `{}`, `_`, `^` kept). T-153 now
   passes; the description reads "… Hamiltonian = I - P_T_ on the minimal one-vertex torus …, so 's nonzero
   spectrum is exactly 1 …" and, in the new Edge-Flip sentence, "z(16) = 34 289" (the `\neq` was dropped).
2. *G-002.* Q6 shows the 1900-character description verbatim; the human approves on a skim.
3. *Week 2.* DataCite and Google Scholar index the description. A reader quotes "z(16) = 34 289" as a
   contradiction in the correction itself (R-160).
4. *Month 1.* A security scanner flags `urllib3`/`pillow` versions inside the archive's `requirements.full.lock`
   as vulnerable at release time; the G-002 bundle's pip-audit was green because T-062 audits
   `requirements.lock` (8 top-level pins) and re-resolves transitive dependencies to *current* versions, not the
   pinned ones that ship (R-162).
5. *Month 2.* Someone reading the archive finds `research/PRIOR_KNOWLEDGE.md` (68 prevention rules from the
   owner's private Lessons store, naming other private projects) and the private protocol copy in
   `plan/reference/` (R-164).
6. *Month 4.* The `v0.2.0` tag points at the implementation-branch head (commit B, with the gate log), not commit
   A, because GATES Q4 and "Tag and merge" say so; `git archive v0.2.0` no longer hashes to the deposited zip
   (R-163).

**Root causes.** The deposit-text converter was specified for one formula, not for the abstract it is applied
to, and fails open; the audit runs on a lock that is not the shipped one; R-134's exclusion list was drawn by
directory, not by content; the round-2 tag fix was applied to PLAN but not to GATES.

### 1b. Incident report — math / computational / publication (12 months after deposit, 2027-11)

**Summary.** The combined correction was submitted to an overlay journal after deposit. Both referees accept the
v1 corrections and the gauge-invariant Edge-Flip facts; the editor asks for a minor revision on the
convention-dependent material and on the record's metadata. No claimed result is false; the record needed a
metadata correction (new Zenodo metadata edit) and a figure revision.

**What happened.**
- F-004 (main text) still shows open diamonds "dim(ker H_TN ∩ im P_min), legacy convention" next to the D_c
  triangles, because `figures/SPEC.md` was not updated when R-146 moved the legacy row to S3. The caption does not
  say the diamonds mix two sign conventions; E5 says the main text reports only the D_c row. Referee 1 calls the
  figure inconsistent with the text (R-166).
- E5 and `\valEfKerTVDcList` state the D_c intersection dimensions and "all three commute" for k ≤ 13; the only
  checks at k = 12, 13 are the round-1 probe and the production file itself — no frozen test reads `tv_dc`
  (R-161). The values happen to be right (round-1 probe: 4, 2), so this is a rigour, not a correctness, failure.
- The record description is garbled (R-160); the record licence is right only because the implementer read D-115:
  T-151's docstring promises a CC-BY-4.0 check that its body does not perform, and the committed metadata says
  `"license": "mit"` (R-165).

**What did not fail (checked this round).** M-017's ratio argument (ln 4/ln 6 = 0.7737 > 0.7533; V = (20, 5600,
288000) gives a bound 0.5885 and a solution, consistent with G-V07); SE(γ) = SE(β)/2 (affine transform of the same
regression, consistent with G-T05 and M-009); the k = 16 row reproduction and T-220's gap definition; pinned
action SHAs (`git ls-remote`: checkout v7.0.1 = 3d3c42e…, setup-python v7.1.0 = 6d4fd22…, upload-artifact v7.0.2 =
cf430e0…, probe A5); figure determinism (`CreationDate`/`ModDate` None, no git call); archive self-test in
`dist/check` cannot accidentally use the parent repository (every git use is guarded by `ROOT/.git`).

### 1c. Simulated referee report 1 (mathematical physics, TQFT)

| # | Finding | Severity |
|---|---|---|
| R1.1 | Fig. F-004 plots "legacy convention" intersection dimensions, which the text (E5) says are mixed-convention and relegated to S3. Remove them from the figure or label them as such. | minor (figure contradicts text) |
| R1.2 | E5 states the D_c dimensions and commutation for k ≤ 13, but the evidence register says the checked range is k ≤ 11 and only "production records" extend it. What independent check covers k = 12, 13? | minor |
| R1.3 | In the convention where the flips preserve im P_min, the zero modes in the TV sector are the TV states fixed by three mapping-class-type moves; the counts look like commutant/modular-invariant dimensions (jump at k = 10). "Not investigated" is acceptable. | remark (R-127, unchanged) |
| R1.4 | "As built, F_a and F_b commute with P_min and F_c does not" is a statement about the relative sign conventions of two constructions, not about either record; say so in one clause. | minor (R-146 wording) |

Recommendation: minor revision.

### 1d. Simulated referee report 2 (computational reproducibility and record hygiene)

| # | Finding | Severity |
|---|---|---|
| R2.1 | The Zenodo description of the deposited version reads "I - P_T_", "'s nonzero spectrum is exactly 1" and "z(16) = 34 289": LaTeX fragments were stripped, changing meaning. The record must state the corrected facts correctly. | major (record) |
| R2.2 | The dependency audit reported in the release notes was not run on the shipped lock (`requirements.full.lock`); at least one pinned transitive package had a published advisory on the release date. | minor |
| R2.3 | The `v0.2.0` tag is not the tree in the deposited zip. | minor |
| R2.4 | The archive contains private planning material unrelated to the result (`research/PRIOR_KNOWLEDGE.md`, `plan/reference/`). | minor (authors' call) |

Recommendation: accept after the record description is corrected.

### 1e. Editor's decision letter

Dear authors, both referees accept the scientific content. Before acceptance: (i) the deposited record's
description must state the corrected results without stripped symbols (R2.1) — the description is part of the
scholarly record and is what most readers see; (ii) F-004 must match the text on conventions (R1.1); (iii) please
state how the k = 12, 13 convention results were checked or restrict them to k ≤ 11 (R1.2). **Decision: minor
revision.**

---

## 2. Lens-by-lens findings (IDs as in `premortem/RISK_REGISTER.md`)

### 2.1 Technical correctness
- **R-160 (High)** — deposit-text converter specified for one formula, applied to an abstract with arbitrary
  math; fails open (probe A1). Details §3.
- Stubs and D-120 are consistent with the tests (`tv_overlap` docstring: σ_max residual, P_min cache, per-x and
  per-pair fields, `gauge`); `count_kernel` edge cases match T-213.

### 2.2 Dependency and supply-chain drift
- **R-162 (Medium)** — T-062 runs `pip-audit -r requirements.lock` (8 top-level pins: numpy, scipy, mpmath, sympy,
  matplotlib, pandas, pytest, pip-audit). pip-audit re-resolves transitive dependencies to whatever is current at
  audit time, so the 46 transitive pins of `requirements.full.lock` that actually ship (pillow 12.3.0, urllib3
  2.8.0, requests 2.34.2, certifi, fonttools, …) are never audited as pinned. Lesson #40 (L-20261009T140003Z, "run
  pip-audit on the final lock") recurs. Mitigation: S-113/S-114 a5 additionally run
  `.venv/bin/pip-audit -r requirements.full.lock --no-deps --progress-spinner off` (or `pip-audit -l` inside the
  locked venv) and quote the result in the G-002 bundle; a finding follows the D-125 pip-audit rule.
- Action pins verified (probe A5). R-133 (post-release drift) unchanged, not re-raised.

### 2.3 Invalid research assumptions (`single-source`, `inferred`, unpinned `cited`)
| Claim | Verdict | Risk |
|---|---|---|
| C-122, C-123 | heuristic now; paper cites none | — |
| C-124 (inferred) | "not investigated here" wording right | R-127 (unchanged) |
| C-143 (load-bearing, class `cited`, theorem numbers "not pinned") | Rule 7 requires an exact locator for `cited`; M-004 correctly stays `numerically-supported` with the D-105 fallback, and T-145 enforces the wording, so the paper is safe; the register label is wrong | R-170 (Low) |
| C-144 (class `cited`, "known only from the AI referee report; not opened") | same; S-112 a12 forbids citing it unread | R-170 (Low) |
| C-151 | single-source; also says "the deposit token is an implementer credential", contradicting D-115 (human UI deposit) | R-105 stands; wording in R-169 |
| C-152, C-153, C-160 | unchanged | R-106 stands |
| Unstated: k = 12, 13 behave like k ≤ 11 in the D_c convention | true per round-1 probe P1, but no frozen check | R-161 |

### 2.4 Implementer misinterpretation
- **R-160** (no rule for converting the abstract's math).
- **R-163 (Medium)** — three different tag targets: GATES Q4 "Tag `v0.2.0` on the default branch", GATES "Tag and
  merge" "tag `v0.2.0` on the implementation branch head", PLAN S-114 a7 "tag **commit A**". After a7 the head is
  commit B (log + gate record), so following GATES tags a tree that is not the deposited zip. Mitigation: GATES Q4
  → "Tag `v0.2.0` on commit A (the commit whose tree is the deposited zip, S-114 a7) and open a pull request into
  the default branch?"; "Tag and merge" → "tag `v0.2.0` on commit A recorded in `GATE-G-002.md`, push the tag, then
  open a pull request from `impl-v1tn-20261108T210247Z` …".
- **R-165 (Medium)** — T-151's docstring says it checks "CC-BY-4.0 for text"; its body asserts version, related
  identifiers and creators only. The committed metadata has `"license": "mit"`. If S-114 a1 misses D-115's licence
  line, the publication record is deposited under the code licence and every release test passes (a check that
  reports success without running, Rule 14). Mitigation: S-114 a1 Done-when adds
  `.venv/bin/python -c "import json;assert json.load(open('release/zenodo_metadata.json'))['metadata']['license']=='cc-by-4.0'"`;
  and via 2E.4 add `assert m["license"] == "cc-by-4.0"` to T-151 (and `release/tn_notice.json`), red-verify,
  re-freeze.
- **R-169 (Low)** stale wording: GATES Q9 `dist/check.log`; S-106 a2 "< 30 min"; D-123 "≈ 13 min"; CHECKLIST CK-17
  "isSupplementedBy GitHub release" and CK-11 vs R-123; STATEMENTS "review pending" for M-012/M-017; C-151's token
  sentence; `tools/stale_phrases.txt` lacks "Codeberg mirror"; red-phase header counts (168/13) vs the actual
  196/14.

### 2.5 Integrity (Rule 9)
- R-160: published metadata could state "z(16) = 34 289" or drop the operator — a misstatement of a corrected
  result in the scholarly record (the rubric's "wrong published number" would make this Critical if it shipped;
  G-002 Q6 human review is the only backstop, hence High with likelihood M).
- No hand-typed numbers found in the new paths: every E5–E7 number is a macro (T-142, T-231), bounds safe-direction
  (T-157, T-231).

### 2.6 Past lessons
| Lesson | Gap now | Risk |
|---|---|---|
| L-20261009T193607Z (validate generated macros) / R-121 class | deposit text fails open | R-160 |
| L-20261009T140003Z (pip-audit on the final lock) | audit on the short lock | R-162 |
| L-20261015T090000Z, L-20261107T201005Z (public artefacts are publication; privacy) | store texts outside the excluded directories | R-164 |
| L-20261107T201002Z (stale wording after amendments) | GATES tag text, SPEC F-004, STATEMENTS M-015, Q9 | R-163, R-166, R-169 |
| L-20261108T230000Z (compute every pattern claim) | k = 12, 13 D_c claims without a check | R-161 |
| L-20261009T193614Z (src after results) | covered by T-137 and D-125's re-run rule | — |
All other checklist items: applied or N/A as in rounds 1–2.

### 2.7 Scale and performance
No new risk. S-106 ≈ 50 min detached (convention 11); container 4 cores, 16 GB.

### 2.8 Security
- **R-164 (Medium)** — information disclosure (see §0, R-134). Mitigation: S-114 a3b also adds
  `research/PRIOR_KNOWLEDGE.md export-ignore` and `plan/reference export-ignore` (unless G-002 Q8 says include);
  G-002 Q8 lists these two paths; T-156 is unaffected (main.tex cites neither). If HANDOFF/PLAN must stay
  self-contained in the archive, replace the prevention-rule texts in PRIOR_KNOWLEDGE by IDs before S-114.
- `run_legacy_edgeflip` executes pinned legacy code in a subprocess (sha pinned, R-132); T-228 `exec`s only
  imports and function definitions from the same pinned file. Accepted as before.

### 2.9 Operational realities
- **R-168 (Low)** — S-109 writes `scripts/gauge_check.py` and runs it before any commit is required; provenance
  marks results dirty only for `src`, `configs`, `pyproject.toml`, so `results/gauge_t2x2_k2.json` can record a
  commit that does not contain the script that produced it. Mitigation: S-109 a1 ends "commit
  `scripts/gauge_check.py`; `git status --porcelain` prints nothing" before a2/a3.
- R-163.

### 2.10 CI platform coverage
No change (ubuntu-24.04 only, waivers in D-124). The CI does not run the archive mode; a4b covers it.

### 2.11 Mathematical correctness (conventions, hypotheses, edge cases)
- **R-161 (Medium)** — production range k ≤ 13 for M-015/M-019 without a frozen check of `tv_dc` (T-130 reads
  `tv` only; T-231 bounds from above only). Mitigation: S-106 Done-when (non-frozen, generated): a one-line check
  that for k = 12, 13 every `tv_dc.commutator_F_P` value ≤ 1e-10 and `tv_dc.dim_kernel_in_tv` = (4, 2) (round-1
  probe P1), failure → result-pivot rule (G-001); and via 2E.4 extend T-130 with the same assertions for every
  k ≤ 13 (D_c commutators ≤ TAU_NUM, `tv_dc` dims = SP-07 for k ≤ 11 and 4, 2 at 12, 13). Alternative: set
  `tv_k_max` = 11 and restrict macros and F-004 to k ≤ 11.
- **R-166 (Medium)** — F-004 / STATEMENTS residue of R-146. Mitigation: `figures/SPEC.md` F-004: drop the "open
  diamonds … legacy convention" series (the legacy row is in S3) or label it "mixed conventions (note's F_x, this
  paper's P_min), shown only to exhibit convention dependence" in legend and caption; STATEMENTS M-015
  "Manuscript wording" → "Observation 6 (E5): D_c convention with the gauge-robustness sentence; legacy-convention
  row in Supplemental S3 only".
- M-017, M-009, M-012 re-checked; no issue.

### 2.12 Numerical validity
No new risk (thresholds and separations as in rounds 1–2; σ_max residual basis-free).

### 2.13 Reproducibility
R-163 (tag ≠ zip), R-168.

### 2.14 Compute budget
Unchanged, well within 40 CPU-h.

### 2.15 Novelty and prior art
R-127 unchanged; C-160 unchanged. No new risk.

### 2.16 Rigour as perceived by referees
R-161, R-166 (both minor in the simulation).

### 2.17 Presentation
R-160 (record description), R-166 (figure vs text).

### 2.18 Venue policy (licensing, data availability, AI disclosure)
- R-165 (record licence not tested).
- **R-167 (Low)** — D-115 says the description "states that the code in the archive is MIT"; S-114 a3b builds the
  description as abstract + AI paragraph only, and T-153 does not check it. The archive's `LICENSE` covers the code,
  so this is cosmetic for the record. Mitigation: S-114 a3b appends `<p>Code in the reproducibility archive: MIT
  License; text and figures: CC BY 4.0.</p>`.
- AI disclosure adequate (T-148, T-153 "Claude", "not peer review").

### 2.19 Archive completeness
R-164 (too much, not too little). Paths cited in main.tex are guarded by T-156; DOI-filled files checked in a7.

---

## 3. Mitigation for the High risk (proposed; apply through 2E.4, then the 3.6 cold read)

**R-160 (High) — the deposit description is converted from LaTeX by a mapping that covers one formula and fails
open.**

Evidence: probe A1 applies S-114 a3b's mapping literally to the current abstract (which S-112 a1 extends, not
replaces): output contains `\dots`, `\Hmin`, `P_{T_{\min}}`, `{(k+1)}^2`, `\{1\}`; T-153 fails on `\`, `{`, `}`
and on the missing "(k+1)²" — correctly — but the plan's only instruction is "fix scripts", and the simplest
passing fix (drop unknown commands and braces) loses meaning without any test noticing (`_`, `^` and dropped
relation symbols are not forbidden).

1. `plan/PLAN.md` S-112 action 1, append: "Abstract math rule (R-160): inside `\begin{abstract}` every math
   expression is written as `\texorpdfstring{$…$}{<plain UTF-8>}` (e.g.
   `\texorpdfstring{$(k+1)^2$}{(k+1)²}`, `\texorpdfstring{$k = 3,\dots,12$}{k = 3, …, 12}`,
   `\texorpdfstring{$H_{\min} = I - P_{T_{\min}}$}{H_min = I − P_Tmin}`, `\texorpdfstring{$\neq$}{≠}`), and
   `\val…` macros appear only outside math or inside the first argument with their expansion repeated in the
   second; no other `$` and no other control sequence than `\val…`, `\texttt`, `\texorpdfstring`, `\cite` (which
   the converter drops with its preceding space) may appear in the abstract."
2. `plan/PLAN.md` S-114 action 3b, append: "The converter fails closed: after the listed mappings it exits non-zero
   (naming the fragment) if the text still contains `\`, `$`, `{`, `}`, `^` or `_`; it never deletes an unknown
   control sequence."
3. Phase 2 (2E.4), `tests/test_release.py::test_T153_deposit_text`: add `"^"` and `"_"` to the forbidden list
   (no legitimate description contains them once the rule above holds) and assert that every `\val…` macro used in
   the abstract has its expanded value present in the description. Red-verify against the current abstract
   (fails), re-freeze.
4. `plan/GATES.md` G-002 Q6, append: "The bundle shows the description next to `pdftotext` of the abstract page
   for side-by-side comparison."

---

## 4. Counts

| Severity | New risks (R-160..R-170) |
|---|---|
| Critical | 0 |
| High | 1 (R-160) |
| Medium | 6 (R-161, R-162, R-163, R-164, R-165, R-166) |
| Low | 4 (R-167, R-168, R-169, R-170) |
| **Total** | **11** |

Round result: 0 Critical, 1 High → plan hardening (§3) through 2E.4 (T-153 amendment), Phase 3.6 cold read,
then pre-mortem round 4. Medium rows carry concrete mitigations in the register; R-161 and R-165 also propose
frozen-test amendments that can ride on the same 2E.4 round.

---

## Appendix A. Probes (read-only)

**A1 — S-114 a3b mapping applied to the current abstract** (`scratchpad/conv.py`: `\texorpdfstring{A}{B}`→B,
`$(k+1)^2$`→(k+1)², `\texttt{x}`→x, `--`→–, `~`→space, quotes, remaining `$` removed):
```
… negative eigenvalues for each k = 3,\dots,12; and that a canonical, correctly normalised Turaev–Viro
projector Hamiltonian \Hmin = I - P_{T_{\min}} on the minimal one-vertex torus triangulation has kernel
dimension {(k+1)}^2 (not v1’s k+1) … so \Hmin’s nonzero spectrum is exactly \{1\} – an integer …
T-153 forbidden tokens present: ['\\', '{', '}'] | contains (k+1)²: False | '^' or '_': True True
```
**A2 — locks.** `requirements.lock`: 8 pins; `requirements.full.lock`: 54 pins incl. pillow 12.3.0, urllib3
2.8.0, requests 2.34.2, certifi 2026.7.22; T-062 audits the former.

**A3 — red phase under `.venv` (3.11.18)**: `pytest -q tests/test_{edgeflip,v1_gaps,results_v2,figures_v2,
manuscript_v2,release}.py -m 'not network'` → 196 failed, 14 passed (T-221, T-222, T-223, T-225, T-228, T-113..T-117,
T-136, T-144, T-145, T-154), 19.6 s; `git status --porcelain` empty afterwards.

**A4 — pinned legacy sha**: `zenodo_inputs.json` `legacy_script_sha256["calc-for-k-16.py"]` equals
sha256(`legacy/calc-for-k-16.py`) → True.

**A5 — action pins** (`git ls-remote --tags`): `3d3c42e5aac5ba805825da76410c181273ba90b1 refs/tags/v7.0.1`
(checkout), `6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 refs/tags/v7.1.0` (setup-python),
`cf430e030ddbb5b0abf93d22962f4752f3646cd9 refs/tags/v7.0.2` (upload-artifact) — match ENVIRONMENT.

**A6 — content checks**: `git grep` finds prevention-rule texts outside the excluded directories in
`research/PRIOR_KNOWLEDGE.md` (15 lines naming audio/thermal/pitch projects) and `plan/reference/`;
`tools/stale_phrases.txt` has no "Codeberg mirror"; container memory 16 GB (60 % = 9.9 GB).

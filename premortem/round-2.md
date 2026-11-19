# Pre-mortem round 2 (protocol Phase 4)

Run `v1tn-20261108T210247Z`, branch `gen-20261108T210247Z-v1-tn-gap-correction` at `33cc76b`. Conducted by a
fresh-context Opus agent that did not author the plan and did not run round 1. Read: `HANDOFF.md`, `plan/*.md`
(PLAN, DECISIONS, GATES, ENVIRONMENT, protocol Phase 4 and Global Rules), `research/GAP_REGISTER.md`,
`research/claims.json` (every `single-source` and `inferred` claim and C-163), `research/PRIOR_KNOWLEDGE.md`
(checklist and per-lesson table) and this run's lessons, `math/STATEMENTS.md`, `math/EVIDENCE_LOG.md`,
`math/NOTATION.md`, `manuscript/OUTLINE.md`, `manuscript/preamble.tex`, `manuscript/main.tex` (paths and title),
`figures/SPEC.md`, the frozen tests `tests/test_{edgeflip,results_v2,manuscript_v2,release}.py` and
`tests/test_manuscript.py` (T-085, T-086), the fixture `tests/fixtures/edgeflip_sp07_gauge.json`, the stubs in
`src/tvtorus/edgeflip.py`, `research/spikes/sp07_gauge/`, `Makefile`, `.gitignore`, `.gitattributes`,
`pyproject.toml`, `README.md`, `CITATION.cff`, `release/zenodo_metadata.json`, `premortem/RISK_REGISTER.md` and
`premortem/round-1.md`.

Nothing in the repository was changed except this file and the new rows R-140.. of `premortem/RISK_REGISTER.md`.
Six read-only probes were run with `/home/user/qg/.venv/bin/python` (scripts in the session scratchpad, essentials
and outputs in Appendix A).

---

## 0. Check of the round-1 mitigations against the files now

| Risk | Mitigation claimed | Present in files? | Closes the risk? |
|---|---|---|---|
| R-120 | C-163, M-019, M-013/M-015/M-016 restated, `tv_overlap(gauge=)` per-x/per-pair, T-202 amended, T-229/T-230, OUTLINE/SPEC/GAP/G-001 Q1 | Yes (STATEMENTS M-013, M-015, M-016, M-019; stub docstring; `test_edgeflip.py` T-202/T-229/T-230; SPEC F-004; GATES Q1) | **Mostly.** Probe Q1 confirms that the D_c intersection dimensions are the same in every commuting ±1 gauge found (exhaustive at k = 2, 3; 128-element family k ≤ 10), so the D_c numbers are not a second artefact. Residues: G-T01 still quotes the legacy-convention dimensions "3, 1, 4, 1, 3 at k = 2..6" without naming the convention and keeps "has no stated relation to one" (R-145); evidence range k ≤ 11 vs production/macros/figure k ≤ 13 (R-144); the "legacy convention" intersection is a mixed-convention number presented as an Observation (R-146). |
| R-121 | `\texorpdfstring` + UTF-8 `pdftitle`, deposit text generated from LaTeX, T-153, T-154, G-002 Q6 | Yes | **Title: yes** (probe Q6: `pdfinfo` Title ends "dimension (k+1)²", no hyperref warning). **Description: partly** — frozen T-153 is weaker than the round-1 text: it does not require "(k+1)²", both DOIs or the AI paragraph in the description, and forbids only "(k + 1) (not" (R-150). T-153 runs only after the DOI is reserved (R-158). |
| R-122 | Convention 11, edgeflip `--resume`, explore slices, S-104 split | Yes | **Partly.** The new per-k TV blocks make the *non-slow* tests and S-106 much longer than any estimate in the plan (probe Q5; R-142). |
| R-123 | `release/repo_visibility.txt`, S-112 a10/a15, T-155, G-002 Q7 | Yes | **Partly.** `CITATION.cff` (`repository-code`, `url`) and `README.md` line 53 (`git clone https://github.com/qualitycoding/qg.git`) still name the private repository and ship in the archive; T-155 checks only `main.tex` and the metadata (R-148). |
| R-124 | S-114 a4b archive self-test, T-137 archive branch, `release/src_manifest.json` | Yes | **Partly.** The self-test runs on the first archive only; the archive actually deposited is rebuilt in a7 — before the commit that contains the DOI-filled files — and never re-tested (R-140). The log `dist/check.log` is git-ignored, so the G-002 Q9 evidence is not on the branch (R-149). |
| R-125 | S-112 a13, T-156 | Yes | Yes. |
| R-126 | per-pair T-201, per-x T-202, `commutator_F_P`/`commutator_F_F` | Yes | Yes. |
| R-127 | C-124 reworded; no interpretation | Yes | Yes (Medium residue unchanged). |
| R-129 | T-157, `round_down` | Yes for two macros | **Partly**: T-157 does not cover `\valEfMaxCommFcLegacy`, `\valEfMaxCommDc`, `\valGaugeMaxResidual` (R-141). |
| R-130 | four E5 macros (S-111 a2) | Defined in PLAN | **Partly**: no test requires them to be used (T-142's list is the 25 D-121 macros), and integer lists such as "1, 3, 1, 4, 1, 4" pass T-085 typed by hand (allowed literals 0–20) (R-147). One of the four macros has the wrong semantics (R-141). |
| R-131 | title narrowed | OUTLINE title | **No**: the title "… which has dimension (k+1)²" states M-004 unconditionally, which the mitigation allowed only if M-004 is `cited` (R-151). |
| R-132, R-134, R-136, R-137 | as recorded | Yes | Yes. |
| R-138 | cite only read sources (S-112 a14) | Yes for the paper | Yes for the paper; `research/claims.json` still labels C-122/C-123 `cited` (Low, R-157). |

---

## 1. Simulation

### 1a. Incident report — software (6 months after release, 2027-05)

**Summary.** The paper and the reproducibility archive are on Zenodo. The archive is inconsistent with the
record it belongs to, and a reader's re-run reports a "non-reproducible" result. Nothing deviated from the plan.

**Timeline.**
1. *Release day.* S-114 action 7 is executed literally: "run `make values`, rebuild the PDF, copy it to
   `manuscript/main.pdf`, rebuild and re-hash the archive, commit, push". `git archive HEAD` reads the last
   *commit*, so the deposited `tvtorus-repro-v0.2.0.zip` contains the pre-DOI `values.tex` (placeholder DOI macros)
   and the pre-DOI `manuscript/main.pdf`; the archive's PDF differs from the PDF deposited next to it. T-152
   passed — on the working tree. The archive self-test (a4b) had run on the action-4 archive only (R-140).
2. *Week 1.* A reader runs `make test-release` inside the archive: T-152 fails ("placeholder"), T-153 fails
   (archive PDF Title vs `deposit_title.txt` regenerated after the DOI). The reader reports "the archive's own
   release tests fail".
3. *Week 3.* The reader re-runs `edgeflip_k1_20` on an AMD laptop and compares with `tools/compare_results.py`:
   every `tv.max_kernel_residual` and `tv_dc.max_kernel_residual` differs by up to 1e-2. The quantity is the max
   entry of P_min K − K for an orthonormal basis K of a degenerate kernel, whose basis is arbitrary; a 1e-16
   perturbation of H_TN moves it from 0.601 to 0.587 at k = 4 (probe Q4; R-143).
4. *Month 2.* `CITATION.cff` in the archive names `https://github.com/qualitycoding/qg` (private, 404) as
   `repository-code`; the README tells readers to `git clone` it (R-148).
5. *Month 4.* A student follows the README and runs `make test`: the non-slow part alone now takes ≈ 18 min
   because each `tv_overlap` call rebuilds `cylinder_projector` (k = 11: 111 s) and T-202/T-211/T-229/T-230 call it
   ≈ 60 times (probe Q5; R-142); they assume it hangs.

**Root causes.** Order of commit and `git archive` not fixed; final artefact never re-verified; a basis-dependent
statistic stored and compared at 1e-9; repository URLs outside the two files T-155 checks; no runtime estimate for
the new TV tests.

### 1b. Incident report — math / computational / publication (12 months after deposit, 2027-11)

**Summary.** The combined correction received a major-revision decision on the Edge-Flip part from an overlay
journal to which it was submitted after deposit, and a correction to the record itself (new Zenodo version) was
needed for one number.

**What happened.**
- E5 states, using the macro `\valEfMaxCommFcLegacy` that S-111 a2 defines as "max over 3 ≤ k ≤ 13 of
  `tv.commutator_F_P.c`, 2 s.f. rounded down: a lower bound", that "as built, F_c fails to commute with P_min, with
  a commutator entry of at least 0.43 for 3 ≤ k ≤ 13". The maximum is attained at k = 3 (0.435); at k = 13 the
  value is 0.244 (round-1 probe P1). The printed "lower bound" bounds the maximum, not each k; the sentence is false
  for k = 4..13. T-157 checks no such macro (R-141).
- Observation 6 reports dim(ker H_TN ∩ im P_min) "in the legacy convention" (1, 3, 1, 4, 1, 3, 1, 3, 1, 3, …) next to
  the D_c values. Referee 1 notes that the note never defines P_min: the "legacy convention" number pairs the note's
  F_x with this paper's P_min in mismatched sign conventions and is not a property of either record (R-146).
- Observation 4b is stated for k ≤ 13 (because the macros, F-004 and G-001 table run to 13) while M-019, C-163 and
  the frozen tests T-229/T-230 cover k ≤ 11, and the `tv_dc` block of the production file has no frozen check at
  all (T-130 reads only `tv`) (R-144).
- The title states "the Turaev–Viro state space, which has dimension (k+1)²" while the body uses the D-105 fallback
  "consistent with" wording (R-151).
- Referee 2 re-ran the code and reported the `max_kernel_residual` mismatch (R-143) and the archive problems (R-140).

**Root cause.** Round-1 mitigations were applied as new text and new macros, but the macros' semantics, ranges and
uses were not tied to the statements (M-019's "≥ 0.2 for each k ≥ 3") by a test; the release sequence was not
re-read after action 4b was inserted.

**What did not fail (checked in this round).** The D_c sign convention is not a second artefact: every ±1 diagonal
gauge that makes all three flips commute with P_min gives the same intersection dimension (exhaustive over all
2⁹ and 2¹⁹ gauges at k = 2, 3; all 128 commuting gauges in a 1024-element parity family at each k = 2..10; probes
Q1, Q2). Gauge-invariant statements (z(k), gap, multiplicity, F_x² = I, pairwise non-commutation, H_TN ⪰ 0,
P_leg not idempotent, Tr P_leg, H_leg spectrum, rank/idempotence of P_T and the tents product) are invariant under
any diagonal sign or phase similarity and need no convention statement. The hyperref title now survives (probe Q6).

### 1c. Simulated referee report 1 (mathematical physics, TQFT)

| # | Finding | Severity |
|---|---|---|
| R1.1 | E5 says the commutator of F_c with P_min is at least 0.43 for 3 ≤ k ≤ 13. Your own data file gives 0.244 at k = 13. Please state the minimum over k (or per k). | major (wrong number) |
| R1.2 | Observation 6's "legacy convention" row combines the note's F_x with your P_min written in another sign convention; the note has no P_min. This row is not a property of the note. Keep only the convention in which the flips preserve im P_min, say why it is natural, and say whether the number depends on which such convention is chosen (it should not; please show it). | major |
| R1.3 | Observation 4b is stated to k = 13; the evidence class register and tests stop at k = 11. Align. | minor |
| R1.4 | The title asserts dim 𝓗_TV(T²) = (k+1)², the body says "consistent with". Either cite (TV = RT(Z(C)), Z(C) ≅ C ⊠ C̄) or soften the title. | minor |
| R1.5 | In the commuting convention ker H_TN ∩ im P_min is the space of TV states fixed by three mapping-class-type symmetries; the sequence 1, 3, 1, 4, 1, 4, 1, 4, 1, 7 (jump at k = 10) looks like a commutant/modular-invariant count. "Not investigated" is acceptable but say so explicitly. | minor |
| R1.6 | `max_kernel_residual` (reported in the data) is basis-dependent; report the largest principal-angle sine instead (it is 1.0: some zero mode is orthogonal to the TV space). | minor |

Recommendation: major revision.

### 1d. Simulated referee report 2 (computational reproducibility)

| # | Finding | Severity |
|---|---|---|
| R2.1 | The deposited archive contains a `main.pdf` and `values.tex` without the DOI; its `make test-release` fails; its PDF differs from the deposited PDF. | major (record) |
| R2.2 | `CITATION.cff` and the README in the archive point to a GitHub repository that returns 404. | minor |
| R2.3 | Re-running `edgeflip_k1_20` on another CPU changes `max_kernel_residual` by 1e-2; the compare tool (1e-9) reports the result as not reproduced. | minor |
| R2.4 | `make test` takes ≈ 50 min, ≈ 18 min of it in four non-`slow` tests that recompute the same projector; please cache or mark them slow and state the run time in the README. | minor |
| R2.5 | The Zenodo title reads "Correction to `Spectral gap …'" with a grave accent. | cosmetic |

Recommendation: minor revision of the paper, mandatory fix of the archive.

### 1e. Editor's decision letter

Dear authors, both referees accept the v1 part and the gauge-independent Edge-Flip facts. Before the correction
can stand: (i) the number in E5 that is printed as a bound for every k is the maximum over k and is false for most k
(R1.1); (ii) the "legacy convention" intersection row must be removed from the main text or explicitly labelled a
mixed-convention artefact, and the robustness of the D_c row shown (R1.2); (iii) the deposited archive must match the
deposited PDF and pass its own release tests (R2.1). **Decision: major revision.**

---

## 2. Lens-by-lens findings

Severity per Global Rule 4; likelihood L/M/H. IDs are the rows R-140..R-158 added to `premortem/RISK_REGISTER.md`.

### 2.1 Technical correctness
- **R-140 (High)** — S-114 a7 orders "rebuild and re-hash the archive, commit": `git archive HEAD` then misses the
  DOI-filled `values.tex`, the rebuilt PDF, the Q7/Q8 changes. S-114 a4 says the rebuild happens "in action 8",
  a7 says a7 (contradiction). The final archive is never self-tested (a4b runs once, before G-002).
- **R-143 (Medium)** — `tv_overlap`'s `max_kernel_residual` = max entry of P K − K over an orthonormal kernel
  basis K is basis-dependent (k = 10: 0.877 in the eigh basis, 0.374 after a random rotation; k = 4: 0.601 → 0.587
  under a 1e-16 perturbation of H). D-118 compares it at 1e-9 (S-108 and any third party). Its basis-invariant
  replacement, the largest singular value of (I − P)K, is 1.0 for k = 2..10.
- Stubs, D-120, tests: otherwise consistent (D_c definition `(-1)**(c // 2)` = NOTATION (−1)^{⌊n_c/2⌋}; SP-07
  spike F construction = docstring).

### 2.2 Dependency and supply-chain drift
No new risk above R-133. Pins and action SHAs unchanged since round 1.

### 2.3 Invalid research assumptions (`single-source`, `inferred`, and the new C-163)
| Claim | Verdict | Risk |
|---|---|---|
| C-163 (verified) | Confirmed and strengthened: commuting gauges give one intersection dimension (Q1, Q2). The claim text says k ≤ 11; production uses 13 (R-144). | R-144, R-146 |
| C-122, C-123 (single-source, class `cited`) | Class label still `cited` in claims.json although R-138 downgraded the paper usage. | R-157 (Low) |
| C-124 (inferred) | Unchanged; "not investigated here" wording is right. | — |
| C-143, C-144 | Unchanged; but the title now asserts M-004 unconditionally. | R-151 |
| C-151, C-152, C-153, C-160 | Unchanged (R-105, R-106 stand). | — |
| Unstated: "S-106 < 30 min" and "full suite ≈ 13 min" (D-123) | Falsified by Q5: P_min costs 57 s (k = 10), 111 s (k = 11), ≈ 210 s and ≈ 380 s (k = 12, 13, extrapolated ×1.9/step); `tv` and `tv_dc` each rebuild it. | R-142 |

### 2.4 Implementer misinterpretation
- **R-141 (High)** — `\valEfMaxCommFcLegacy` is a *maximum over k* "rounded down: a lower bound"; M-019 asserts
  "≥ 0.2" *for each* 3 ≤ k ≤ 11. The only macro available for that sentence is the wrong statistic; the implementer
  must guess, and the natural sentence prints a false bound (0.43 vs 0.244 at k = 13). No test checks it (T-157
  covers only two macros).
- **R-142 (Medium)** — S-104 a2's `-m "not network and not slow"` run is written as a foreground command, but now
  includes T-202 (10 P_min builds), T-211 (9), T-229 (22), T-230 (22): ≈ 1100 s single-threaded. Convention 11 only
  detaches commands "expected to exceed 300 s" and gives no estimate for this one; S-106's "< 30 min" estimate
  omits ≈ 27 min of `tv`+`tv_dc` builds. Lesson L-20261108T220000Z (Medium) would recur.
- S-112 actions are numbered 1–10, 13, 14, 15, 11, 12 (Low, R-156).
- **R-153 (Low)** — D-121's macro list and Sources omit the four E5 macros that S-111 a2 adds (and `\valGaugeMaxResidual`);
  an implementer reading D-121 as "the closed list" (S-112 a2 says "every number via a D-121 macro") may skip them.
- **R-154 (Low)** — GATES "Release tests by response" names T-151 and T-152 only, while `make test-release` also runs
  T-153 and T-155; R-124's register row names `logs/archive-mode-test.log`, the plan `dist/check.log` (stale wording).
- S-114 a4 vs a7 rebuild location (part of R-140).

### 2.5 Integrity (Rule 9)
- **R-147 (Medium)** — the R-130 E5 macros are not in any test's required-use list, and T-085 allows the integers
  0–20, so the intersection-dimension lists can be typed by hand and pass.
- R-141 is also an integrity issue (a generated number used for a claim it does not support).

### 2.6 Past lessons
| Lesson | Gap now | Risk |
|---|---|---|
| L-20261108T220000Z (Medium), L-20261009T192617Z | New TV tests and S-106 exceed the call limit without an estimate | R-142 |
| L-20261009T193609Z (Medium) "safe-direction bound + unit test" | Three bound macros without a test; one bound of the wrong statistic | R-141 |
| L-20261009T193610Z "never type a number" | E5 lists typable as integers | R-147 |
| L-20261009T193615Z "hash the released PDF only" / L-20261004T153000Z "verify derived file against a fresh build" | Final archive built from the previous commit, never re-verified | R-140 |
| L-20261009T193608Z (High) "external-state sentences need a command output" | README/CITATION.cff assert a GitHub location that is private | R-148 (Medium: paper and metadata are clean; the archive's README/CFF are secondary) |
| L-20261009T193611Z (High) "wording per evidence class" | Title vs M-004 class | R-151 (Medium, as R-131) |
| L-20261107T201002Z "stale wording after amendments" | G-T01 legacy-convention numbers, "no stated relation" | R-145 |
| L-20261108T230000Z (High) "compute every pattern claim" | M-019's "≥ 0.2 for each k" is supported by the fixture and T-202 for k ≤ 10; production k = 11..13 only via T-130's `tv` block, which does not check the commutator at all | folded into R-144 |
All other checklist items: applied or N/A as in round 1.

### 2.7 Scale and performance
R-142. Production `edgeflip` with `tv_k_max` = 13 and two gauges: ≈ 2 × (220 + 210 + 380) s ≈ 27 min of P_min
builds on top of the ≈ 20 min measured; S-108 repeats it. Within the 4 CPU-h/run limit; detached (convention 11).

### 2.8 Security
No new risk. Archive includes `.gitattributes` exclusions per Q8 (R-134 holds).

### 2.9 Operational realities
- **R-149 (Medium)** — the archive self-test log is `dist/check.log` (S-114 a4b, G-002 Q9) while `dist/` is
  git-ignored; R-124's mitigation named `logs/archive-mode-test.log`, which is also ignored (`logs/*.log`). The
  human answers Q9 without the log on the branch (Rule 6).
- **R-158 (Low)** — T-153/T-155 (release-marked) first run in S-114 a8, after the DOI is reserved; the G-002
  bundle shows no T-153 result.

### 2.10 CI platform coverage
No change; R-124's archive mode is exercised by a4b (with R-140's gap for the final archive).

### 2.11 Mathematical correctness (conventions)
Convention-dependent items re-examined:
1. **D_c vs other diagonal gauges** — invariant among commuting gauges (Q1, Q2): no new risk; the paper should
   say so (folded into R-146's mitigation).
2. **P_min's own gauge (positive-weight)** — rank, idempotence, H_min spectrum invariant; the identification of
   P_T with the TV cylinder at k ≥ 2 rests on rank/idempotence (D-128, caveat (i)); unchanged. The flips commuting
   with P_min in the D_c gauge is supporting evidence; P_min is not covariant under the plain S3 permutation of
   edge labels (else F_c = σF_aσᵀ would commute raw), so "S3 symmetry" statements must be about H_TN only (T-205
   does that). No new risk.
3. **Legacy v1 operator** — E1/M-006 claims (non-idempotence, negative eigenvalues, Tr P_leg = −3.1495) are
   similarity invariants. No risk.
4. **Tents normalisation** — idempotence and rank (k+1)² verified; agreement with the staircase only up to a ±1
   gauge at k = 1 (disclosed). No new risk.
5. **"Legacy convention" intersection** — mixed-convention number presented as an Observation (R-146, Medium).
6. **Basis-dependent residual** — R-143.
7. Ranges: R-144.

### 2.12 Numerical validity
R-143. Thresholds otherwise sound (round 1).

### 2.13 Reproducibility
R-140, R-143, R-148.

### 2.14 Compute budget
≈ +1 CPU-h over round 1's estimate (R-142); well below 40 CPU-h.

### 2.15 Novelty and prior art
R-127 holds. The commuting-convention kernel sequence likely relates to known commutant/modular-invariant counts;
"not investigated" wording required (folded into R-146).

### 2.16 Rigour as perceived by referees
R-141, R-146, R-144, R-151.

### 2.17 Presentation
- **R-150 (Medium)** — T-153 does not require the description to contain "(k+1)²", both DOIs and the AI paragraph,
  and does not forbid "(k+1)2" / "(k+1)^2" (round-1 R-121 text proposed these).
- **R-155 (Low)** — the deposit title will contain "`Spectral gap …'" (grave accent) because the converter has no
  quote mapping and T-153 forces equality with the PDF Title (probe Q6 shows the grave accent in Title).
- R-145, R-151.

### 2.18 Venue policy
R-148 (data availability via private URLs in archive files). AI disclosure unchanged (adequate).

### 2.19 Archive completeness
R-140, R-149.
- **R-152 (Medium)** — S-114 a4b clones `../../legacy.bundle` (the working tree's copy) instead of running the
  archive's own route (`make legacy`, which clones the archive's `legacy.bundle` and checks out `3d5890d`), so the
  self-test passes even if the archive's bundle were missing or different, and the README route is not exercised.

---

## 3. Mitigations for Critical and High risks (proposed; apply through 2E.4, then the 3.6 cold read)

**R-140 (High) — final archive built before the commit and never re-verified.**
1. `plan/PLAN.md` S-114 action 7, replace "run `make values`, rebuild the PDF, copy it to `manuscript/main.pdf`,
   rebuild and re-hash the archive, commit, push and wait for CI" by: "run `make values`, rebuild the PDF, copy it
   to `manuscript/main.pdf`, regenerate the deposit text (action 3b), **commit**; then `git status --porcelain`
   must print nothing; then `rm -f dist/tvtorus-repro-v0.2.0.zip && git archive --format=zip -o
   dist/tvtorus-repro-v0.2.0.zip HEAD`; check `unzip -p dist/tvtorus-repro-v0.2.0.zip manuscript/generated/values.tex
   | grep -F "$(cat release/zenodo_doi.txt)"` succeeds and `unzip -p … manuscript/main.pdf | sha256sum` equals
   `sha256sum manuscript/main.pdf`; re-run action 4b on this archive and run `make test-release` inside
   `dist/check`; record both sha256 values and the 4b result in `GATE-G-002.md`; push; wait for CI. The human
   uploads exactly `manuscript/main.pdf` and this zip."
2. S-114 action 4: change "(rebuilt and re-hashed in action 8 …)" to "(rebuilt, re-hashed and re-tested in action 7
   …)".
3. `plan/GATES.md` G-002 "Branches": add "the human uploads the PDF and archive whose sha256 values are recorded in
   `GATE-G-002.md` after action 7".

**R-141 (High) — the commutator macro bounds the wrong statistic.**
1. `plan/PLAN.md` S-111 a2: replace "`\valEfMaxCommFcLegacy` (max over 3 ≤ k ≤ 13 of `tv.commutator_F_P.c`, 2 s.f.
   rounded down: a lower bound)" by "`\valEfMinCommFcLegacy` (**min** over 3 ≤ k ≤ 13 of `tv.commutator_F_P.c`,
   2 s.f. rounded down: a lower bound valid for every such k)" and keep `\valEfMaxCommDc` (max over k ≤ 13 of the
   three `tv_dc.commutator_F_P` values, 1 s.f. rounded up).
2. S-112 a2, E5: the sentence is fixed: "As built, F_a and F_b commute with P_min to within \valEfMaxCommDc and,
   for every 3 ≤ k ≤ 13, F_c has a commutator entry of at least \valEfMinCommFcLegacy; after the sign change D_c all
   three commute to within \valEfMaxCommDc." (`\valEfMaxCommDc` must then also bound `tv.commutator_F_P.a/b`; define
   it as the max over k of `tv_dc` a, b, c and `tv` a, b.)
3. New frozen test T-231 (Phase 2, `tests/test_manuscript_v2.py`): `\valEfMinCommFcLegacy` ≤ min over 3 ≤ k ≤ 13 of
   `tv.commutator_F_P.c`; `\valEfMaxCommDc` ≥ every value it bounds; `\valGaugeMaxResidual` ≥ `max_residual` when
   `computed`; both commutator macros and the two E5 list macros appear in `main.tex` (closes R-147 too).
   Red-verify, re-freeze.

---

## 4. Counts

| Severity | New risks (R-140..R-158) |
|---|---|
| Critical | 0 |
| High | 2 (R-140, R-141) |
| Medium | 11 (R-142, R-143, R-144, R-145, R-146, R-147, R-148, R-149, R-150, R-151, R-152) |
| Low | 6 (R-153, R-154, R-155, R-156, R-157, R-158) |
| **Total** | **19** |

Round result: 0 Critical, 2 High → plan hardening (Section 3) through 2E.4 for T-231 and the S-111/S-112/S-114
text, Phase 3.6 cold read, then pre-mortem round 3. Medium rows carry proposed mitigations in the register.

---

## Appendix A. Probes (read-only; `.venv`, `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1`)

Common construction (identical to `research/spikes/sp07_gauge/run.py`): F_x from `SU2k(k).sixj` on
`admissible_basis(minimal_torus(), k)`; P = `cylinder_projector(minimal_torus(), k)`; kernel K = eigenvectors of
H_TN with eigenvalue < 1e-8; intersection = number of singular values of (I − P)K below 1e-8.

**Q1 — exhaustive gauge search, k = 2, 3.** For every s ∈ {±1}^N with s₀ = 1, P_s = diag(s) P diag(s); record
whether max_x |[F_x, P_s]| < 1e-12 and dim(ker H_TN ∩ im P_s).
```
k 2 N 10 z 4 valid gauges by ker∩TV dim: {3: 512}  all gauges by dim: {3: 512}
k 3 N 20 z 2 valid gauges by ker∩TV dim: {1: 128}  all gauges by dim: {1: 524288}
```
**Q2 — parity-feature gauges, k = 2..10.** s = (−1)^{Σ v_i f_i} over the 2¹⁰ subsets of features
f ∈ {⌊a/2⌋, ⌊b/2⌋, ⌊c/2⌋, a mod 2, b mod 2, c mod 2, ⌊(a+b+c)/2⌋, ⌊(a+b−c)/2⌋, ⌊(a−b+c)/2⌋, ⌊(−a+b+c)/2⌋}
(twice-spin labels). Commuting gauges and their intersection dimensions:
```
k=2 z=4  {3: 1024 gauges}     k=3 z=2  {1: 128}   k=4 z=8  {4: 128}   k=5 z=3 {1: 128}   k=6 z=12 {4: 128}
k=7 z=4  {1: 128}             k=8 z=16 {4: 128}   k=9 z=5  {1: 128}   k=10 z=23 {7: 128}
```
(every commuting gauge contains ⌊c/2⌋; the D_c values of M-015 are reproduced and unique within the family.)

**Q3 — max_kernel_residual under kernel-basis rotation** (300 random orthogonal Q; σ_max = largest singular value
of (I − P)K):
```
k  z   eigh basis  min over rotations  SVD basis  sigma_max
2  4   0.25        0.271               0.5        1.0
4  8   0.601       0.427               0.707      1.0
6  12  0.758       0.438               0.659      1.0
8  16  0.828       0.389               0.706      1.0
10 23  0.877       0.374               0.629      1.0
```
**Q4 — sensitivity to rounding** (H + E, E symmetric with N(0, 1e-16) entries, three draws):
`k=4: 0.601164, 0.587347, 0.587279, 0.602991`; `k=10: 0.87719 ×4`.

**Q5 — cost of `cylinder_projector(minimal_torus(), k)`** (single thread): k = 6: 2.6 s, 7: 5.9 s, 8: 13.4 s,
9: 28.8 s, 10: 57.2 s, 11: 111.3 s (cumulative k ≤ 11: 220 s); k = 12, 13 not run (5-min probe limit), ≈ 210 s and
≈ 380 s by the observed ×1.9 per step. Flip construction < 0.1 s for all k ≤ 13.

**Q6 — title with `\texorpdfstring{$(k+1)^2$}{(k+1)²}` and UTF-8 `pdftitle`** (pdfTeX 1.40.25, TeX Live 2023):
no "Token not allowed" warning; `pdfinfo` → `Title: Correction to `Spectral gap' and its Edge-Flip technical
note: neither published operator's kernel is the Turaev–Viro state space, which has dimension (k+1)²`.

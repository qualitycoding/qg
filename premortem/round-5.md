# Pre-mortem round 5 (protocol Phase 4) — last permitted round (4.5)

Run `v1tn-20261108T210247Z`, branch `gen-20261108T210247Z-v1-tn-gap-correction` at `29f6e4f` (clean tree before and
after this round). Conducted by a fresh-context Opus agent that did not author the plan and did not run rounds 1–4.
Read: `HANDOFF.md`, `plan/PLAN.md` (conventions and every step), `plan/DECISIONS.md` (D-101..D-128),
`plan/GATES.md`, `plan/ENVIRONMENT.md`, protocol Global Rules 4 and 14 and Phase 4
(`plan/reference/planning-protocol-v3.15.md`), `research/GAP_REGISTER.md`, `research/claims.json` (every
`single-source`, `inferred`, `corroborated` claim), `research/PRIOR_KNOWLEDGE.md` (checklist and application table),
`math/STATEMENTS.md`, `math/EVIDENCE_LOG.md`, `manuscript/OUTLINE.md`, `manuscript/CHECKLIST.md`, `figures/SPEC.md`,
the frozen tests `tests/test_{edgeflip,v1_gaps,results_v2,figures_v2,manuscript_v2,release,performance}.py` and
`conftest.py`, the stubs in `src/tvtorus/edgeflip.py`, `src/tvtorus/provenance.py`, `src/tvtorus/cli.py` (run/resume
path), `scripts/make_figures.py` (meta logic), `tools/timed.py`, `Makefile`, `.gitignore`, `.gitattributes`,
`CITATION.cff`, `release/zenodo_metadata.json`, `research/spikes/sp08_lock_upgrade/*`,
`premortem/RISK_REGISTER.md`, `premortem/round-1.md`..`round-4.md`.

Nothing in the repository was changed except this file and rows R-200.. of `premortem/RISK_REGISTER.md`. Probes
(Appendix A) were read-only, used `.venv` (CPython 3.11.18), and wrote only to the session scratchpad.

Severity is calibrated strictly by Global Rule 4: a problem that a later gate, test or human review would visibly
catch, with a documented workaround, is Medium.

---

## 0. Check of the round-4 mitigations (and earlier) against the files now

`sha256sum -c tests/FROZEN_MANIFEST.sha256`: every line OK. Red phase re-run (probe A1): 196 failed, 14 passed,
2 deselected, as `tests/red_phase_report_v2.txt` documents.

| Risk | Mitigation recorded | In the files? | Closes the risk? |
|---|---|---|---|
| R-180 | pre-DOI archive name; md5/size in `GATE-G-002.md`; GATES "Uploads" comparison; `tools/verify_zenodo_record.py` | Yes (S-114 a4, a7, a8; GATES "Uploads") | **Detection designed, not verified**: the verifier is written after G-002 (a8), has no test and no negative case, and D-125's "review every `tools/` change after S-ADVERSARIAL before G-002" cannot apply to it → **R-202** (Medium; the human's pre-publish comparison in GATES "Uploads" remains as the preventive control) |
| R-181 | S-113 Done-when lists the external-failure cases; S-114 reuses it | Yes (S-113 Done-when, last sentence) | Yes |
| R-182 | lock upgrade at S-000 a1b (SP-08); D-125 lock rule | Yes; `requirements.full.lock.proposed` sha256 = `5f03d3e1…` = ENVIRONMENT (probe A2); SP-08 `run.out`: clean audit, freeze identical, figure/value scripts OK, 38 earlier fast tests pass | Yes |
| R-183 | `publication_type` preprint | Yes (D-115; T-151 asserts it) | Yes |
| R-184 | a7 re-copies deposit text into the metadata | Yes, but the sentence sits after the commit-B sentence while saying "before commit A" → **R-210** (Low) | Yes, with the ordering residue |
| R-185 | CI only on the implementation branch, concurrency, `permissions: contents: read`, 30-min no-start fallback | **In D-124 only.** PLAN S-102 a1 still says "Write `.github/workflows/ci.yml` exactly as D-124: `on: [push, pull_request, workflow_dispatch]`" and names neither `concurrency` nor `permissions` → **R-200** (Medium) | Partly |
| R-186 | "not reproduced by the published script" | Yes (GAP_REGISTER G-T03, OUTLINE run section abstract and E6) | Yes |
| R-187 | abstract cut priority | Yes (S-112 a1) | Yes |
| R-188 | notice metadata assertion | Yes (S-114 a2) | Yes |
| R-189 | creator "G.H.S.C. Research" | Yes (D-115, T-151, S-114 a3) | Yes; residue: `CITATION.cff` has a second author entry (line 26) → **R-208** (Low) |
| R-190 | stale wording | C-151, D-123, S-106 a2, CK-17, CK-19 fixed | Yes; other stale step IDs remain in GAP_REGISTER/TRACEABILITY → **R-206** (Low) |
| R-191 | G-002 Q3 recommends `link` | Yes (GATES Q3, S-114 a7b) | Yes |
| R-101..R-170 | as recorded | Spot-checked: D_c docstring and T-130 `tv_dc` block; T-137 archive branch and `release/src_manifest.json` (S-108 a5a); T-153 (description content, forbidden characters, abstract macros); T-157/T-231 safe-direction bounds; export-ignore lines (S-114 a3b); S-112 a10/a13 (no GitHub URL); `\texorpdfstring` title rule | Yes |

---

## 1. Simulation

### 1a. Incident report — software (6 months after release, 2027-06)

**Summary.** The v2 record, its paper and archive are public. The run itself finished; the failures were in the CI
evidence chain and in the post-deposit verification, and one cost a second Zenodo version. Every step was followed
as written.

**Timeline.**
1. *S-102.* The implementer writes `ci.yml` from S-102 action 1's literal list `on: [push, pull_request,
   workflow_dispatch]` (the step says "exactly as D-124", but the list it quotes is not D-124's), with no
   `concurrency` and no `permissions` block, because neither is named in the step. Every push runs both jobs; the
   pull request opened at G-002 runs them again. R-185's mitigation never reaches the workflow file (R-200).
2. *S-104 → S-108.* Several pushes per hour during S-104/S-105 each start a ≈ 55-minute `test` job on the private
   repository's 2-vCPU runner; none is cancelled. By S-REVIEW the account's included minutes are used up; new runs
   queue and do not start. The D-124 "no start in 30 min" fallback applies, so S-113 is completed locally, which
   weakens the G-002 evidence (no `main-pdf` artefact from a clean runner) but is documented (R-200, R-185).
3. *S-108.* The container is recycled once during the multi-hour regeneration. The detached explore_x001 slices and
   their partial state lived in git-ignored or untracked files (`logs/*.log`, `results/explore_x001.json.partial.json`);
   both vanish with the container. Convention 11 counts this as the first "death"; the re-run succeeds, but a second
   recycle would have turned an environmental event into `BLOCKED.md`. Lesson L-20261105T233000Z was marked "N/A:
   no detached loops" in `research/PRIOR_KNOWLEDGE.md`, although convention 11 introduced them (R-204).
4. *S-113 (after the quota reset, on a second attempt).* The first green-looking run is still in progress after 60
   minutes (queue ≈ 6 min, apt TeX ≈ 4 min, suite ≈ 50 min on a slower core). S-113 action 1 polls "≤ 60 min" and says
   nothing about a run that is still running; the implementer guesses and applies the local fallback a second time
   (R-201).
5. *G-002 → deposit.* The human reserves the DOI in a new-version draft and clicks "Import files" by habit, so the
   draft holds v1's `paper.pdf` and `accompanying_files.tar.gz` next to the new `main.pdf` and archive. The names and
   sizes of the two new files match `GATE-G-002.md`, so the pre-publish comparison passes. After publication the
   implementer writes `tools/verify_zenodo_record.py` (S-114 a8) for the first time: it loops over the `--files`
   mapping and checks each named file's md5, so the two extra files are never looked at; it exits 0. The v2 record
   now serves the withdrawn v1 paper as `paper.pdf` beside the correction (R-202).
6. *Month 4.* A reader downloads `paper.pdf` from the v2 record and cites the withdrawn claim as "v2". Published files
   cannot be removed; the fix is a v3 and an explanatory note.

**Root causes.** A mitigation recorded in a decision (D-124) was not carried into the step that implements it
(S-102). The only content check of the irreversible deposit was specified as prose and first executed after the
deposit, with no test and no negative case. Long-run durability was planned for process death but not for loss of
the container that holds the git-ignored state.

### 1b. Incident report — math / computational / publication (12 months after deposit, 2027-11)

**Summary.** The combined correction was submitted to an overlay journal in mathematical physics. No statement was
found false and every number in the paper matched the archive. The editor asked for a minor revision: one sentence
in Supplemental S3 claimed more than the authors had checked, and the record carried two stray files from v1.

### 1c. Simulated referee report 1 (mathematical physics, TQFT / lattice models)

| # | Finding | Severity |
|---|---|---|
| R1.1 | Supplemental S3 states that the D_c intersection dimensions "are the same in every ±1 diagonal convention that makes all three flips commute with P_min". No proof is given and no statement number is attached. The text of E5 and Figure F-004 cover k ≤ 13. What was actually checked? If the check covers a family of conventions at small k, say so and give the range. | major (overclaim, R-203) |
| R1.2 | M-004 is stated as "consistent with the Turaev–Viro state-space dimension (k+1)²". The identification TV = RT(Z(C)) is standard; a precise reference would help. Not fatal for a correction. | minor (R-104, accepted) |
| R1.3 | The D_c sign convention appears without motivation in E5; one sentence on why it is natural (it makes F_c preserve im P_min) is enough. | minor |
| R1.4 | The kernel counts in the D_c convention (1, 3, 1, 4, 1, 4, 1, 4, 1, 7, …) invite an interpretation; "not investigated" is acceptable for a correction. | remark (R-127) |

Recommendation: minor revision.

### 1d. Simulated referee report 2 (reproducibility and record hygiene)

| # | Finding | Severity |
|---|---|---|
| R2.1 | The v2 record contains four files: the correction, its archive, and v1's `paper.pdf` and `accompanying_files.tar.gz`. A reader of "version 2" can download the withdrawn paper under the name `paper.pdf`. The authors' verification log reports success. | major (record, R-202) |
| R2.2 | The archive's `make test` passed in 52 minutes on my machine. The README should state the expected run time and that TeX Live is needed for the manuscript tests. | minor |
| R2.3 | The CI evidence cited in the gate record is a local run, not a hosted runner; the authors explain why (quota). Acceptable, but the workflow in the archive triggers on every push and pull request, which contradicts the plan the authors publish alongside it. | minor (R-200) |
| R2.4 | The `results/*.json` provenance names commits of a private repository; the archive's `release/src_manifest.json` lets me check the source files instead. Fine. | remark |

Recommendation: major revision of the record (R2.1); the paper is acceptable after R1.1.

### 1e. Editor's decision letter

Dear authors, both referees accept the mathematical content and the reproduction. Before acceptance: (i) restate
the gauge-independence sentence of Supplemental S3 within the range you checked, or remove it (R1.1); (ii) publish a
corrected version of the record without v1's files and explain the extra files in its notes (R2.1); (iii) align the
archived workflow with the stated CI design or say why it differs (R2.3). **Decision: minor revision (paper), major
revision (record).**

---

## 2. Lens-by-lens findings (IDs as in `premortem/RISK_REGISTER.md`)

### 2.1 Technical correctness
- Stubs, D-120, D-121 and the frozen tests are mutually consistent (re-checked T-130, T-131, T-137, T-153, T-157,
  T-231 against the docstrings and the S-111 macro definitions).
- `projector_err` ≥ 1 (T-130) holds with margin: min over x of max|F_x² − F_x| = 2.0 for k = 1..8 (probe A4).
- The intersection count `dim_kernel_in_tv` has no separation guard in its docstring (unlike D-110's kernel count).
  Probe A5 shows it needs none: for k = 2..9 the largest "zero" singular value of (I − P_min)K is ≤ 1.2e-14 and the
  smallest non-zero one is ≥ 0.29 (legacy) and exactly 1.000 (D_c, where H_TN commutes with P_min and the kernel
  splits), a ratio ≥ 8.8e13. No risk.
- **R-202 (Medium)** — the deposit verifier (§2.9).

### 2.2 Dependency and supply-chain drift
- R-182's upgraded lock is in place (probe A2). New advisories between 2026-11-20 and S-000 would hit D-125's
  pip-audit rule, whose condition "keeps every frozen test green" cannot be evaluated at S-000 a1b, when the new tests
  are red by design → **R-209 (Low)**.
- Post-release drift (R-133) unchanged and accepted.

### 2.3 Invalid research assumptions
| Claim / premise | Verdict | Risk |
|---|---|---|
| C-122, C-123, C-124, C-143, C-144 (single-source/inferred, all `heuristic`) | unchanged; not used as `cited` | — |
| C-150 (corroborated) | re-checked in round 4 | — |
| C-151, C-152, C-153, C-160 | unchanged; wording safe | R-105, R-106 stand |
| Premise (unstated): a Zenodo new-version draft contains only the files the human uploads | false in general (the new-version form offers "Import files" from the previous version); not covered by the verifier as specified | R-202 |
| Premise (unstated): the CI `test` job finishes within S-113's 60-minute poll window | unmeasured (no workflow has ever run, round-4 probe A4); planning estimate ≈ 50–60 min plus setup | R-201 |
| Premise (PRIOR_KNOWLEDGE row): "no detached loops (stable environment)" | false since convention 11 | R-204 |
| Premise (S-112 a2): the D_c intersection dimension is the same in every commuting ±1 gauge | supported exhaustively at k = 2, 3 and within restricted families at k = 4..10 (round-2 Q1, Q2; this round's separable family g₁(a)g₂(b)g₃(c) at k = 2..5, probe A3); unchecked at k = 11..13 | R-203 |

### 2.4 Implementer misinterpretation
- **R-200 (Medium)** — S-102 a1 quotes a trigger list that contradicts D-124 and omits R-185's controls.
- **R-201 (Medium)** — S-113 a1 has no rule for a run still in progress at 60 min.
- **R-205 (Low)** — S-108 needs all regenerated results to share one `git_commit` (make_figures asserts it per figure,
  `scripts/make_figures.py` line 66) but never says "no commit between the config runs"; Rule 6's push cadence invites
  one during a multi-hour step. A violation is caught at a5b (`make figures` fails) and costs a re-run.
- **R-210 (Low)** — S-114 a7's R-184 instruction is placed after the commit-B sentence.

### 2.5 Integrity (Rule 9)
- **R-203 (Medium)** — a universal statement without an evidence ID or committed evidence (Rule 7, lesson #4).
- No number is typed: every new number is a D-121 macro (T-142, T-231); the note's printed values enter only from
  `tests/fixtures/tn_published.json` and only inside `legacyquote` (T-144).

### 2.6 Past lessons
| Lesson | Gap now | Risk |
|---|---|---|
| #14 L-20261105T233000Z (detached loops need durable storage, Medium) | application row says N/A, but convention 11 runs detached jobs whose state is git-ignored/untracked | R-204 |
| #4 L-20261009T193611Z (verb per evidence class, High) | S-112 a2's gauge-independence sentence | R-203 (Medium: S-REFEREE checks every claim against its evidence ID, a visible later check) |
| #5 L-20261009T193608Z (external-state sentences need a command output, High) | the verifier's output is the command output, but the command is untested and can pass vacuously | R-202 (Medium: the human's pre-publish comparison is the preventive control) |
| #13 L-20261107T201002Z (stale wording after amendments) | S-102 a1 vs D-124; GAP_REGISTER/TRACEABILITY step IDs | R-200, R-206 |
| #60 L-20261004T102002Z (budgets derived from measured runs) / Rule 14 per-environment targets | S-113's 60-min window and T-063/T-064 time limits are planning-sandbox figures applied to a hosted runner | R-201 |
All other checklist items: applied or N/A as recorded in rounds 1–4.

### 2.7 Scale and performance
- CI duration on the private runner class is unmeasured (R-201). Planning numbers: earlier suite ≈ 13 min, new
  Edge-Flip tests ≈ 20 min + ≈ 10 min slow (D-123, S-104), plus T-160 figures and T-080 LaTeX, plus apt TeX and
  `make venv`.
- S-106 (≈ 50 min) and S-108 (hours, explore_x001 6.5 GB ≤ 60 % of 16 GB) unchanged.

### 2.8 Security
- `permissions: contents: read` is in D-124 but not in S-102 a1 (R-200); a workflow written from S-102 alone gets the
  repository's default token permissions while installing unhashed pins.
- Subprocess/pickle use in `run_legacy_edgeflip` unchanged (S-REVIEW checklist). `tools/git_askpass.sh` ships in the
  archive and contains no secret (reads an environment variable). No new risk.

### 2.9 Operational realities
- **R-202 (Medium)** — the verifier: written after G-002, no test, file set not required to be exact, and the
  "Import files" behaviour of a new-version draft is not mentioned in GATES "Uploads".
- **R-211 (Low)** — after the human merges the pull request, the workflow (push filter on the implementation branch)
  never runs on the default branch; there is no post-release monitoring of the record or the archive. Accepted for a
  one-shot correction.
- **R-212 (Low)** — under the D-124 fallback, local `make test-network` cannot reach api.crossref.org /
  api.datacite.org (blocked in planning, D-106), and S-113's Done-when accepts T-083 failing on an unreachable host,
  so DOIs added to `refs.bib` in S-103 can ship unverified; the G-002 bundle lists the failure but asks no question.

### 2.10 CI platform coverage
- R-200 (trigger/controls not carried into S-102), R-201 (job duration vs poll window). Runner label and action pins
  unchanged (ENVIRONMENT).

### 2.11 Mathematical correctness (conventions, hypotheses, edge cases)
- R-203. Re-checked: M-014's list equals the SP-03 fixture for k = 1..20 and 2(k+1) only at k = 14, 16; M-015's legacy
  and D_c lists equal probe A5 for k = 2..9; M-017's ratio 0.0113/0.0150 = 0.7533 < ln 4/ln 6 = 0.7737; M-018's
  multiplicities and odd-k peaks hold in the fixture; T-110/T-111 values agree with M-017 and G-V07.

### 2.12 Numerical validity
- No new risk (§2.1: intersection count separation ≥ 8.8e13; kernel count per D-110).

### 2.13 Reproducibility
- R-204 (state lost with the container), R-205 (shared `git_commit` across one step's results).
- The archive self-test (S-114 a4b) runs inside `dist/check`, nested in the working tree; the frozen tests that use
  git guard on `(ROOT / ".git").exists()` (T-061, T-137) and provenance's `_is_tvtorus_checkout` checks `ROOT/.git`, so
  the nested location does not leak the parent repository into the test. No risk.

### 2.14 Compute budget
- **R-207 (Low)** — convention 9's CPU budget (≤ 4 CPU-h per run, ≤ 40 total) is informational: `tools/timed.py`
  records CPU after the run and always exits with the child's code (Rule 14 "budgets gate"). Planned use ≈ 2–4 CPU-h,
  an order of magnitude below the limit, so no practical exposure.

### 2.15 Novelty and prior art
- No new risk (C-160; the paper claims no novelty).

### 2.16 Rigour as perceived by referees
- R-203; R-104 (M-004 fallback wording) unchanged at Medium.

### 2.17 Presentation
- Figures: F-003/F-004 specs agree with E5/E6 and the data (F-004 plots D_c only; caption ranges match). No
  figure–text contradiction found.
- R-206, R-208, R-210 (stale or misplaced text).

### 2.18 Venue policy (licensing, data availability, AI disclosure, record metadata)
- No new risk: licence cc-by-4.0 and preprint type (T-151), AI paragraph in the description (T-153), GitHub URL only
  after `Q7=public` (T-155).

### 2.19 Archive completeness
- `history/run-tvrem-20260921T161309Z/` holds no store texts (probe A6); export-ignore lines cover
  `research/prior-lessons`, `research/PRIOR_KNOWLEDGE.md`, `lessons`, `knowledge`. The CLI's untracked
  `results/<name>.json.partial.json` is not git-ignored; if committed by a broad `git add` during S-108 it would ship
  (folded into R-204's mitigation).

---

## 3. Mitigations

**Critical and High: none.** This round finds 0 Critical and 0 High risks, so Phase 4 converges at round 5 (4.5) and
no residual Critical/High risk needs human sign-off.

Recommended text changes for the Medium risks (optional under 4.4; each is plan text only, no frozen test changes):

- **R-200** — `plan/PLAN.md` S-102 action 1: replace "`on: [push, pull_request, workflow_dispatch]`" by "`on: {push:
  {branches: [impl-v1tn-20261108T210247Z]}, workflow_dispatch: {}}`, top-level `permissions: {contents: read}` and
  `concurrency: {group: ci-${{ github.ref }}, cancel-in-progress: true}` (D-124, R-185)"; add to S-102 Done-when:
  "`grep -q 'cancel-in-progress: true' .github/workflows/ci.yml && grep -q 'contents: read' .github/workflows/ci.yml
  && ! grep -q pull_request .github/workflows/ci.yml`".
- **R-201** — `plan/PLAN.md` S-113 action 1: replace "(60 s interval, ≤ 60 min)" by "(60 s interval): a run not
  started within 30 min is the D-124 'no CI' case; a started run is polled until it completes, up to 180 min, then
  `BLOCKED.md` with the run URL"; S-102 action 3: "record the wall time of the first completed run of the `test` job
  in `EXECUTION_LOG.md`".
- **R-202** — `plan/PLAN.md` S-114: move the writing of `tools/verify_zenodo_record.py` from action 8 to a new action
  5b (before G-002), with a self-test logged to `logs/S-114-verify-selftest.txt`: run against record 20395773 with
  `--files` mapped from `tests/fixtures/zenodo_inputs.json` (`paper.pdf`, `accompanying_files.tar.gz`) and the
  expected licence and concept DOI → exit 0; the same with one md5 altered, one expected file missing, and one
  expected file omitted from `--files` (an extra file on the record) → each exits non-zero. The tool asserts that the
  record's file set equals the `--files` set exactly. The tool's diff goes through D-125's after-S-ADVERSARIAL review
  before G-002. `plan/GATES.md` "Uploads": add "Do not import files from the previous version; the draft must contain
  exactly `main.pdf` and `tvtorus-repro-v0.2.0.zip` (and, for the notice, `notice.pdf`)."
- **R-203** — `plan/PLAN.md` S-112 action 2: replace "and that the D_c values are the same in every ±1 diagonal
  convention that makes all three flips commute with P_min (round-2 probe)" by "and, as a Remark (heuristic, no
  number), that in every convention checked in planning (all ±1 diagonal conventions at k = 2, 3; restricted families
  up to k = 10) the D_c values did not change; no claim is made for k = 11..13 or in general".
- **R-204** — `research/PRIOR_KNOWLEDGE.md`, row L-20261105T233000Z: application "applied: convention 11 (R-122) runs
  detached jobs; their logs and partial state are disposable and re-creatable". `plan/PLAN.md` convention 11: add "A
  run whose pid file and log are both missing (container recycled) is restarted from scratch and does not count as a
  death"; S-000 action 7: also ignore `results/*.partial.json` (the CLI's existing resume file).

Low risks (R-205..R-212) are recorded with their suggested fixes in the register.

---

## 4. Counts

| Severity | New risks (R-200..R-212) |
|---|---|
| Critical | 0 |
| High | 0 |
| Medium | 5 (R-200, R-201, R-202, R-203, R-204) |
| Low | 8 (R-205, R-206, R-207, R-208, R-209, R-210, R-211, R-212) |
| **Total** | **13** |

Round result: **0 Critical, 0 High → Phase 4 converges** (4.5). The Medium mitigations in §3 are plan-text edits;
if they are applied, the Phase 3.6 cold read re-runs on the changed steps (4.4). None needs a frozen-test change.

---

## Appendix A. Probes (read-only; scripts in the session scratchpad, not committed)

**A1 — freeze and red phase.** `sha256sum -c tests/FROZEN_MANIFEST.sha256` → all OK. `pytest -q
tests/test_{edgeflip,v1_gaps,results_v2,figures_v2,manuscript_v2,release}.py -m "not network"` → 196 failed, 14
passed, 2 deselected (12 s); `git status --porcelain` empty before and after.

**A2 — lock.** `sha256sum requirements.full.lock` → `c80431ba…` (pre-upgrade, as committed);
`research/spikes/sp08_lock_upgrade/requirements.full.lock.proposed` →
`5f03d3e1b3f80a8394cf978b74239eca03c1d9adcc2ff105b687b08845a7177c` = the value in `plan/ENVIRONMENT.md`; `lock.diff` changes only
certifi, filelock, msgpack, pillow. All seven committed results carry `env_lock_sha256 = c80431ba…` and
`env_matches_lock: false`; S-108 regenerates all of them (T-132).

**A3 — gauge family.** Gauges s = g₁(a)·g₂(b)·g₃(c) (arbitrary ±1 functions of each twice-spin label, global sign
fixed); count those with max_x |[F_x, S P_min S]| < 1e-10 and their dim(ker H_TN ∩ im S P_min S):
```
k=2 N=10 z=4  commuting by dim {3: 256}
k=3 N=20 z=2  commuting by dim {1: 32}
k=4 N=35 z=8  commuting by dim {4: 32}
k=5 N=56 z=3  commuting by dim {1: 32}
```
Consistent with M-015's D_c values (3, 1, 4, 1); supports the sentence within this family and range only (R-203).

**A4 — `projector_err`.** min over x of max|F_x² − F_x| = 2.0 for k = 1..8 (T-130 requires ≥ 1).

**A5 — intersection-count separation** (largest singular value of (I − P_min)K below 1e-8 vs smallest above):
```
k  legacy: dim, largest zero, smallest non-zero      D_c: dim, largest zero, smallest non-zero
2  3  1.1e-15  1.000                                 3  1.1e-15  1.000
3  1  5.1e-16  0.727                                 1  5.5e-16  1.000
4  4  1.9e-15  0.707                                 4  4.6e-15  1.000
5  1  9.4e-16  0.700                                 1  1.4e-15  1.000
6  3  3.3e-15  0.293                                 4  1.1e-14  1.000
7  1  2.3e-15  0.677                                 1  2.6e-15  1.000
8  3  3.0e-15  0.323                                 4  7.0e-15  1.000
9  1  3.9e-15  0.658                                 1  3.7e-15  1.000
```

**A6 — archive contents.** `git ls-files history | grep -iE 'prior|lesson|knowledge'` → nothing;
`.gitignore` has no `results/*.partial.json` entry; `src/tvtorus/cli.py` writes `RESULT.json.partial.json`.

**A7 — CI text.** `grep -rn "on: \[push" plan/` → PLAN S-102 a1 only; D-124 has the branch filter, concurrency and
permissions; no `timeout-minutes` anywhere in the plan.

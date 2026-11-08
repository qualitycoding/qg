<!-- STATUS HEADER: written in Phase 5 -->

# Plan: one paper correcting the v1 record and its Edge-Flip technical note

Profiles: `math`, `computational`, `software`, `publication` (`plan/PROFILE.md`). Run `v1tn-20261108T210247Z`.
Read `HANDOFF.md` first. Every step appends one line to `EXECUTION_LOG.md` per attempt, commits once, rewrites
`.checkpoints/state.json` in that commit (`python tools/checkpoint.py S <step> '{…}'`), pushes, and checks
`git ls-remote origin impl-v1tn-20261108T210247Z` equals `git rev-parse HEAD` (Global Rule 6).
All Python runs use `.venv/bin/python` with `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1` (D-107).
"τ_num" = 1e-10 (NOTATION). Heavy steps (S-106, S-108, S-109) never run concurrently (exclusive resource `cpu-heavy`).

---

### S-000 Environment & access verification
- Tier: Haiku
- Profile: all
- Depends on: none
- Inputs: generation branch `gen-20261108T210247Z-v1-tn-gap-correction`; `plan/ENVIRONMENT.md`
- Actions:
  1. `git fetch origin gen-20261108T210247Z-v1-tn-gap-correction && git checkout -b impl-v1tn-20261108T210247Z origin/gen-20261108T210247Z-v1-tn-gap-correction && git push -u origin impl-v1tn-20261108T210247Z`.
  2. Run every command of `plan/ENVIRONMENT.md` "Setup commands" in order; `make venv` must exit 0 and the `_env_lock_info` line must print `True`.
  3. `sha256sum -c tests/FROZEN_MANIFEST.sha256` — every line `OK`.
  4. Probe hosts (one `curl -sS -m 20 -o /dev/null -w '%{http_code}'` each): zenodo.org/api/records/20395773, zenodo.org/api/records/20524252, codeberg.org/api/v1/repos/ghsc-research/hamil-3-qg-pos-cosmo, doi.org/10.5281/zenodo.20524252, arxiv.org/abs/1006.3501, api.github.com, pypi.org/simple/numpy/. Record codes in `EXECUTION_LOG.md`.
  5. If zenodo.org and codeberg.org answer 200: `.venv/bin/python -m pytest -q -m network tests/test_v1_gaps.py` (T-120, T-121) must pass; otherwise record "network tests deferred to CI (D-106)".
  6. Check permissions: `git push` works (action 1); GitHub API read of the repository through the GitHub tools works; record whether `.github/workflows/` can be pushed only at S-102 (D-124).
  7. Create `EXECUTION_LOG.md` (header: `utc | step | attempt | outcome | commit | note`) and `DEVIATIONS.md` (header only).
- Outputs: `EXECUTION_LOG.md`, `DEVIATIONS.md`, `.venv/` (ignored), `legacy/` (ignored)
- Evidence produced: none
- Done when: actions 2–3 succeed; T-120/T-121 pass or are recorded as deferred; post-conditions: `EXECUTION_LOG.md` exists with ≥ 1 line after the header; `DEVIATIONS.md` exists.
- Checkpoint: `{"phase":"S","subphase":"S-000","active_step_id":"S-000","completed":["S-000"]}`
- On failure: write `BLOCKED.md` listing exactly what is missing (package, host, permission); stop before any delivery step.
- Gate: none
- Relevant decisions/claims: D-104, D-106, D-107, C-103, C-104
- Lessons applied: L-20261009T193601Z (probe every host), L-20261031T000000Z (environment class), L-20261009T191800Z (verify HEAD), L-20261009T193603Z (ambient git config)
- Exclusive resources: none

### S-101 Build hygiene: `make legacy`, test selection, README
- Tier: Sonnet
- Profile: software
- Depends on: S-000
- Inputs: `Makefile`, `README.md`, D-122
- Actions:
  1. Add Makefile target `legacy:` → `test -d legacy || git clone -q legacy.bundle legacy; git -C legacy checkout -q 3d5890d0be619a4ccccbb0b7a00733a7fdd3cf28` (literal SHA; the target text must contain `legacy.bundle` and `3d5890d`).
  2. Change `test:` to `python -m pytest -q -m "not network and not release"`; add `test-network:` → `python -m pytest -q -m network` and `test-release:` → `python -m pytest -q -m release`.
  3. README: add a "Requirements" paragraph naming `make venv`, `make legacy`, TeX Live with `latexmk` and `chktex`, and `poppler-utils`; replace the README's title paragraph to say the repository corrects both records (DOIs …773 and …252). Keep the existing reproduction section.
  4. `.venv/bin/python -m pytest -q tests/test_results_v2.py::test_T135_test_setup_documented`.
- Outputs: `Makefile`, `README.md`
- Evidence produced: T-135
- Done when: T-135 passes; `make legacy` run twice exits 0 both times (idempotent).
- Checkpoint: completed S-101
- On failure: fix the Makefile/README text; retry ≤ 3 times; then `BLOCKED.md`.
- Gate: none
- Relevant decisions/claims: D-122, G-R17
- Lessons applied: L-20261105T215500Z (bootstrap never resets), L-20261009T232010Z (no build output committed)
- Exclusive resources: none

### S-102 CI workflow
- Tier: Sonnet
- Profile: software
- Depends on: S-101
- Inputs: D-124, `plan/ENVIRONMENT.md` pins
- Actions:
  1. Write `.github/workflows/ci.yml` exactly as D-124: `on: [push, pull_request, workflow_dispatch]`; jobs `test` and `network` on `ubuntu-24.04`, `strategy.fail-fast: false`, action pins by SHA with the tag in a comment; job `test` ends with a step `test -s manuscript/build/main.pdf` (fails if absent) and then uploads it with `actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9` (`if-no-files-found: error`). No `continue-on-error`, `|| true` or `set +e` anywhere.
  2. Commit and push. If the push is refused because of workflow permissions: remove the file from the commit, log in `DEVIATIONS.md` (D-124 fallback) and continue; S-113 then uses the local fallback.
  3. Read the run status via the GitHub tools (`actions_list` for the workflow on `impl-v1tn-20261108T210247Z`). A red run is expected now (stubs); record the run URL only.
- Outputs: `.github/workflows/ci.yml`
- Evidence produced: none (CI evidence at S-113)
- Done when: the workflow file is on the remote branch and a run exists for its commit, or the fallback is logged; `grep -nE 'continue-on-error|\|\| true|set \+e' .github/workflows/ci.yml` prints nothing.
- Checkpoint: completed S-102, `ci_available: true|false`
- On failure: as action 2.
- Gate: none
- Relevant decisions/claims: D-124, D-106
- Lessons applied: L-20261009T151301Z (workflow branch handling), L-20261028T210000Z (LF for hashed files: add `.gitattributes` line `tests/** text eol=lf` if absent)
- Exclusive resources: none

### S-103 Literature locators and references (referee P2, P5, P9)
- Tier: Opus
- Profile: math, publication
- Depends on: S-000
- Inputs: D-105, D-111, D-113, `manuscript/refs.bib`, `math/EVIDENCE_LOG.md`, C-143, C-144
- Actions:
  1. Probe arxiv.org/abs/1006.3501, arxiv.org/abs/1010.1222 and a source for Müger 2003 (doi.org/10.1016/S0022-4049(02)00248-7 via the CI network job is acceptable). Record each outcome in `research/SOURCES-implementation.md` and append rows to the source register (R7 rule for late sources).
  2. If reachable: read the theorem statements; pin (i) TV_C ≅ RT_{Z(C)} (theorem number, page) and (ii) Z(C) ≅ C ⊠ C̄ for modular C. Read the hypotheses and record that SU(2)_k at q = e^{iπ/(k+2)} with all spins is modular (cite the locator used).
  3. Apply D-105: branch 1 (pinned) → refs.bib entries with `note = {Thm …, p. …; read YYYY-MM-DD}`, EVIDENCE_LOG M-004 → `cited`; branch 2 → no change, prepare G-001 Q4.
  4. Apply D-111 for M-008/M-011 similarly (KR89/CFS95 or any reachable Tier-1 text).
  5. Referee P9: if the DOI 10.1142/9789812798329_0012 resolves (CI network job) and its registered title matches KR89, fix the refs.bib comment to say so; otherwise remove the `doi` field and the contradictory comment.
  6. Referee P5 per D-113: remove the inline "Vidal et al." text and its claim from `manuscript/main.tex` (S-112 does the surrounding wording).
- Outputs: `research/SOURCES-implementation.md`, register rows, `manuscript/refs.bib`, `math/EVIDENCE_LOG.md`
- Evidence produced: M-004/M-008/M-011 classes (upgraded only with locators)
- Done when: every attempted source has a recorded outcome; T-145 passes; EVIDENCE_LOG rows match the chosen branch; post-condition: `research/SOURCES-implementation.md` non-empty.
- Checkpoint: completed S-103, `m004_class`, `m008_class`, `m011_class`
- On failure: unreachable → branch 2 (not a failure).
- Gate: none (feeds G-001 Q4)
- Relevant decisions/claims: D-105, D-111, D-113, C-143, C-144
- Lessons applied: L-20261004T102001Z (retrieve literature facts from the primary source), L-20261009T092004Z (never cite unread sources), L-20261009T123005Z (count publishers, not URLs)
- Exclusive resources: none

### S-104 Implement `tvtorus.edgeflip`
- Tier: Opus
- Profile: software, computational, math
- Depends on: S-101
- Inputs: `src/tvtorus/edgeflip.py` (stubs, D-120 docstrings), `math/NOTATION.md`, `tests/test_edgeflip.py`, `tests/test_v1_gaps.py`, `research/spikes/sp02_flip_structure/run.py`, `research/spikes/sp03_kernel_robust/run.py`, D-110, D-119
- Actions:
  1. Implement every function exactly to its docstring. `flip_operators` uses `SU2k(k, precision)` with the legacy argument order (C-112); `count_kernel` implements D-110; `kernel_dimension` uses `numpy.linalg.svd` of the stacked matrix; `gap_tn` uses `numpy.linalg.eigvalsh`; `tv_overlap` uses `cylinder_projector(minimal_torus(), k)` and `scipy.linalg.orth`/SVD for the intersection; `run_legacy_edgeflip` follows D-119 (subprocess, one textual replacement, 600 s timeout, pickled `evals`/`H` via a wrapper written to a temporary directory outside the tree); `ols_loglog` with intercept and the standard OLS slope SE; `three_point_continuum` scans α ∈ (−50, 0) ∪ (0, 50) on a log grid, brackets sign changes, refines with `scipy.optimize.brentq` (only inside brackets) and returns `ratio_bounds` per the docstring.
  2. Run `.venv/bin/python -m pytest -q tests/test_edgeflip.py tests/test_v1_gaps.py -m "not network"` (includes slow T-200s; ≈ 10 min).
  3. Run `.venv/bin/python -m pytest -q -m "not network and not release"` for regressions in earlier tests.
- Outputs: `src/tvtorus/edgeflip.py`
- Evidence produced: T-200..T-213, T-220..T-228, T-110..T-117 pass; M-010 (entrywise, T-203)
- Done when: all tests named in action 2 pass; every earlier test passes; post-condition: `grep -c NotImplementedError src/tvtorus/edgeflip.py` = 0.
- Checkpoint: completed S-104
- On failure: a frozen-test failure that the implementation cannot fix without contradicting the docstring → result-pivot rule "production value differs from the planning reference" (D-125 list in DECISIONS); never edit a frozen test (2E.3).
- Gate: none
- Relevant decisions/claims: D-110, D-119, D-120, C-111..C-121, C-135
- Lessons applied: L-20261008T151500Z (expected values from executed references), L-20261004T150500Z (re-run the whole suite after numeric changes), L-20261009T123011Z (dedicated exception classes), L-20261008T223321Z (check the module does not already exist elsewhere), L-20261108T220000Z (stream per-level output in long loops)
- Exclusive resources: cpu-heavy (action 2)

### S-105 CLI tasks and the legacy Edge-Flip reproduction result
- Tier: Sonnet
- Profile: software, computational
- Depends on: S-104
- Inputs: `src/tvtorus/cli.py`, D-120, `tests/fixtures/tn_published.json`
- Actions:
  1. Add tasks `edgeflip` and `legacy_edgeflip` to `VALID_TASKS` with config validation (exit 2 on invalid config) and record builders per D-120; `minimal` and `lattice` records gain `ker_dim_from_H` (count of eigenvalues of H below τ_deg = 1e-8); `lattice` accepts `"assume_symmetric": false` passed to `cylinder_projector`.
  2. Write `configs/edgeflip_k1_20.json` = `{"task": "edgeflip", "k": [1,2,…,20], "tv_k_max": 13}` and `configs/legacy_edgeflip.json` = `{"task": "legacy_edgeflip", "k": [3, 4, 6, 12, 16], "legacy_dir": "legacy"}`.
  3. Commit (clean tree), then `python tools/timed.py legacy_edgeflip -- .venv/bin/python -m tvtorus run --config configs/legacy_edgeflip.json --out results/legacy_edgeflip.json`.
  4. `.venv/bin/python -m pytest -q tests/test_results_v2.py::test_T131_legacy_edgeflip_results`.
- Outputs: `src/tvtorus/cli.py`, `configs/edgeflip_k1_20.json`, `configs/legacy_edgeflip.json`, `results/legacy_edgeflip.json`, `logs/cpu_hours.tsv`
- Evidence produced: T-131; `table_1_comparison` (C-111)
- Done when: T-131 passes; post-condition: the result file parses, has 5 records, provenance `env_matches_lock` true and `git_commit` without `-dirty`.
- Checkpoint: completed S-105
- On failure: legacy subprocess failure → D-119 retry once, then `BLOCKED.md`.
- Gate: none
- Relevant decisions/claims: D-119, D-120, C-111, C-129
- Lessons applied: L-20261009T193614Z (src change after a production run — results come after the last src change; T-137), L-20261004T153000Z (re-run the script after a crash fix)
- Exclusive resources: results/

### S-106 Edge-Flip production results
- Tier: Sonnet
- Profile: computational
- Depends on: S-105
- Inputs: `configs/edgeflip_k1_20.json`
- Actions:
  1. Memory pre-flight: N ≤ 1771, dense 3N × N stacked matrix ≈ 75 MB; `tv` block for k ≤ 13 (N ≤ 560): proceed (lesson L-20261009T193613Z).
  2. `python tools/timed.py edgeflip -- .venv/bin/python -m tvtorus run --config configs/edgeflip_k1_20.json --out results/edgeflip_k1_20.json` (resumable per k through the CLI's step cache, as the existing tasks; expected < 30 min, measured planning time for k ≤ 20 without the TV block ≈ 20 min).
  3. `.venv/bin/python -m pytest -q tests/test_results_v2.py::test_T130_edgeflip_results`.
- Outputs: `results/edgeflip_k1_20.json`, `logs/cpu_hours.tsv`
- Evidence produced: T-130; M-013..M-015, M-018 production evidence
- Done when: T-130 passes; post-condition: 20 records; provenance clean and locked.
- Checkpoint: completed S-106, CPU hours used
- On failure: a value differs from SP-03 → result-pivot rule (re-run k at mp50; persisting → halt G-001 with a test challenge).
- Gate: none
- Relevant decisions/claims: D-110, D-120, C-116..C-121
- Lessons applied: L-20261009T193613Z (memory pre-flight), L-20261009T192617Z (resumable slices)
- Exclusive resources: cpu-heavy, results/

### S-107 Comparison tool option and referee code items
- Tier: Sonnet
- Profile: software
- Depends on: S-105
- Inputs: `tools/compare_results.py`, D-118
- Actions:
  1. Add repeatable `--ignore-key K` to `tools/compare_results.py` (drops key K at every depth of `payload` on both sides before comparison); keep the existing usage string otherwise.
  2. `.venv/bin/python -m pytest -q tests/test_results_v2.py::test_T138_compare_results_ignore_key`.
- Outputs: `tools/compare_results.py`
- Evidence produced: T-138
- Done when: T-138 passes; running the tool on two copies of `results/` exits 0.
- Checkpoint: completed S-107
- On failure: fix and retry ≤ 3 times.
- Gate: none
- Relevant decisions/claims: D-118
- Lessons applied: L-20261004T150700Z (verify edits landed)
- Exclusive resources: none

### S-108 Regenerate every earlier result in the locked environment (referee D1, C3, P10)
- Tier: Sonnet
- Profile: computational
- Depends on: S-105, S-106, S-107 (no `src/` change may follow this step: T-137)
- Inputs: `configs/*.json` (earlier six plus `lattice_tents_optional.json`), `results/*.json`
- Actions:
  1. `cp -r results results.before` (ignored by git: add `results.before/` to `.gitignore` in this commit).
  2. Edit `configs/lattice_staircase.json` to add `"assume_symmetric": false` (referee P10) — the only config change; log it in `DEVIATIONS.md`.
  3. Clean tree check: `git status --porcelain` prints nothing (commit first).
  4. For each earlier config (counts, explore_x001, lattice_staircase, lattice_tents, lattice_tents_optional, legacy, minimal_k2_12): delete its result, then `python tools/timed.py <name> -- .venv/bin/python -m tvtorus run --config configs/<name>.json --out results/<name>.json`. Memory pre-flight per case from the earlier run's logs (lattice_tents_optional records "not computed (budget)" cases unchanged).
  5. `python tools/compare_results.py results.before results --ignore-key ker_dim_from_H` → must exit 0 (D-118). `sym_err` of lattice_staircase may change from exactly 0 to a measured value ≤ τ_num; that is the purpose of P10 and is within tolerance.
  6. `.venv/bin/python -m pytest -q tests/test_results_v2.py` (T-132..T-134, T-137) and the earlier tests that read results.
- Outputs: `results/*.json` (all regenerated), `configs/lattice_staircase.json`, `logs/cpu_hours.tsv`, `logs/S-108-compare.txt`
- Evidence produced: T-132, T-133, T-134, T-137; regenerated M-005, M-007 evidence
- Done when: action 5 exits 0 and action 6 passes; post-condition: every `results/*.json` provenance has `env_matches_lock` true and a clean 40-hex `git_commit`.
- Checkpoint: completed S-108, per-file hashes
- On failure: comparison differences → halt at G-001 with `logs/S-108-compare.txt` (D-118); memory exhaustion → record and halt (the earlier results are published numbers).
- Gate: none
- Relevant decisions/claims: D-107, D-118, G-R14, G-R16, G-R10
- Lessons applied: L-20261009T193614Z, L-20261009T192606Z (regenerate every table after a change), L-20261009T193613Z
- Exclusive resources: cpu-heavy, results/

### S-109 Gauge check beyond k = 1 (referee P3, bounded)
- Tier: Opus
- Profile: math, computational
- Depends on: S-108
- Inputs: D-112, `src/tvtorus/projectors.py`, K-20261009T193510Z-t036-gauge-components (seed every component)
- Actions:
  1. Estimate memory and time for the T_{2×2}, k = 2 staircase (N = 528) with a vectorised implementation (new private function in `projectors.py`, used only when `assume_symmetric=False` is not requested — or a script under `scripts/gauge_check.py` that imports public functions only; prefer the script to avoid changing `src/` after S-108).
  2. If the estimate exceeds D-112's budget: write `results/gauge_t2x2_k2.json` with `{"computed": false, "reason": "budget", "estimate": …}` via `tvtorus.provenance.write_result`.
  3. Else compute P_staircase and the tents product, find the diagonal ±1 gauge seeded on every connected component of the support graph, and record `{"computed": true, "max_residual": …, "components": …, "agree": max_residual <= 1e-10}`.
- Outputs: `scripts/gauge_check.py`, `results/gauge_t2x2_k2.json`
- Evidence produced: G-001 bundle item 4 (result-agnostic: no frozen expected value, Rule 8)
- Done when: the result file exists, parses, has `computed`, and (if computed) `max_residual` and `agree`; provenance clean and locked.
- Checkpoint: completed S-109, outcome
- On failure: disagreement → continue to S-110 (G-001 Q5 handles it); crash → retry once, then record "not computed (error: …)".
- Gate: none
- Relevant decisions/claims: D-112, G-R03
- Lessons applied: L-20261009T193612Z (no silent single-seed fallback), L-20261009T193613Z
- Exclusive resources: cpu-heavy, results/

### S-110 G-001 evidence bundle and halt
- Tier: Haiku (assembles) / Opus (writes the summary)
- Profile: math, computational
- Depends on: S-103, S-106, S-108, S-109
- Inputs: `plan/GATES.md` G-001
- Actions:
  1. Extend `scripts/make_values.py --gate-table` with an Edge-Flip table, the Table 1 comparison and the gauge result (reading results only).
  2. Write `GATE-G-001.md` with the bundle items and the questions of `plan/GATES.md`, verbatim.
  3. Commit, push, halt. While halted, S-102 follow-ups and S-113 preparation may continue; nothing from S-111 onwards.
  4. On response: record it in `GATE-G-001.md` in the same commit that applies it (D-126 for Q3 → `CHANGELOG.md`, `math/EVIDENCE_LOG.md`).
- Outputs: `GATE-G-001.md`, `scripts/make_values.py`
- Evidence produced: none
- Done when: `GATE-G-001.md` exists with every bundle item and question; a human response is recorded in it.
- Checkpoint: `{"gate":"G-001","status":"waiting|answered"}`
- On failure: n/a
- Gate: G-001
- Relevant decisions/claims: D-105, D-112, D-118, D-126
- Lessons applied: L-20261101T042000Z (commit the gate record with the response), L-20261009T193608Z (no unverified external-state sentences)
- Exclusive resources: none

### S-111 Figures and generated values
- Tier: Sonnet
- Profile: computational, publication
- Depends on: S-110 (`proceed`)
- Inputs: `figures/SPEC.md` F-003, F-004; D-121
- Actions:
  1. Add F-003 and F-004 to `scripts/make_figures.py` exactly per SPEC (meta.json with source sha256s).
  2. Add every D-121 macro and `manuscript/generated/table_edgeflip.tex` to `scripts/make_values.py` (bounds rounded in the safe direction; `\valEfTwoKplusTwoKs` computed by code from the result file).
  3. `.venv/bin/python scripts/make_figures.py && .venv/bin/python scripts/make_values.py`.
  4. `.venv/bin/python -m pytest -q tests/test_figures.py tests/test_figures_v2.py`.
- Outputs: `scripts/make_figures.py`, `scripts/make_values.py`, `figures/F-001.pdf`, `figures/F-001.meta.json`, `figures/F-002.pdf`, `figures/F-002.meta.json` (regenerated from the S-108 results), `figures/F-003.pdf`, `figures/F-003.meta.json`, `figures/F-004.pdf`, `figures/F-004.meta.json`, `manuscript/generated/values.tex`, `manuscript/generated/table_edgeflip.tex`
- Evidence produced: F-001, F-002 (regenerated), F-003, F-004; T-070..T-072, T-160..T-162 (T-073, T-163 after S-112)
- Done when: T-070..T-072 and T-160..T-162 pass; post-conditions: both PDFs ≥ 2 kB with embedded fonts; every D-121 macro defined in `values.tex`.
- Checkpoint: completed S-111
- On failure: fix scripts; never hand-edit generated files.
- Gate: none
- Relevant decisions/claims: D-121, F-003, F-004
- Lessons applied: L-20261009T193610Z (no hand-typed numbers), L-20261009T193609Z (safe-direction rounding), L-20261009T193607Z (validate generated macros)
- Exclusive resources: none

### S-112 The combined paper
- Tier: Opus
- Profile: publication, math
- Depends on: S-111, S-103
- Inputs: `manuscript/OUTLINE.md` (run section), `manuscript/CHECKLIST.md` CK-20..CK-30, `research/GAP_REGISTER.md`, `math/STATEMENTS.md`, `math/EVIDENCE_LOG.md`, `math/proofs/`, G-001 response
- Actions:
  1. Rewrite title and abstract per OUTLINE; add both DOIs and both checksums (introduction).
  2. Edit E4's last paragraph (the k = 16 script is the note's code); write E5, E6, E7 per OUTLINE with `\label{err:E5}` etc.; every number via a D-121 macro; every mathematical statement worded to its class in EVIDENCE_LOG (Rule 7); the note's claims only inside `legacyquote`.
  3. Add `\section*{Supplemental Material}` with `\label{sm:matrix-elements}` (P_T, P_v, P_leg, F_x formulae as displayed equations) and `\label{sm:proofs}` (proofs of Prop. 1, Lemmas 1–2, M-012, M-017 and M-011 per its class; at least five `proof` environments) and S3 tables (`\input{generated/table_edgeflip}`).
  4. Apply the G-001 Q3 ruling (X-001 wording) and update `CHANGELOG.md` to match (referee P4).
  5. Update "Use of AI Tools" (CK-29) and "Code and Data Availability" (CK-30); remove "Vidal et al." (D-113).
  6. Include F-003 and F-004 with labels `fig:F-003`, `fig:F-004` and reference them.
  7. `cd manuscript && latexmk -pdf -halt-on-error -interaction=nonstopmode -outdir=build main.tex`; then `.venv/bin/python -m pytest -q tests/test_manuscript.py tests/test_manuscript_v2.py tests/test_figures_v2.py -m "not network"`. Run `chktex` after each section (lesson L-20261009T193610Z).
  8. If pages > 20: D-114.
- Outputs: `manuscript/main.tex`, `manuscript/preamble.tex` (only new macros for NOTATION symbols, defined once), `manuscript/refs.bib`, `CHANGELOG.md`, `manuscript/build/main.pdf` (ignored)
- Evidence produced: T-080..T-090, T-140..T-150, T-163
- Done when: those tests pass; post-conditions: PDF exists, `pdfinfo` pages ≤ 20, `pdffonts` all embedded, `pdftotext` contains "20524252".
- Checkpoint: completed S-112, page count
- On failure: test failures → fix text; a statement cannot be worded within its class → downgrade wording, never upgrade the class.
- Gate: none
- Relevant decisions/claims: D-105, D-109, D-113, D-114, D-121, all G-T and G-V rows
- Lessons applied: L-20261009T193611Z (wording per evidence class; referee simulation before freeze), L-20261102T232000Z (British English), L-20261009T193607Z
- Exclusive resources: none

### S-REFEREE Simulated referee review of the combined paper
- Tier: Opus (fresh context, did not write the paper)
- Profile: publication
- Depends on: S-112
- Inputs: `manuscript/build/main.pdf`, repository at HEAD
- Actions:
  1. Two referee reports and an editor's letter, as for a Comment/correction format; check every claim against its evidence ID and every number against `results/`.
  2. Every required change is fixed by the implementer (not the referee) through S-112's machinery; new tests only through the Phase 2 machinery (unfreeze, add, red-verify, re-freeze — planning agent amendment).
- Outputs: `manuscript/REFEREE-sim-v2.md`, `manuscript/RESPONSE-sim-v2.md`
- Evidence produced: none
- Done when: every required change is marked fixed with its commit, or rejected with a reason in RESPONSE; manuscript tests still pass.
- Checkpoint: completed S-REFEREE
- On failure: a finding that invalidates a frozen test → `TEST_CHALLENGE.md` and halt (2E.4).
- Gate: none
- Relevant decisions/claims: all
- Lessons applied: L-20261009T193611Z
- Exclusive resources: none

### S-REVIEW Traditional code review
- Tier: Opus (fresh context)
- Profile: software
- Depends on: S-REFEREE, S-102
- Inputs: `git diff origin/gen-20261108T210247Z-v1-tn-gap-correction..HEAD -- src scripts tools Makefile .github` (`.github/` from S-102, or absent under the D-124 fallback, which the reviewer records)
- Actions: protocol 3.8.1 (bad code, untested paths mapped to frozen tests, security incl. the subprocess in `run_legacy_edgeflip` and pickle use (temporary files written and read only by our own wrapper), outdated dependencies compared by version). Critical/High fixed before S-ADVERSARIAL; each fix of an implementer mistake is a lesson.
- Outputs: `reviews/CODE_REVIEW.md`
- Evidence produced: none
- Done when: every finding links to a fix commit or an R-### entry; `make test` passes.
- Checkpoint: completed S-REVIEW
- On failure: n/a
- Gate: none
- Relevant decisions/claims: D-119, D-120
- Lessons applied: L-20261007T150100Z (no credentials in commands), L-20261004T102008Z (duplicate modules)
- Exclusive resources: none

### S-ADVERSARIAL Adversarial review
- Tier: Opus or Fable (fresh context)
- Profile: software, computational
- Depends on: S-REVIEW
- Inputs: the package, CLI, configs, results
- Actions: protocol 3.8.2: malformed configs (types, ranges, k = 0/41, bool k), a legacy directory missing or tampered (wrong hash), timeouts, NaN/inf in inputs to `ols_loglog`/`three_point_continuum`, separation failures, very large k with `precision="mp50"`, concurrent CLI runs writing the same result (atomic write). Confirmed breaks become frozen tests via the Phase 2 machinery or accepted risks; Critical/High block S-114.
- Outputs: `reviews/ADVERSARIAL_REVIEW.md`
- Evidence produced: new T-### if any
- Done when: every break is fixed with a test or an accepted risk with severity; `make test` passes.
- Checkpoint: completed S-ADVERSARIAL
- On failure: n/a
- Gate: none
- Relevant decisions/claims: D-120, D-123
- Lessons applied: L-20261009T123001Z (untrusted input at boundaries)
- Exclusive resources: none

### S-113 CI green on the release candidate
- Tier: Sonnet
- Profile: software
- Depends on: S-ADVERSARIAL, S-102
- Inputs: `.github/workflows/ci.yml` or the D-124 fallback
- Actions:
  1. Push; read the run for HEAD through the GitHub tools; both jobs must conclude `success`; record the run URL, the "Set up job" image version line, and the PDF artefact name in `EXECUTION_LOG.md`.
  2. Fallback (no CI): run `make test` and `make test-network` locally in `.venv`; commit their full logs to `logs/ci-local/`; network tests that cannot reach their host here are a failure to report at G-002, not a pass.
- Outputs: `EXECUTION_LOG.md` lines; `logs/ci-local/*.log` (fallback only)
- Evidence produced: CI evidence for G-002
- Done when: both jobs green for HEAD (or fallback logs show every test passed); post-condition: the artefact `main.pdf` exists in the run (or locally).
- Checkpoint: completed S-113, run URL
- On failure: fix the cause (never the workflow's strictness); pip-audit finding → D-125 engineering rule.
- Gate: none
- Relevant decisions/claims: D-106, D-124
- Lessons applied: L-20261009T193601Z, L-20261004T102009Z (counts from commands)
- Exclusive resources: CI runner

### S-114 Release package, G-002, and post-gate actions
- Tier: Sonnet (human performs deposits)
- Profile: publication, software
- Depends on: S-113
- Inputs: D-115, D-116, `release/zenodo_metadata.json`, `CITATION.cff`, `CHANGELOG.md`
- Actions:
  1. Update `release/zenodo_metadata.json`: version "v2", title from OUTLINE, description including the AI-use statement (CK-19), creators `G. H. S. C. Research`, licence CC-BY-4.0 (text) with MIT for code noted, related identifiers per D-115.
  2. Write `release/tn_notice/notice.tex` (one page) and `release/tn_notice.json`; build `notice.pdf` with latexmk.
  3. `CITATION.cff` and `CHANGELOG.md`: version 0.2.0 (unreleased until G-002).
  4. Build the reproducibility archive with the earlier run's archive command (README "Reproduce"), record its sha256.
  5. Run `make test`; record the summary line.
  6. Write `GATE-G-002.md` (bundle and questions verbatim from `plan/GATES.md`); commit, push, halt.
  7. On `deposit`: the human reserves the DOI and pastes it; set `\valZenodoDOI` and `\valZenodoConceptDOI` (concept DOI 10.5281/zenodo.20395772, C-150) in `scripts/make_values.py` inputs (`release/zenodo_concept_doi.txt` and a new `release/zenodo_version_doi.txt`), regenerate, rebuild.
  8. `.venv/bin/python -m pytest -q -m release` (T-151, T-152) must pass; then the human uploads and publishes; verify via the Zenodo API (or human confirmation) and record in `GATE-G-002.md`. On `deposit-notice` repeat 7–8 for the notice. On `tag`: tag `v0.2.0` and open the merge as instructed.
- Outputs: `release/*`, `CITATION.cff`, `CHANGELOG.md`, `GATE-G-002.md`
- Evidence produced: T-151, T-152
- Done when: `GATE-G-002.md` records the response and every approved action's verification; or `hold`/`stop` recorded.
- Checkpoint: `{"gate":"G-002", "actions_done": [...]}`
- On failure: Zenodo unreachable → the human completes the upload; record their confirmation verbatim.
- Gate: G-002
- Relevant decisions/claims: D-115, D-116, C-150, C-151
- Lessons applied: L-20261015T090000Z (public artefacts are publication), L-20261009T193608Z, L-20261009T193607Z, L-20261009T193615Z (hash the released PDF only)
- Exclusive resources: none

### S-RETRO Retrospective
- Tier: Opus (fresh context; a Haiku agent first builds the digest)
- Profile: all
- Depends on: S-114
- Inputs: protocol 3.7.1 list (EXECUTION_LOG, commits, DEVIATIONS, BLOCKED, TEST_CHALLENGE, GATE records, CI history, `research/PRIOR_KNOWLEDGE.md`, lessons and knowledge on the branch)
- Actions: answer protocol 3.7.1 questions 1–5 (including the 1a diff of workflows/manifests against `plan/ENVIRONMENT.md`); write lessons and knowledge items for every gap; amend the source register for late sources.
- Outputs: `RETROSPECTIVE.md`, new `lessons/L-*.md`, `knowledge/K-*.md`
- Evidence produced: none
- Done when: every finding links to an L- or K- file; `python` Appendix C schema check (in `tools/check_knowledge_schema.py`, created here from the protocol's listing) exits 0.
- Checkpoint: completed S-RETRO
- On failure: n/a
- Gate: none
- Relevant decisions/claims: —
- Lessons applied: L-20261004T102010Z (map controls to delivery), L-20261009T191900Z (deviations log complete)
- Exclusive resources: none

### S-KNOW Lessons & knowledge push
- Tier: Haiku
- Profile: all
- Depends on: S-RETRO
- Inputs: `lessons/`, `knowledge/` (including the planner's), A-118
- Actions: protocol 3.7.2: write `GATE-G-003.md`, halt; on sign-off copy into `qualitycoding/Lessons` (`lessons/<primary-tag>/`) and `qualitycoding/knowledge` (`knowledge/<subject>/`), add `subject:edge-flip-hamiltonian` to the knowledge store's `TAXONOMY.md` (D-102), regenerate indexes with each store's `scripts/build_index.py`, run each store's schema script, push; on rejection pull, regenerate, retry ≤ 3 per store; fallback bundles.
- Outputs: `GATE-G-003.md`; pushes to the stores (or bundles)
- Evidence produced: none
- Done when: protocol 3.7.2 item 4.
- Checkpoint: completed S-KNOW
- On failure: bundle fallback (3.7.2.3).
- Gate: G-003
- Relevant decisions/claims: D-102, A-118
- Lessons applied: L-20261009T193602Z (attached-repository pushes), L-20261102T085622Z (Git Data API fallback)
- Exclusive resources: none

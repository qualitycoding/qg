**STATUS: READY** — run `v1tn-20261108T210247Z`, protocol v3.15. Profiles: `math`, `computational`, `software`, `publication`.

- Claims by confidence: corroborated 1, inferred 2, single-source 8, verified 38 (total 49).
- Tests (test functions per file; parametrised cases not counted): test_edgeflip.py 24, test_exploration.py 1, test_figures.py 4, test_figures_v2.py 4, test_lattice.py 5, test_legacy.py 8, test_manuscript.py 10, test_manuscript_v2.py 15, test_performance.py 2, test_prl_review.py 4, test_projectors.py 9, test_provenance_ops.py 6, test_qgroup.py 10, test_release.py 4, test_results_v2.py 9, test_security.py 3, test_v1_gaps.py 10 (total 128).
- Steps: 20 (S-000 … S-KNOW). Gates: G-001, G-002, G-003.
- Risks by severity as identified (each now mitigated or accepted; status column of `premortem/RISK_REGISTER.md`): Critical 2, High 8, Low 35, Medium 46 (total 91); none open.
- Assumption audit: pass 1 98 confirmed / 7 falsified / 11 unverifiable; pass 2 (changed set) 22 confirmed / 6 falsified (all Low, corrected) / 0 unverifiable (`premortem/ASSUMPTION_AUDIT.md`, D-129).
- Statements by current evidence class: heuristic 1, numerically-supported 12, proved 6 (M-001..M-019); conjectures: X-001 (earlier run).
- Figures: 4 (F-001, F-002, F-003, F-004). Code review, adversarial review: steps S-REVIEW, S-ADVERSARIAL (implementation); mutation testing opted out (D-123).
- Cold read: 5 passes (90 → 17 → 7 → 5 → 3 items) plus a re-run after each pre-mortem round; pre-mortem: 5 rounds (Critical/High 2/3 → 0/2 → 0/1 → 0/2 → 0/0).
- Final consistency check: `plan/FINAL_CHECK.md` (25 PASS, 0 FAIL).

# Plan: one paper correcting the v1 record and its Edge-Flip technical note

Profiles: `math`, `computational`, `software`, `publication` (`plan/PROFILE.md`). Run `v1tn-20261108T210247Z`.
Read `HANDOFF.md` first. Protocol text cited by section number: `plan/reference/planning-protocol-v3.15.md`.
Store lessons cited by ID: `research/prior-lessons/` (this run's own: `lessons/`).

## Execution conventions (apply to every step)

1. **Interpreter and threads.** After S-101 every Makefile target uses `PY ?= .venv/bin/python` and exports
   `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1`. Any Python command outside `make` is written
   `env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PATH="$PWD/.venv/bin:$PATH" .venv/bin/python …` (shell exports do not persist between calls; the PATH part makes the bare `python` that frozen tests T-136, T-138 and `make` recipes call resolve to the venv).
   Before S-101, use that literal prefix.
2. **Commits.** A step may commit several times; its last commit has the message `S-xxx: <title> (done)` and
   contains the step's checkpoint and its `EXECUTION_LOG.md` line. After every commit: push, then check that
   `git ls-remote origin impl-v1tn-20261108T210247Z` equals `git rev-parse HEAD` (Global Rule 6); on mismatch,
   retry the push with backoff 2, 4, 8, 16 s and report a persistent mismatch in `BLOCKED.md`.
3. **`EXECUTION_LOG.md`** is a Markdown table `| utc | step | attempt | outcome | parent_commit | note |`; one row
   per attempt; `parent_commit` = `git rev-parse --short HEAD` before the step's last commit (a row cannot hold
   its own commit's hash; the step's own commit is found by its message).
4. **Checkpoint.** `python tools/checkpoint.py S <step-id> '{"active_step_id":"<step-id>","completed":["<step-id>"], <extra keys from the step's Checkpoint field>}'`
   (JSON; extra keys exactly as named in the step).
5. **Formats.** `DEVIATIONS.md`: one `## <step-id>-D<n>: <title>` section per deviation with lines `What:`,
   `Why:`, `Old:`, `New:`, `Rule:` (the D-### or default rule applied). `BLOCKED.md`: `Step:`, `What is missing:`,
   `Evidence:`, `Options:`. `TEST_CHALLENGE.md`: as protocol 2E.4 — `Item:` (T-/M-/F-ID), `Evidence:`, `Proposed fix:`.
6. **Fresh-context agents** (S-REFEREE, S-REVIEW, S-ADVERSARIAL, S-RETRO, any re-review): spawn a subagent with the
   named model tier through the agent tool, giving it only the repository and the step text; if that tier is
   unavailable use the next higher tier (Global Rule 5) and record it in `.checkpoints/state.json`
   `tier_substitutions`; if no subagents can be spawned, start a new session from the repository alone and record
   that in `DEVIATIONS.md`. A "Haiku digest" is a short file the cheaper agent writes for the reviewer to read.
7. **Halt.** Commit and push the gate or blocker record, then end the turn with a message to the human that
   lists the questions; start no step that depends on the outcome. "Halt at G-001 with …" in an earlier step's
   failure rule means: write `TEST_CHALLENGE.md` (if a frozen test or fixture is involved) or `BLOCKED.md`, continue
   only steps that do not depend on the failed result, and carry the record into the G-001 bundle at S-110.
8. **Test selection.** *Earlier tests* = `tests/test_{exploration,figures,lattice,legacy,manuscript,performance,projectors,provenance_ops,qgroup,security,prl_review}.py`.
   *New tests* = `tests/test_{edgeflip,v1_gaps,results_v2,figures_v2,manuscript_v2,release}.py`; each new test is
   expected red until the producing step named in `plan/TRACEABILITY.md` §3. "`make test` passes" before S-112 means:
   every earlier test passes and every failure is in that expected-red set.
9. **Resources.** Memory limit = the first of: `/sys/fs/cgroup/memory.max` (cgroup v2; value `max` means no limit), `/sys/fs/cgroup/memory/memory.limit_in_bytes` (cgroup v1), `MemTotal` of `/proc/meminfo` — whichever exists and is a number, else the next; the 60 % rule of
   D-125 uses it. CPU budget: `logs/cpu_hours.tsv` (written by `tools/timed.py`) — any single run ≤ 4 CPU-h and the
   run total ≤ 40 CPU-h (A-115); before each heavy run, compare the logged total plus the run's estimate with
   40 CPU-h and do not start if it would exceed it; a single run passing 4 CPU-h is stopped (`kill`); either case
   halts with `BLOCKED.md` (R-207). Heavy steps (S-104 actions 2–3, S-106,
   S-108, S-109) never run concurrently (exclusive resource `cpu-heavy`).
10. **"τ_num"** = 1e-10 (NOTATION).
11. **Long runs (R-122, lesson L-20261108T220000Z).** Any command expected to exceed 300 s (S-104 slow tests,
   S-106, S-108 per-config runs, S-109, S-114 action 4b) is started detached:
   `nohup sh -c '<command>; echo EXIT=$?' > logs/<step>-<name>.log 2>&1 & echo $! > logs/<step>-<name>.pid`,
   then polled every 60 s (`kill -0 $(cat …pid)`; read the log tail) until it exits; its exit status is the final
   `EXIT=` line. A run that dies without `EXIT=` is re-run once; a second death → `BLOCKED.md`. The `edgeflip` task
   writes one JSON line per k to `<out>.partial.jsonl` and resumes from it with `--resume` (D-120); `explore_x001`
   in S-108 runs as `--resume --max-steps 1` slices until exit code 0. If the container was recycled (pid file and log both gone), restart the command (with `--resume` where supported); this does not count as a death (lesson L-20261105T233000Z, R-204).

---

### S-000 Environment & access verification
- Tier: Haiku
- Profile: all
- Depends on: none
- Inputs: generation branch `gen-20261108T210247Z-v1-tn-gap-correction`; `plan/ENVIRONMENT.md`
- Actions:
  1. `git fetch origin gen-20261108T210247Z-v1-tn-gap-correction && git checkout -b impl-v1tn-20261108T210247Z origin/gen-20261108T210247Z-v1-tn-gap-correction && git push -u origin impl-v1tn-20261108T210247Z`.
  1b. Lock upgrade (R-182; spike SP-08): `cp research/spikes/sp08_lock_upgrade/requirements.full.lock.proposed requirements.full.lock` (certifi 2026.10.18, filelock 4.2.1, msgpack 1.2.3, pillow 13.0.0 — the fixed versions of the four packages `pip-audit` flagged on 2026-11-20; SP-08 showed a clean audit, an exact freeze match and passing figure/value scripts); log it as `S-000-D1` in `DEVIATIONS.md`; check `sha256sum requirements.full.lock` = `5f03d3e1b3f80a8394cf978b74239eca03c1d9adcc2ff105b687b08845a7177c` (the value in `plan/ENVIRONMENT.md`); commit. Then `env PATH="$PWD/.venv/bin:$PATH" pip-audit --strict -r requirements.full.lock --no-deps --disable-pip` after action 2 must report no vulnerability, else apply D-125's pip-audit rule now (before any result exists).
  2. Run every command of `plan/ENVIRONMENT.md` "Setup commands" in order; `make venv` must exit 0 and the `_env_lock_info` line must print `True`.
  3. `sha256sum -c tests/FROZEN_MANIFEST.sha256` — every line `OK`.
  4. Probe hosts (one `curl -sS -m 20 -o /dev/null -w '%{http_code}'` each): zenodo.org/api/records/20395773, zenodo.org/api/records/20524252, codeberg.org/api/v1/repos/ghsc-research/hamil-3-qg-pos-cosmo, doi.org/10.5281/zenodo.20524252, arxiv.org/abs/1006.3501, api.github.com, pypi.org/simple/numpy/. Record codes in `EXECUTION_LOG.md` (note column). Expected: 200 for pypi.org (required — else `BLOCKED.md`); any other code for the rest is recorded and handled by D-106 (CI channel) or D-105/D-111 fallbacks; nothing else depends on them here.
  5. If zenodo.org and codeberg.org answer 200: `env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PATH="$PWD/.venv/bin:$PATH" .venv/bin/python -m pytest -q -m network tests/test_v1_gaps.py` (T-120, T-121) must pass; if T-120 fails because the live head moved, apply D-104 (log, keep the pinned bundle, note for S-112) and continue; otherwise record "network tests deferred to CI (D-106)".
  6b. Check read access to `qualitycoding/Lessons` and `qualitycoding/knowledge` (`git ls-remote` after attaching each with the session's repository tool) and record whether push access is offered; S-KNOW uses the bundle fallback if not (SC-12, R-221).
  6. Check permissions: `git push` works (action 1); `mcp__github__get_file_contents` (owner `qualitycoding`, repo `qg`, path `README.md`, ref `impl-v1tn-20261108T210247Z`) returns the file. Workflow-file push permission is tested at S-102, not here (record "deferred to S-102").
  7. `mkdir -p logs`; append to `.gitignore` the lines `logs/*.log`, `logs/*.pid`, `results/*.partial.jsonl`, `results/*.partial.json` (the CLI's resume file, R-204) (transient files of convention 11 and D-120; `logs/cpu_hours.tsv` stays tracked). Create `EXECUTION_LOG.md` (header row `| utc | step | attempt | outcome | parent_commit | note |`, convention 3) and `DEVIATIONS.md` (header only).
- Outputs: `EXECUTION_LOG.md`, `DEVIATIONS.md`, `.venv/` (ignored), `legacy/` (ignored)
- Evidence produced: none
- Done when: actions 2–3 succeed; pypi.org answered 200; T-120/T-121 pass, or are recorded as deferred, or D-104 was applied; post-conditions: `EXECUTION_LOG.md` exists with ≥ 1 line after the header; `DEVIATIONS.md` exists.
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
  2. At the top of the Makefile add `PY ?= .venv/bin/python` and `export OMP_NUM_THREADS=1`, `export OPENBLAS_NUM_THREADS=1` and `export PATH := $(CURDIR)/.venv/bin:$(PATH)` (so `pip-audit` in T-062 resolves to the venv); replace `python` by `$(PY)` in every recipe that runs Python (`results`, `figures`, `values`, `test`, `test-all`). Change `test:` to `$(PY) -m pytest -q -m "not network and not release"`, `test-all:` to `$(PY) -m pytest -q -m "not release"`, and add `test-network:` → `$(PY) -m pytest -q -m network` and `test-release:` → `$(PY) -m pytest -q -m release`.
  3. README: (a) directly under the first heading insert one paragraph: "This repository corrects two Zenodo records: the v1 paper (10.5281/zenodo.20395773) and its Edge-Flip technical note (10.5281/zenodo.20524252)."; (b) add a section `## Requirements` naming `make venv`, `make legacy`, TeX Live with `latexmk` and `chktex`, and `poppler-utils`; (c) leave every other section unchanged (S-112 revisits wording after the paper).
  4. `.venv/bin/python -m pytest -q tests/test_results_v2.py::test_T135_test_setup_documented`.
- Outputs: `Makefile`, `README.md`
- Evidence produced: T-135
- Done when: T-135 passes; `rm -rf legacy && make legacy && make legacy` exits 0 (`legacy/` is an ignored clone; the second run must be a no-op) and `git -C legacy rev-parse HEAD` = `3d5890d0be619a4ccccbb0b7a00733a7fdd3cf28`.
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
  1. Write `.github/workflows/ci.yml` exactly as D-124: `on: {push: {branches: [impl-v1tn-20261108T210247Z]}, workflow_dispatch: {}}`, `permissions: {contents: read}`, `concurrency: {group: ci-${{ github.ref }}, cancel-in-progress: true}` (R-185, R-200); jobs `test` and `network` on `ubuntu-24.04`, `strategy.fail-fast: false`, action pins by SHA with the tag in a comment; job `test` ends with a step `test -s manuscript/build/main.pdf` (fails if absent) and then uploads it with `actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9` (`if-no-files-found: error`). No `continue-on-error`, `|| true` or `set +e` anywhere.
  2. Commit and push. If the push is refused because of workflow permissions: remove the file from the commit, log in `DEVIATIONS.md` (D-124 fallback) and continue; S-113 then uses the local fallback.
  3. Poll `mcp__github__actions_list` (owner `qualitycoding`, repo `qg`, branch `impl-v1tn-20261108T210247Z`) every 60 s for up to 30 min until a run for the pushed commit appears; record its URL and, when it completes, its wall time (R-201). A red run is expected now (stubs). If no run appears in 30 min, or Actions are disabled for the repository, apply the D-124 fallback. The push uses the session's attached GitHub access (ENVIRONMENT, Credentials).
- Outputs: `.github/workflows/ci.yml`, `.gitattributes` (line `tests/** text eol=lf`)
- Evidence produced: none (CI evidence at S-113)
- Done when: the workflow file is on the remote branch and a run exists for its commit, or the fallback is logged; `grep -nE 'continue-on-error|\|\| true|set \+e|pull_request' .github/workflows/ci.yml` prints nothing and `grep -c 'cancel-in-progress: true\|contents: read' .github/workflows/ci.yml` prints 2 (R-200).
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
  1. Probe (curl from the implementer's sandbox) arxiv.org/abs/1006.3501, arxiv.org/abs/1010.1222 and https://doi.org/10.1016/S0022-4049(02)00248-7 (Müger 2003). Append one row per source checked to the table of `knowledge/K-20261108T235900Z-source-register-tv-torus-correction.md` in the same 12-column format (R7 late-source rule), update the counts in its `statement`, mirror the row into `research/SOURCES.md`, and run `python tools/check_source_register.py` (must exit 0).
  2. If reachable: read the theorem statements; pin (i) TV_C ≅ RT_{Z(C)} (theorem number, page) and (ii) Z(C) ≅ C ⊠ C̄ for modular C. Read the hypotheses and record that SU(2)_k at q = e^{iπ/(k+2)} with all spins is modular (cite the locator used).
  3. Apply D-105: branch 1 (pinned) → refs.bib entries with `note = {Thm …, p. …; read YYYY-MM-DD}`, EVIDENCE_LOG M-004 → `cited`; branch 2 → no change, prepare G-001 Q4.
  4. Apply D-111 for M-008/M-011 similarly (KR89/CFS95 or any reachable Tier-1 text).
  5. Referee P9: `curl -sSL -m 20 -H 'Accept: application/vnd.citationstyles.csl+json' https://doi.org/10.1142/9789812798329_0012`; if it answers and the title matches KR89, fix the refs.bib comment to say so; otherwise (unreachable or mismatch) remove the `doi` field and the contradictory comment.
  6. Record the D-113 decision for P5 (the text change itself is in S-112 action 5).
- Outputs: register rows (`knowledge/K-20261108T235900Z-source-register-tv-torus-correction.md`), `research/SOURCES.md`, `manuscript/refs.bib`, `math/EVIDENCE_LOG.md`
- Evidence produced: M-004/M-008/M-011 classes (upgraded only with locators)
- Done when: every attempted source has a register row; `python tools/check_source_register.py` exits 0; EVIDENCE_LOG rows for M-004, M-008, M-011 match the chosen branches (T-145 is checked at S-112).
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
  1. Implement every function exactly to its docstring. `flip_operators` uses `SU2k(k, precision)` on `admissible_basis(minimal_torus(), k)` (the same lexicographic (a,b,c) order as the legacy script's nested loops) with entries (F_a)[(a,b,c),(a',b,c)] = √(d_a d_a')·sixj(b,c,a,b,c,a'), (F_b)[(a,b,c),(a,b',c)] = √(d_b d_b')·sixj(a,c,b,a,c,b'), (F_c)[(a,b,c),(a,b,c')] = √(d_c d_c')·sixj(a,b,c,a,b,c') (twice-spin labels; C-112; `research/spikes/sp03_kernel_robust/run.py` is a working reference); `count_kernel` implements D-110; `kernel_dimension` uses `numpy.linalg.svd` of the stacked matrix; `gap_tn` uses `numpy.linalg.eigvalsh`; `tv_overlap` uses `cylinder_projector(minimal_torus(), k)` and `scipy.linalg.orth`/SVD for the intersection; `run_legacy_edgeflip` follows D-119 (subprocess, one textual replacement, 600 s timeout, pickled `evals`/`H` via a wrapper written to a temporary directory outside the tree); `ols_loglog` with intercept and the standard OLS slope SE; `three_point_continuum` evaluates the residual at 4000 log-spaced |α| in [1e-6, 50] on each side of 0, brackets every sign change between neighbouring finite values, refines with `scipy.optimize.brentq` inside each bracket (xtol 1e-14), and returns `ratio_bounds` per the docstring (as `research/spikes/sp04_statistics/continuum.py`); `count_kernel` with no value below `tol` returns dim 0, `largest_zero_sv` None, `separation` inf, and with no value ≥ tol returns `smallest_nonzero_sv` None, `separation` inf; all functions raise `ValueError` for non-finite inputs.
  2. Run `env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PATH="$PWD/.venv/bin:$PATH" .venv/bin/python -m pytest -q tests/test_edgeflip.py tests/test_v1_gaps.py -m "not network and not slow"` detached per convention 11 (≈ 20 min even with the P_min cache, R-142), then the same command with `-m slow`, also detached (≈ 10 min).
  3. Run `make test` and check convention 8 (every earlier test passes; failures only in the expected-red set).
- Outputs: `src/tvtorus/edgeflip.py`
- Evidence produced: T-200..T-213, T-220..T-228, T-110..T-117 pass; M-010 (entrywise, T-203)
- Done when: all tests named in action 2 pass; convention 8 holds for `make test`; post-condition: `grep -c 'raise NotImplementedError' src/tvtorus/edgeflip.py` = 0.
- Checkpoint: completed S-104
- On failure: a frozen-test failure that the implementation cannot fix without contradicting the docstring → result-pivot rule "production value differs from the planning reference" (D-125 list in DECISIONS); never edit a frozen test (2E.3).
- Gate: none
- Relevant decisions/claims: D-110, D-119, D-120, C-111..C-121, C-135
- Lessons applied: L-20261008T151500Z (expected values from executed references), L-20261004T150500Z (re-run the whole suite after numeric changes), L-20261009T123011Z (dedicated exception classes), L-20261008T223321Z (check the module does not already exist elsewhere), L-20261108T220000Z (stream per-level output in long loops)
- Exclusive resources: cpu-heavy (actions 2–3)

### S-105 CLI tasks and the legacy Edge-Flip reproduction result
- Tier: Sonnet
- Profile: software, computational
- Depends on: S-104
- Inputs: `src/tvtorus/cli.py`, D-120, `tests/fixtures/tn_published.json`
- Actions:
  1. Add tasks `edgeflip` and `legacy_edgeflip` to `VALID_TASKS` with the validation, record fields and comparison rule of D-120 (exit 2 on invalid config); `minimal` and `lattice` records gain `ker_dim_from_H` as defined in D-120; `lattice` accepts `"assume_symmetric": false` passed to `cylinder_projector`. The new tasks do not use the CLI's per-step cache (single atomic write).
  2. Write `configs/edgeflip_k1_20.json` = `{"task": "edgeflip", "k": [1,2,…,20], "tv_k_max": 13}` and `configs/legacy_edgeflip.json` = `{"task": "legacy_edgeflip", "k": [3, 4, 6, 12, 16], "legacy_dir": "legacy"}`.
  3. Commit, check `git status --porcelain -- src configs pyproject.toml` prints nothing (the paths `tvtorus.provenance` treats as making a result `-dirty`), then `env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PATH="$PWD/.venv/bin:$PATH" .venv/bin/python tools/timed.py legacy_edgeflip -- .venv/bin/python -m tvtorus run --config configs/legacy_edgeflip.json --out results/legacy_edgeflip.json`.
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
  1. Memory pre-flight: peak ≈ 4 dense N × N float64 matrices plus the 3N × N stack at N = 1771 ≈ 0.2 GB; proceed if below 60 % of the convention-9 limit, else `BLOCKED.md`.
  2. `env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PATH="$PWD/.venv/bin:$PATH" .venv/bin/python tools/timed.py edgeflip -- .venv/bin/python -m tvtorus run --config configs/edgeflip_k1_20.json --out results/edgeflip_k1_20.json` (detached per convention 11; ≈ 20 min for k ≤ 20 without the TV block plus ≈ 30 min for the two TV blocks to k = 13 with the P_min cache — estimate from round-2 probes).
  3. `.venv/bin/python -m pytest -q tests/test_results_v2.py::test_T130_edgeflip_results`.
- Outputs: `results/edgeflip_k1_20.json`, `logs/cpu_hours.tsv`
- Evidence produced: T-130; M-013..M-015, M-018 production evidence
- Done when: T-130 passes; post-condition: 20 records; provenance clean and locked.
- Checkpoint: completed S-106, CPU hours used
- On failure: a value differs from SP-03 → result-pivot rule: re-run with a temporary config `{"task": "edgeflip", "k": [<k>], "tv_k_max": 0, "precision": "mp50"}` written to `logs/mp50-k<k>.json` (output to `logs/`, not `results/`); if the difference persists, `TEST_CHALLENGE.md` (convention 7).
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
  1. Convert `tools/compare_results.py` to `argparse` (positional `committed_dir`, `recomputed_dir`; repeatable `--ignore-key K` that drops key K at every depth of `payload` on both sides before comparing); compare every `*.json` that exists in `committed_dir` (a file missing from `recomputed_dir` is a difference; files only in `recomputed_dir` are ignored); exit 0 only if no difference.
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
  1. Add `results.before/` to `.gitignore`; edit `configs/lattice_staircase.json` to add `"assume_symmetric": false` (referee P10, the only config change; log in `DEVIATIONS.md`); commit both.
  2. `rm -rf results.before && cp -r results results.before`.
  3. Clean tree check: `git status --porcelain` prints nothing.
  4. (No commit between any of the runs of this action 4, `lattice_tents_optional` included: every result must carry the same `git_commit`, R-205; the next commit is action 5b's.) For each config except `lattice_tents_optional` (counts, explore_x001, lattice_staircase, lattice_tents, legacy, minimal_k2_12, and also this run's legacy_edgeflip and edgeflip_k1_20, so that every result shares one `git_commit` — `scripts/make_figures.py` asserts this per figure): delete its result, then `env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PATH="$PWD/.venv/bin:$PATH" .venv/bin/python tools/timed.py <name> -- .venv/bin/python -m tvtorus run --config configs/<name>.json --out results/<name>.json`. Memory pre-flight per config: time from `history/run-tvrem-20260921T161309Z/logs/cpu_hours.tsv`; memory = 1.5 × the 4.3 GB resident measured for the largest case, explore_x001 [2,3,2] (N = 8256; knowledge item K-20261009T193506Z-sparse-projector-memory; that figure was read at an OOM kill and is a lower bound, R-135), i.e. 6.5 GB, and 10 dense matrices × 8N² bytes for every other case; run a config only if its figure is ≤ 60 % of the convention-9 limit (so a container below 10.8 GB halts at explore_x001 with `BLOCKED.md` naming the memory needed); `lattice_tents_optional` (both of its cases were "not computed (budget)" in the earlier run, N up to 42065): delete its result and run `env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PATH="$PWD/.venv/bin:$PATH" .venv/bin/python -m tvtorus run --config configs/lattice_tents_optional.json --out results/lattice_tents_optional.json --mark-not-computed`, which writes the two `not computed (budget)` records without computing (the earlier run's mechanism; never attempt the sparse build).
  5. `python tools/compare_results.py results.before results --ignore-key ker_dim_from_H --ignore-key stdout_head` → must exit 0 (D-118; `stdout_head` contains the legacy script's wall-clock time). `sym_err` of lattice_staircase may change from exactly 0 to a measured value ≤ τ_num; that is the purpose of P10 and is within tolerance.
  5a. Write `release/src_manifest.json` = {path: sha256} for every `src/tvtorus/*.py` (T-137 archive branch, R-124).
  5b. Regenerate the derived files that hash or quote the results: `make figures values` (F-001/F-002 meta sha256s for T-072; `values.tex` for T-088, including `valMaxSymErrAll`, which changes with P10 by design); commit.
  6. `make test` (convention 8) — T-132..T-134, T-137, T-138 and every earlier test must pass.
- Outputs: `results/*.json` (all regenerated), `configs/lattice_staircase.json`, `.gitignore`, `figures/F-001.*`, `figures/F-002.*`, `manuscript/generated/values.tex`, `logs/cpu_hours.tsv`, `logs/S-108-compare.txt`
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
  1. Write `scripts/gauge_check.py` (no change to `src/`; no new projector implementation, D-112/D-128): it calls `cylinder_projector(torus_lattice(2, 2), k, assume_symmetric=False)` and the tents product as T-036 does. Estimate: run it at k = 1 (N = 32), time it, and extrapolate to k = 2 by 2 × (N₂/N₁)³ × (interior labellings at k = 2 / at k = 1) (factor 2: the model underestimated measured growth by 1.7–1.9×, R-227); stop if the estimate exceeds D-112's budget.
  1b. Commit `scripts/gauge_check.py` before running it (results must come from committed code, R-168).
  2. If the estimate exceeds D-112's budget: write `results/gauge_t2x2_k2.json` with `{"computed": false, "reason": "budget", "estimate": …}` via `tvtorus.provenance.write_result`.
  3. Else compute P_staircase and the tents product, find the diagonal ±1 gauge with the component-seeded propagation implemented in frozen test T-036 (`tests/test_projectors.py`, lines 66–107: seed +1 in every connected component of the support graph, propagate signs, assert every state visited), and record `{"computed": true, "max_residual": …, "components": …, "agree": max_residual <= 1e-10}`.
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
  1. Extend `scripts/make_values.py --gate-table` with an Edge-Flip table (k, N, z(k), separation, gap, multiplicity, dim(ker ∩ im P_min)), the Table 1 comparison and the gauge result (reading results only).
  2. Write `GATE-G-001.md` with the bundle items and the questions of `plan/GATES.md`, verbatim.
  3. Run `make test` and list its failures against the expected-red set (convention 8) in the bundle. Commit, push, halt (convention 7). While halted only S-102 follow-ups may continue.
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
  1. Add F-003 and F-004 to `scripts/make_figures.py` per SPEC; each meta.json lists the `results/` files under `sources` (exactly those of T-162) and the fixture `tests/fixtures/tn_published.json` (F-003 only) under a separate key `inputs` with its sha256.
  2. Add every D-121 macro, the E5 macros `\valEfKerTVLegacyList` and `\valEfKerTVDcList` (dim(ker H_TN ∩ im P_min), k = 1..13, from the `tv` and `tv_dc` records), `\valEfMinCommFcLegacy` (**min** over 3 ≤ k ≤ 13 of `tv.commutator_F_P.c`, 2 s.f. rounded down: a lower bound valid for every such k) and `\valEfMaxCommDc` (max over k ≤ 13 of `tv_dc.commutator_F_P` a, b, c and `tv.commutator_F_P` a, b; 1 s.f. rounded up) (R-130, R-141), `\valGaugeMaxResidual` (from `results/gauge_t2x2_k2.json`: `max_residual` in scientific notation to 1 significant figure rounded up, or the text "not computed" when `computed` is false) and `manuscript/generated/table_edgeflip.tex` to `scripts/make_values.py` (bounds rounded in the safe direction; `\valEfTwoKplusTwoKs` computed by code from the result file). The table is a `tabular` with columns k, N, z(k), gap_TN (6 d.p.), multiplicity, and for k ∈ {3,4,6,12,16} the note's printed zero modes and gap (other rows "–"), rows k = 1..20, `\small`, no `longtable`.
  3. `.venv/bin/python scripts/make_figures.py && .venv/bin/python scripts/make_values.py`.
  4. `env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PATH="$PWD/.venv/bin:$PATH" .venv/bin/python -m pytest -q tests/test_figures.py tests/test_figures_v2.py -k "not T073 and not T163"` (T-073 and T-163 need the paper, S-112).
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
  1. Rewrite title and abstract per OUTLINE (title text in the run section of OUTLINE). In `\title{…}` write the square as `\texorpdfstring{${(k+1)}^2$}{(k+1)²}`; set `pdftitle={…}` in `\hypersetup` of `manuscript/preamble.tex` (line ≈ 14) to the same title in plain UTF-8 with "(k+1)²" and typographic quotes ‘…’ (no backquote; R-121, R-155; T-153, T-154). Write squares of parenthesised expressions as `${(k+1)}^2$` (chktex Warning 3, frozen T-082). Abstract math rule (R-160): inside `\begin{abstract}` every math expression is written as `\texorpdfstring{$…$}{<plain UTF-8>}` (e.g. `\texorpdfstring{${(k+1)}^2$}{(k+1)²}`, `\texorpdfstring{$k = 3,\dots,12$}{k = 3, …, 12}`, `\texorpdfstring{$H_{\min} = I - P_{T_{\min}}$}{Hmin = I − P(Tmin)}`, `\texorpdfstring{$\neq$}{≠}`; the plain form contains no `_` or `^`); `\val…` macros appear outside math; no other `$` and no control sequence other than `\val…`, `\texttt`, `\texorpdfstring` and `\cite` appears in the abstract. Constraints the frozen tests impose: `\title{…}` is followed directly by `\author` (T-140); the title contains "technical note" and "(k+1)" (T-140); the abstract contains both DOIs `10.5281/zenodo.20395773` and `10.5281/zenodo.20524252` (T-140) and ≤ 1920 characters of LaTeX source (T-086; if over, cut in this order: the sentence on v1's Table I/II details, the sentence on the note's statistics, the no-novelty clause shortened to "no novelty is claimed") (R-187); the introduction quotes both md5 checksums inside `\texttt{…}` (T-147; `\texttt` contents are exempt from T-085's numeral rule).
  2. Edit E4's last paragraph (the k = 16 script is the note's code); write E5, E6, E7 as `\paragraph{E5: …}` etc. inside `\section{Erratum}` with `\label{err:E5}` etc. (T-141); every number via a D-121 macro; the note's printed numbers and phrases (β = 1.88 ± 0.06, γ = 1.44, "parity-doubled", "gap collapse", …; T-144 list) only inside `legacyquote`. Wording by class: `proved` → Lemma; `cited` → stated with `\cite[locator]`; `numerically-supported` → Observation with bounds; `heuristic` → Remark; numbers in OUTLINE ("Lemma 3", "Observation 5") are indicative — use LaTeX labels and counters. E5 sentence on commutators (fixed wording, R-141): "As built, F_a and F_b commute with P_min to within \valEfMaxCommDc and, for every 3 ≤ k ≤ 13, F_c has a commutator entry of at least \valEfMinCommFcLegacy; after the sign change D_c all three commute to within \valEfMaxCommDc." (macros in math mode). The intersection dimensions are stated for the D_c convention in E5 (`\valEfKerTVDcList`); the legacy-convention row `\valEfKerTVLegacyList` goes to Supplemental S3 with one sentence that it mixes the note's convention for F_x with this paper's for P_min, and a Remark (no numbers) that in the sign conventions checked during planning (all ±1 diagonal conventions at k = 2, 3 and restricted families up to k = 10) the D_c values did not change — no claim beyond the checked range (R-146, R-203). Macro placement (all 25 must appear, T-142): E5 — `valEfKernelList`, `valEfTwoKplusTwoKs`, `valEfZeroKsixteen`, `valEfNKsixteen`, `valTVdimKsixteen`, `valEfMaxInvolutionErr`, `valEfMinSeparation`; E6 — `valEfGapKsixteen`, `valTNrowsReproduced`, `valTNrowsTotal`, `valTNbetaOwn`, `valTNbetaOwnSE`, `valTNrsqOwn`, `valTNbetaRep`, `valTNbetaRepSE`, `valTNrsqRep`, `valTNgammaSE`, `valTNgammaOwn`; E7 — `valVonePlegTraceKthree`, `valVoneRatio`, `valVoneRatioBound`, `valVoneDinfCorrect`, `valVoneDinfPrinted`, `valVoneDinfLinear`, `valVoneNegAlpha`.
  3. Add `\section*{Supplemental Material}` with `\label{sm:matrix-elements}` (P_T, P_v, P_leg, F_x formulae as displayed equations) and `\label{sm:proofs}` (proofs of Prop. 1, Lemmas 1–2, M-012, M-017 and M-011 per its class; at least five `proof` environments) and S3 tables (`\input{generated/table_edgeflip}`).
  4. Apply the G-001 Q3 ruling (X-001 wording) and update `CHANGELOG.md` to match (referee P4).
  5. Update `\section*{Use of AI Tools}` (must contain "Claude", "not peer review", "technical note"; T-148) and `\section*{Code and Data Availability}` (must contain `edgeflip\_k1\_20.json`, `legacy\_edgeflip.json`, `20524252`; T-149). D-113: delete the clause "; see also Vidal et al., ``Partition function of the Levin--Wen model'' (…), which gives the general Levin--Wen spectrum with degeneracies on arbitrary surfaces" and the dependent clause "nor confirmed against the cited reference that the \Hloc construction used here is the Levin--Wen plaquette Hamiltonian for which it applies" (main.tex lines ≈ 240–245); end the first sentence after the macro list with ")." and the second after "type $(a,a)$." (T-146).
  6. Include F-003 and F-004 with labels `fig:F-003`, `fig:F-004` and reference them.
  7. `cd manuscript && latexmk -pdf -halt-on-error -interaction=nonstopmode -outdir=build main.tex`; then `.venv/bin/python -m pytest -q tests/test_manuscript.py tests/test_manuscript_v2.py tests/test_figures_v2.py -m "not network"`. Run `chktex` after each section (lesson L-20261009T193610Z).
  8. If pages > 20: D-114.
  9. Copy `manuscript/build/main.pdf` to the tracked `manuscript/main.pdf` (the file the README and the deposit use); update README wording that describes the paper (one paragraph).
  10. Repository link: the repository is private (R-123), so remove `\url{https://github.com/qualitycoding/qg/tree/v0.1.0}` and its sentence and point readers to the reproducibility archive deposited with the record; S-114 adds a GitHub URL only after a G-002 `Q7=public` answer.
  11. Archive paths (R-125): every repository path quoted in `\texttt{…}` must exist in the archive (T-156): replace `research/addendum\_k16.md` by `history/run-tvrem-20260921T161309Z/research/addendum\_k16.md`, and cite files such as `manuscript/REFEREE-sim.md` only if they are not export-ignored (else drop the path and describe the content).
  12. Citations (R-138): cite only `refs.bib` entries whose source was read (an entry added in this run carries `note = {read YYYY-MM-DD …}`); the M-016 Remark cites no unread source; the E5 description of z(k) offers no interpretation (C-124).
  13. Code and data availability (R-123): the deposited archive is the only route named for code and data (no GitHub URL; T-155).
  14. Caveat (i) on staircase symmetry (referee P10): replace the sentence saying `sym_err` = 0 is enforced by computing the upper triangle and mirroring it with one stating that the staircase rows were recomputed with every entry evaluated (`assume_symmetric=False`) and the measured maximum asymmetry is `\valMaxSymErrAll` (existing macro).
  15. Gauge check (D-112, D-128): write the sentence in Supplemental S1 that D-128 prescribes for the S-109 outcome and the G-001 Q5 answer.
- Outputs: `manuscript/main.tex`, `manuscript/preamble.tex` (the `pdftitle` value, new macros for NOTATION symbols, and `\theoremstyle{remark}\newtheorem*{remark}{Remark}` for `heuristic` statements; each defined once), `manuscript/refs.bib`, `CHANGELOG.md`, `manuscript/main.pdf` (tracked copy), `README.md`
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
  1. Two referee reports and an editor's letter in the format of the earlier `manuscript/REFEREE-sim.md` (numbered findings R1.x, R2.x with severity; editor's decision); check every claim against its evidence ID and every number against `results/`.
  2. Every required change is fixed by the implementer (not the referee) through S-112's actions. If a finding needs a new or changed frozen test, the implementer writes `TEST_CHALLENGE.md` (Item: "addition") and halts (convention 7); the planning agent amends (2E.4).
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
- Actions: protocol 3.8.1 (bad code, untested paths mapped to frozen tests, security incl. the subprocess in `run_legacy_edgeflip` and pickle use (temporary files written and read only by our own wrapper), outdated dependencies compared by version against `https://pypi.org/pypi/<name>/json`). Output goes to the new directory `reviews/` (distinct from the earlier `review/`). Critical/High fixed before S-ADVERSARIAL; each fix of an implementer mistake is a lesson.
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
- Actions: protocol 3.8.2. Expected behaviour (anything else is a break): malformed configs → exit 2 (D-120 rules); legacy directory missing → `FileNotFoundError`; a modified `calc-for-k-16.py` → the result's `script_sha256` differs and T-131 fails (no silent acceptance); legacy timeout → `RuntimeError`; NaN/inf input to `ols_loglog`/`three_point_continuum` → `ValueError`; separation failure → `NumericalSeparationError`; k > 40 → `ValueError`; two CLI runs writing one result → the atomic write leaves one complete file. Confirmed breaks: fix, and request a frozen test through `TEST_CHALLENGE.md` (Item: "addition") or record an accepted risk; Critical/High block S-114.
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
  1. Push; poll `mcp__github__actions_list` for the run of HEAD every 60 s: a run that has not started after 30 min counts as "no CI" (D-124 fallback); a started run is polled until it completes, up to 180 min, then `BLOCKED.md` (R-201); `mcp__github__actions_get` must show both jobs `success`; read the image version line with `mcp__github__get_job_logs`; record the run URL, image line and artefact name `main-pdf` in `EXECUTION_LOG.md`.
  1b. Also run `env PATH="$PWD/.venv/bin:$PATH" pip-audit --strict -r requirements.full.lock --no-deps --disable-pip` (the lock that ships; T-062 audits `requirements.lock`, R-162); a finding follows D-125's pip-audit rule.
  2. Fallback (no CI): run `make test` and `make test-network` locally; commit their full logs to `logs/ci-local/`.
- Outputs: `EXECUTION_LOG.md` lines; `logs/ci-local/*.log` (fallback only)
- Evidence produced: CI evidence for G-002
- Done when (R-181): the `test` job is green; the `network` job is green, or every failing test in it is one of — T-120 with its D-104 entry and introduction sentence; T-062 with its D-125 pip-audit record; T-083 or T-121 failing on an unreachable host or a changed external record — each listed by test ID with its failure line in `EXECUTION_LOG.md` and in the G-002 bundle; no test is skipped, deselected or marked xfail and the workflow is not changed; (fallback) `make test` passed and `make test-network` failures meet the same rule; post-condition: the artefact `main-pdf` exists in the run (or `manuscript/build/main.pdf` locally). The same Done-when applies wherever S-114 waits for CI.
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
  1. Update `release/zenodo_metadata.json` exactly as specified in D-115 (delete `_open_items`; `license` becomes `cc-by-4.0`, T-151); `title` = contents of `release/deposit_title.txt`, `description` = contents of `release/deposit_description.html` (written in action 3b, run before this action; T-153).
  2. Write `release/tn_notice/notice.tex` and `release/tn_notice.json` per D-116 and check `python -c "import json;m=json.load(open('release/tn_notice.json'))['metadata'];assert m['license']=='cc-by-4.0' and any(r['identifier']=='10.5281/zenodo.20524252' for r in m['related_identifiers'])"` exits 0 (R-188); build `notice.pdf` with `latexmk -pdf -halt-on-error -interaction=nonstopmode -outdir=release/tn_notice release/tn_notice/notice.tex`.
  3. `CITATION.cff` (every author `name` entry, including the one under `preferred-citation`, → "G.H.S.C. Research", the spelling of the Zenodo records, R-189, R-208) and `CHANGELOG.md`: version 0.2.0 (the package version is already 0.2.0 in `pyproject.toml` and `tvtorus.__version__`), marked unreleased until G-002.
  3a. While `release/repo_visibility.txt` is `private`, remove GitHub URLs of this repository from `CITATION.cff` (`repository-code`, `url`) and `README.md` (clone command becomes "unpack the deposited archive") (R-148).
  3b. Write `release/repo_visibility.txt` with `private` (the state recorded on 2026-11-08, R-123; it changes to `public` only on a G-002 `Q7=public` answer, see action 7), and `release/deposit_title.txt` and `release/deposit_description.html` with `python scripts/make_values.py --deposit-text` (new option: title and abstract from `main.tex` with `\val…` macros expanded from `values.tex`, `\texorpdfstring{A}{B}` → B, `${(k+1)}^2$` → "(k+1)²", `\texttt{x}` → x, `--` → –, `~` → space, ``` `` ``` → “, `''` → ”, `` ` `` → ‘, `'` → ’ (R-155), remaining `$` removed; `\cite{…}` dropped with its preceding space; description = `<p>`abstract`</p><p>`AI-use paragraph and the sentence "Code in the archive is MIT-licensed; text and figures are CC BY 4.0."`</p>` (R-167)). The converter fails closed (R-160): after the mappings it exits non-zero, naming the fragment, if the text still contains `\`, `$`, `{`, `}`, `^` or `_`; it never deletes an unknown control sequence. Add to `.gitattributes`: `research/prior-lessons export-ignore`, `research/PRIOR_KNOWLEDGE.md export-ignore`, `lessons export-ignore`, `knowledge export-ignore` (texts from the private stores; R-134, R-164; `plan/reference/` is a public Apache-2.0 copy and stays) unless G-002 Q8 says otherwise.
  4. Build the pre-DOI reproducibility archive (after action 3b): `mkdir -p dist && git archive --format=zip -o dist/tvtorus-repro-v0.2.0-predoi.zip HEAD` (R-180: distinct name from the final archive) (as the earlier run's S-015; `dist/` is ignored); record its sha256 (rebuilt, re-hashed and re-tested in action 7 after the DOI is filled; the G-002 record keeps both hashes, and the final one is the deposited one).
  4b. Archive self-test (R-124), detached per convention 11: `rm -rf dist/check && mkdir -p dist/check && cd dist/check && unzip -q ../tvtorus-repro-v0.2.0-predoi.zip && make venv && make legacy && make test` (in action 7: the final `../tvtorus-repro-v0.2.0.zip`) (the archive's own `legacy.bundle` and `make legacy`, R-152), log `dist/check.log`; `EXIT=0` required (T-137 uses its archive branch there); copy the log to the tracked `logs/S-114-archive-check.txt` and commit it for G-002 Q9 (R-149).
  5b. Write `tools/verify_zenodo_record.py` now, before G-002 (interface in action 8), requiring the record's file set to equal the expected set exactly; the tool has an option `--only files` that runs only the file-set/md5 check and, if `--concept-doi` is given, the concept-DOI check. Self-test: download the v1 record's two files into `dist/selftest/` (`curl -sSL -o dist/selftest/paper.pdf https://zenodo.org/api/records/20395773/files/paper.pdf/content`, likewise `accompanying_files.tar.gz`) and check their md5s equal `tests/fixtures/zenodo_inputs.json`; then `python tools/verify_zenodo_record.py --record 20395773 --only files --files dist/selftest/paper.pdf=paper.pdf --files dist/selftest/accompanying_files.tar.gz=accompanying_files.tar.gz --concept-doi 10.5281/zenodo.20395772` must exit 0; it must exit non-zero for (a) a copy of `paper.pdf` with one byte appended, (b) only one `--files` given (the record then has an extra file), (c) an extra `--files dist/selftest/paper.pdf=missing.pdf`; log all four runs to `logs/S-114-verify-selftest.txt`; if zenodo.org is unreachable, record that and run the self-test at action 8 before use; commit (D-125's post-S-ADVERSARIAL review rule applies to this file) (R-202).
  5. Run `make test` and `env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PATH="$PWD/.venv/bin:$PATH" .venv/bin/python -m pytest -q -m release -k "T153 or T155"` (deposit text and visibility; they need no DOI, R-158); push; wait for CI on this commit (S-113 action 1); record all three results for the G-002 bundle.
  6. Write `GATE-G-002.md` (bundle and questions verbatim from `plan/GATES.md`); commit, push, halt.
  7. On `deposit`: the human reserves the DOI and pastes it; write it to `release/zenodo_doi.txt` and `10.5281/zenodo.20395772` to `release/zenodo_concept_doi.txt` (C-150); if G-002 answered `Q7=public` (the human made the repository public), write `public` to `release/repo_visibility.txt`, add the sentence "The development repository is https://github.com/qualitycoding/qg" (with `/tree/v0.2.0` if `tag` was approved) to Code and Data Availability and the `isSupplementedBy` identifier to the metadata (D-115), and regenerate the deposit text (action 3b); with `Q7=archive-only` (default) no GitHub URL is added anywhere; run `make values`, rebuild the PDF, copy it to `manuscript/main.pdf`, regenerate the deposit text (action 3b) and copy `release/deposit_title.txt` and `release/deposit_description.html` into `release/zenodo_metadata.json` again (R-184, R-210), **commit**; then `git status --porcelain` must print nothing; then `rm -f dist/tvtorus-repro-v0.2.0.zip && git archive --format=zip -o dist/tvtorus-repro-v0.2.0.zip HEAD`; check that `unzip -p dist/tvtorus-repro-v0.2.0.zip manuscript/generated/values.tex | grep -F "$(cat release/zenodo_doi.txt)"` succeeds and that `unzip -p dist/tvtorus-repro-v0.2.0.zip manuscript/main.pdf | sha256sum` equals `sha256sum manuscript/main.pdf`; call this commit A (its tree is exactly the zip); re-run action 4b on this archive (its log is copied to `logs/S-114-archive-check-final.txt`, not over the first one) and run `make test-release` inside `dist/check`; then, in a separate later commit B, add that log and record the sha256, md5 and byte size of `manuscript/main.pdf` and of `dist/tvtorus-repro-v0.2.0.zip`, commit A's hash and the 4b result in `GATE-G-002.md` (R-180);  push; wait for CI on B (S-113 action 1); if `tag` was approved, tag **commit A** `v0.2.0` (`git tag v0.2.0 <A>`) and push the tag, so the tagged tree equals the deposited zip. Only then does the human upload exactly `manuscript/main.pdf` and this zip (R-140).
  7b. Technical note's record (G-002 Q3): `Q3=link` (default) — the human adds `isReferencedBy` <the paper's version DOI> to the metadata of 10.5281/zenodo.20524252 (edit, no new version); the implementer then checks `https://zenodo.org/api/records/20524252` lists that identifier (or records the human's confirmation) in `GATE-G-002.md`; `Q3=notice` — as `deposit-notice`; `Q3=none` — record it.
  8. Release tests per `plan/GATES.md` ("Release tests by response") must pass; then the human uploads and publishes (GATES "Uploads"). Verify with `tools/verify_zenodo_record.py` (written and self-tested in action 5b) that writes `logs/S-114-zenodo-verify.txt` and exits non-zero on any mismatch: file md5s against `manuscript/main.pdf` and `dist/tvtorus-repro-v0.2.0.zip`; title against `release/deposit_title.txt`; HTML-stripped description against HTML-stripped `release/deposit_description.html`; `license` cc-by-4.0; `version` v2; resource type preprint; related identifiers; concept DOI 10.5281/zenodo.20395772 (R-180). Metadata mismatch → G-002 `revise` (record edit); file mismatch → stop and ask the human (a published file cannot be replaced); Zenodo unreachable → the human quotes the record's md5s and title, the implementer compares them and records both in `GATE-G-002.md`. The same for the notice. Tool interface: `python tools/verify_zenodo_record.py --record <id> --files <path>=<zenodo file name> … --metadata <json> --title <file> --description <file> [--concept-doi 10.5281/zenodo.20395772]`; the human uploads the paper as `main.pdf` and the archive as `tvtorus-repro-v0.2.0.zip` (the notice as `notice.pdf`), so the md5 mapping is by those names; description comparison: remove tags with `<[^>]+>`, `html.unescape`, collapse whitespace, strip; API fields: `files[].key`/`checksum`, `metadata.title`, `metadata.description`, `metadata.license.id`, `metadata.resource_type` (`type` publication, `subtype` preprint), `metadata.version`, `metadata.related_identifiers`, `conceptdoi`. On `deposit-notice` do the same for the notice (its DOI goes into `release/tn_notice.json` and the notice is rebuilt). On `tag`: per `plan/GATES.md` (tag, then pull request into the default branch; the human merges).
- Outputs: `release/zenodo_metadata.json`, `release/tn_notice/notice.tex`, `release/tn_notice/notice.pdf`, `release/tn_notice.json`, `release/zenodo_doi.txt`, `release/zenodo_concept_doi.txt`, `manuscript/generated/values.tex`, `manuscript/main.pdf`, `CITATION.cff`, `CHANGELOG.md`, `GATE-G-002.md`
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
- Done when: every finding links to an L- or K- file; `python tools/check_knowledge_schema.py` (Appendix C, already in the repository) exits 0; `python tools/gap_counts.py --json` exits 0 and T-136 passes (SC-1 re-check).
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
- Actions: protocol 3.7.2 (`plan/reference/planning-protocol-v3.15.md`): write `GATE-G-003.md`, halt. On `push-to-proposed` (or `push-to: …` with the named targets): attach each store with push access through the session's repository tool, clone it, copy `lessons/*.md` (and `research/`-independent planner lessons already in `lessons/`) to `lessons/<primary-tag>/` and `knowledge/*.md` to `knowledge/<first subject without 'subject:'>/`, add `subject:edge-flip-hamiltonian` to the knowledge store's `TAXONOMY.md` (D-102), run each store's `python scripts/build_index.py` and `python scripts/check_knowledge_schema.py` (exit 0), commit, push; on rejection fetch, rebase, regenerate indexes, retry ≤ 3 per store. If attaching or pushing still fails: `git bundle create lessons-v1tn-20261108T210247Z.bundle <branch>` (and `knowledge-…`) in the repository root, commit them, report their paths. On `do-not-push`: record it and stop.
- Outputs: `GATE-G-003.md`; pushes to the stores (or bundles)
- Evidence produced: none
- Done when: protocol 3.7.2 item 4.
- Checkpoint: completed S-KNOW
- On failure: bundle fallback (3.7.2.3).
- Gate: G-003
- Relevant decisions/claims: D-102, A-118
- Lessons applied: L-20261009T193602Z (attached-repository pushes), L-20261102T085622Z (Git Data API fallback)
- Exclusive resources: none

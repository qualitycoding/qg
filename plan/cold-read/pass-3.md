# Cold read, pass 3 (protocol 3.6 step 1): dry run of HANDOFF.md and plan/PLAN.md

Reader: fresh-context agent, read-only, no step executed. Process note: the reader opened
`plan/cold-read/pass-2.md` and `pass-2-resolutions.md` before writing this list (against the brief),
then verified every item below independently against the repository files.

## Blocking items

1. **S-111 (F-003) / S-105, S-106 - frozen test T-160/T-162 cannot pass as scripted.**
   `scripts/make_figures.py::_write_meta`: `assert len(commits) == 1, f"{figure}: source results were produced at different git commits"`.
   F-003's sources are `results/legacy_edgeflip.json` (written at S-105 action 3, git_commit = the S-105 pre-run commit) and
   `results/edgeflip_k1_20.json` (written at S-106, after the S-105 "(done)" commit, so a different git_commit).
   `make_figures.py` therefore aborts, T-160 fails, and F-003.meta.json (T-162) is never written. S-111 action 1 does not say
   whether to relax the assertion (an integrity check) or to re-run so both share one commit. Judgement call, not pre-decided.

2. **Execution convention 9 - undefined input.** "Memory limit = `/sys/fs/cgroup/memory.max` (if `max`, the `total` of `free -b`)".
   The file does not exist in this sandbox (`cat: /sys/fs/cgroup/memory.max: No such file`). The 60 % rule of D-125 and the
   pre-flights in S-106, S-108 and S-109 need a number; the fallback for an absent file is not stated.

3. **S-112 action 10 / S-114 - missing action.** S-112 says "S-114 changes it to `.../tree/v0.2.0` only if G-002 approves `tag`",
   but no S-114 action edits `main.tex`, rebuilds the PDF or says when (before the deposit upload, in action 7, or after).
   D-115 also says `isSupplementedBy <GitHub release URL>`, while GATES/S-114 only ever create a tag, never a GitHub release.
   Which URL goes in the metadata, and the order tag / rebuild / upload, are undecided.

4. **GATES.md G-002 "Branches" vs PLAN S-114 - contradiction.** GATES: "S-114 action 8 fills the DOI macros, rebuilds, runs
   `pytest -m release`". PLAN: filling DOI macros and rebuilding is action 7; release tests are action 8. Same sequence, different
   action numbers; harmless only if the reader guesses.

5. **S-112 action 2 / preamble constraint - undecided.** Wording rules require `Remark` for heuristic items (M-016) and
   `Observation`/`Lemma` for others, but `manuscript/preamble.tex` has `\newtheorem` only for lemma, proposition, observation,
   conjecture (no `remark`). The Outputs line allows preamble changes "only new macros for NOTATION symbols". Adding a `remark`
   environment is neither forbidden nor allowed.

6. **D-120 `legacy_edgeflip` payload - ambiguous.** "`run_legacy_edgeflip(k)` without 'stdout' over 10 kB": drop `stdout` always,
   drop it only when longer than 10 kB, or truncate it to 10 kB? Different file contents; T-131 does not constrain it but
   S-108/D-118 comparisons and the S-113 archive do.

7. **D-121 `valVoneDinfCorrect` - hand-typed input.** "V = (20, 5600, 288000) with 5600 and 288000 taken from `results/counts.json`".
   The source of the first entry 20 is not given (it is the k = 3, 1x1 `formula` record), while Rule 9 forbids typed numbers.

## Pass-2 items still unresolved

None found. All 17 pass-2 items were checked against the current PLAN/DECISIONS/GATES/tests/Makefile/cli.py/compare_results.py:
the corrected tests T-134 (`r["case"]`) and T-138 (probe key) match the code and the plan, D-124 has `fetch-depth: 0` and `$GITHUB_PATH`,
`precision` is on the stubs, `--mark-not-computed` is in S-108, and the header of `EXECUTION_LOG.md` is consistent.

**Count: 7 items** (1 test unsatisfiable as scripted; 6 undefined/contradictory/judgement items).

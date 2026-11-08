# Cold read, pass 1 (protocol 3.6 step 1): dry run of HANDOFF.md and plan/PLAN.md

Reader: no knowledge beyond the repository. Snapshot: branch `gen-20261108T210247Z-v1-tn-gap-correction`; the
repository moved from `7bbd410` to `d7f6663` while reading, so items already fixed by commits `31701b7` and `d7f6663`
(D-125 entry, D-121 macro sources, S-REVIEW dependency on S-102, F-001/F-002 in S-111 outputs, the "src changes after
S-108" rule, full K-id for the gauge item) are not repeated. Nothing was executed, edited or committed.
Categories: question, undefined, missing input, ambiguous, credential, judgment, contradiction, unmeetable test.

## Cross-cutting (all steps)

1. X / missing input: HANDOFF.md and PLAN.md cite protocol sections 2E.3, 2E.4, 3.7.1, 3.7.2 (incl. 3.7.2.3 and item 4),
   3.8.1, 3.8.2, 3.9.3, Appendices A/B/C, "R7 rule for late sources", Rule 0, 4 (severity scale), 8, 10, 14 and
   "Tier 1 source". HANDOFF restates only Rules 6, 7, 9, 11, 12, 13. The protocol (`qualitycoding/skills`) is not in the
   repository, so S-103, S-REFEREE (no format), S-REVIEW, S-ADVERSARIAL, S-RETRO and S-KNOW cannot be executed
   without questions (what is "Critical/High", what is Tier 1, what are the 3.7.1 questions, what is the Appendix C schema).
2. X / missing input: lessons cited in PLAN "Lessons applied" are not in the repository (only the six planner lessons and
   `research/PRIOR_KNOWLEDGE.md` titles): L-20261009T123011Z, L-20261009T193615Z, L-20261009T232010Z have no text anywhere in
   the repo; most others appear only as a one-line title in PRIOR_KNOWLEDGE. An implementer without the external stores
   cannot "apply" them.
3. X / ambiguous: interpreter. PLAN header says every run uses `.venv/bin/python`, but `Makefile` (`test`, `results`,
   `figures`, `values`, `pdf`) uses bare `python`; tests call `["python", "tools/..."]` and `pip-audit` by name; README tells
   the reader to `source .venv/bin/activate`; no plan file says to activate or to put `.venv/bin` on PATH. In this sandbox
   bare `python` is 3.13.18 (no locked env). Whether `make test`, HANDOFF's "Run: make test" and CI use the venv is undecided.
4. X / ambiguous: `export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1` in ENVIRONMENT "Setup commands" does not persist
   across separate shell calls; T-132 requires thread counts "1" in provenance. PLAN header says to prefix every run, but
   the step command lines (S-105, S-106, S-108 `python tools/timed.py ... -- .venv/bin/python ...`) do not show the prefix.
5. X / ambiguous: "commits once ... EXECUTION_LOG.md: one line per attempt with commit hash". A line cannot contain the hash of
   the commit that contains it; PLAN also says S-105 action 3 and S-108 action 3 "commit" mid-step (two commits per step).
   Which hash is recorded, and is the "commit once" rule suspended there?
6. X / ambiguous: "Checkpoint:" fields. S-000 gives a full JSON patch; every other step gives prose
   ("completed S-101", "completed S-103, `m004_class`, ...", "CPU hours used", "per-file hashes", "page count", "run URL").
   The key names/value formats to pass to `python tools/checkpoint.py S <step> '{...}'` are undefined.
7. X / ambiguous: the formats of `EXECUTION_LOG.md` (pipes or tabs? PLAN says `utc | step | attempt | outcome | commit | note`),
   `DEVIATIONS.md` ("header only": what header), `BLOCKED.md`, `TEST_CHALLENGE.md` (location: root? history copy is under
   `history/...`) are not specified.
8. X / ambiguous: "fresh context" agents (S-REFEREE, S-REVIEW, S-ADVERSARIAL, S-RETRO), "Haiku agent first builds the digest",
   tier names Opus/Sonnet/Haiku/Fable: no instruction on how to spawn them, what to do if a tier is unavailable
   (`tier_substitutions` exists in state.json but no rule), or whether the implementing agent may play the role.
9. X / judgment: "halt" at a gate (G-001, G-002, G-003) and at "halt at G-001 with a test challenge" in step failure rules:
   no statement of how the agent waits, how the human response arrives, or what happens if the session ends.
   D-125 and S-104/S-106/S-108 failure paths say "halt at G-001", but G-001 is only triggered at S-110, long after
   S-104/S-106; HANDOFF says a bad frozen test means "stop, write TEST_CHALLENGE.md, halt (planning agent amends)".
   Which halt applies to an S-104 failure?
10. X / contradiction: plan/PROFILE.md "No mobile platforms at intake (A-121)": A-121 is "British English"; the platform
    assumption is A-122.
11. X / contradiction: plan/ASSUMPTIONS.md A-108 "No page limit" vs CK-14, T-086, D-114 and S-112 "pages <= 20".
12. X / contradiction: research/GAP_REGISTER.md line 11 "E5-E8 are new in this run" vs OUTLINE, CHECKLIST CK-22 and T-141
    (E5-E7 only). Is there an E8?
13. X / credential: no file states which credential authorises `git push` (tools/git_askpass.sh reads `GITHUB_TOKEN_QG`,
    undocumented in HANDOFF/ENVIRONMENT/PLAN), `sudo apt-get`, GitHub Actions read (`actions_list`, job logs), pushes to
    `qualitycoding/Lessons` and `qualitycoding/knowledge` (A-118 says "attached to the session": which session?), or
    tagging/merging on the default branch (G-002 Q4; default branch name never given).

## S-000

14. S-000 / contradiction: PLAN action 1 runs `git checkout -b impl-... origin/gen-...` and action 2 says "run every command
    of ENVIRONMENT Setup commands in order"; the first Setup command is the same `git checkout -b impl-...`, which fails
    (branch exists). Also the Setup list includes `git clone ... legacy` ("`make legacy` after S-101") and `sudo apt-get
    install ... # if absent` with no test for "absent".
15. S-000 / ambiguous: action 4 records HTTP codes for seven hosts but gives no expected codes and no branch for failure
    (D-106 says doi.org and arxiv.org were blocked in planning; the only stated consequences are for zenodo/codeberg in
    action 5). Whether a non-200 for pypi.org or api.github.com is a BLOCKED condition is undefined.
16. S-000 / ambiguous: action 6 "record whether `.github/workflows/` can be pushed only at S-102 (D-124)". What is recorded at S-000?
17. S-000 / ambiguous: "GitHub API read of the repository through the GitHub tools works": tool names, owner/repo
    (qualitycoding/qg only appears in README/state.json), and success criterion unspecified.
18. S-000 / ambiguous: Done-when "T-120/T-121 pass or are recorded as deferred" but ENVIRONMENT/D-104 add a branch (live head
    moved -> new sentence in the paper, DEVIATIONS entry) with no owner step.

## S-101

19. S-101 / contradiction: action 2 sets `test:` to `python -m pytest ...` (bare python), against PLAN header and D-107 (see item 3).
    Also `make test-all` = `pytest -q` now runs `release`-marked tests that fail by design, contradicting D-122
    ("no other deselection") and README's description; `.PHONY` additions are not mentioned.
20. S-101 / ambiguous: action 3 "replace the README's title paragraph": README has a title heading, an opening paragraph and a
    "Correction notice" section; which text is replaced, where the "Requirements" paragraph goes, and whether stale README
    statements ("all seven are committed", `make all`, `make test` description, the Reproduction block that omits `make legacy`)
    must be updated are not stated. Only T-135's three substrings are checked.
21. S-101 / ambiguous: Done-when "`make legacy` run twice exits 0": `legacy/` already exists, so the second run tests nothing about a
    fresh clone; and `git -C legacy checkout -q <sha>` on a modified/untracked tree behaviour is unspecified.

## S-102

22. S-102 / credential: pushing `.github/workflows/ci.yml` needs a token with workflow permission; unstated (fallback exists but
    "refused" detection is vague: the commit already exists locally when the push fails, and PLAN says "remove the file from the commit").
23. S-102 / ambiguous: D-124 job steps `make venv`, `make legacy`, apt, `make test` with `setup-python 3.11.18`: `make test` runs bare
    `python -m pytest`, which imports numpy/tvtorus that exist only in `.venv`; the `network` job's `python -m pytest -q -m network`
    imports numpy/tvtorus at module level (tests/test_v1_gaps.py) and T-062 needs `pip-audit` on PATH. No step activates `.venv`.
24. S-102 / ambiguous: D-124 "job test ends with a step `test -s manuscript/build/main.pdf`" and uploads it: nothing builds the PDF except
    T-080 inside `make test` (and T-150 depends on T-080 running first); no artefact `name:` is given although S-113 must record
    "the PDF artefact name"; no `if: always()` rule if `make test` fails.
25. S-102 / ambiguous: Done-when "a run exists for its commit": no wait/poll time, and no rule if Actions are disabled on the repo
    or the branch has no run (then neither "fallback" nor "run" is satisfied).
26. S-102 / contradiction: "Lessons applied" tells the step to add `tests/** text eol=lf` to `.gitattributes` (absent today), but
    Outputs lists only `ci.yml`; `.gitattributes` is not in the freeze manifest but `tests/` is, with no statement that this
    attribute is safe for the manifest.

## S-103

27. S-103 / ambiguous: step 1 offers "via the CI network job" to read Müger/DOI sources. The `network` job only runs pytest; there is no
    instruction for extracting text through CI (it would need a workflow change contradicting S-102 "exactly as D-124"), and S-103
    depends only on S-000, not S-102.
28. S-103 / undefined: "Tier-1 source/locator" (D-111, Rule 7) is never defined in the repository; which sources count is a judgment.
29. S-103 / ambiguous: "append rows to the source register (R7 rule for late sources)". The register is
    `knowledge/K-20261108T235900Z-source-register-tv-torus-correction.md` (12 non-empty fields per row, checked by
    `tools/check_source_register.py`, which also compares with research/SOURCES.md and round logs); the new file
    `research/SOURCES-implementation.md` is outside the checker's union. Which file(s) to update, and the 12-field format, are not said.
30. S-103 / contradiction: branch 1 (M-004 -> `cited`): Done-when requires T-145 to pass, but T-145 then requires main.tex to contain
    `\cite[Thm...]{...}`; S-103 Outputs do not include main.tex wording (S-112 does it), so T-145 turns red between S-103 and S-112.
    The same applies to the reverse (class changed in EVIDENCE_LOG first).
31. S-103 / ambiguous: action 6 "remove the inline 'Vidal et al.' text and its claim": main.tex line 240 is a mid-sentence
    "see also Vidal et al., ``Partition function of the ...''". Which clause/claim is removed, and who repairs the sentence
    (S-112 "does the surrounding wording") so main.tex builds at S-103, is unspecified.
32. S-103 / judgment: action 5 (DOI 10.1142/9789812798329_0012): "resolves ... (CI network job)" cannot be known at S-103 if CI is
    absent or has not run; whether "cannot check" means "remove the doi field" is not pre-decided.
33. S-103 / judgment: pinning "SU(2)_k at q = e^{i pi/(k+2)} with all spins is modular" and reading hypotheses from sources the plan
    itself says may only be OCR/paywalled: the sufficiency rule (what reading is enough for `cited`) is left to the agent.

## S-104

34. S-104 / ambiguous: `flip_operators` docstring: "(F_a)[(a,b,c),(a',b,c)] = sqrt(d_a d_a') sixj(b, c, a, b, c, a')" and "F_b, F_c with the kept
    pair (a,c) and (a,b) in that order"; the exact six-label tuples for F_b, F_c, the twice-spin vs spin convention, and that
    `admissible_basis(minimal_torus(), k)` order equals the legacy script's `basis` order must be inferred from
    `legacy/calc-for-k-16.py` lines 84-107 (T-203 entrywise 1e-12 makes any mismatch fatal).
35. S-104 / ambiguous: D-119 says the subprocess uses "the `.venv` interpreter"; hard-coded `.venv/bin/python` vs `sys.executable` is
    undecided (matters for CI and for tests run from another interpreter). The wrapper's temp-directory/pickle layout and where
    `H_max_abs_diff_vs_tvtorus` is computed (child or parent) are not given.
36. S-104 / ambiguous: `three_point_continuum`: "scans on a log grid, brackets sign changes": grid size, endpoints near 0, handling of
    sign changes at the singular alpha = 0 and of several roots are unspecified; T-110/T-111 fix only the outcomes.
37. S-104 / ambiguous: `count_kernel` return value when dim == 0 or when no value is >= tol (`largest_zero_sv`/`smallest_nonzero_sv` None? inf
    separation?) is stated only for `kernel_dimension`.
38. S-104 / contradiction: action 3 and Done-when "every earlier test passes" with `-m "not network and not release"`: that selection also
    contains T-130..T-134, T-137, T-140..T-150, T-160..T-163 which stay red until S-105..S-112 (see tests/red_phase_report_v2.txt).
    "Earlier" is undefined (T-001..T-095 only?). "Evidence produced: T-110..T-117" includes T-113..T-117 that already pass at baseline.
39. S-104 / ambiguous: exclusive resource `cpu-heavy` is declared for action 2 only, but action 3 (the whole suite, ~13 min per D-123) is also heavy.

## S-105

40. S-105 / undefined: validation rules for the new tasks. "config validation (exit 2 on invalid config)" gives no ranges: k list bounds
    (S-ADVERSARIAL probes k = 0/41, bool k; `flip_operators` allows 1..40), `tv_k_max` type/range, `legacy_dir` existence/type,
    `assume_symmetric` type, and whether `precision` is a config key.
41. S-105 / undefined: definitions of record fields in D-120: `sym_err`, `involution_err`, `projector_err` (max over the three F_x? which
    norm?), `lambda_min/lambda_max`, `largest_zero_sv` None serialisation, `separation` = inf (JSON `Infinity`), `gap_mult`
    vs gap_tn's `multiplicity`; T-130 only reveals thresholds.
42. S-105 / undefined: `table_1_comparison` row field `reproduced: bool`: criterion (zero modes equal and gap equal to 6 d.p.? either?)
    is not defined; neither is "printed_gap" provenance (fixture vs T-131). D-121's `valTNrowsReproduced` depends on it.
    Also "records ... without 'stdout' over 10 kB": drop the key only if large, or truncate?
43. S-105 / ambiguous: "resumable per k through the CLI's step cache": `_steps_for`, `_step_key`, `_record_step_value` in cli.py handle only
    minimal/legacy as flat-k tasks and `legacy_edgeflip` needs the extra `table_1_comparison` payload; PLAN lists only "record builders".
44. S-105 / ambiguous: `ker_dim_from_H` for `lattice` records with `sparse_only` (no dense H) and for `explore`/`legacy`/`counts`: only
    "minimal and lattice" are named; T-133 covers three files only, and D-118's ignore-key must cover whatever is added.
45. S-105 / ambiguous: action 3 "Commit (clean tree)" then run: `_git_commit` marks `-dirty` only for src, configs, pyproject and
    requirements, but the plan says "clean tree" (git status empty?) and does not say whether `logs/` or untracked result files
    from earlier attempts matter.

## S-106

46. S-106 / unmeetable (as written): On failure "re-run k at mp50", but D-120's `edgeflip` config schema has no `precision` key
    and no CLI flag exists, so a CLI re-run at mp50 cannot be expressed; no other route is given for producing a production record at mp50.
47. S-106 / ambiguous: step 1 "proceed" has no stated threshold (D-125's 60 % rule needs the container memory limit, which is never read from a file).

## S-107

48. S-107 / contradiction: ENVIRONMENT "Commands used by plan steps" and D-118 say `--ignore-key` is added in S-108 (and "first action of S-108
    runs it on an identical pair"); PLAN adds it in S-107. S-108 has no such action.
49. S-107 / ambiguous: `tools/compare_results.py` hard-codes six names, requires exactly two positional args (`len(sys.argv) != 3`) and
    prints a fixed usage string; "keep the existing usage string otherwise" cannot hold if the option is added; "at every depth
    of payload" for lists of dicts is not defined.

## S-108

50. S-108 / ambiguous: `lattice_tents_optional`: action 4 says delete and re-run it, but the "records 'not computed (budget)' cases unchanged"
    clause gives no command. Its config is `sparse_only` tents [4,2,2], [3,3,2] that previously exceeded budget; re-running may
    attempt a huge computation, while `--mark-not-computed` needs a partial file. Whether to attempt or mark, and under what memory
    estimate, is a judgment the plan does not make; T-132 needs a clean locked provenance for this file, and compare_results checks it only for existence and bool flags.
51. S-108 / missing input: "Memory pre-flight per case from the earlier run's logs": no `logs/` directory exists at the root; the logs are in
    `history/run-tvrem-20260921T161309Z/logs/` (cpu_hours.tsv, S-016.txt). Path not named.
52. S-108 / ambiguous: action 1 says add `results.before/` to `.gitignore` "in this commit", action 3 says "commit first" so the tree is clean;
    order of actions 1-3 versus commit is inconsistent, and `tools/checkpoint.py` hashes untracked non-ignored files (including
    `results.before/`) until the ignore line is committed.
53. S-108 / ambiguous: action 6 "and the earlier tests that read results" is unspecified (all of `make test`?).
54. S-108 / ambiguous: A-115 (4 CPU-h per run, 40 total) is not tied to S-108's regeneration of every result; no cumulative CPU-hours
    check is specified though `logs/cpu_hours.tsv` is kept.

## S-109

55. S-109 / ambiguous: action 1 allows a private function in `projectors.py` (src change after S-108, which D-125 now answers with re-runs) or a
    script "that imports public functions only". A vectorised staircase projector cannot be built from public functions: the public
    `cylinder_projector` is the loop version; the matrix-element formulas (SM S1) are not written yet. The algorithm to implement is undefined.
56. S-109 / missing input: the gauge procedure ("diagonal +-1 gauge seeded on every connected component of the support graph") is defined only
    by the knowledge item K-20261009T193510Z-t036-gauge-components, which is not in the repository (`knowledge/` has no such file; only a title in
    PRIOR_KNOWLEDGE). Which matrix's support graph, and how signs are fixed, is unspecified.
57. S-109 / contradiction: D-112 says "S-110 implements a vectorised staircase projector"; the step is S-109 (S-110 is the gate bundle).
58. S-109 / ambiguous: "estimate memory and time": no estimation formula; budget (2 CPU-h, 8 GB) vs A-115 and the 60 % rule; JSON shape of `estimate`.

## S-110

59. S-110 / contradiction: GATES.md G-001 bundle item 1: gate-table "extended in S-111's first action or, if S-111 has not run, by S-110 action 2";
    PLAN has the extension as S-110 action 1, and S-111 action 1 is F-003/F-004 (and S-111 cannot precede G-001).
60. S-110 / ambiguous: bundle item 6 "Full test run summary (make test output tail)" at S-110 includes the still-red manuscript, figure and
    release-adjacent tests (T-140..T-150, T-160..T-163, T-137?). No list of expected failures is given, so "tail" cannot be judged.
61. S-110 / ambiguous: allowed responses to G-001: Q3 has defaults but no syntax to choose "Observation"; `proceed-with-rescope: <text>` is to be recorded
    "in DEVIATIONS.md and plan-level notes" ("plan-level notes" undefined) and applied by the implementer, whatever the text says.
62. S-110 / contradiction: "While halted, S-102 follow-ups and S-113 preparation may continue" but S-113 depends on S-ADVERSARIAL <- S-112 <- S-111 <- G-001;
    S-102 is already complete. HANDOFF/GATES say the same ("any step that does not depend on its outcome") with no example that is actually available.

## S-111

63. S-111 / unmeetable test: figures/SPEC.md F-003 lists `tests/fixtures/tn_published.json` as plotted data, and the plan says "exactly per SPEC (meta.json
    with source sha256s)", but T-162 requires `{s["path"] for s in meta["sources"]}` to equal exactly {results/edgeflip_k1_20.json,
    results/legacy_edgeflip.json} and calls `read_result` on each source. Listing the fixture breaks T-162; the plan does not say to take the
    printed gaps from `table_1_comparison` instead.
64. S-111 / ambiguous: `table_edgeflip.tex` layout (tabular vs longtable, columns, number formats, which rows), and the digit formats of D-121
    macros ("3 d.p. unless stated" for integers like `\valTNrowsTotal`, `\valEfZeroKsixteen`; sign of `\valVoneNegAlpha`) are not defined.
65. S-111 / ambiguous: action 4 runs `tests/test_figures_v2.py`, whose T-163 must fail until S-112, so the command cannot exit 0; Done-when names
    T-160..T-162 only.
66. S-111 / ambiguous: D-121 says macros come "from results/*.json and tests/fixtures/tn_published.json only", yet the new Sources list also uses
    `tests/fixtures/legacy_published.json` and calls library functions (`three_point_continuum`, `ols_loglog`, `legacy_scaling_fits`) inside make_values.py;
    `valVoneDinfLinear` uses V = (1, 2, 3) "R5" with no frozen test pinning it.

## S-112

67. S-112 / unmeetable (as written): T-085 (earlier frozen) allows only integers 0-20 and macros in main.tex outside legacyquote/\texttt/DOIs. T-147 requires the two md5
    hex strings verbatim in main.tex, T-149 requires the bare string "20524252" in the availability section (a bare record number is a numeral >20 unless inside a DOI pattern
    or \texttt), and OUTLINE E6 needs the note's printed values ("+-0.06", "0.999") that are neither macros nor allowed outside legacyquote (T-144 bans "1.44", "1.88").
    The plan never says to put checksums/record numbers in `\texttt{}` or how to quote printed values.
68. S-112 / ambiguous: T-142 requires every one of the 25 D-121 macros to be used in main.tex; OUTLINE does not place some (e.g. `\valVoneDinfLinear`, `\valVoneRatioBound`,
    `\valTNgammaSE`), so the implementer must invent placements.
69. S-112 / ambiguous: structural constraints hidden in tests: T-140 (`\title{...}` immediately before `\author`, literal "(k+1)" and "technical note" in the title, both DOIs in the
    abstract), T-141 (E5-E7 inside `\section{Erratum}` before the next `\section{`), T-143 (labels in order; >= 3 `equation|align` environments, not `\[ \]`; >= 5 `proof` after
    `sm:proofs`), T-148/T-149 (a `\section` must follow "Use of AI Tools" and "Code and Data Availability"). None is in PLAN/OUTLINE.
70. S-112 / ambiguous: lemma numbering words in OUTLINE/TRACEABILITY ("Lemma 3 or Observation 3", "Lemma 4", "Lemma 5") clash with main.tex's automatic counters (the scaling lemma
    for M-009 is already Lemma 3).
71. S-112 / ambiguous: the tracked `manuscript/main.pdf` (10 pages, stale) and README refer to a committed PDF; S-112 produces only the ignored `manuscript/build/main.pdf`.
    Which PDF is hashed/deposited (L-20261009T193615Z "hash the released PDF only" is not available) is undefined.
72. S-112 / judgment: "worded to its class" for M-011 depends on S-103 outcome; for M-013..M-015, M-018 the plan says "Observation", for X-001 depends on G-001 Q3; the implementer
    must reconcile CHANGELOG.md ("Conjecture 1") and main.tex ("Observation ... conj:x001") without a stated procedure for label renames.

## S-REFEREE / S-REVIEW / S-ADVERSARIAL

73. S-REFEREE / contradiction: "new tests only through the Phase 2 machinery (unfreeze, add, red-verify, re-freeze - planning agent amendment)", but the implementer may not
    unfreeze (`tools/freeze.sh` planner-only) and no step says what the implementer does meanwhile (halt? TEST_CHALLENGE? BLOCKED?). Same for S-ADVERSARIAL "Confirmed breaks become frozen tests".
74. S-REFEREE / undefined: "Comment/correction format" referee reports and editor letter: no template; output names `REFEREE-sim-v2.md`/`RESPONSE-sim-v2.md` vs existing `REFEREE-sim.md`.
75. S-REVIEW / ambiguous: output directory `reviews/` (new) vs existing `review/` (PRL review); "outdated dependencies compared by version" needs a package index source (network) not stated;
    "R-### entry" means a row in `premortem/RISK_REGISTER.md`, not named.
76. S-ADVERSARIAL / undefined: expected behaviour for "legacy directory tampered (wrong hash)" (D-119/D-120 define no hash check; `script_sha256` is only returned), for `edgeflip` with
    `precision="mp50"` and "very large k" (no precision config key), and for NaN/inf in `ols_loglog`/`three_point_continuum` (docstrings list ValueError cases only for count/positivity).

## S-113

77. S-113 / contradiction: fallback branch: "network tests that cannot reach their host here are a failure to report at G-002, not a pass", but Done-when says "fallback logs show every test passed".
78. S-113 / ambiguous: "Push; read the run for HEAD": S-114 afterwards changes metadata, DOI macros, notice, CITATION, CHANGELOG and rebuilds the PDF, so G-002's "CI run URLs ... for the release commit (both jobs)"
    has no producing step (no CI re-run is scheduled after S-114 action 7).
79. S-113 / ambiguous: how to read "Set up job" image line (job log tool, parameters) and which GitHub tool names to use.

## S-114

80. S-114 / contradiction: action 7 uses a new `release/zenodo_version_doi.txt`; `scripts/make_values.py` (line 423) reads `release/zenodo_doi.txt`, which `scripts/zenodo_publish.py` also writes. make_values.py is not in S-114 Outputs,
    and `release/zenodo_concept_doi.txt` currently holds placeholder prose.
81. S-114 / missing input: action 4 "the earlier run's archive command (README 'Reproduce')": README's Reproduce section has none. The command (`git archive --format=zip -o dist/tvtorus-repro-v0.1.0.zip HEAD`, after
    copying the built PDF to `manuscript/main.pdf`) is in `history/run-tvrem-20260921T161309Z/plan/PLAN.md` S-015; file name/version for 0.2.0 is not given.
82. S-114 / ambiguous: `release/zenodo_metadata.json` currently has `license: "mit"`, `_open_items` placeholders and `isSupplementedBy` GitHub URL, v1-era description. Action 1 says "CC-BY-4.0 (text) with MIT
    for code noted" (Zenodo has one licence id; where is MIT noted?), "related identifiers per D-115" (isNewVersionOf + references) vs CHECKLIST CK-17 (isSupplementedBy GitHub release) vs CK-31 (isSupplementTo/references).
83. S-114 / contradiction: action 3 sets version 0.2.0 in CITATION.cff/CHANGELOG, but `pyproject.toml` (version 0.1.0) is hash-locked in FROZEN_MANIFEST and no step bumps it; the tag `v0.2.0` would disagree with `tvtorus_version` in provenance.
84. S-114 / ambiguous: `release/tn_notice/notice.tex` contents ("one page: the note's claims are corrected ... with its DOI": which DOI, which claims) and `release/tn_notice.json` schema (T-151 says "same checks": version "v2"? creators?).
85. S-114 / ambiguous: G-002 Q4 "Tag v0.2.0 on the default branch and merge": the default branch name, merge method (PR, fast-forward), branch protection and permission are not stated; "open the merge as instructed" has no instruction source.
86. S-114 / ambiguous: step 8 `pytest -m release` before upload, but action 7 only runs after the human pastes DOIs; if the response is `deposit-notice` only, T-152 (main paper DOI macros) still runs but cannot pass.

## S-RETRO / S-KNOW

87. S-RETRO / missing input: "Appendix C schema check (in `tools/check_knowledge_schema.py`, created here from the protocol's listing)": protocol listing is not in the repository; invocation (`python tools/check_knowledge_schema.py <dir>`?) is undefined.
88. S-RETRO / contradiction: TRACEABILITY SC-1 says "S-RETRO re-runs" T-136; S-RETRO has no such action.
89. S-KNOW / credential: pushes to `qualitycoding/Lessons` and `qualitycoding/knowledge`, cloning their `scripts/build_index.py`/schema scripts, and editing the store's `TAXONOMY.md` need credentials/permissions not named; the fallback "bundles" (3.7.2.3) are undefined in the repo.
90. S-KNOW / ambiguous: G-003 responses (`push-to-proposed`, `push-to:`, `do-not-push`) have no stated mapping to "retry <= 3 per store" and fallback bundles.

## Count

90 items. Primary category counts: ambiguous 51, contradiction 17, missing input 6, undefined 6, judgment 4, credential 3, unmeetable test 3 (item 46 as written, 63, 67), question 0. Several items also have a secondary category (for example 13 is credential and judgment; 30 is contradiction and unmeetable).

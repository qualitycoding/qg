# Prior knowledge (R0)

Lesson store `qualitycoding/Lessons` @ `9934bb5` and knowledge store `qualitycoding/knowledge` @ `af4c545`, matched by tags (A-117): 109 active lessons, 68 current knowledge items. Read in order of severity, then most recent first.

## Checklist of applicable prevention rules (used by the cold read and the pre-mortem)

1. [Critical]  — `L-20261106T010000Z-verify-blind-references-against-sources`
2. [High] Run the whole frozen suite against stubs and list every test that passes; each must be one that is meant to pass before implementation, or it is rewritten. — `L-20261105T220000Z-frozen-tests-must-fail-against-stubs`
3. [High] If the knowledge store check fails at intake, do not proceed with an empty R0. Search the owner's repositories including private ones (`gh search repos --owner <owner> knowledge` and `lessons`, `gh api user/repos?affiliation=owner`), and if nothing is found, ask the human for the store location in the intake batch as an explicit, non-defaulted question. — `L-20261022T120000Z-store-not-found-ask-human`
4. [High] Strengthened: for each claim sentence cite the measurement, test or evidence class (or write UNVERIFIED); record its evidence class from math/EVIDENCE_LOG.md in a comment and use only the verb allowed for that class; run a referee-simulation pass before the manuscript freeze. — `L-20261009T193611Z-manuscript-overstated-verified-scope`
5. [High] Strengthened: every sentence in release text asserting an external state (mirror, archive, DOI registered, record published) must cite a command output or be rewritten as a future action owned by a named person. — `L-20261009T193608Z-false-codeberg-mirror-claim`
6. [High] At planning time (and again at S-001), run a one-line connectivity probe against every external host that any step, test or gate names, record the result in plan/ENVIRONMENT.md, and re-plan every dependent step before freezing the plan. — `L-20261009T193601Z-plan-assumed-hosts-reachable`
7. [High] Count distinct publishers (not URLs) when assigning corroborated. Vendor pages for one vendor count as one source. Add the count to the claim record and have the consistency check compare it with the label. — `L-20261009T123005Z-corroborated-label-without-independent-sources`
8. [High] Every expected value that results from running an algorithm on an input must be produced by executing the reference implementation on the exact test input. A formula derived by hand is never accepted, even inside the generator script. — `L-20261008T151500Z-reasoned-expected-value-wrong`
9. [High] Freeze a test only together with its executable form and the recorded baseline that sets its threshold; route any later threshold change through the reset rule and log the old and new values. — `L-20261004T162211Z-frozen-tests-drifted-from-harness`
10. [High] After any change to shared or general-purpose scoring code motivated by fixing one specific failing case, re-run the complete test suite before considering the fix validated -- especially when the change alters a computed numeric value rather than only a branch condition, since a value-level change can silently shift other, previously-correct cases. — `L-20261004T150500Z-cross-library-float-fix-regressed-passing-cases`
11. [High] For every parameter that defines the scored state, add a test asserting how many notes the energy function receives before writing calibration or demo code. — `L-20261004T102003Z-window-semantics-off-by-one`
12. [Medium] Before specifying a control, ask which identity can execute and which can approve it. If the same identity does both, record the control as procedural and the consequences as an accepted risk; do not write a test that presumes two identities. — `L-20261107T201003Z-tests-were-specified-for-owner-only-controls-that-an-agent-holding-the`
13. [Medium] After every amendment batch, search the whole plan for the phrases the batch superseded and fix or mark each hit, and add those phrases to the mechanical checker so the next batch is covered automatically. — `L-20261107T201002Z-amendment-rounds-left-stale-wording-that-contradicted-the-new-decision`
14. [Medium]  — `L-20261105T233000Z-detached-loops-need-durable-storage`
15. [Medium] A bootstrap or resume script must never reset, force-checkout or delete a branch; it fast-forwards or stops with a distinct exit code. — `L-20261105T215500Z-bootstrap-branch-reset-is-not-idempotent`
16. [Medium] Write each source into the round log's 'Sources checked' section as it is opened, with its outcome and licence, so that a context reset cannot erase it. — `L-20261105T221000Z-source-facts-lost-in-context-reset`
17. [Medium] When a controller pins audited source commits but a rollout phase publishes artifacts onto the same branches, expect uniform one-commit drift and verify parentage instead of comparing SHAs; write the observed SHA and the parent-chain evidence into the per-repository deviation record. — `L-20261102T085700Z-rollout-addendum-commits-cause-predictable-tip-drift`
18. [Medium] The commit that applies a gate response also adds/updates the gate record file on the branch that will merge; the merge checklist includes "GATE-*.md for every gate passed". — `L-20261101T042000Z-commit-gate-records-with-the-response`
19. [Medium] When the intake batch includes a knowledge store, always present the proposed location explicitly as its own numbered intake item and probe its existence (`git ls-remote` / repo API) before recording it; never silently adopt the protocol default. — `L-20261027T121000Z-wrong-knowledge-store`
20. [Medium] Make S-000 the first plan step: clone qualitycoding/Lessons and qualitycoding/knowledge, list the lessons matching the task's tags, record the commits read in state.json, and start no research until it is done. — `L-20261009T234124Z-addendum-adopted-after-run-and-stores-not-read-again`
21. [Medium] Add a first plan step S-000 that clones qualitycoding/Lessons and qualitycoding/knowledge, lists the lessons matching the task's tags and records the commits read, and do not start research until it is done. — `L-20261009T232008Z-addendum-adopted-after-run-stores-not-read`
22. [Medium] On the first turn of any task, before research, clone or ls-remote qualitycoding/Lessons and qualitycoding/knowledge (anonymously or with the session credentials), load the lessons whose tags match the task, and tell the human which tags and commits were used, whether or not the addendum was supplied. — `L-20261009T193619Z-addendum-adopted-after-run-again`
23. [Medium] Install a check (pre-commit or Makefile target) that fails when src/ changes while results/*.json carry an older provenance.git_commit, and run it at every step after S-009. — `L-20261009T193614Z-src-change-after-production-run-d025`
24. [Medium] Before any job above N=5e3, estimate peak memory from nnz and compare with 'free -m' and the cgroup limit, abort if the estimate exceeds 60 percent, and never run two heavy jobs concurrently. — `L-20261009T193613Z-heavy-jobs-without-memory-preflight`
25. [Medium] Never type a numeric result into manuscript text or a report (same class as the typed-counts lessons); add it to make_values.py and reference the macro, and run chktex plus the manuscript tests after every section, not at the end. — `L-20261009T193610Z-hand-typed-numbers-and-lint-rounds`
26. [Medium] Any number printed as a bound must be rounded in the safe direction (up for upper bounds, down for lower bounds), and a unit test must check bound >= value for a value that rounds down. — `L-20261009T193609Z-sci-bound-round-to-nearest`
27. [Medium] When a step is blocked by the environment, state the block and offer the human the cheapest alternative (do it themselves, skip, or unblock the environment) before writing any tooling whose only purpose is that step. — `L-20261009T193606Z-built-blocked-tooling-before-offering-alternative`
28. [Medium] Make every long study resumable from saved state and run it in slices shorter than the tool limit; test survival with a heartbeat before relying on a background process. — `L-20261009T192617Z-solver-studies-exceeded-tool-limit-and-background-runs-died`
29. [Medium] When a host is reported unreachable, read `$HTTPS_PROXY/__agentproxy/status` and the allowlist configuration before attributing the failure to either. — `L-20261009T192613Z-codeberg-called-not-allowlisted-without-checking-the-live-proxy`
30. [Medium] Before a history rewrite, record the remote HEAD from `git ls-remote` and use it as the explicit lease; never fall back to --force. — `L-20261009T192612Z-filter-branch-rewrite-then-force-push-with-the-wrong-lease`
31. [Medium] After any change to the model formulation, regenerate every table and figure that cites it, and list each data file's formulation in the manifest. — `L-20261009T192606Z-results-from-superseded-ramp-stayed-in-the-thermal-table`
32. [Medium] When a point in a series does not converge, inspect its residual history for periodicity before assigning a cause, and state the evidence in the report. — `L-20261009T192605Z-limit-cycle-described-as-ran-out-of-time`
33. [Medium] On the first turn of any task, before research, run `git ls-remote https://github.com/qualitycoding/Lessons HEAD` and the same for `knowledge`; if both answer, load the lessons whose tags match the task and tell the person which tags were used, whether or not the addendum was supplied. — `L-20261009T192000Z-lessons-addendum-adopted-after-implementation-and-follow-on-research`
34. [Medium] Commit once per plan step, rewrite `.checkpoints/state.json` in that commit, and open DEVIATIONS.md at the first departure from the plan with one line per changed assertion or decision. — `L-20261009T191900Z-implementation-reported-in-one-66-file-commit-with-no-deviations-or-execution-log`
35. [Medium] At the start of each turn that continues a run, run `git -C <dir> rev-parse HEAD` and `git fetch origin && git log --oneline HEAD..origin/main`; before numbering any spike, decision or test, list the existing IDs on origin. — `L-20261009T191800Z-local-clone-fell-behind-origin-and-was-later-lost-in-a-sandbox-reset`
36. [Medium] Commit once per plan step and rewrite .checkpoints/state.json in that commit; open DEVIATIONS.md at the first departure from the plan, and list in it every changed assertion, dropped test, or section-3.3 behaviour not built. — `L-20261009T160600Z-protocol-records-not-kept-one-implementation-commit`
37. [Medium] At Phase 0, if the knowledge store is not named in intake, ask for it once, and until it is named load the default store (a repository called Lessons or knowledge owned by the target repo's owner) before research starts. — `L-20261009T160500Z-lessons-addendum-adopted-after-implementation-again`
38. [Medium] When a file must exist on main early, commit the same final content in both places, or bootstrap a minimal workflow that the branch does not override; diff before choosing a merge strategy. — `L-20261009T151301Z-workflow-files-were-pushed-straight-to-main-which-diverged-h`
39. [Medium] Load relevant lessons at intake of every task and note which were loaded in the intake file. — `L-20261009T140015Z-the-lessons-and-knowledge-addendum-was-adopted-after-plannin`
40. [Medium] Include the build backend in the lock inputs from the start, and run pip-audit on the final lock before treating the environment as done. — `L-20261009T140003Z-the-hash-locked-environment-omitted-the-build-backend-and-th`
41. [Medium] At intake, ask whether the lessons and knowledge repositories exist and attach them before any research, even if the addendum has not been supplied. — `L-20261009T123015Z-addendum-adopted-after-run-again`
42. [Medium] Create pyproject.toml, list the build backend in the input file, run pip-audit and a clean-room install in one step before any code is written. — `L-20261009T123010Z-build-backend-pin-and-pyproject-order`
43. [Medium] Write the checkpoint file at the time of each checkpoint from what exists at that moment, and append to a log as each step finishes. After a reset, add a dated note rather than rewriting earlier entries. — `L-20261009T123004Z-checkpoints-back-filled-no-execution-log`
44. [Medium] Every resource opened by a tool must be released in the same finally block, or owned by a context manager. Add a test that the log file is closed (or flushed) after both a normal run and a run that raises. — `L-20261009T123000Z-transcript-log-never-closed`
45. [Medium] Load lessons whose domain: or tech: tags match the task before planning, even without a protocol requirement; the store README states the matching rule. — `L-20261009T120019Z-protocol-adopted-mid-run-without-before-run-step`
46. [Medium] When a check against a published table fails by a large factor but some cells match, check the table's index orientation before suspecting the model. — `L-20261009T120004Z-published-table-orientation-misread`
47. [Medium] Do not write 'I read/pulled the source' unless a fetch in the same turn returned that text; give its URL, and mark every other claim about a framework or platform UNVERIFIED in the reply. — `L-20261009T092004Z-claims-attributed-to-sources-not-read`
48. [Medium] Never expand a credential into a command line, URL, header argument or file; use the tool's own authenticated client. — `L-20261007T150100Z-no-credentials-in-command-lines`
49. [Medium] In a sandbox without sudo, create Python venvs with `--without-pip` plus get-pip.py and take build tools from release binaries; never assume apt or system pip. — `L-20261007T150000Z-sandbox-no-pip-no-sudo`
50. [Medium] When editing several branches, commit or stash and confirm 'git branch --show-current' before each branch's edits, and run multi-branch scripts with 'set -e' so a failed checkout stops them. — `L-20261004T162222Z-multi-branch-edit-loop-ran-on-wrong-branch`
51. [Medium] Every number, causal claim, or behaviour claim written into code, docs, or a reply must cite the measurement, test, or code location that supports it in the same turn, or carry the word UNVERIFIED. — `L-20261004T162218Z-unmeasured-claims-stated-as-fact`
52. [Medium] After fixing the root cause of a script crash, re-run that exact script to completion (not just a different validator) before committing its output, and verify any generated/derived file's basic invariant (e.g. entry count matches source file count) against a fresh clone, not the local working copy, before considering a push complete. — `L-20261004T153000Z-index-regen-skipped-after-crash-fix`
53. [Medium] After any push performed via a non-git-push mechanism (the GitHub API, a bundle import, etc.), treat the local branch as stale: fetch and reset to the remote tip before making further commits, rather than continuing to build on the pre-push local HEAD. — `L-20261004T150900Z-local-head-diverged-from-api-pushed-remote`
54. [Medium] After any non-interactive search-and-replace edit, immediately diff or grep the target file to confirm the expected change landed, rather than trusting a script's own completion message; prefer a replace primitive that fails loudly on a non-match over one (like Python's str.replace) that silently returns the input unchanged. — `L-20261004T150700Z-scripted-str-replace-silently-no-opped`
55. [Medium] Before closing implementation, map every plan step and pre-mortem control to a file or test that delivers it, and list each unmapped one in DEVIATIONS.md. — `L-20261004T102010Z-plan-controls-not-traced-to-delivery`
56. [Medium] Produce every test count in a report or reply from pytest --collect-only -q per file in the same turn, and never carry counts over from earlier text. — `L-20261004T102009Z-stale-test-counts-in-reports`
57. [Medium] Before adding a module, grep the package for one with the same responsibility and extend it; if two exist, name the unused one in DEVIATIONS.md before the push. — `L-20261004T102008Z-duplicate-pitch-modules-shipped`
58. [Medium] At the start of each turn that continues a run, verify the working tree with git -C <dir> rev-parse HEAD, restore from the remote if it fails, and refresh the exported bundle after every push. — `L-20261004T102007Z-sandbox-reset-lost-working-tree`
59. [Medium] In any rotate-to-backup routine, validate the file being rotated, never replace a backup with an unvalidated file, and test a save that follows a corrupted current file. — `L-20261004T102004Z-checkpoint-rotated-corrupt-file`
60. [Medium] Derive every performance budget from a measured reference run or a stated requirement, and time only the public API that is meant to serve that workload. — `L-20261004T102002Z-perf-test-budget-not-derived`
61. [Medium] Before a citation year, venue, formula constant or default value appears in an answer, test or code, retrieve it from the primary source in the same turn and record its locator; otherwise label it UNVERIFIED in the text. — `L-20261004T102001Z-recalled-literature-facts-wrong`
62. [Low] Ask the owner early which data is already public, and verify what can be verified (repository visibility through the API), before choosing what outputs must hide. — `L-20261107T201005Z-output-restrictions-were-set-on-a-privacy-assumption-before-asking-wha`
63. [Low] Scan metadata and file names; never raw sample bytes. — `L-20261106T180400Z-scan-for-leaks-must-skip-audio-payload`
64. [Low] During red verification, invoke the stub before any optional downloaded fixture access, and require every reported error to be the explicit planning-stub exception. — `L-20261104T012000Z-red-test-reached-fixture-before-stub`
65. [Low] Before a broad research staging operation, inspect the staged file list and ignore `__pycache__/`, `*.py[cod]` and local build outputs; commit only source, deterministic outputs and intended evidence. — `L-20261104T011700Z-generated-python-cache-staged`
66. [Low] When a package-index DNS or connection failure occurs, identify the configured index and switch explicitly to the verified public PyPI index without changing package pins; do not treat the failure as evidence that a package version is unavailable. — `L-20261104T004000Z-configured-package-index-unreachable`
67. [Low] After a Git index-lock write failure, verify that no Git process is active and inspect the lock before retrying; remove only a confirmed stale lock, never an active operation's lock. — `L-20261104T000900Z-stale-git-index-lock-after-mount-error`
68. [Low] At intake, verify the knowledge store is reachable and record its location + commit + readability in .checkpoints/state.json; if it postdates the work or is unreadable, record that in research/PRIOR_ — `L-20261101T042300Z-probe-knowledge-store-dont-adopt-defaults`

- [Low] On the second git-transport failure to github.com, switch to the codeload tarball for reads and record push as environment-blocked with a bundle fallback — do not keep retrying git. — `L-20261101T042100Z-github-git-flaky-use-codeload-tarball`
- [Low] Bound generated artifact-ID search patterns so a reference cannot begin inside a longer uppercase alphanumeric technical token, and test the checker against cryptographic names before treating its output as a plan defect. — `L-20261029T002439Z-artifact-id-boundaries`
- [Low] Before every Git network command, construct the URL directly from the user-supplied owner/repository pair and compare it character-for-character. — `L-20261028T222647Z-malformed-clone-url`
- [Low] At the last implementation step, update state.json (phase, steps done, tag) and run `git ls-remote --symref origin HEAD`; the symref must name the branch you released. — `L-20261009T234122Z-checkpoint-state-stale-after-implementation-and-main-not-default`
- [Low] At intake, list every licence file the plan needs and check that its full text is obtainable in the sandbox (/usr/share/common-licenses or an allowed host); if not, ask the owner for the text before S-001. — `L-20261009T232011Z-licence-text-not-obtainable-offline-pointer-left`
- [Low] Before a commit that adds a new directory, run git status --short and add files by name, or ignore the directory's build output first. — `L-20261009T232010Z-built-binaries-committed-no-gitignore`
- [Low] After each implementation step, regenerate the artifacts hash map and updated_at in .checkpoints/state.json from git ls-files and append one line to EXECUTION_LOG.md, with a make target so it is one command. — `L-20261009T232009Z-checkpoint-state-stale-after-implementation`
- [Low] Compare rebuilt PDFs by pdftotext output (or set SOURCE_DATE_EPOCH and FORCE_SOURCE_DATE=1) and record the hash only of the artefact actually released. — `L-20261009T193615Z-nondeterministic-pdf-hash`
- [Low] Change 'subphase' only in the checkpoint call made at the start of the step it names; completion/N-A patches must not touch it. — `L-20261009T193605Z-premature-checkpoint-subphase`
- [Low] Compute every count quoted in a report or prompt from the repository at that moment; never type one. — `L-20261009T192611Z-tracked-file-count-typed-in-a-prompt-was-wrong`
- [Low] After writing or changing .gitignore, run `git ls-files` against every file the manifest names and fail on any missing one. — `L-20261009T192610Z-gitignore-log-pattern-left-manifest-logs-untracked`
- [Low] Print the effective parameter values at the start of every study run and compare them with the intended values before the run proceeds. — `L-20261009T192607Z-patch-assumed-applied-mushy-width-default-was-0-02`
- [Low] After writing or editing .gitignore, run `git check-ignore -v` on every fixture path the tests read and `git status --short --ignored`; every needed file must print nothing from check-ignore. — `L-20261009T191500Z-gitignore-model-pattern-excluded-the-tiny-test-fixtures`
- [Low] Validate any derived naming or tuning rule against every cell of the published table, in a script committed with the research, before the rule enters the plan or a frozen test. — `L-20261009T160800Z-naming-rule-first-draft-failed-14-of-217-oracle-cells`
- [Low] Update state.json at the end of every implementation step and append to an execution log with step, commit, time and run id. — `L-20261009T152201Z-the-checkpoint-state-was-never-updated-after-planning-and-th`
- [Low] Namespace gate IDs by source (for example PUSH-1) or allocate the next free number. — `L-20261009T140014Z-the-addendum-s-gate-id-g-003-collided-with-the-plan-s-own-g-`
- [Low] Generate every count in a report from the test run, and never type it. — `L-20261009T140011Z-test-category-counts-in-the-traceability-report-were-estimat`
- [Low] When the spec cites a protocol rule (padding, compact mode), add a test for each variant it names at the freeze, not at implementation. — `L-20261009T140010Z-parsing-slips-found-only-by-the-implementation-compact-frame`
- [Low] Check that classified counts sum to the collected total and reason-code each test, not just the category. — `L-20261009T140009Z-the-red-verification-classifier-mis-read-junit-failure-and-e`
- [Low] Stage by explicit file list and read `git diff --cached --stat` before every commit; add .gitignore entries when a tool first writes a log. — `L-20261009T140008Z-a-blanket-git-add-a-committed-emulator-log-files-again`
- [Low] For a simulator you will drive from tests, check at the first spike that the in-process API exposes every handle you need, and prefer it over the CLI. — `L-20261009T140001Z-the-emulator-s-cli-batch-mode-does-not-print-the-pty-path-so`
- [Low] Generate every count in a report from a command and paste its output; do not type numbers from memory or from an earlier summary. — `L-20261009T123012Z-status-counts-typed-and-commit-count-misreported`
- [Low] In red verification, treat any passing test as a defect in the test. Use dedicated exception classes in assertions about failure paths, never builtins that a stub may raise. — `L-20261009T123011Z-red-verification-matched-wrong-exception`
- [Low] Before writing an oracle spike, print dir() of the module and the signature of the call to be used. — `L-20261009T123008Z-oracle-spike-assumed-library-api`
- [Low] Compute the budget from the measurement in the same script that writes the test, or state the real multiple. Prefer a budget near 3-5x so a regression can fail. — `L-20261009T123006Z-performance-budget-docstring-wrong-multiple`
- [Low] Stage by explicit file list and read `git diff --cached --stat` before every commit. — `L-20261009T120016Z-blanket-git-add-swept-in-foreign-file`
- [Low] Choose the search bound from the required count (Weyl estimate N ~ lambda^2/4) with margin, and assert the row count after generation. — `L-20261009T120006Z-plate-table-too-short-for-mode-budget`
- [Low] When the user's notes list a project repository that matches the request's subject, clone it first and say in the first reply whether the work is for that repository or for a separate file. — `L-20261009T090806Z-built-new-app-without-checking-the-named-project-repo`
- [Low] Create the .gitignore (build output directories) before the first `git add -A` in a directory where a build will run, and read `git status --short` before committing. — `L-20261008T223321Z-git-add-all-committed-build-directories`
- [Low] When told to restart, use only the remote repository and the current conversation as inputs; do not open other sessions' scratchpads. — `L-20261007T150200Z-restart-means-fresh-state`
- [Low] Compare detector output with ground truth numerically in code (assert the difference is within a tolerance) and format times with divmod, never by eye from rounded strings. — `L-20261004T161501Z-synthetic-ground-truth-misprinted`
- [Low] Write the intended expression directly and grep the staged diff for multiply-by-zero, TODO and FIXME before committing. — `L-20261004T102006Z-placeholder-arithmetic-left-in-code`
- [Low] Estimate the attainable score range for each sonority size by random search before choosing calibration targets, and print that range beside the targets. — `L-20261004T102005Z-calibration-targets-before-attainable-range`

## Each lesson and how it is applied

| Lesson | Severity | Matching tags | Application |
|---|---|---|---|
| L-20261106T010000Z-verify-blind-references-against-sources | Critical | tech:python | N/A: blind audio references (no prevention text in the store) |
| L-20261009T192601Z-convection-omitted-vortex-stretching-and-was-non-conservative | Critical | tech:python | N/A as written (CFD convergence); its intent (convergence evidence) is covered by M-012/M-014 exact or threshold-robust counts and D-110 |
| L-20261004T150300Z-fixture-cents-reference-undeclared | Critical | tech:python | N/A: audio/DSP domain, not part of this task |
| L-20261107T213402Z-quota-and-cadence-arithmetic-was-not-done-before-choosing-a-weekly-job | High | applies:all | N/A: no scheduled jobs or third-party providers |
| L-20261107T213401Z-provider-swap-done-by-annotation-without-re-deriving-the-operating-model | High | applies:all | N/A: pushes use the session's attached repositories (add_repo), no pasted tokens; S-000 checks push |
| L-20261105T220000Z-frozen-tests-must-fail-against-stubs | High | tech:pytest | applied in planning: red phase run, every passing test justified (`tests/red_phase_report_v2.txt`) |
| L-20261102T085622Z-git-transport-blocked-use-git-database-api | High | applies:all,tech:git | applied: S-KNOW |
| L-20261022T120000Z-store-not-found-ask-human | High | applies:all | applied at intake: both stores found, attached and read before research (round-1 R0, state.json) |
| L-20261015T090000Z-public-repo-artifacts-are-publication | High | applies:all | N/A: git push works; no manual upload bundles |
| L-20261009T193611Z-manuscript-overstated-verified-scope | High | domain:quantum-gravity | applied: S-112, S-REFEREE |
| L-20261009T193608Z-false-codeberg-mirror-claim | High | domain:quantum-gravity | applied: S-110, S-114 |
| L-20261009T193607Z-debug-text-leaked-into-published-pdf | High | domain:quantum-gravity,tech:latex | applied: S-111, S-112, S-114 |
| L-20261009T193602Z-proxy-repo-authorization-blocks-push | High | tech:git | applied: S-KNOW |
| L-20261009T193601Z-plan-assumed-hosts-reachable | High | domain:quantum-gravity,tech:zenodo | applied: S-000, S-113 |
| L-20261009T192616Z-fixed-width-mushy-ramp-left-a-free-parameter | High | tech:python | N/A as written (CFD convergence); its intent (convergence evidence) is covered by M-012/M-014 exact or threshold-robust counts and D-110 |
| L-20261009T123005Z-corroborated-label-without-independent-sources | High | applies:all | applied: S-103 |
| L-20261008T151500Z-reasoned-expected-value-wrong | High | tech:python | applied: S-104 |
| L-20261008T010500Z-circular-fft-filter-fakes-onsets | High | tech:python | N/A: audio/DSP domain, not part of this task |
| L-20261004T162211Z-frozen-tests-drifted-from-harness | High | applies:all | applied in planning: fixtures generated by executed spikes (edgeflip_sp03.json); thresholds traced to D-110/T-213 |
| L-20261004T150500Z-cross-library-float-fix-regressed-passing-cases | High | tech:numpy | applied: S-104 |
| L-20261004T102003Z-window-semantics-off-by-one | High | tech:python | applied: test inputs counted explicitly (T-210 per k, T-130 record count) |
| L-20261107T201003Z-tests-were-specified-for-owner-only-controls-that-an-agent-holding-the | Medium | applies:all | applied: G-002 is procedural (the human acts); no test presumes two identities |
| L-20261107T201002Z-amendment-rounds-left-stale-wording-that-contradicted-the-new-decision | Medium | applies:all | applied: superseded-phrase grep in the cold-read checker (`tools/stale_phrases.txt`, 3.6) |
| L-20261105T233000Z-detached-loops-need-durable-storage | Medium | tech:git | applied: PLAN convention 11 (restart after a recycled container; results committed per step) |
| L-20261105T215500Z-bootstrap-branch-reset-is-not-idempotent | Medium | tech:git | applied: S-101 |
| L-20261105T221000Z-source-facts-lost-in-context-reset | Medium | applies:all | applied: round logs list sources as checked (round-1..4) |
| L-20261104T010000Z-spike-workload-exceeded-call-lifetime | Medium | tech:python | N/A: audio/DSP domain, not part of this task |
| L-20261104T004100Z-cmake-package-needs-data-and-exec-bits | Medium | tech:python | N/A: environment class stable (PROFILE); cadence rule kept (Global Rule 6) |
| L-20261102T232000Z-american-conventions-and-us-sources-for-british-english-user | Medium | applies:all,domain:technical-writing | applied: S-112 |
| L-20261102T085700Z-rollout-addendum-commits-cause-predictable-tip-drift | Medium | applies:all,tech:git | N/A: no multi-repository rollout |
| L-20261101T042200Z-portal-mount-no-symlinks-or-exec-bits | Medium | tech:git | N/A: environment class stable (PROFILE); cadence rule kept (Global Rule 6) |
| L-20261101T042000Z-commit-gate-records-with-the-response | Medium | applies:all | applied: S-110 |
| L-20261031T000000Z-probe-environment-class-at-run-start | Medium | tech:git | applied: S-000 |
| L-20261028T210000Z-crlf-breaks-hash-manifests-on-windows | Medium | tech:git | applied: S-102 |
| L-20261027T121000Z-wrong-knowledge-store | Medium | applies:all | applied at intake: store locations were explicit intake item 17 and probed (A-118) |
| L-20261023T223300Z-r0-table-quoted-proposals-not-adopted-text | Medium | applies:all | N/A: pushes use the session's attached repositories (add_repo), no pasted tokens; S-000 checks push |
| L-20261009T234124Z-addendum-adopted-after-run-and-stores-not-read-again | Medium | applies:all | applied at intake: stores cloned and matched before research (round-1 R0) |
| L-20261009T234112Z-token-url-left-in-git-config-after-unsetting-insteadof | Medium | tech:git | N/A: pushes use the session's attached repositories (add_repo), no pasted tokens; S-000 checks push |
| L-20261009T232008Z-addendum-adopted-after-run-stores-not-read | Medium | applies:all | applied at intake (as above) |
| L-20261009T232004Z-deviation-evidence-cited-lost-tmp-spikes | Medium | tech:git | N/A: pushes use the session's attached repositories (add_repo), no pasted tokens; S-000 checks push |
| L-20261009T193619Z-addendum-adopted-after-run-again | Medium | applies:all | applied at intake (as above) |
| L-20261009T193617Z-manual-upload-bundle-hygiene | Medium | tech:git | N/A: pushes use the session's attached repositories (add_repo), no pasted tokens; S-000 checks push |
| L-20261009T193614Z-src-change-after-production-run-d025 | Medium | tech:python | applied: S-105, S-108 |
| L-20261009T193613Z-heavy-jobs-without-memory-preflight | Medium | tech:python | applied: S-106, S-108, S-109, D-112 |
| L-20261009T193612Z-frozen-test-silent-fallback-single-seed | Medium | domain:quantum-gravity,tech:pytest | applied: S-109 |
| L-20261009T193610Z-hand-typed-numbers-and-lint-rounds | Medium | domain:quantum-gravity,tech:latex,tech:pytest | applied: S-111, S-112 |
| L-20261009T193609Z-sci-bound-round-to-nearest | Medium | domain:quantum-gravity,tech:python | applied: S-111, D-121 |
| L-20261009T193606Z-built-blocked-tooling-before-offering-alternative | Medium | domain:quantum-gravity | applied: D-106/D-105 fallbacks offered before building tooling for blocked hosts |
| L-20261009T193604Z-zip-exclude-dotfiles-dropped-checkpoints | Medium | tech:git | N/A: git push works; no manual upload bundles |
| L-20261009T193603Z-ambient-git-config-breaks-fetch | Medium | tech:git | applied: S-000 |
| L-20261009T192617Z-solver-studies-exceeded-tool-limit-and-background-runs-died | Medium | tech:python | applied: S-106 |
| L-20261009T192613Z-codeberg-called-not-allowlisted-without-checking-the-live-proxy | Medium | tech:git | applied: round-1 log read the proxy status before attributing failures |
| L-20261009T192612Z-filter-branch-rewrite-then-force-push-with-the-wrong-lease | Medium | tech:git | applied: no history rewrite in this plan (S-KNOW pushes only) |
| L-20261009T192609Z-van-leer-correction-claimed-second-order-measured-1-55 | Medium | tech:python | N/A as written (CFD convergence); its intent (convergence evidence) is covered by M-012/M-014 exact or threshold-robust counts and D-110 |
| L-20261009T192606Z-results-from-superseded-ramp-stayed-in-the-thermal-table | Medium | tech:git | applied: S-108 |
| L-20261009T192605Z-limit-cycle-described-as-ran-out-of-time | Medium | tech:python | N/A: CFD residual histories |
| L-20261009T192604Z-order-fitted-from-pre-asymptotic-meshes-then-withdrawn | Medium | tech:python | N/A as written (CFD convergence); its intent (convergence evidence) is covered by M-012/M-014 exact or threshold-robust counts and D-110 |
| L-20261009T192602Z-point-extrema-and-interpolated-isotherm-gave-nonsense-orders | Medium | tech:python | N/A as written (CFD convergence); its intent (convergence evidence) is covered by M-012/M-014 exact or threshold-robust counts and D-110 |
| L-20261009T192000Z-lessons-addendum-adopted-after-implementation-and-follow-on-research | Medium | applies:all | applied at intake (as above) |
| L-20261009T191900Z-implementation-reported-in-one-66-file-commit-with-no-deviations-or-execution-log | Medium | tech:git | applied: S-RETRO |
| L-20261009T191800Z-local-clone-fell-behind-origin-and-was-later-lost-in-a-sandbox-reset | Medium | tech:git | applied: S-000 |
| L-20261009T191700Z-pasted-tokens-failed-three-ways-and-add-repo-gave-read-only-on-the-target | Medium | tech:git | N/A: pushes use the session's attached repositories (add_repo), no pasted tokens; S-000 checks push |
| L-20261009T160600Z-protocol-records-not-kept-one-implementation-commit | Medium | tech:git | applied: one commit per step (plan header) |
| L-20261009T160500Z-lessons-addendum-adopted-after-implementation-again | Medium | applies:all | applied at intake (as above) |
| L-20261009T160400Z-pasted-token-rejected-401-add-repo-not-tried-first | Medium | tech:git | N/A: pushes use the session's attached repositories (add_repo), no pasted tokens; S-000 checks push |
| L-20261009T151301Z-workflow-files-were-pushed-straight-to-main-which-diverged-h | Medium | tech:git | applied: S-102 |
| L-20261009T140015Z-the-lessons-and-knowledge-addendum-was-adopted-after-plannin | Medium | applies:all | applied at intake (as above) |
| L-20261009T140003Z-the-hash-locked-environment-omitted-the-build-backend-and-th | Medium | tech:python | applied: requirements.full.lock (existing, includes build backend) and pip-audit in the CI network job |
| L-20261009T123015Z-addendum-adopted-after-run-again | Medium | applies:all | applied at intake (as above) |
| L-20261009T123014Z-pat-purged-before-push-needed-again | Medium | tech:git | N/A: pushes use the session's attached repositories (add_repo), no pasted tokens; S-000 checks push |
| L-20261009T123010Z-build-backend-pin-and-pyproject-order | Medium | tech:python | applied (as above) |
| L-20261009T123004Z-checkpoints-back-filled-no-execution-log | Medium | tech:git | applied: checkpoint written at each step (plan header) |
| L-20261009T123002Z-unguarded-first-element-indexing | Medium | tech:python | N/A: hardware/OBD tooling, not part of this task |
| L-20261009T123001Z-non-ascii-vin-uncaught | Medium | tech:python | applied: S-ADVERSARIAL |
| L-20261009T123000Z-transcript-log-never-closed | Medium | tech:python | applied: D-119 wrapper closes its temporary files (S-REVIEW checks) |
| L-20261009T120019Z-protocol-adopted-mid-run-without-before-run-step | Medium | applies:all | applied at intake (as above) |
| L-20261009T120010Z-calibration-nonlinearity-from-plan-did-not-converge | Medium | tech:python | N/A: audio/DSP domain, not part of this task |
| L-20261009T120008Z-analyser-hann-window-erased-fast-decaying-modes | Medium | tech:python | N/A: audio/DSP domain, not part of this task |
| L-20261009T120007Z-emitted-float-literals-invalid-or-subnormal | Medium | tech:python | N/A: technology not used |
| L-20261009T120004Z-published-table-orientation-misread | Medium | tech:python | applied: T-220 matches the note's rows by k, not by position |
| L-20261009T120002Z-partial-counter-counted-noise-floor | Medium | tech:python | N/A: audio/DSP domain, not part of this task |
| L-20261009T092004Z-claims-attributed-to-sources-not-read | Medium | applies:all | applied: S-103 |
| L-20261008T223321Z-fixed-a-snapshot-without-checking-the-project-repo | Medium | tech:git | applied: S-104 |
| L-20261008T173534Z-build-directory-vanished-between-turns | Medium | tech:git | N/A: environment class stable (PROFILE); cadence rule kept (Global Rule 6) |
| L-20261007T150100Z-no-credentials-in-command-lines | Medium | applies:all | applied: S-REVIEW |
| L-20261007T150000Z-sandbox-no-pip-no-sudo | Medium | tech:python | N/A as written: pip and apt available in this environment (verified); rule kept as fallback |
| L-20261004T162222Z-multi-branch-edit-loop-ran-on-wrong-branch | Medium | tech:git | applied: single implementation branch; no multi-branch loops |
| L-20261004T162218Z-unmeasured-claims-stated-as-fact | Medium | applies:all | applied: every number in the plan cites a spike or result; cold read checks for uncited numbers |
| L-20261004T161500Z-fade-in-onset-clipped-by-single-threshold | Medium | tech:python | N/A: audio/DSP domain, not part of this task |
| L-20261004T153000Z-index-regen-skipped-after-crash-fix | Medium | tech:python | applied: S-105 |
| L-20261004T150900Z-local-head-diverged-from-api-pushed-remote | Medium | tech:git | applied: pushes by git only; S-KNOW fetch before push |
| L-20261004T150800Z-bulk-delete-removed-tracked-file | Medium | tech:git | N/A: pushes use the session's attached repositories (add_repo), no pasted tokens; S-000 checks push |
| L-20261004T150700Z-scripted-str-replace-silently-no-opped | Medium | tech:python | applied: S-107 |
| L-20261004T150600Z-git-push-pack-transport-failed-reproducibly | Medium | tech:git | N/A: pushes use the session's attached repositories (add_repo), no pasted tokens; S-000 checks push |
| L-20261004T102010Z-plan-controls-not-traced-to-delivery | Medium | applies:all | applied: S-RETRO |
| L-20261004T102009Z-stale-test-counts-in-reports | Medium | tech:pytest | applied: S-113 |
| L-20261004T102008Z-duplicate-pitch-modules-shipped | Medium | tech:python | applied: S-REVIEW |
| L-20261004T102007Z-sandbox-reset-lost-working-tree | Medium | applies:all,tech:git | applied: S-000 action 1 and the plan header's ls-remote check |
| L-20261004T102004Z-checkpoint-rotated-corrupt-file | Medium | tech:python | N/A: no rotate-to-backup routine |
| L-20261004T102002Z-perf-test-budget-not-derived | Medium | tech:pytest | applied: no new performance tests; runtime budgets derived from planning measurements (S-104, S-106) |
| L-20261004T102001Z-recalled-literature-facts-wrong | Medium | applies:all | applied: S-103 |
| L-20261107T201005Z-output-restrictions-were-set-on-a-privacy-assumption-before-asking-wha | Low | applies:all | applied: repository visibility read (private) before choosing outputs; public deposit only at G-002 |
| L-20261106T180400Z-scan-for-leaks-must-skip-audio-payload | Low | tech:python | N/A: audio payload scanning |
| L-20261104T021500Z-credential-cache-shell-and-socket | Low | tech:git | N/A: pushes use the session's attached repositories (add_repo), no pasted tokens; S-000 checks push |
| L-20261104T012000Z-red-test-reached-fixture-before-stub | Low | tech:python | applied: red phase hits stubs before fixtures (NotImplementedError first) |
| L-20261104T011700Z-generated-python-cache-staged | Low | tech:git,tech:python | applied: staged by explicit paths; __pycache__ ignored |
| L-20261104T004000Z-configured-package-index-unreachable | Low | tech:python | applied as a general rule: checklist item (this file, top) |
| L-20261104T000900Z-stale-git-index-lock-after-mount-error | Low | tech:git | applied as a general rule: checklist item (this file, top) |
| L-20261101T042300Z-probe-knowledge-store-dont-adopt-defaults | Low | applies:all | applied as a general rule: checklist item (this file, top) |



| L-20261101T042100Z-github-git-flaky-use-codeload-tarball | Low | tech:git | applied: archive built with git archive and checked (S-114 a4/a7); store bundles only as fallback (S-KNOW) |
| L-20261029T002439Z-artifact-id-boundaries | Low | tech:python | N/A: attached repository access, no pasted tokens (ENVIRONMENT credentials) |
| L-20261028T222647Z-malformed-clone-url | Low | tech:git | applied as a general rule: listed in the checklist above |
| L-20261009T234122Z-checkpoint-state-stale-after-implementation-and-main-not-default | Low | tech:git | applied as a general rule: listed in the checklist above |
| L-20261009T232011Z-licence-text-not-obtainable-offline-pointer-left | Low | tech:git | applied as a general rule: listed in the checklist above |
| L-20261009T232010Z-built-binaries-committed-no-gitignore | Low | tech:git | applied: cited in plan/PLAN.md or plan/DECISIONS.md (search for L-20261009T232010Z) |
| L-20261009T232009Z-checkpoint-state-stale-after-implementation | Low | tech:git | applied as a general rule: listed in the checklist above |
| L-20261009T193615Z-nondeterministic-pdf-hash | Low | tech:latex | applied: cited in plan/PLAN.md or plan/DECISIONS.md (search for L-20261009T193615Z) |
| L-20261009T193605Z-premature-checkpoint-subphase | Low | tech:python | applied as a general rule: listed in the checklist above |
| L-20261009T192611Z-tracked-file-count-typed-in-a-prompt-was-wrong | Low | tech:git | applied as a general rule: listed in the checklist above |
| L-20261009T192610Z-gitignore-log-pattern-left-manifest-logs-untracked | Low | tech:git | applied as a general rule: listed in the checklist above |
| L-20261009T192607Z-patch-assumed-applied-mushy-width-default-was-0-02 | Low | tech:python | N/A as written (CFD convergence); intent covered by D-110 threshold-robust counts |
| L-20261009T191500Z-gitignore-model-pattern-excluded-the-tiny-test-fixtures | Low | tech:git | applied as a general rule: listed in the checklist above |
| L-20261009T160800Z-naming-rule-first-draft-failed-14-of-217-oracle-cells | Low | tech:python | applied as a general rule: listed in the checklist above |
| L-20261009T152201Z-the-checkpoint-state-was-never-updated-after-planning-and-th | Low | applies:all | applied as a general rule: listed in the checklist above |
| L-20261009T140014Z-the-addendum-s-gate-id-g-003-collided-with-the-plan-s-own-g- | Low | applies:all | applied as a general rule: listed in the checklist above |
| L-20261009T140011Z-test-category-counts-in-the-traceability-report-were-estimat | Low | tech:pytest | applied as a general rule: listed in the checklist above |
| L-20261009T140010Z-parsing-slips-found-only-by-the-implementation-compact-frame | Low | tech:python | applied as a general rule: listed in the checklist above |
| L-20261009T140009Z-the-red-verification-classifier-mis-read-junit-failure-and-e | Low | tech:pytest | applied as a general rule: listed in the checklist above |
| L-20261009T140008Z-a-blanket-git-add-a-committed-emulator-log-files-again | Low | tech:git | applied as a general rule: listed in the checklist above |
| L-20261009T140001Z-the-emulator-s-cli-batch-mode-does-not-print-the-pty-path-so | Low | tech:python | applied as a general rule: listed in the checklist above |
| L-20261009T123012Z-status-counts-typed-and-commit-count-misreported | Low | tech:pytest | applied as a general rule: listed in the checklist above |
| L-20261009T123011Z-red-verification-matched-wrong-exception | Low | tech:pytest | applied: cited in plan/PLAN.md or plan/DECISIONS.md (search for L-20261009T123011Z) |
| L-20261009T123008Z-oracle-spike-assumed-library-api | Low | tech:python | applied as a general rule: listed in the checklist above |
| L-20261009T123006Z-performance-budget-docstring-wrong-multiple | Low | tech:pytest | applied as a general rule: listed in the checklist above |
| L-20261009T120016Z-blanket-git-add-swept-in-foreign-file | Low | tech:git | applied as a general rule: listed in the checklist above |
| L-20261009T120006Z-plate-table-too-short-for-mode-budget | Low | tech:python | N/A: audio/DSP domain, not part of this task |
| L-20261009T090806Z-built-new-app-without-checking-the-named-project-repo | Low | tech:git | applied as a general rule: listed in the checklist above |
| L-20261008T223321Z-git-add-all-committed-build-directories | Low | tech:git | applied: cited in plan/PLAN.md or plan/DECISIONS.md (search for L-20261008T223321Z) |
| L-20261007T150200Z-restart-means-fresh-state | Low | applies:all | applied as a general rule: listed in the checklist above |
| L-20261004T161501Z-synthetic-ground-truth-misprinted | Low | tech:python | applied as a general rule: listed in the checklist above |
| L-20261004T102006Z-placeholder-arithmetic-left-in-code | Low | tech:python | applied as a general rule: listed in the checklist above |
| L-20261004T102005Z-calibration-targets-before-attainable-range | Low | tech:python | N/A: audio/DSP domain, not part of this task |

## Knowledge items used (seeded claims or decisions; version check per R0.4)

| Item | Used for | Version match |
|---|---|---|
| K-20261009T194000Z-tv-torus-state-space-dimension | M-004 context; z(16) ≠ (k+1)² | version-independent |
| K-20261009T194002Z-idempotent-gap-lemma | M-012 contrast (M-001) | version-independent |
| K-20261009T194003Z-quantum-integers-su2k | NOTATION, C-112 | version-independent |
| K-20261009T194010Z-staircase-cylinder-projector | P_min used in M-013, M-015 | version-independent |
| K-20261009T194020Z-legacy-k16-different-hamiltonian | starting point of G-T04 (re-verified this run) | legacy 3d5890d — matches |
| K-20261009T194012Z-legacy-exponent-fit, K-20261009T194013Z-legacy-gamma-convention-dependence | E3 (unchanged) | version-independent |
| K-20261009T193510Z-t036-gauge-components | D-112 (seed every component) | tvtorus @ 88bb74d (same algorithm) |
| K-20261009T193506Z-sparse-projector-memory-limit | D-112 budget, S-108 pre-flight | earlier container; re-estimated at S-108 |
| K-20261009T194018Z-zenodo-new-version-doi, K-20261009T193507Z-zenodo-reserve-doi-web-ui | D-115 | version-independent / unverified (human at G-002) |
| K-20261009T193508Z-zenodo-v1-record-license | **superseded this run**: 'no separate k=16 Zenodo record exists' is false (C-101); a superseding item is written at S-KNOW | record v1 |
| K-20261009T193505Z-pdflatex-nondeterministic-id | S-114 (hash the released PDF only) | TeX Live 2023 — matches |
| K-20261009T194023Z-tex-toolchain-in-sandbox | ENVIRONMENT (chktex via apt) | TeX Live 2023 — matches |
| K-20261105T223300Z-sandbox-reachability-2026-11-05, K-20261009T193501Z-sandbox-egress-policy | D-106 (re-probed this run) | superseded by this run's probes (round-1 log) |
| K-20261004T102023Z-github-access-from-sandbox, K-20261009T120115Z-github-repo-access-is-per-session, K-20261102T232330Z-git-push-refused-github-app-scope | S-000 push check, S-KNOW | as observed |
| other matched items (audio, OBD, CFD, numpy PRNG internals) | not applicable to this task | — |

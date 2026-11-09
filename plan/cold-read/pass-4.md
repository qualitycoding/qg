# Cold read pass 4 (protocol 3.6 step 1) -- dry run of HANDOFF.md and plan/PLAN.md

Note on the strict rule: I ran one `ls plan/cold-read | head -2` by mistake while checking protocol section numbers; it printed two file names (mechanical-1.md, mechanical-2.md). No file under plan/cold-read/ was opened, read or grepped, and nothing from it was used.

Items that block a zero-question execution:

1. S-105 / S-108 (D-120, D-118) -- contradiction between the regeneration check and the result schema.
   Text: D-120 "payload `{"records": [run_legacy_edgeflip(k) with the key `stdout` removed and its first 2000 characters stored as `stdout_head`]`"; S-108 action 5 "`python tools/compare_results.py results.before results --ignore-key ker_dim_from_H` -> must exit 0 (D-118)"; D-118 "ints, strings, bools exactly".
   Why it blocks: legacy/calc-for-k-16.py prints "Calculation Time: {time.time()-start_time:.2f}s" as its last line, and the whole stdout is far below 2000 characters, so `stdout_head` of every legacy_edgeflip record contains a wall-clock time. S-108 re-runs legacy_edgeflip (action 4: "also this run's legacy_edgeflip"); the string differs from results.before, compare_results exits 1, and "On failure: comparison differences -> halt at G-001". Only `ker_dim_from_H` may be ignored, so the step cannot succeed as written. Needs a pre-decision (drop timing text / do not store stdout_head / add `--ignore-key stdout_head` to the command and D-118).

2. S-108 action 1/5b and S-112 -- required paper edit not assigned (P10 caveat).
   Text: manuscript/main.tex lines ~277-281: "for the staircase-lattice rows of Table~\ref{tab:lattice} it is enforced by only computing the upper triangle and mirroring it, so \texttt{sym\_err}$\,=0$ there is not an independent confirmation"; research/GAP_REGISTER.md G-R10 and plan/TRACEABILITY.md G-R10: "Regenerate lattice_staircase.json with assume_symmetric=False ..., update caveat".
   Why it blocks: after S-108 the statement is false (sym_err is measured, T-134). No S-112 action (1-10) says to change this sentence or how (delete / rewrite with measured \val macro). No frozen test catches it, so the outcome (a false sentence shipped vs a rewritten caveat) is a judgement call that is not pre-decided.

3. S-109 / S-110 / S-112 -- gauge-check outcome and G-001 Q5 are never wired into the paper.
   Text: D-112 "agree within tau_num -> report it in Supplemental S1; ... over budget -> record 'not computed (budget)' and keep the existing caveat"; GATES G-001 Q5 "how should the paper describe the identification of P_T with the TV cylinder?" with default `keep-caveat`; S-112 action 4 applies only "the G-001 Q3 ruling"; S-112 Inputs list "G-001 response" but no action uses Q5 or `results/gauge_t2x2_k2.json`. main.tex lines ~268-272 currently say the gauge match was checked only on "$T_{2\times2}$, $k=1$".
   Why it blocks: three outcomes (computed-agree, not computed, disagree) and three Q5 answers lead to different text, and numbers must be macros (T-085), but D-121 has no macro for the gauge result (max_residual, components) and S-111/S-112 name none. The implementer would have to invent a macro and a wording rule.

4. S-109 action 1 vs D-112 -- ambiguous instruction with materially different outcomes.
   Text: D-112 "S-109 implements a vectorised staircase projector for T_{2x2} and compares it with the TV-normalised tents product at k = 2 (N = 528)"; S-109 action 1 "Write scripts/gauge_check.py (no change to src/: it may import private helpers ...) ... measured by running the script first at k = 1 (N = 32) and extrapolating time proportional to N^3; stop if the estimate exceeds D-112's budget".
   Why it blocks: the only staircase code for a non-minimal triangulation is `_cylinder_general` (src/tvtorus/projectors.py), a Python loop over every (i, j) pair and 3^(V+E) = 3^16 interior labellings per entry at k = 2 on T_{2x2}; extrapolating from k = 1 with N^3 under-estimates this, and any honest estimate exceeds 2 CPU-h, so following S-109 literally always gives "not computed (budget)". D-112 evidently intends a new vectorised implementation (no reference implementation exists in the repository), but S-109 does not say whether the implementer must write one, nor what extrapolation law to use for it. Result (computed vs not computed) changes the G-001 bundle and paper text.

5. Convention 1 / 4 vs frozen tests T-136 and T-138 -- unstated assumption about a bare `python`.
   Text: convention 1 "Any Python command outside `make` is written `env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 .venv/bin/python ...`"; S-107 action 2 runs `.venv/bin/python -m pytest ... test_T138...` outside make; convention 4 and S-103/S-108/S-RETRO use `python tools/...`. tests/test_results_v2.py T-136 and T-138 spawn `subprocess.run(["python", "tools/..."])`.
   Why it blocks: outside `make` (S-101's PATH export is only in the Makefile) the tests resolve `python` from the ambient PATH. ENVIRONMENT.md does not state that a `python` executable exists on the implementer's PATH (only `/usr/bin/python3.11`); if it does not, T-138 (S-107 done-when) cannot pass and the conventions give no instruction (e.g. run pytest with `PATH=$PWD/.venv/bin:$PATH`, or always via `make`).

Count: 5 items.

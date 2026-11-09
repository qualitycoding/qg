# Cold read, pass 2 (protocol 3.6 step 1): dry run of HANDOFF.md and plan/PLAN.md

Reader: a new fresh-context agent. It read only the repository at `f797122`, branch
`gen-20261108T210247Z-v1-tn-gap-correction`. It ran read-only commands only and executed no step.
It wrote the list below before it opened `plan/cold-read/pass-1*.md`.
Items are listed by step. Each item gives its category, the file and exact text, and why it blocks a
zero-question execution.

## Blocking items

1. **S-107 / S-108 / S-110…S-114 — frozen test unsatisfiable after a planned step.**
   `tests/test_results_v2.py::test_T138_compare_results_ignore_key`:
   `rec3["payload"]["records"][0]["ker_dim_from_H"] = rec3["payload"]["records"][0]["ker_dim"]` … `assert run().returncode != 0`.
   T-138 copies the *committed* `results/`. After S-108, every `minimal_k2_12.json` record already holds
   `ker_dim_from_H == ker_dim`, because T-133 requires it and S-105/D-120 add it. So `rec3` is identical to `rec`, the
   tool exits 0, and the assertion fails. T-138 passes at S-107 but fails from S-108 action 6 onwards
   ("T-132..T-134, T-137, T-138 … must pass"), in the G-001 bundle and in CI at S-113. No action of any step
   can satisfy it, so this needs a TEST_CHALLENGE.

2. **S-108 (and S-105, D-120) — frozen test unsatisfiable as the record schema stands.** T-134:
   `assert any(r.get("Lx") == 2 and r.get("Ly") == 2 and r["k"] == 1 for r in recs)`. The lattice records that
   `src/tvtorus/cli.py::_record_lattice` writes nest these under `"case": {"k","Lx","Ly"}`, as does the
   committed `results/lattice_staircase.json`. No step and no part of D-120 adds top-level `k`/`Lx`/`Ly`. If the
   implementer adds them, the D-118 comparison at S-108 action 5 reports new keys, because only
   `ker_dim_from_H` is ignored, and S-108 halts. As written, T-134 cannot pass.

3. **S-108 action 6 / S-110 — contradiction with earlier frozen tests.** S-108 action 6 says "every earlier
   test must pass", and G-001 bundle item 6 says "any other failure is a blocker". Regenerating
   `results/minimal_k2_12.json` and `results/legacy.json` changes their bytes (new provenance). That breaks
   `figures/F-001.meta.json`/`F-002.meta.json` sha256, so earlier test T-072 fails. T-088 (`values.tex`
   byte-identical) can also fail: `valMaxSymErrAll` reads lattice `sym_err`, which S-108 changes on purpose
   from 0 to a measured value. Figures and values are regenerated only at S-111, which comes after G-001.
   The plan does not say whether to regenerate them at S-108 or to treat T-072/T-088 as expected red until S-111.

4. **S-108 action 4 — wrong premise and missing flag.** The plan says "`lattice_tents_optional` is re-run with its
   unchanged config, whose CLI path writes the `not computed (budget)` records itself". It does not. The CLI writes those
   records only with `--mark-not-computed`, which the S-108 command omits. A plain run tries the sparse
   N = 42065 build. The earlier run's version of this failed with MemoryError after 1300 CPU-s and left
   only `results/lattice_tents_optional.json.partial.json`
   (`history/run-tvrem-20260921T161309Z/DEVIATIONS.md` S-009-D1). The result is then missing, so the action 5
   comparison and T-132 fail, and the action 3 clean-tree check fails too. The plan does not say whether to skip
   the compute and run `--mark-not-computed` directly. The convention-9 / D-125 60 % pre-flight would
   also refuse to start the run, and S-108 "On failure" says "memory exhaustion → record and halt". These conflict.

5. **S-102 / S-113 — CI cannot go green: shallow checkout breaks T-137.** D-124 / S-102 action 1 specify
   `actions/checkout@…` with no `fetch-depth`, so it uses the default depth 1. T-137 runs
   `git diff --name-only <result git_commit> HEAD -- src/tvtorus`. In a depth-1 clone that commit is absent, git
   exits 128 and the test fails. S-113's "both jobs `success`" can then never hold. The step needs
   `fetch-depth: 0`, but D-124 says to write the workflow "exactly as D-124".

6. **S-102 / S-113 — CI `network` job cannot go green: `pip-audit` not on PATH.** Frozen T-062 runs the bare
   command `pip-audit`. In CI, `make test-network` runs `.venv/bin/python -m pytest`, and nothing puts `.venv/bin` on
   `PATH` or installs pip-audit globally (D-124, S-101). The result is FileNotFoundError, and T-062 fails in the
   `network` job and in the S-113 local fallback. G-002 needs the "pip-audit result".

7. **S-106 (failure rule), D-110, D-120 — interface contradiction on `precision`.** D-120 says the config's
   `precision` is "used by `flip_operators` for every k of the run". The record fields must come "from
   `kernel_dimension`", "from `gap_tn`" and from `tv_overlap(k)`. None of those has a `precision` parameter
   (`src/tvtorus/edgeflip.py` docstrings). The mp50 re-run that S-106 "On failure" and D-110 require therefore cannot
   be expressed through the specified functions. The implementer must either change a public interface (the default rule
   says halt) or bypass the named functions. The plan does not say which.

8. **S-103 actions 2–4, D-105, D-111 — undecided source tier.** The only reachable candidates are arXiv
   preprints (1006.3501, 1010.1222). The protocol tiers (`plan/reference/planning-protocol-v3.15.md` R2) put
   "preprints" in **Tier 2**, and D-105 requires Tier 1 for `cited`. The plan does not decide whether an arXiv copy of a
   later peer-reviewed paper (whose theorem numbers may differ from the published version) counts as Tier 1 for
   branch 1. Action 4 ("KR89/CFS95 or any reachable Tier-1 text") also gives no candidate URL or search bound
   for M-008/M-011.

9. **S-104 — undefined return fields.** The `tv_overlap` docstring lists `max_commutator_F_P` and
   `max_commutator_F_F` but does not define them: max over x, or over pairs; entrywise max or a norm. T-202
   thresholds (≤ τ_num, ≥ 0.2) depend on the definition.

10. **S-107 action 1 — contradictory comparison rule.** The text reads "compare … `lattice_tents_optional.json`,
    `edgeflip_k1_20.json`, `legacy_edgeflip.json` *when present in both directories*, and report a file present in
    only one as a difference". These conflict for the three added files. It is also unclear whether "a file present in
    only one" covers any `*.json`, such as `results/gauge_t2x2_k2.json` from S-109. That matters for the D-125
    "src changes after S-108" re-run of S-108 actions 3–6, which compares against the old `results.before/`. That
    directory is ignored and absent in a fresh container, and the re-run does not repeat action 2.

11. **S-112 action 8, D-114, OUTLINE move priority — conflict with T-143.** T-143 needs ≥ 5 `proof`
    environments after `\label{sm:proofs}`. If M-011 stays numerically-supported (D-111 branch 2, "proof as a remark"),
    the proofs are Prop. 1, Lemmas 1–2, M-012 and M-017, exactly five. The run's move priority 3 ("Proof of Lemma 5
    (M-017) → archive") and the earlier priority 3 ("Move proof of Proposition 1") would each leave four, and T-143
    would fail. The plan does not say whether those moves are forbidden or whether the D-111 remark must be a `proof`
    environment.

12. **S-112 action 5 — undefined deletion scope.** "delete the clause beginning 'see also Vidal et al.' … together
    with the claim it supports". In `main.tex` lines 240–246, the claim that this clause supports ("gives the general
    Levin–Wen spectrum…") is followed by "nor confirmed against the cited reference that …", which depends on it. The
    plan does not decide whether that later sentence is part of "the claim it supports". This is an integrity-wording
    judgement.

13. **S-114 action 2, D-116 — notice needs a DOI that may never exist.** The notice must cite "the combined paper's
    version DOI", and `tn_notice.json` must carry `isReferencedBy <combined paper version DOI>`. That DOI exists only
    after G-002 `deposit`. GATES allows `deposit-notice` alone. Action 2 builds the notice before any DOI exists, and
    the plan specifies no placeholder or ordering.

14. **S-114 actions 4, 7, 8 — stale archive.** The reproducibility zip is built at action 4, before the DOI is
    filled. Action 7 then changes `values.tex` and `main.pdf`, and action 8 has "the human uploads PDF and archive".
    The plan does not say whether to rebuild the archive (and re-hash it for `GATE-G-002.md`) after action 7.

15. **S-114 action 1, D-115 — undefined text conversion.** `metadata.title` = "the paper's title" and
    `description` = "the abstract followed by the AI-use paragraph". Both are LaTeX (`$(k+1)^2$`, `--`, `\Hmin`,
    `\texttt{}`). The plan does not say whether Zenodo gets plain text or HTML, or how to convert it.

16. **S-112 action 5 / S-114 — wrong tag in the paper.** `main.tex` Code and Data Availability links
    `https://github.com/qualitycoding/qg/tree/v0.1.0`. This run releases `v0.2.0`, and that tag exists only if
    G-002 approves `tag`. S-112 action 5 lists only the strings T-149 needs. The plan does not say which URL the
    paper should give before and after G-002.

17. **S-000 action 7 vs Execution convention 3 vs HANDOFF — contradictory log header.** S-000 says
    "header: `utc | step | attempt | outcome | commit | note`". Convention 3 says
    `| utc | step | attempt | outcome | parent_commit | note |`, where the row cannot hold its own commit. HANDOFF
    says "commit hash". These three disagree on the file's schema.

**Count: 17 blocking items** (frozen test unsatisfiable or contradicted: 1, 2, 3, 5, 6, 11; interface or decision
contradiction: 4, 7, 8, 10, 17; undefined term or judgement call: 9, 12, 13, 14, 15, 16).

## Pass-1 items still unresolved

These were checked against `plan/cold-read/pass-1.md` and `pass-1-resolutions.md` after the list above was written.

- **Pass-1 item 23** (the `network` job: "T-062 needs `pip-audit` on PATH"): the resolution (convention 1, Makefile
  `PY`) fixes the interpreter for pytest only. The bare `pip-audit` subprocess is still not on PATH in CI or in the
  local fallback. Still open; see item 6 above.
- **Pass-1 item 46** (mp50 re-run cannot be expressed): the resolution adds a `precision` config key to D-120, but
  `kernel_dimension`, `gap_tn` and `tv_overlap`, from which D-120 requires the record fields, have no `precision`
  parameter. Only partly resolved; see item 7.
- **Pass-1 item 50** (`lattice_tents_optional`): the resolution's mechanism ("whose CLI path writes the
  `not computed (budget)` records itself") is factually wrong. Only `--mark-not-computed` does that, and the S-108
  command omits it. The resolution is wrong; see item 4.
- **Pass-1 item 7** (log format): convention 3 now says `parent_commit`, but S-000 action 7 still prescribes the old
  header `… | commit | note`, and HANDOFF says "commit hash". Not propagated; see item 17.
- **Pass-1 item 84** (notice contents, "which DOI"): D-116 now says to cite the combined paper's version DOI, but the
  plan gives no ordering or placeholder for building the notice before that DOI exists, or for the `deposit-notice`-only
  response. Only partly resolved; see item 13.
- **Pass-1 item 31** (Vidal clause scope): the text change moved to S-112 action 5, but "the claim it supports"
  still leaves undecided whether the dependent sentence "nor confirmed against the cited reference …" goes too.
  Only partly resolved; see item 12.

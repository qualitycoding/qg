# Decisions (D-###), interfaces and decision rules

## Planning decisions

**D-101 — Earlier run's planning records moved to `history/`.** The layout of 1.1 reuses paths that the
previous run (`tvrem-20260921T161309Z`) already occupied (`plan/`, `research/` logs, `premortem/`,
`HANDOFF.md`, `.checkpoints/`). Those records were moved unchanged with `git mv` to
`history/run-tvrem-20260921T161309Z/` so that this run's artefacts sit at the protocol's paths and the
earlier records keep their history. Kept in place: `src/`, `tests/`, `scripts/`, `tools/`, `configs/`,
`results/`, `figures/`, `math/`, `manuscript/`, `release/`, `review/`, `legacy.bundle`,
`research/original_v1_materials/`. Rejected alternative: a fresh orphan branch, which would cut the
evidence chain the paper builds on. Checked: no code or test reads a moved path (search recorded in
`research/rounds/round-1.md`).

**D-102 — Store tags.** Use existing taxonomy tags (A-117) rather than the intake proposals
`domain:topological-quantum-field-theory` and `subject:turaev-viro-torus-spectrum`, which are not in either
store's `TAXONOMY.md`; `domain:quantum-gravity` is defined there to include Turaev–Viro lattice models.
One new subject tag, `subject:edge-flip-hamiltonian`, is added to the knowledge store's taxonomy at `S-KNOW`.

**D-103 — The technical note is stored in the repository.** `research/original_tn_materials/note 1.pdf`
(CC BY 4.0, C-102), unmodified, with attribution in its README. It is an input under test.

**D-104 — Legacy reference.** The pinned `legacy.bundle` @ `3d5890d` is the code under test; on 2026-11-08 it
equals the live Codeberg `main` (C-103). Rule: T-120 runs at S-000 and in the CI `network` job; if the live head has
moved, record the new head in `DEVIATIONS.md`, keep the pinned bundle as the reference, and add one sentence to
the paper's introduction naming both commits. Do not re-run anything against the new head.

**D-105 — M-004 (dim 𝓗_TV(T²) = (k+1)²) citation (referee P2).** "Tier 1" and "locator" are as defined in
`plan/reference/planning-protocol-v3.15.md` (R2 source tiers; Rule 7): a peer-reviewed paper, monograph or
official specification, with an exact theorem, equation or page number, read from the source itself. An arXiv
preprint is Tier 2 and is not enough for `cited` on its own; it may be used only to locate the theorem, whose
number and statement must then be read in the published version (journal article or the PM 322 monograph).
Search bound for D-105 and D-111: the sources named here plus, for M-008, CFS95 and KR89 (refs.bib) — nothing
else; one attempt per source per channel. Step S-103 tries to open Turaev–Virelizier
(arXiv:1006.3501; monograph PM 322, 2017), Balsam (arXiv:1010.1222) and Müger (2003) and to pin, for each, the
theorem number that gives (i) TV_C ≅ RT_{Z(C)} for spherical fusion C and (ii) Z(C) ≅ C ⊠ C̄ for modular C.
- If (i) and (ii) are pinned with locators read from the source: set M-004 to `cited` in
  `math/EVIDENCE_LOG.md`, add the entries to `refs.bib` with the locator in a `note` field, and state M-004
  with `\cite[Thm …]{…}` (T-145 branch 1; checked at S-112, when main.tex is edited).
- Otherwise: M-004 stays `numerically-supported`; the paper keeps the fallback wording "consistent with the
  Turaev–Viro state-space dimension (k+1)²" (T-145 branch 2) and G-001 asks the human whether they can
  supply the locators (Q4). Never state M-004 as a theorem without the locator (Rule 7).

**D-106 — Unreachable hosts and their channels.** (Superseded in part by D-129: doi.org and arxiv.org reachable from 2026-11-20; doi.org content negotiation still needs the blocked api.crossref.org.) From the planning sandbox doi.org, arxiv.org (and
info/export), sandbox.zenodo.org, api.crossref.org, api.datacite.org, help/about/developers.zenodo.org are
blocked (round-1 log). Channels: (a) the `network`-marked tests (T-083 DOI resolution, pip-audit, T-120,
T-121) run in the CI job `network` (D-124), whose result is read through the GitHub API; (b) S-000 re-probes
each host from the implementer's sandbox and records the result; (c) literature locators (D-105, D-111) that
remain unreachable fall back as stated there. A network test is never skipped or deselected inside its CI job.

**D-107 — Python versions.** Planning spikes ran on CPython 3.13.18 (sandbox default). All production results
of this run, and the regeneration of every earlier result, run in `.venv` created by `make venv` (CPython
3.11.18 + `requirements.full.lock`; `env_matches_lock` = True verified in `research/spikes/sp06_locked_env/`).
T-132 enforces it.

**D-108 — ID namespaces.** This run uses C-101+, A-101+, D-101+, R-101+, S-000/S-101+, T-110+ (the earlier
run's IDs, still cited by kept files, are C-001..C-026, A-001..A-021, D-001..D-026, R-001..R-070,
S-001..S-019, T-001..T-095, M-001..M-009, F-001..F-002, X-001..X-003). M-010+ and F-003+ continue the
earlier sequences. Gate IDs G-001/G-002/G-003 are the protocol's names; in kept files they refer to the
earlier run's gates (`history/run-tvrem-20260921T161309Z/GATE-G-001.md`); this run's gate records are
`GATE-G-00x.md` at the repository root.

**D-109 — Amending the earlier freeze.** The earlier manifest hash-locked `math/STATEMENTS.md`,
`math/NOTATION.md`, `figures/SPEC.md`, `manuscript/OUTLINE.md`, `manuscript/CHECKLIST.md` and `pyproject.toml`.
This run changes them mostly by appending (rows M-010..M-019, NOTATION rows, SPEC F-003/F-004, OUTLINE and CHECKLIST
sections headed "run v1tn-…", one pytest marker). In-place edits, all listed here (corrected after both 4.7 audit
passes, D-129): STATEMENTS' topological-order line and rows M-013, M-015, M-016 (restated after R-120) and the
review status of M-012/M-017; OUTLINE's working-title line and back-matter row; CHECKLIST CK-17 and CK-19;
`pyproject.toml`'s version line (0.1.0 → 0.2.0). Every earlier test file and fixture is unchanged, and the earlier
tests that read these files still pass. The manifest is regenerated with `tools/freeze.sh` (planner only).

**D-110 — Kernel count rule.** z(k) = number of singular values of [I−F_a; I−F_b; I−F_c] below 1e-8, valid
only if the smallest singular value ≥ 1e-8 exceeds the largest < 1e-8 by a factor ≥ 1e6 (planning minimum
observed 8.96e12). Otherwise `NumericalSeparationError`: re-run that k with `precision="mp50"`; if it still
fails, halt at G-001 with the singular values (never move the threshold).

**D-111 — Evidence class of M-011 and M-008.** S-103 tries to pin a Tier-1 locator for q-6j orthogonality and
tetrahedral symmetry (KR89, CFS95; or any Tier-1 text reachable). If pinned: M-008 → `cited`, M-011 → `proved`
(Lemma 3). Otherwise M-008 stays `numerically-supported` and M-011 is stated as an Observation for k = 1..20
with the proof as a remark ("the standard orthogonality relation implies …").

**D-112 — Referee P3 (staircase vs tents gauge beyond k = 1).** Option (b), bounded, without new projector
code: S-109 uses the existing general staircase path (`tvtorus.projectors._cylinder_general` through
`cylinder_projector`) for T_{2×2} and compares it with the TV-normalised tents product at k = 2
(N = 528) up to a diagonal ±1 gauge (seeded on every connected component, K-20261009T193510Z-t036-gauge-components). Budget 2 CPU-hours and
8 GB resident memory (lesson L-20261009T193613Z: estimate memory before the run, abort above 60 % of the
limit). Outcomes: agree within τ_num → report it in Supplemental S1; disagree → halt at G-001 (it would
contradict the identification of P_T with the TV cylinder); over budget → record "not computed (budget)"
and keep the existing caveat, disclosed at G-001.

**D-113 — Referee P5 (Vidal reference).** (Premise corrected by D-129: the reference is verifiable; the decision stands because the supported content claim is unchecked.) The reference cannot be verified from the planning sandbox. S-112
removes the inline "Vidal et al." sentence and the claim it supports from the paper (the most reversible
option that does not widen scope); it may be reinstated only through `refs.bib` with a `note` recording the
verification date and channel (T-146).

**D-114 — Length.** The combined paper including Supplemental Material stays ≤ 20 pages (CK-14, frozen
T-086). If exceeded, apply the run's supplementary-move priority in `manuscript/OUTLINE.md`, then the
earlier list, skipping any move that would leave fewer than five `proof` environments after
`\label{sm:proofs}` (T-143); if no permitted move remains, halt with `BLOCKED.md`.

**D-115 — Zenodo deposit route.** Human-performed at G-002 through the web UI: "New version" of
10.5281/zenodo.20395773, "Reserve DOI", metadata from `release/zenodo_metadata.json` (version "v2"; related
identifiers: `isNewVersionOf` 10.5281/zenodo.20395773 (implicit in versioning) and `references`
10.5281/zenodo.20524252 by default — the human may choose another relation at G-002). The implementer then
fills the DOI macros (S-114) and the human uploads the final PDF and archive. `scripts/zenodo_publish.py`
is not used for publication unless the human asks at G-002.
`release/zenodo_metadata.json` after S-114: keep the file's structure (`_comment`, `metadata`); delete
`_open_items`; `metadata.title` = the paper's title; `upload_type` "publication", `publication_type` "preprint" (as the v1 record; a non-peer-reviewed correction, R-183);
`creators` [{"name": "G.H.S.C. Research"}] (the spelling of both existing records, R-189; the paper's byline keeps "G. H. S. C. Research", frozen T-086); `version` "v2"; `language` "eng"; `license` "cc-by-4.0" (the v1
record's licence, C-104; the description states that the code in the archive is MIT); `related_identifiers` =
[{"relation": "isNewVersionOf", "identifier": "10.5281/zenodo.20395773", "scheme": "doi"},
{"relation": "references", "identifier": "10.5281/zenodo.20524252", "scheme": "doi"}] plus
{"relation": "isSupplementedBy", "identifier": "https://github.com/qualitycoding/qg" (or `…/tree/v0.2.0` if `tag`
is approved), "scheme": "url"} only after a G-002 `Q7=public` answer; `description` = the abstract followed by the AI-use paragraph (CK-19); `notes` names the deposited reproducibility archive (and the repository URL only after `Q7=public`). DOI inputs for `make_values.py`: `release/zenodo_doi.txt` (version DOI, written from the
human's G-002 response) and `release/zenodo_concept_doi.txt` (10.5281/zenodo.20395772, C-150) — the files the
script already reads (line 423).

**D-116 — Optional notice on the technical note's record.** Contents: title "Notice: the claims of this
technical note are corrected"; one paragraph stating that the claims listed in E5–E6 of the combined paper
(zero-mode formula, Table 1 rows k < 16, the exponent β and γ) are withdrawn and why in one sentence each, citing
the combined paper's version DOI; byline as the paper; CC BY 4.0. `release/tn_notice.json` has the same keys as
`release/zenodo_metadata.json` with title as above, version "v2", resource type publication/other, and
related identifiers `isNewVersionOf` 10.5281/zenodo.20524252 and `isReferencedBy` <combined paper version DOI>.
S-114 prepares `release/tn_notice/notice.tex`
(one page: the note's claims are corrected in the combined paper, with its DOI) and
`release/tn_notice.json` (Zenodo metadata for a version 2 of 10.5281/zenodo.20524252). Deposited only if
the human answers `deposit` and `deposit-notice` at G-002, after the paper's deposit (its DOI is cited).

**D-117 — Earlier tests stay authoritative.** All earlier frozen tests (T-001..T-095 and
`tests/test_prl_review.py`) must keep passing; a conflict between an earlier test and this plan is a test
challenge (2E.4), not a reason to edit either.

**D-118 — Regeneration comparison.** When S-108 regenerates an earlier result in the locked environment, the
new file must agree with the committed one under the earlier run's comparison tool and tolerance (D-007 of
that run: ints, strings, bools exactly; floats within 1e-9; provenance ignored):
`python tools/compare_results.py results.before/ results/ --ignore-key ker_dim_from_H --ignore-key stdout_head` (S-107 adds the
repeatable `--ignore-key` option, which drops the named keys from both sides before comparing; its own test
is T-138), where `results.before/` is a copy of `results/` taken at the start of S-108. Any
disagreement halts at G-001 with the diff; values are never edited to agree.

**D-119 — Running legacy code.** `run_legacy_edgeflip` executes `legacy/calc-for-k-16.py` in a subprocess
(the `.venv` interpreter, `OMP_NUM_THREADS=1`), with exactly one textual change (`k_val = 16` → `k_val = <k>`)
and a 600 s timeout per k, using the interpreter `sys.executable` of the calling process (the `.venv` interpreter
in production); the script's printed output and its `evals`/`H` (pickled to a temporary file by a
wrapper that `exec`s the patched source) are returned. Never import legacy code into the package.

## Interfaces (2B.1)

**D-120 — `tvtorus.edgeflip` and CLI tasks.** Signatures, return fields and errors are the docstrings of
`src/tvtorus/edgeflip.py` (stubs committed at planning). CLI (`python -m tvtorus run --config <cfg> --out
<file>`) gains two tasks:
- `{"task": "edgeflip", "k": [1, …, 20], "tv_k_max": 13}` → `results/edgeflip_k1_20.json`, payload
  `{"records": [{k, N, sym_err, involution_err, projector_err, ker_dim, ker_dim_from_H, separation,
  largest_zero_sv, smallest_nonzero_sv, gap, gap_mult, lambda_min, lambda_max, tv?}]}` where `tv` (k ≤
  tv_k_max) = `tv_overlap(k)`.
- `{"task": "legacy_edgeflip", "k": [3, 4, 6, 12, 16], "legacy_dir": "legacy"}` →
  `results/legacy_edgeflip.json`, payload `{"records": [run_legacy_edgeflip(k) with the key `stdout` removed and its first 2000 characters stored as `stdout_head`],
  "table_1_comparison": [{k, printed_zero_modes, printed_gap, script_zero_modes_1e-7, script_gap_first_above_1e-5,
  reproduced: bool}]}`.
Config validation (exit code 2 with a message, as the existing tasks): `k` a non-empty list of distinct plain
ints in 1..40 (bools rejected), ascending; `tv_k_max` a plain int in 0..20 (default 13); optional `precision` in
{"float64", "mp50"} (default "float64"; passed to `kernel_dimension`, `gap_tn` and `tv_overlap`, which pass it to
`flip_operators`); for
`legacy_edgeflip`, `k` ⊆ 1..20 and `legacy_dir` an existing directory containing `calc-for-k-16.py`.
Record fields: `sym_err` = max over x of max|F_x − F_xᵀ|; `involution_err` = max over x of max|F_x² − I|;
`projector_err` = min over x of max|F_x² − F_x|; `ker_dim`, `separation`, `largest_zero_sv`,
`smallest_nonzero_sv` from `kernel_dimension`; `ker_dim_from_H` = number of eigenvalues of H_TN below 1e-8;
`gap`, `gap_mult`, `lambda_min`, `lambda_max` from `gap_tn`; `tv` = `tv_overlap(k, gauge="legacy")` and
`tv_dc` = `tv_overlap(k, gauge="dc")` for k ≤ tv_k_max (both conventions, M-019, R-120).
`table_1_comparison` row: `reproduced` = (script zero modes with eig < 1e-7 equal the printed count) AND
(round(script gap, 6) equals the printed gap), the gap being the first eigenvalue > 1e-5 minus the lowest.
The `edgeflip` task appends one JSON line per completed k to `<out>.partial.jsonl` and, with `--resume`, skips k
already present; the final result is one atomic write, after which `<out>.partial.jsonl` is deleted; a run without `--resume`
deletes any existing `<out>.partial.jsonl` first (R-122). S-108 re-runs `edgeflip_k1_20` without `--resume`, so
every record is recomputed at S-108's commit.
For `minimal` and `lattice` records, `ker_dim_from_H` = multiplicity of the level 0 in the record's `levels`
(the full spectrum is computed for every record in `minimal_k2_12`, `lattice_staircase`, `lattice_tents`); a
record without `levels` (sparse-only cases of `lattice_tents_optional`) gets no `ker_dim_from_H` (T-133 does not
read that file). Production records of `minimal` and
`lattice` gain `ker_dim_from_H` (referee C3), and `lattice` accepts `"assume_symmetric": false` (referee P10).

**D-121 — Manuscript macros.** `scripts/make_values.py` emits, from `results/*.json` and
`tests/fixtures/*.json` only, through the functions named in the Sources list below: `\valEfKernelList` (z(k), k = 1..20, comma-separated),
`\valEfTwoKplusTwoKs` ("14 and 16", computed), `\valEfZeroKsixteen`, `\valEfNKsixteen`, `\valTVdimKsixteen`,
`\valEfGapKsixteen` (6 d.p.), `\valEfMaxInvolutionErr` (1 s.f., rounded up), `\valEfMinSeparation` (1 s.f.,
rounded down), `\valTNrowsReproduced`, `\valTNrowsTotal`, `\valTNbetaOwn`, `\valTNbetaOwnSE`, `\valTNrsqOwn`,
`\valTNbetaRep`, `\valTNbetaRepSE`, `\valTNrsqRep`, `\valTNgammaSE`, `\valTNgammaOwn` (3 d.p. unless stated),
`\valVonePlegTraceKthree` (4 d.p.), `\valVoneRatio`, `\valVoneRatioBound` (4 d.p.), `\valVoneDinfCorrect`,
`\valVoneDinfPrinted` (4 d.p.), `\valVoneDinfLinear` (3 d.p.), `\valVoneNegAlpha` (4 d.p.), plus a table file
`manuscript/generated/table_edgeflip.tex` (k, N, z(k), gap_TN, multiplicity, and for k ∈ {3,4,6,12,16} the
note's printed values). Bounds are rounded in the safe direction (lesson L-20261009T193609Z).
Sources (each macro is computed by code at `make_values` time; nothing is typed):
- `valEf*`, `valTVdimKsixteen`: `results/edgeflip_k1_20.json` (z(k), N, gap, involution_err, separation;
  `valTVdimKsixteen` = (16+1)² computed, `valEfTwoKplusTwoKs` = the k with z(k) = 2(k+1), joined with "and").
- `valTNrowsReproduced`, `valTNrowsTotal`: `results/legacy_edgeflip.json` `table_1_comparison`.
- `valTNbetaOwn`, `valTNbetaOwnSE`, `valTNrsqOwn`: `tvtorus.edgeflip.ols_loglog` on `tests/fixtures/tn_published.json`
  Table 1; `valTNgammaOwn` = `legacy_scaling_fits(...)["gamma"]` on the same data; `valTNgammaSE` = its
  `gamma_se`.
- `valTNbetaRep*`, `valTNrsqRep`: `ols_loglog` on the k = 3, 4, 6, 12, 16 gaps of `results/edgeflip_k1_20.json`.
- `valVonePlegTraceKthree` = N − Σ `eigenvalues_sym` of the k = 3 record of `results/legacy.json`
  (Tr P_leg = Tr(I − H_leg)).
- `valVoneRatio`, `valVoneRatioBound`, `valVoneNegAlpha`: `three_point_continuum(V=(1,4,6), D=table_II gaps)` from
  `tests/fixtures/legacy_published.json`; `valVoneDinfCorrect`: V = (20, 5600, 288000), all three
  taken from `results/counts.json` (field `formula` of the records with case k = 3, (Lx, Ly) = (1, 1), (2, 2) and (3, 2)); `valVoneDinfPrinted`: V = the printed
  N column of `table_II`; `valVoneDinfLinear`: V = (1, 2, 3) (the linear size reading, R5).
- Added after the pre-mortem (defined in PLAN S-111 action 2; T-231): `valEfKerTVLegacyList`, `valEfKerTVDcList`,
  `valEfMinCommFcLegacy`, `valEfMaxCommDc` (`results/edgeflip_k1_20.json` `tv`/`tv_dc`), `valGaugeMaxResidual`
  (`results/gauge_t2x2_k2.json`). "Every number via a D-121 macro" includes these.

**D-122 — Test selection.** `make test` = `python -m pytest -q -m "not network and not release"` (S-101).
`network` tests run in the CI `network` job (D-106); `release` tests run in S-114 after G-002 (T-151, T-152);
`slow` tests run in `make test` and in the steps that name them. No other deselection is allowed.

**D-123 — Mutation testing opt-out.** `S-MUTATE` is omitted: the new code is a small numerical module whose
correctness is pinned by value-level frozen tests against three independent constructions (legacy script,
tvtorus, R5's own Racah formula), and a mutation run over numpy-heavy code would exceed the A-115 budget
(the full suite takes ≈ 13 minutes plus ≈ 30 minutes for the new Edge-Flip tests; a mutant run multiplies that per mutant). Accepted with risk R-112.

**D-124 — CI (3.9).** Add `.github/workflows/ci.yml`: jobs `test` (runner `ubuntu-24.04`,
`actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1`,
`actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0`, `actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2`, with `python-version: "3.11.18"`,
with `actions/checkout` input `fetch-depth: 0` (T-137 diffs against result commits), then `make venv`, a step `echo "$PWD/.venv/bin" >> "$GITHUB_PATH"` (puts `pip-audit` and the venv on PATH for T-062), `make legacy`, `sudo apt-get install -y latexmk texlive-latex-recommended
texlive-latex-extra texlive-fonts-recommended texlive-science chktex poppler-utils`, `make test`) and
`network` (same setup, then `make test-network`), `fail-fast: false`, no `continue-on-error`,
permissions `contents: read`; trigger `on: push` limited to `branches: [impl-v1tn-20261108T210247Z]` plus `workflow_dispatch`, with `concurrency: {group: ci-${{ github.ref }}, cancel-in-progress: true}` (R-185: private repository minutes); a run that does not start within 30 min counts as "no CI" (fallback); artefact post-condition: `make test` builds `manuscript/build/main.pdf` (frozen T-080 runs latexmk), the next
step `test -s manuscript/build/main.pdf` fails if it is absent, and the upload step (artefact name `main-pdf`,
`if-no-files-found: error`) publishes it. The Makefile's `PY ?= .venv/bin/python` (S-101) makes both jobs use the
locked venv; the `network` job runs `make test-network`. Waivers
(3.9.3): ARM64 — the artefact is a Python package validated only on x86-64 (A-122), no ARM claim is made;
libc-variant — no native code; oldest-toolchain — the lock is exact, there is no supported range. If pushing
a workflow file is refused (permission), record it in `DEVIATIONS.md`, run the same commands locally with
their logs committed under `logs/ci-local/`, and ask the human at G-002 to add the workflow (not a blocker
for G-001).

## Decision rules (3.2)

**D-125 — Decision rules.** The rules below (engineering forks, result-pivot rules and the default rule) are
referred to collectively as D-125.

Engineering forks:
- **An installed package version differs from the lock** (`env_matches_lock` false): delete `.venv`, re-run
  `make venv`; if still false, halt with `BLOCKED.md` (never regenerate results outside the lock).
- **`make venv` cannot download a wheel**: retry 3 times with 30 s backoff; then halt with `BLOCKED.md` naming
  the package and host.
- **The lock file changes after S-108** (a pip-audit upgrade): treat exactly as a `src/` change after S-108 (re-run S-105 a3, S-106 a2, S-108 a3–6) and check that every result's `env_lock_sha256` equals `sha256sum requirements.full.lock` (R-182).
- **A legacy subprocess exceeds 600 s or fails**: record stderr; retry once; then halt with `BLOCKED.md` (the
  reproduction is a headline result).
- **pip-audit reports a vulnerability in a pinned package** (CI `network` job): follow the earlier run's rule —
  upgrade the pin only if the upgrade keeps every frozen test green (before S-112: every earlier test green and failures only in the expected-red set, PLAN convention 8; R-209), log it in `DEVIATIONS.md`; else record a
  risk at G-002.
- **Memory estimate for a step exceeds 60 % of the container limit**: do not start; record "not computed
  (budget)" where the plan allows it (D-112), else halt.
- **The PDF exceeds 20 pages**: D-114.
- **`src/` changes after S-108** (e.g. a fix from S-REVIEW or S-ADVERSARIAL): recreate `results.before/` from git
  (`rm -rf results.before && mkdir results.before && git archive <commit of 'S-108: … (done)'> results | tar -x -C results.before --strip-components=1`),
  then re-run S-105 action 3, S-106 action 2 and S-108 actions 3–6 before S-113, so that T-137 holds; log the re-run in `EXECUTION_LOG.md`.
- **Any change to `src/`, `scripts/`, `tools/`, `Makefile` or `.github/` after S-ADVERSARIAL** (fixes in S-113 or
  S-114): a fresh Opus reviewer reviews that diff alone against the S-REVIEW checklist before G-002; findings
  are appended to `reviews/CODE_REVIEW.md`.

Result-pivot rules (Rule 8):
- **A production value differs from the planning reference** (SP-03 fixture: z(k), gap, multiplicity; R5's
  third construction): re-run that k with `precision="mp50"`; if the difference persists, record both, do not
  edit tests or fixtures, and halt at G-001 with a test challenge.
- **A regenerated earlier result differs** (D-118): halt at G-001.
- **The gauge check (D-112) disagrees**: halt at G-001.
- **A proof obligation fails review in implementation** (M-011, M-012, M-017 are already reviewed): downgrade
  per Rule 7 and change the wording.
- **Prior art for a claimed statement is found**: halt and write `BLOCKED.md`.

**Default rule.** Choose the most reversible option that does not expand scope, log it in `DEVIATIONS.md` with
rationale, and continue — **unless** it touches frozen tests, security, data integrity, a public interface,
research integrity, or (upward) a statement's evidence class, in which case halt and write `BLOCKED.md`.

**D-126 — X-001 wording (referee P4).** The earlier human ruling (history GATE-G-001 Q2) made X-001 a
*Conjecture*; the manuscript later changed it to an *Observation* after a simulated review. This run asks the
human at G-001 Q3; the default if unanswered is the earlier ruling (Conjecture). S-112 applies the answer
consistently to `manuscript/main.tex`, `CHANGELOG.md` and `math/EVIDENCE_LOG.md`.

**D-128 — Gauge-check outcome in the paper.** (Write the macro in math mode: `$\valGaugeMaxResidual$`, R-136.) S-109 extrapolates the run time of `_cylinder_general` from k = 1
(time ∝ N³ times the interior-labelling count); writing a new vectorised staircase implementation is out of scope
for this run (the expected outcome is "not computed (budget)"). Paper text by outcome (Supplemental S1, one
sentence each), after G-001 Q5:
- `agree`: "On T_{2×2} at k = 2 the staircase projector and the TV-normalised tents product agree up to a diagonal
  ±1 gauge, with maximum residual \valGaugeMaxResidual." (new macro generated by `make_values.py` from
  `results/gauge_t2x2_k2.json`).
- `not computed (budget)` and Q5 = keep-caveat: "The gauge comparison beyond k = 1 was not computed within this
  run's budget; the identification of P_T with the TV cylinder at k ≥ 2 rests on the rank and idempotence checks."
- `disagree`, or any Q5 text: the wording given in the human's Q5 answer, verbatim, and the disagreement is
  disclosed with \valGaugeMaxResidual.
G-001 Q5 also asks whether to fund a vectorised implementation as follow-up work (outside this run).

**D-129 — Amendment after the assumption audit (4.7, pass 1).** Falsified premises and their corrections:
(1) D-106: on 2026-11-20 doi.org and arxiv.org were reachable from the sandbox (help.zenodo.org, info/export.arxiv.org,
sandbox.zenodo.org, Crossref, DataCite, link.springer.com still blocked). S-103 therefore probes first (as planned);
arXiv versions are Tier 2 and only locate theorems (D-105): Turaev–Virelizier arXiv:1006.3501 Thm 11.1, Thm 11.2,
Lemma 11.3 and the abstract of Müger, JPAA 180 (2003) are recorded as C-164 (single-source, Tier 2); M-004 stays
`numerically-supported` unless the published versions are read. (2) D-113: the Vidal reference is verifiable
(arXiv:2108.13425, single author J. Vidal, Phys. Rev. B 105, L041110 (2022)); "et al." is wrong. The decision stands for a
different reason: the content claim the sentence supports (the H_loc multiplicities follow from the Levin–Wen
spectrum) has not been checked, so S-112 still removes it; a later run may reinstate it through refs.bib with a
verification note (T-146). (3) D-109: corrected above. (4) A-114, A-129: tolerances corrected to absolute.
(5) SC-2: gap rows G-R02, G-R09, G-R16 now name this run's steps (S-103, S-103, S-108). (6) T-151's docstring no
longer claims a notice check (frozen-test docstring amended, re-frozen; behaviour unchanged).
Unverifiable items and their controls are risks R-220..R-230. G-001's bundle adds item 8: the intake answers as
recorded (A-101..A-132, SC-1..SC-12) for one-line confirmation.

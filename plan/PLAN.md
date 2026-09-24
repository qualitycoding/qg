<!-- STATUS HEADER -->
> **Status: READY** — planning complete 2026-09-21; execution not started.
> **Profiles:** software, math, computational, publication (`math.exploration=true`, `software.deploys=false`).
> **Claims (26):** verified 19 · corroborated 5 · single-source 1 (non-load-bearing, C-016) · inferred 1 (non-load-bearing, C-018).
> **Tests (58 frozen, T-001…T-095):** unit/numerical V&V 24 (qgroup 10, lattice 5, projectors+spectrum 9) · legacy-reproduction 8 · provenance/operational 6 · security 3 · performance 2 · figures 4 · manuscript 10 · exploration (unknown-outcome) 1. Red phase: 129 failed, 1 passed (fast selection).
> **Steps:** 19 (S-001…S-019). **Gates:** 3 (G-001 headline, G-002 external actions, G-003 budget).
> **Risks (70, R-001…R-070):** initial severity Critical 8 · High 22 · Medium 33 · Low 7; residual after mitigation Critical 0 · High 0 · Medium 3 (accepted: R-007, R-014, R-025) · Low 67. Pre-mortem converged in round 5.
> **Statements (9):** current — proved 4 (M-001, M-002, M-003, M-009) · numerically-supported 5 (M-004…M-008); targets — proved 4 · cited 2 (M-004, M-008, conditional on S-002 locators) · numerically-supported 3. **Conjectures:** X-001 (open; decided at G-001).
> **Figures:** 2 (F-001, F-002).

# Plan: remediation of the Turaev–Viro torus "spectral gap" paper and code

Profiles: software, math, computational, publication (plan/PROFILE.md). Notation: math/NOTATION.md. Decisions: plan/DECISIONS.md. Gates: plan/GATES.md.

## Success criteria (measurable)
| ID | Criterion | Verified by |
|---|---|---|
| SC-1 | One-vertex torus TV projector is a symmetric idempotent of rank (k+1)² for k=2..12 and spec(H_min) = {0,1} | T-030, T-031, T-032 |
| SC-2 | Quantum-group data correct (quantum integers, 6j symmetries/orthogonality/closed forms, S, Verlinde) | T-001..T-009 |
| SC-3 | Basis dimensions equal Σ_j S_{0j}^{−F}; legacy Table II values shown impossible | T-020..T-024 |
| SC-4 | Refined-lattice projectors (staircase, tents) pass all invariants; H_loc spectrum integer; negative control fails | T-033, T-035..T-038 |
| SC-5 | Every legacy error reproduced from legacy code/data | T-040..T-047 |
| SC-6 | Provenance, reproducibility, resume, config and resource handling | T-050..T-055 |
| SC-7 | Security guards: no network use, no committed secrets, clean dependency audit | T-060..T-062 |
| SC-8 | Performance within budget (≤ 8 CPU-h/run, ≤ 40 CPU-h total) | T-063, T-064, G-003 |
| SC-9 | Figures F-001, F-002 regenerate with one command, fonts embedded, provenance-linked, referenced | T-070..T-073 |
| SC-10 | Manuscript builds cleanly and passes the checklist and integrity checks | T-080..T-090 |
| SC-11 | Every M-### at its target evidence class (or downgraded per D-010) with matching wording | math/EVIDENCE_LOG.md, S-016 check |
| SC-12 | External actions happen only after G-002 `proceed` | GATE-G-002.md, S-019 |
| SC-13 | Exploration X-001 executed within budget; decision recorded at G-001 | T-095, GATE-G-001.md |

## Steps at a glance
S-001 setup → S-002 locators → S-003 qgroup → S-004 lattice → S-005 spectrum+legacy → S-006 cylinder → S-007 provenance+CLI → S-008 tents → S-009 production runs → S-010 addendum audit → S-011 exploration → **S-012 G-001** → S-013 figures → S-014 manuscript → S-015 packaging → S-016 final verification + referee simulation → S-017 Zenodo sandbox dry run (N/A, see D-020 revision) → **S-018 G-002** → S-019 external actions (human executes Zenodo/GitHub publish via web UI; implementer prepares/verifies, see D-020 revision).

Commit attribution: see HANDOFF.md "Commit attribution" (D-014).

---

### S-001 Environment setup, legacy clone, freeze check
- Tier: Haiku
- Profile: software, computational
- Depends on: none
- Inputs: plan/ENVIRONMENT.md, requirements.lock, requirements.full.lock, tests/FROZEN_MANIFEST.sha256, env `GITHUB_TOKEN_QG`
- Actions:
  1. Run the "Setup commands" block of plan/ENVIRONMENT.md literally (clone, checkout plan branch, `git checkout -b impl-tv-remediation`, venv, installs, `pip install -e .`, chktex).
  2. Run the "Legacy inputs" block (clone into `./legacy`, checkout `3d5890d0be619a4ccccbb0b7a00733a7fdd3cf28`).
  3. `sha256sum -c tests/FROZEN_MANIFEST.sha256` — must print only `OK` lines.
  4. `export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1; python -m pytest -q -m "not slow and not network" -p no:cacheprovider > /tmp/red.txt; tail -1 /tmp/red.txt` — expect exactly one passing test (T-061) and every other selected test failing with NotImplementedError or AssertionError, as recorded in tests/red_phase_report.txt.
  5. `sha256sum legacy/paper.pdf legacy/spectra_data.csv` — must equal research/SOURCES.md.
  5b. `pip freeze --exclude-editable | diff - requirements.full.lock` must be empty; if not, run `python -m pip install -r requirements.full.lock` and repeat (so `env_matches_lock` is true).
  5c. `printf 'Authorization: Bearer %s\n' "$GITHUB_TOKEN_QG" | curl -s -H @- https://api.github.com/user | python -c 'import json,sys;d=json.load(sys.stdin);print(d.get("login") or sys.exit("no login in response: "+str(d.get("message"))))'` (token never in argv, R-066); a missing `login` (bad/expired token, rate limit) → BLOCKED.md naming `GITHUB_TOKEN_QG`. Record whether the login equals `GATE_APPROVER_LOGIN` in state.json `open_items` ("token-owner-is-approver: true/false"); if true, gate responses are accepted only in-session (GATES.md).
  6. Create `DEVIATIONS.md` with header `# Deviations` (empty list) and `math/EVIDENCE_LOG.md` copying the "Current" column of math/STATEMENTS.md as initial entries.
  7. Commit `S-001: environment` and push (D-014).
- Outputs: .venv (untracked), legacy/ (ignored), DEVIATIONS.md, math/EVIDENCE_LOG.md
- Evidence produced: none
- Done when: steps 3–5 match; `python -c "import tvtorus"` succeeds.
- Checkpoint: `python tools/checkpoint.py S S-001 '{"completed":["S-001"],"pending":["S-002","S-003","S-004","S-005","S-006","S-007","S-008","S-009","S-010","S-011","S-012","S-013","S-014","S-015","S-016","S-017","S-018","S-019"]}'` (later steps pass only `completed`; the tool removes completed items from `pending` automatically); record Python/numpy versions in the commit message.
- On failure: install failure → D-019; manifest mismatch → halt, write BLOCKED.md (frozen artifacts altered); legacy hash mismatch → BLOCKED.md.
- Gate: none
- Relevant decisions/claims: D-014, D-019, A-018, C-024

### S-002 Pin citation locators
- Tier: Sonnet (retrieval) + Opus (verification of each locator against the statement's hypotheses)
- Profile: math, publication
- Depends on: S-001
- Inputs: research/SOURCES.md, research/claims.json (C-001, C-002, C-004, C-009, C-016), math/STATEMENTS.md (M-004, M-008)
- Actions:
  1. For TV92, Rob95, BK10 (published version if any), LW05, LLB21, KKR10, KR89, CFS95, Ver88, MT92 obtain the full text from freely accessible sources only (arXiv, publisher open access, author pages); do not contact the human; never use sites that host pirated copies.
  2. For each, record in research/SOURCES.md the exact locator (theorem/proposition/equation number and page) that states: TV state space dimension / TV = RT(Z(C)) or |RT|² (C-001); commuting projectors and GSD (C-002); q-Racah formula, orthogonality, closed form (C-004/M-008); Verlinde formula (C-009); semiclassical Λ relation (C-016). Quote the hypotheses verbatim.
  3. Opus sub-check: confirm the hypotheses hold for SU(2)_k with all spins L_k, q = e^{iπ/(k+2)}.
  4. Update research/claims.json `locator` fields; update math/EVIDENCE_LOG.md: M-004 → `cited` only if step 2+3 succeeded for at least one Tier-1 source; M-008 likewise. Otherwise apply D-010.
  5. Commit `S-002: citation locators`, push.
- Outputs: research/SOURCES.md, research/claims.json, math/EVIDENCE_LOG.md
- Evidence produced: M-004, M-008 upgraded to `cited` (conditional)
- Done when: every PENDING locator is either filled or marked `UNOBTAINABLE (<reason>)`; EVIDENCE_LOG consistent with D-010.
- Checkpoint: list of pinned vs unobtainable locators.
- On failure: no full text reachable → D-010 fallback (no halt).
- Gate: none
- Relevant decisions/claims: D-010, D-013, C-001, C-002, C-004, C-009, C-016

### S-003 Implement `tvtorus.qgroup`
- Tier: Sonnet
- Profile: software, computational
- Depends on: S-001
- Inputs: src/tvtorus/qgroup.py (stub), math/NOTATION.md, research/spikes/spike_r5_tv_lib.py (reference), tests/test_qgroup.py
- Actions:
  1. Implement `SU2k` per stub docstrings and NOTATION using twice-spin labels. Quantum factorial table precomputed to index 3k+12. `sixj` via q-Racah sum with Δ factors; return exact 0 for inadmissible triads. Cache 6j in a dict keyed by the 6-tuple. `precision="mp50"`: same formulas with `mpmath.mp.dps = 50` in a local context (`mpmath.workdps(50)`).
  2. `python -m pytest -q tests/test_qgroup.py`.
  3. Commit `S-003: qgroup`, push.
- Outputs: src/tvtorus/qgroup.py
- Evidence produced: T-001..T-009 green (numerical support for M-008)
- Done when: T-001..T-009 pass.
- Checkpoint: test summary line.
- On failure: T-006 mismatch → D-016 precision rule; any other failure → fix code (tests frozen).
- Gate: none
- Relevant decisions/claims: D-002, D-007, C-004, C-005, C-022, C-023

### S-004 Implement `tvtorus.lattice`
- Tier: Sonnet
- Profile: software, computational, math
- Depends on: S-003
- Inputs: src/tvtorus/lattice.py (stub), math/NOTATION.md (T_min, T_{Lx×Ly}), research/spikes/spike_tent_vertex_projectors.py (`lattice`, `basis_states` reference), tests/test_lattice.py
- Actions:
  1. Implement `minimal_torus()` (edges a=0,b=1,c=2 as loops at vertex 0; triangles (0,0,0,0,1,2) and (0,0,0,1,0,2)), `torus_lattice` with the id conventions in the stub, `admissible_basis` by backtracking over edges in id order checking a triangle as soon as its largest edge id is assigned, then sort, `count_formula` (float: `round(sum(S0**-F))`; exact: sympy `nsimplify` of the sum, assert integer).
  2. `python -m pytest -q tests/test_lattice.py`.
  3. Commit `S-004: lattice`, push.
- Outputs: src/tvtorus/lattice.py
- Evidence produced: T-020..T-024 green (M-003 numerical corroboration)
- Done when: T-020..T-024 pass.
- Checkpoint: test summary.
- On failure: fix code.
- Gate: none
- Relevant decisions/claims: D-002, C-009, C-010, M-003

### S-005 Implement `tvtorus.spectrum` and `tvtorus.legacy`
- Tier: Sonnet
- Profile: software, computational, publication
- Depends on: S-003
- Inputs: stubs spectrum.py, legacy.py; legacy/figure_4_breathing_mode.py; legacy/generate_6j_symbols.py; tests/test_legacy.py; tests/test_projectors.py::test_T039_spectrum_utils; tests/fixtures/*
- Actions:
  1. `spectrum`: `levels` = `numpy.linalg.eigvalsh` then cluster consecutive eigenvalues whose gap ≤ tol; `gap` per NOTATION; `check_projector` rank = count(eigvalsh > 0.5); `commutator_err` over all pairs (sparse-aware).
  2. `legacy`: follow D-005 literally (copy the legacy numerical expressions; do not "fix" them). `legacy_qint_halfpower(n,k) = sin(n*pi/(2k+4))/sin(pi/(2k+4))`. `legacy_scaling_fits` per its docstring.
  3. `python -m pytest -q tests/test_legacy.py tests/test_projectors.py::test_T039_spectrum_utils`.
  4. Commit `S-005: spectrum and legacy`, push.
- Outputs: src/tvtorus/spectrum.py, src/tvtorus/legacy.py
- Evidence produced: T-039..T-047 green; M-006 numerical support
- Done when: those tests pass.
- Checkpoint: test summary.
- On failure: T-046 mismatch → diff legacy stdout vs tvtorus output; the legacy script is the ground truth.
- Gate: none
- Relevant decisions/claims: D-005, C-005..C-008, C-013..C-015, M-006, M-009

### S-006 Implement the staircase cylinder projector and H_min
- Tier: Sonnet (Opus review of the tetrahedra/edge mapping before running tests)
- Profile: software, computational, math
- Depends on: S-004, S-005
- Inputs: stub projectors.py; D-003; research/spikes/spike_minimal_vectorised.py, spike_staircase_cylinder_lattice.py; tests/test_projectors.py
- Actions:
  1. Implement `cylinder_projector` per D-003 (general triangulation; vectorised over (x,y) as in spike S-07; raise ResourceLimitError before allocating if N > max_dense_dim) and `hamiltonian_min`.
  2. Opus reviews the implementation against D-003 line by line (edge ids per tetrahedron) and writes `research/reviews/S-006-review.md`.
  3. `python -m pytest -q tests/test_projectors.py -k "T030 or T032 or T033 or T039"` and then `python -m pytest -q tests/test_security.py::test_T060_no_network`.
  4. Commit `S-006: cylinder projector`, push.
- Outputs: src/tvtorus/projectors.py (partial), research/reviews/S-006-review.md
- Evidence produced: T-030, T-032, T-033, T-060 green
- Done when: those tests pass.
- Checkpoint: test summary; timing of k=6.
- On failure: D-016 (projector invariant rule).
- Gate: none
- Relevant decisions/claims: D-003, C-011, M-005, M-007

### S-007 Implement provenance and CLI
- Tier: Sonnet
- Profile: software, computational
- Depends on: S-006
- Inputs: stubs provenance.py, cli.py; D-008; D-009; configs/*.json; tests/test_provenance_ops.py
- Actions:
  1. Implement `write_result`/`read_result` per D-008 and `cli.main` per D-009 (argparse; tasks minimal, lattice, legacy, counts, explore; per-step partial writes via `write_result`).
  2. `python -m pytest -q tests/test_provenance_ops.py tests/test_projectors.py::test_T030_minimal_projector`.
  3. Commit `S-007: provenance and CLI`, push.
- Outputs: src/tvtorus/provenance.py, src/tvtorus/cli.py
- Evidence produced: T-050..T-055 green
- Done when: those tests pass.
- Checkpoint: test summary.
- On failure: fix code.
- Gate: none
- Relevant decisions/claims: D-008, D-009

### S-008 Implement TV-normalised tent projectors and H_loc
- Tier: Sonnet (Opus review of D-004 phase/weight conventions)
- Profile: software, computational, math
- Depends on: S-006
- Inputs: D-004; research/spikes/spike_tent_tv_convention.py; tests/test_projectors.py
- Actions:
  1. Implement `vertex_projectors` (sparse assembly; complex accumulation, real part with |imag| < 1e-12 asserted; `tv_normalisation` flag) and `hamiltonian_local`.
  2. Opus review against D-004 → `research/reviews/S-008-review.md`.
  3. `python -m pytest -q tests/test_projectors.py -k "T035 or T036 or T038"`.
  4. Commit `S-008: tent projectors`, push.
- Outputs: src/tvtorus/projectors.py, research/reviews/S-008-review.md
- Evidence produced: T-035, T-036, T-038 green
- Done when: those tests pass.
- Checkpoint: test summary.
- On failure: D-016.
- Gate: none
- Relevant decisions/claims: D-004, C-012, C-025, M-002, M-005

### S-009 Production runs and slow tests
- Tier: Sonnet
- Profile: computational
- Depends on: S-007, S-008
- Inputs: configs/counts.json, legacy.json, minimal_k2_12.json, lattice_staircase.json, lattice_tents.json, lattice_tents_optional.json
- Actions:
  1. `export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1`. Run `for c in counts legacy minimal_k2_12 lattice_staircase lattice_tents; do python tools/timed.py "$c" -- python -m tvtorus run --config "configs/$c.json" --out "results/$c.json" || break; done` (if a run is interrupted, rerun that single command with `--resume` appended, then continue the loop from the next config). `tools/timed.py` appends CPU time to `logs/cpu_hours.tsv` and prints the running total; if the total would exceed 40 CPU-h or a single run 8 CPU-h → G-003.
  2. Optional cases (2×2 k=4, 3×2 k=3) per D-006 → results/lattice_tents_optional.json.
  3. Write `scripts/make_values.py` with only the `--gate-table` mode (prints the G-001 tables as Markdown from results/*.json via `read_result`); S-014 extends the same script with values.tex generation.
  4. `python -m pytest -q -m slow tests/test_projectors.py tests/test_performance.py`.
  5. `git add results/ && git commit -m "S-009: production results"`, push.
- Outputs: results/{counts,legacy,minimal_k2_12,lattice_staircase,lattice_tents,lattice_tents_optional}.json, logs/cpu_hours.tsv, scripts/make_values.py (gate-table mode)
- Evidence produced: M-005, M-007 at numerically-supported (full range); T-031, T-037, T-063, T-064
- Done when: all five result files exist and pass `read_result`; slow tests pass (T-063/T-064 misses handled by D-019).
- Checkpoint: CPU-h per run; result hashes.
- On failure: invariant failure → D-016 (halt at G-001); runtime overrun → G-003.
- Gate: G-003 (conditional)
- Relevant decisions/claims: D-006, D-009, M-005, M-007

### S-010 Audit the k=16 addendum and the Zenodo v1 bundle
- Tier: Sonnet
- Profile: publication
- Depends on: S-005
- Inputs: D-021; env `ZENODO_TOKEN` (read-only listing only); legacy/calc-for-k-16.py, legacy/eig-k-16.txt, legacy/k-16-cal-results.txt
- Actions:
  1. Query the Zenodo REST API per D-021 (read-only GETs; public search needs no token, the owner-deposition listing uses `ZENODO_TOKEN`); download `accompanying_files.tar.gz` and `paper.pdf` of record 20395773 and of the addendum (if found); record sha256 of each.
  2. Compare Zenodo v1 `paper.pdf` hash with legacy/paper.pdf; list the tarball contents and diff against the legacy repo.
  3. Record the full version list of the concept (`GET https://zenodo.org/api/records/20395773/versions`) in research/addendum_k16.md (so the next version number used in CK-17 is correct, R-062). Save the concept DOI of record 20395773 (`conceptdoi` field of `GET https://zenodo.org/api/records/20395773`) to `release/zenodo_concept_doi.txt`.
  4. Write `research/addendum_k16.md`: record IDs/DOIs, what the addendum claims, which claims are affected by C-021/M-001/M-002, and whether it needs its own correction.
  5. Commit `S-010: addendum audit`, push.
- Outputs: research/addendum_k16.md, release/zenodo_concept_doi.txt
- Evidence produced: none (input to G-001 and manuscript §4 E4)
- Done when: file written with either found IDs or "not found" + queries used.
- Checkpoint: record IDs.
- On failure: API unreachable → record "unreachable (<error>)", continue.
- Gate: none
- Relevant decisions/claims: D-021, A-003, C-021

### S-011 Exploration X-001
- Tier: Sonnet (Opus writes the verdict)
- Profile: math, computational
- Depends on: S-009
- Inputs: configs/explore_x001.json (frozen procedure), math/EXPLORATION.md
- Actions:
  1. `ulimit -v 12000000; timeout 10h python tools/timed.py explore_x001 -- python -m tvtorus run --config configs/explore_x001.json --out results/explore_x001.json` (budget ≤ 10 CPU-h, A-011; case [2,3,2] has N = 8256 — if it fails with MemoryError, rerun with `--resume` after freeing memory once; if it fails again, record the case as invalid in DEVIATIONS.md and halt at G-001 per D-016).
  2. `python -m pytest -q -m slow tests/test_exploration.py`.
  3. Literature check (R-012): search arXiv (listing/API) and the web for published Levin–Wen / Turaev–Viro torus spectra, partition functions or excitation gaps (queries: "Levin-Wen model partition function torus", "string-net spectrum excitation gap Fibonacci SU(2)_k", "Turaev-Viro code Hamiltonian spectrum"); record queries and hits in research/NOVELTY.md (X-001 section).
  4. Opus applies the switching rule of math/EXPLORATION.md and appends "Outcome" to math/EXPLORATION.md (values, verdict, and whether the observation is already known — if known, it may only be reported with that citation).
  5. Commit `S-011: exploration X-001`, push.
- Outputs: results/explore_x001.json, math/EXPLORATION.md (Outcome section)
- Evidence produced: X-001 numerically-supported or dropped
- Done when: T-095 passes and the Outcome section exists.
- Checkpoint: exploration_round = 1; CPU-h.
- On failure: invalid case (projector checks fail) → D-016.
- Gate: none
- Relevant decisions/claims: X-001, C-026, A-011

### S-012 Gate G-001
- Tier: Opus
- Profile: math, computational
- Depends on: S-002, S-009, S-010, S-011
- Inputs: plan/GATES.md (G-001 bundle list), env `GATE_APPROVER_LOGIN`
- Actions:
  1. Run `python -m pytest -q -m "not network and not figures and not manuscript" -p no:cacheprovider` (all must pass) and record the summary line; figure/manuscript tests are not yet applicable.
  2. Assemble `GATE-G-001.md` exactly as listed in plan/GATES.md (tables generated by code, not typed).
  3. Commit, push, open GitHub issue `GATE-G-001` whose body links the file and states the valid response channel (per GATES.md and the S-001 token-owner check). Append the issue URL and the gate commit SHA (`git rev-parse HEAD`) to GATE-G-001.md and state.json; commit and push. **HALT** until a valid response.
- Outputs: GATE-G-001.md
- Evidence produced: none
- Done when: a valid response is recorded in GATE-G-001.md (append "Response: …, date").
- Checkpoint: gate status.
- On failure: n/a
- Gate: G-001
- Relevant decisions/claims: D-016

### S-013 Figures F-001, F-002
- Tier: Sonnet
- Profile: computational, publication
- Depends on: S-012 (`proceed`)
- Inputs: figures/SPEC.md, results/*.json
- Actions:
  1. Write `scripts/make_figures.py` per figures/SPEC.md (matplotlib, `rcParams["pdf.fonttype"]=42`, `savefig(..., metadata={"CreationDate": None, "ModDate": None})` for deterministic output, cividis, meta.json with sha256 of sources and `git_commit` taken from the source results' own provenance (`read_result(path)["provenance"]["git_commit"]`); the script must not call git, so it works in the unpacked archive).
  2. `python scripts/make_figures.py && python -m pytest -q tests/test_figures.py -k "T070 or T071 or T072"`.
  3. Commit `S-013: figures`, push.
- Outputs: scripts/make_figures.py, figures/F-001.pdf, figures/F-002.pdf, figures/F-00{1,2}.meta.json
- Evidence produced: F-001, F-002; T-070..T-072
- Done when: those tests pass.
- Checkpoint: figure hashes.
- On failure: font embedding fails → set `pdf.fonttype 42` and `ps.fonttype 42`; retry.
- Gate: none
- Relevant decisions/claims: D-015

### S-014 Manuscript and generated values
- Tier: Sonnet (drafting) + Opus (wording vs evidence classes)
- Profile: publication, math
- Depends on: S-013
- Inputs: manuscript/OUTLINE.md, manuscript/CHECKLIST.md, math/STATEMENTS.md, math/EVIDENCE_LOG.md, math/proofs/*, results/*.json, research/SOURCES.md, research/addendum_k16.md, GATE-G-001.md response
- Actions:
  1. Extend `scripts/make_values.py` (created in S-009 with `--gate-table`): default mode writes manuscript/generated/values.tex and table_*.tex from results; `--stdout` prints values.tex only.
  2. Write `manuscript/preamble.tex` (packages per template/README.md; `\newcommand{\qint}`, `\Dtot`, `\Hmin`, `\Hloc` once; `legacyquote` environment; `\hypersetup{pdfauthor={G. H. S. C. Research}}`), `manuscript/main.tex` following OUTLINE.md section by section (results inside `%BEGIN-RESULTS`/`%END-RESULTS` using only `\val…` macros and `\input{generated/table_*.tex}`), `manuscript/refs.bib` from research/SOURCES.md (DOIs included).
  3. Word every mathematical statement per its class in math/EVIDENCE_LOG.md (Rule 7). Every observed spectral number (gaps, multiplicities, dim ker) in §3–§5 comes from a `\val…` macro or a generated table (R-046). Citation locators go inside `\cite[Thm.~4.3]{key}` with a single optional argument (T-085 strips `\cite`, `\citep`, `\citet` with at most one optional argument); use `\ref`/`\eqref` only (not `\autoref`/`\cref`). Link the code as `https://github.com/qualitycoding/qg/tree/v0.1.0` (R-065). Include sections: Data availability, Use of AI tools (A-007: code generation, adversarial review, drafting by Claude models; human responsibility), Competing interests, licences.
  4. Opus checks each claim against OUTLINE evidence IDs and evidence classes, and checks every integer literal in §3–§5 of main.tex against results/*.json; writes `manuscript/REVIEW-wording.md` (any typed spectral number → replace by a macro).
  5. `python scripts/make_values.py && python -m pytest -q -m "manuscript and not network"` then `python -m pytest -q -m network tests/test_manuscript.py`.
  6. Commit `S-014: manuscript`, push.
- Outputs: scripts/make_values.py, manuscript/{main.tex, preamble.tex, refs.bib, generated/*.tex, REVIEW-wording.md}
- Evidence produced: T-073, T-080..T-090
- Done when: those tests pass.
- Checkpoint: page count, test summary.
- On failure: > 20 pages → D-018; chktex warnings → fix source; undefined refs → fix.
- Gate: none
- Relevant decisions/claims: D-015, D-018, D-023, D-026, A-006, A-007, A-016

### S-015 Repository packaging
- Tier: Sonnet
- Profile: software, publication
- Depends on: S-014
- Inputs: all
- Actions:
  1. Write README.md (purpose; correction notice; one-command reproduction: `make all`; validated platform: Linux x86_64, Python 3.11, OpenBLAS wheels from requirements.lock; the virtual environment must be created as `.venv` inside the repo (T-061 archive mode skips only `.venv`, R-058) — the Makefile target `venv` does exactly that; note that legacy.bundle contains the withdrawn v1 code and paper as the pinned input for the erratum), CITATION.cff (byline, version 0.1.0, no `doi` field — it is added in S-019 once the DOI is reserved), CHANGELOG.md, LICENSE-text (exact content: "Text and figures of the manuscript in manuscript/ and figures/ are © 2026 G. H. S. C. Research and licensed under the Creative Commons Attribution 4.0 International licence (CC BY 4.0), https://creativecommons.org/licenses/by/4.0/legalcode. Code is licensed under the MIT License (see LICENSE)."), Makefile with targets: `venv` (`python3.11 -m venv .venv && .venv/bin/pip install -r requirements.full.lock && .venv/bin/pip install -e .`), `results` (runs every config of S-009/S-011 via tools/timed.py, skipping configs whose result file exists), `figures` (`python scripts/make_figures.py`), `values` (`python scripts/make_values.py`), `pdf` (latexmk command of HANDOFF), `test` (`python -m pytest -q -m "not network"` — includes slow, figures, manuscript), `test-all` (`python -m pytest -q`), `all` = results figures values pdf test.
  2. (`.gitattributes` and `src/tvtorus/_commit.txt` already exist from planning; do not modify them.) First commit all step-1 outputs (`git add README.md CITATION.cff CHANGELOG.md Makefile LICENSE-text && git commit -m "S-015: packaging files"`). Create `legacy.bundle` with `git -C legacy bundle create ../legacy.bundle HEAD` (legacy is checked out at 3d5890d0be619a4ccccbb0b7a00733a7fdd3cf28; verify with `git bundle verify legacy.bundle` and `git bundle list-heads legacy.bundle` showing that commit) (archive completeness, R-005). Run `make pdf && cp manuscript/build/main.pdf manuscript/main.pdf`. Commit legacy.bundle and manuscript/main.pdf together, then build `dist/tvtorus-repro-v0.1.0.zip` via `git archive --format=zip -o dist/tvtorus-repro-v0.1.0.zip HEAD` (only after every packaging file is committed) (includes src, tests, configs, results, figures, scripts, manuscript sources + built PDF copied to `manuscript/main.pdf`, LICENSE, LICENSE-text (CC-BY-4.0 notice), requirements locks, legacy.bundle). Record sha256.
  3. Commit `S-015: packaging`, push.
- Outputs: README.md, CITATION.cff, CHANGELOG.md, Makefile, LICENSE-text, manuscript/main.pdf, dist/ (untracked; hash recorded)
- Evidence produced: none
- Done when: `make all` from a fresh clone (S-016) succeeds.
- Checkpoint: zip sha256.
- On failure: fix.
- Gate: none
- Relevant decisions/claims: A-012, CK-17

### S-016 Final verification and referee simulation
- Tier: Opus (referee) + Haiku (mechanical checks)
- Profile: all
- Depends on: S-015
- Inputs: whole repo
- Actions:
  0. In the working repo: write `tools/compare_results.py` (for each of the six recomputed files compare every numeric payload field with D-007 tolerances, ignoring `provenance`; for results/lattice_tents_optional.json only check that it exists and its `computed` flags are booleans; exit 1 on any difference), commit and push it.
  1. Run the whole of this step as ONE shell script (shell state does not persist between separate calls; R-068). Fresh clone (do NOT run the ENVIRONMENT setup block, which targets the plan branch): `export GIT_AUTH_HEADER="Authorization: Basic $(printf 'x-access-token:%s' "$GITHUB_TOKEN_QG" | base64 -w0)"; git --config-env=http.https://github.com/.extraheader=GIT_AUTH_HEADER -c credential.helper= clone -b impl-tv-remediation https://github.com/qualitycoding/qg.git /tmp/verify; unset GIT_AUTH_HEADER; cd /tmp/verify; git clone legacy.bundle legacy && git -C legacy checkout 3d5890d0be619a4ccccbb0b7a00733a7fdd3cf28; make venv; . .venv/bin/activate; make all && make test-all` (full suite incl. slow and network). Then, in the same script and still in /tmp/verify with `.venv/bin/python`: `mkdir -p /tmp/recompute && for c in counts legacy minimal_k2_12 lattice_staircase lattice_tents explore_x001; do .venv/bin/python tools/timed.py "recompute-$c" -- .venv/bin/python -m tvtorus run --config "configs/$c.json" --out "/tmp/recompute/$c.json" || break; done; .venv/bin/python tools/compare_results.py results /tmp/recompute` (D-025).
  1b. Unzip `dist/tvtorus-repro-v0.1.0.zip` into /tmp/archive (no .git), create a venv at /tmp/archive/.venv from requirements.lock, `pip install -e .`, clone legacy from `legacy.bundle` (ENVIRONMENT alternative), and run `python -m pytest -q -m "not network"` there; it must pass (R-004).
  1c. If `python3.12` or `python3.13` is available, run `python -m pytest -q -m "not slow and not network"` under it with the ranged dependencies from pyproject.toml and record the result in logs/S-016.txt (informational; failures → DEVIATIONS.md, not a blocker).
  2. `sha256sum -c tests/FROZEN_MANIFEST.sha256`; `python -m pytest -q tests/test_security.py::test_T061_no_secrets_committed`; `python tools/scan_env_secrets.py` (all three secret env vars set) must exit 0.
  3. Check SC-11: for each M-### compare EVIDENCE_LOG class with the manuscript wording (Lemma/Proposition/Observation/Conjecture/Remark).
  3b. Opus checks every integer literal in §3–§5 of main.tex against results/*.json (R-046) and appends the check to manuscript/REVIEW-wording.md.
  4. Opus (fresh context) writes two referee reports and an editor decision on the built PDF into `manuscript/REFEREE-sim.md`; every Major point is fixed or answered in `manuscript/RESPONSE-sim.md` (fixes that change results → return to G-001). If any file changed in this step, re-run S-015 step 2 (rebuild main.pdf and the zip) and S-016 steps 1b and 2 (R-059).
  5. Commit `S-016: final verification`, push.
- Outputs: manuscript/REFEREE-sim.md, manuscript/RESPONSE-sim.md, verification log `logs/S-016.txt`
- Evidence produced: all T-### green
- Done when: every test passes in the fresh clone (network tests may be re-run once on transient failure), manifest OK, SC-11 OK, no open Major referee point.
- Checkpoint: test totals by category.
- On failure: fix and repeat S-016.
- Gate: none
- Relevant decisions/claims: D-016, D-022, D-024, D-025

### S-017 Zenodo sandbox dry run — **N/A, marked not applicable (2026-09-23)**
- Tier: Sonnet
- Profile: publication
- Depends on: S-016
- **Status: not applicable.** Superseded by the D-020 revision ("Option 1", human decision 2026-09-23):
  the sandbox rehearsal existed only to de-risk an agent-driven Zenodo API publish; that API flow is
  itself superseded because (a) this implementer's sandbox cannot reach `zenodo.org`/`sandbox.zenodo.org`
  at all (org egress policy block, confirmed directly, DEVIATIONS.md S-001-D1/S-017-D1) and (b) the human
  will execute the real publish themselves via the Zenodo web UI, which needs no scripted rehearsal.
  Full history of the attempt (what was tried, both blockers, what was still produced without network
  access) is in DEVIATIONS.md S-017-D1 (marked RESOLVED there). `scripts/zenodo_publish.py` and
  `release/zenodo_metadata.json` were written during the attempt and are kept: the script as an optional
  tool for the human to run themselves from a machine with real Zenodo access, the metadata file as the
  CK-17 text source S-019 now hands the human directly (two fields in it — `license`,
  `isSupplementedBy` — are explicitly flagged placeholders needing confirmation before real use).
- Original inputs/actions/outputs (for reference, not executed): env `ZENODO_SANDBOX_TOKEN`;
  manuscript/main.pdf; dist zip; CHECKLIST CK-17; write `scripts/zenodo_publish.py` per C-019/D-020
  (original)/D-024, rehearse the full newversion/upload/publish/edit-description sequence on sandbox,
  save the sandbox record URL. See D-020's preserved original text for the exact commands this would
  have run.
- Gate: none
- Relevant decisions/claims: D-020 (revision), D-022, C-019

### S-018 Gate G-002
- Tier: Opus
- Profile: publication
- Depends on: S-017
- Inputs: plan/GATES.md (G-002 bundle), env `GATE_APPROVER_LOGIN`
- Actions: assemble `GATE-G-002.md`, commit, push, open issue `GATE-G-002` whose body states the valid response channel; append the issue URL and the gate commit SHA (= `<approved-commit>` for S-019 step 3) to GATE-G-002.md and state.json; commit, push. **HALT** until a valid response.
- Outputs: GATE-G-002.md
- Evidence produced: none
- Done when: valid response recorded.
- Checkpoint: gate status.
- On failure: n/a
- Gate: G-002
- Relevant decisions/claims: D-020

### S-019 External actions (only per G-002 response) — **revised to a human-executes/agent-prepares flow, see D-020**
- Tier: Sonnet
- Profile: publication, software
- Depends on: S-018 (`proceed`, `proceed-zenodo-only` or `proceed-github-only`)
- Inputs: release/* (no `ZENODO_TOKEN`/`GITHUB_TOKEN_QG` API calls in the critical path — both
  `zenodo.org` and `api.github.com` are unreachable from this sandbox regardless, DEVIATIONS.md S-001-D1)
- Actions (implementer prepares and verifies; the human performs every actual Zenodo/GitHub write —
  full detail and rationale in the D-020 revision):
  1. If Zenodo approved: ask the human to start "New version" of `10.5281/zenodo.20395773` on the Zenodo
     web UI and click "Reserve DOI" on the draft (without publishing), then report the reserved DOI
     back in-session. If only GitHub is approved, skip to step 4 without a DOI.
  2. Once the human reports the reserved DOI: insert it into CITATION.cff (`doi:` field), README.md, and
     the manuscript via `python scripts/make_values.py` (macro `\valZenodoDOI`); `make pdf && cp
     manuscript/build/main.pdf manuscript/main.pdf`; `python -m pytest -q -m "not slow and not figures
     and not network"` (never regenerate figures here, R-009); commit `S-019: insert DOI` (push via the
     manual-upload workaround if the git proxy is still blocked); `git archive --format=zip -o
     dist/tvtorus-repro-v0.1.0.zip HEAD`; checks: `unzip -p dist/tvtorus-repro-v0.1.0.zip CITATION.cff |
     grep -q "$(cat release/zenodo_doi.txt)"`, `unzip -p dist/tvtorus-repro-v0.1.0.zip
     release/zenodo_doi.txt` succeeds, and inside the unpacked zip `python scripts/make_values.py
     --stdout | diff - manuscript/generated/values.tex` is empty (R-045). Diff against the
     G-002-approved commit: `git diff --stat <approved-commit> -- . ':!release' ':!dist'
     ':!.checkpoints' ':!GATE-G-002.md' ':!manuscript/main.pdf'` may list only CITATION.cff, README.md
     and manuscript/generated/values.tex, and the diff of those files may only add/replace the DOI
     string; otherwise stop and write BLOCKED.md. Hand the human (`SendUserFile`, or the manual-upload
     package pattern) `manuscript/main.pdf`, the rebuilt zip, and the CK-17 metadata text from
     `release/zenodo_metadata.json` (confirm/correct the flagged `license` placeholder first — ask the
     human for v1's actual license if still unconfirmed) plus, if GitHub is approved, proposed release
     notes (including the AI-use statement, CK-19) and the `v0.1.0` tag name.
  3. If GitHub approved: ask the human to create the GitHub release on the DOI commit via the GitHub web
     UI (`tag_name` `v0.1.0`), upload the zip, paste the prepared release notes, and publish (or save as
     draft first and publish after the Zenodo record is live, human's choice — the ordering reason for
     "draft first" was to keep `isSupplementedBy` accurate, which the human can equally guarantee by
     just doing Zenodo second). Ask them to report the release URL back.
  4. If Zenodo approved: ask the human to, on the reserved-DOI draft, delete every file inherited from
     v1 (critical: v1's `paper.pdf` must never be re-published under the v2 DOI), upload `main.pdf` and
     the zip, paste in the metadata text from step 2 (with `isSupplementedBy` pointing at the actual
     GitHub release URL from step 3, or omitted if GitHub was not approved), and publish. Ask them to
     report the published DOI, concept DOI, and record URL back.
  5. Assert the human-reported published DOI equals `release/zenodo_doi.txt`; if it does not, do not
     treat the record as final — ask the human to double check by hand and write BLOCKED.md if it's
     genuinely wrong. Record the DOI, concept DOI, record URL, GitHub release URL and reported file
     list in `release/zenodo_record.txt`.
  6. If G-002 Q4 approved: prepare the v1 (and addendum) withdrawal-notice text per D-020 and hand it to
     the human to paste via the Zenodo UI's edit-description screen; ask them to confirm once done.
  7. If G-002 Q7 approved: ask the human to set `impl-tv-remediation` as the repository's default branch
     via GitHub repository settings (R-065) — this is also a plain web-UI action, not an API call.
  8. Commit `S-019: release` (records release/zenodo_record.txt and any remaining bookkeeping), push (or
     manual-upload). Write `DONE.md` summarising what was published and what the human still does
     (Codeberg mirror, arXiv).
- Outputs: release/zenodo_record.txt, DONE.md
- Evidence produced: none
- Done when: the human has reported a published Zenodo record and (if approved) GitHub release, the
  reported DOI equals `release/zenodo_doi.txt`, and release/zenodo_record.txt is filled in.
- Checkpoint: DOIs, release URL; `pending` = [].
- On failure: human reports something looks wrong (DOI mismatch, files uploaded in wrong order, v1 files
  not deleted from the v2 record) → do not paper over it, write BLOCKED.md and ask the human to correct
  it by hand on Zenodo/GitHub (there is no API rollback available from here either). The only content
  difference allowed between the G-002-approved files and the published files is the inserted DOI string
  (verify with `diff` of text sources; record in release/zenodo_record.txt).
- Gate: none (already approved)
- Relevant decisions/claims: D-020 (revision), A-002, A-004

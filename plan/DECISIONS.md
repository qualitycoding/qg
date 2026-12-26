# Decisions, interfaces and decision rules (D-###)

## D-001 Scope: correction, not new physics
The deliverable is a correction note + verified reference implementation (A-001). No novelty is claimed (research/NOVELTY.md). Any result that would add a new physical claim must go through G-001.

## D-002 Public interfaces (stubs committed in `src/tvtorus/`)
- Label encoding: every edge label is the int `n = 2j ∈ {0..k}`. Floats are never used as labels inside `tvtorus` except in `tvtorus.legacy` (which mirrors legacy float labels).
- Modules and signatures exactly as in the stub docstrings: `qgroup.SU2k`, `lattice.{Triangulation, minimal_torus, torus_lattice, admissible_basis, count_formula}`, `projectors.{cylinder_projector, vertex_projectors, hamiltonian_min, hamiltonian_local}`, `spectrum.{levels, gap, check_projector, commutator_err}`, `legacy.{legacy_qint_halfpower, legacy_operator, legacy_basis, legacy_hamiltonian, legacy_table_iii, legacy_scaling_fits}`, `provenance.{write_result, read_result, REQUIRED_KEYS}`, `cli.main`, `errors.{TVTorusError, ProvenanceError, ConfigError, ResourceLimitError}`.
- Error behaviour: TypeError for wrong types (bool is not int), ValueError for out-of-range values, ResourceLimitError when a dense matrix would exceed `max_dense_dim`.
- `count_formula(F,k)`: ValueError if F < 2 or F odd.
- `levels()` returns Python floats (mean of cluster) and ints; `gap()` returns a Python float or None.
- Return types: dense → `numpy.ndarray` float64; sparse → `scipy.sparse.csr_matrix` float64.

## D-003 Staircase cylinder projector (validated: S-01, S-03, S-07; C-011)
Notation: v = vertex of the bottom copy T×{0}, v′ = its copy in the top copy T×{1} (NOTATION). For triangulation T with Δ-complex triangles (p,q,r) listed in local order (edges e_pq, e_qr, e_pr), bottom labels x, top labels y, interior labels: one vertical label t_v per vertex v (edge v–v′), one diagonal label δ_e per edge e (the edge from the bottom copy of tail(e) to the top copy of head(e), i.e. tail(e)–head(e)′).
**General edge-label rule** for any tetrahedron of the staircase: an edge between two unprimed vertices u,w carries x_e (e = the triangle's edge u–w); between two primed vertices u′,w′ carries y_e; between v and v′ carries t_v; between an unprimed u and a primed w′ (u ≠ w) carries δ_e (e = the triangle's edge u–w).
With local vertex numbers 0=p, 1=q, 2=r, each triangle contributes the tetrahedra [0,1,2,2′], [0,1,1′,2′], [0,0′,1′,2′], i.e.
[0,1,2,2′]: {x01 x12 x02; t_r δ02 δ12}, [0,1,1′,2′]: {x01 t_q δ01; y12 δ02 δ12}, [0,0′,1′,2′]: {t_p y01 δ01; y12 δ02 y02}
(6j argument order {e01 e12 e02; e23 e03 e13} for the tetrahedron's vertices listed in the order shown, [a0,a1,a2,a3]; e.g. for [0,1,1′,2′]: e01 = x_{pq}, e12 = t_q, e02 = δ_{pq}, e23 = y_{qr}, e03 = δ_{pr}, e13 = δ_{qr}).
P_T[x,y] = D^{−2V} · √(∏_e d_{x_e} d_{y_e}) · Σ_{t,δ} (∏_v d_{t_v}) (∏_e d_{δ_e}) ∏_{tets} {6j}.
Positive dimensions and plain Racah–Wigner 6j are used here (signs cancel globally; verified). Implementation: loop over interior assignments (t, δ) with early pruning of inadmissible interior faces; vectorise over (x, y) with numpy fancy indexing (template: research/spikes/spike_minimal_vectorised.py for T_min; research/spikes/spike_staircase_cylinder_lattice.py for lattices). Symmetrise nothing: assert |P−Pᵀ| < τ_num instead.

## D-004 TV-normalised tent vertex projectors (validated: S-06; C-025, C-012)
P_v[x→y] (y differs from x only on edges incident to v) = D^{−2} Σ_t w_t² ∏_{star triangles i} [ i^{−(sum of the 6 twice-spin labels)} · {t, y_{e1}, x_{e1}; x_l, x_{e2}, y_{e2}} ] · ∏_{e∋v} w_{x_e} w_{y_e},
with w_n² = (−1)^n d_n, principal complex square roots, each star triangle giving tetrahedron [v, v′, u1, u2] where e1 = (v,u1), e2 = (v,u2), l = (u1,u2) are that triangle's own edge ids (handles multi-edges). Take the real part (imaginary part must be < 1e-12; assert). Reference code: research/spikes/spike_tent_tv_convention.py + spike_r5_tv_lib.py. `tv_normalisation=False` (negative control, T-038): positive weights √d, no phase.
**Acceptance never relies on Tr(∏P_v) alone** (C-012): idempotence, symmetry and commutation must all pass, and an odd-vertex-count k=1 case (3×3) must be included.

## D-005 Legacy re-implementation fidelity
`tvtorus.legacy` must reproduce legacy `figure_4_breathing_mode.py` exactly: spins list `[i/2 for i in range(k+1)]`, basis loop order a,b,c with the legacy admissibility test, float arithmetic with `np.sin`, element `(dim_i*dim_j/D)*q_6j(a,b,c,ap,bp,cp)` computed for j ≥ i and mirrored (symmetrise=True), `scipy.linalg.eigh`, "vacuum" = mean of |evecs[:,0:5]|², "excited" = evecs[:,5], sign "+" iff amplitude > 0. T-046 compares against the real legacy script output.

## D-006 Large lattices: 2×2 at k=4 (N = 42065) and 3×2 at k=3 (N = 288000)
Required: basis enumeration counts 42065 and 288000 (counts.json, `enumerate_max` = 400000). Projector/spectrum computations on these two cases (`configs/lattice_tents_optional.json`) are **optional**, decided per case:
1. Run `ulimit -v 8000000; timeout 8h python tools/timed.py optional -- python -m tvtorus run --config configs/lattice_tents_optional.json --out results/lattice_tents_optional.json` (8 CPU-h and ~8 GB caps). For these sparse-only cases the CLI checks symmetry, idempotence and pairwise commutation exactly on the sparse matrices and computes dim ker H_loc as the exact sparse trace of ∏P_v; levels/gap are null. Stochastic or sampled traces are not acceptable.
2. If the run is killed by the caps or fails with MemoryError: rerun with `--resume` is NOT attempted; instead write results/lattice_tents_optional.json with `python -m tvtorus run --config configs/lattice_tents_optional.json --out results/lattice_tents_optional.json --mark-not-computed` (records `computed: false, note: "not computed (budget)"` for every unfinished case) and state in the manuscript that these spectra were not computed.
Never report a spectral number for these cases without the full invariant checks. The staircase construction is used only on T_min, T_{2×1} and T_{2×2} (k=1) (cost grows as (k+1)^{V+E}); it is a cross-check of the tents, not a production method for larger lattices.

## D-007 Tolerances
τ_num = 1e-10 (matrix identities), τ_deg = 1e-8 (level clustering), eigenvalue equalities 1e-9, 6j identities 1e-12, float vs mp50 1e-12, reproducibility identical-run 1e-12 / 1-vs-2 threads 1e-10. Justification in tests/conftest.py. Never loosened (Immutability Rule).

## D-008 Provenance contract
`write_result` embeds: git_commit (git is run with `cwd` = the tvtorus repository root, i.e. the parent of `src/`, and only if that directory contains `.git` and `pyproject.toml` with `name = "tvtorus"`; `git rev-parse HEAD`; append `-dirty` only if `git status --porcelain -- src configs pyproject.toml requirements.lock requirements.full.lock` is non-empty, so untracked results/logs do not mark runs dirty; outside a git checkout read `src/tvtorus/_commit.txt`, which carries `$Format:%H$` expanded by `git archive` via `.gitattributes` `export-subst`), env_lock_sha256 = sha256(requirements.full.lock), seeds (list; [] when no randomness), params (the run config), utc_timestamp (ISO-8601 Z), hardware {machine, processor, cpu_count, omp_num_threads, openblas_num_threads}, tvtorus_version, plus `software` {python, numpy, scipy, mpmath (importlib.metadata versions), blas (numpy config name)} and `env_matches_lock` (bool: every package **listed in** requirements.full.lock is installed at exactly the listed version; packages not listed, e.g. pip, setuptools, tvtorus itself, are ignored; false if the lock file is absent, in which case env_lock_sha256 = "unavailable"). Atomic: write `<path>.tmp.<pid>` then `os.replace`. All files under `results/` are produced only by `python -m tvtorus run`.

## D-009 CLI and payload formats
Config JSON keys: `task` ∈ {minimal, lattice, legacy, counts, explore}; `k` (list of int ≥ 1) for minimal/legacy; `cases` (list of [k, Lx, Ly]) for lattice/counts/explore; `construction` ∈ {cylinder, tents} for lattice/explore; `max_dense_dim` (int ≥ 0; required for minimal/lattice/explore; not used and optional for counts/legacy); optional `sparse_only`, `enumerate_max`, `tau_deg`. Missing/invalid → exit 2, stderr `config error: <reason>`.
One "step" = one k or one case. After every completed step the CLI (re)writes `<out>.partial.json` atomically with all completed records, so a timeout or out-of-memory kill never loses completed steps (R-060); on normal completion it writes `<out>` and deletes the partial file. If a ResourceLimitError (or MemoryError) occurs at step N > 1, the completed steps 1..N−1 are written to `<out>.partial.json` before exiting with code 3 (so `--resume` or `--mark-not-computed` can continue). `--max-steps N` stops after N steps: writes `<out>.partial.json` (same provenance format; payload.records so far) and exits 4. `--resume` loads the partial file, skips completed steps, finishes, writes `<out>`, deletes the partial file. Resource limit → exit 3, stderr contains `max_dense_dim`.
Payloads (`payload.records`, one per step, in config order):
- minimal: {k, N, eigenvalues (sorted list, all N), trace_P, idem_err, sym_err, rank, ker_dim, levels [[value, mult]…], gap}
- lattice: {case, construction, N, levels, ker_dim, gap, idem_err, sym_err, comm_err (tents; null for cylinder), trace, computed (bool), note}
- legacy: {k, N, eigenvalues_sym, min_eig, n_near_zero, E_kplus1, E5, idem_err_sym, idem_err_raw, asym_raw}; plus payload.table_III_k4, payload.fits (= legacy_scaling_fits on Table I fixture), payload.json_table_check, payload.published (fixture copy)
- counts: {case, F, formula, enumerated (int or null if N > enumerate_max)}
- explore: {case, N, valid, idem_err, comm_err, ker_dim, levels, gap}

## D-010 Citation locators (S-002)
Only freely accessible sources are used (arXiv, publisher open access, author pages); the implementer does not contact the human mid-step. The arXiv version of a peer-reviewed paper counts as the Tier-1 source if its journal-ref/DOI matches the published version (record both). For LW05, the Frobenius–Schur/half-integer caveat is handled by citing LLB21 or KKR10 alongside. Additional locators to pin: TV invariance for singular (one-vertex / Δ-complex) triangulations (e.g. TV92 or Benedetti–Petronio / Matveev special spines) — if unobtainable, state the one-vertex triangulation as a hypothesis validated numerically (C-011). M-003 keeps `proved` status with the Verlinde formula stated as a cited input and numerically checked for k ≤ 7 (T-008). If a Tier-1 full text is obtainable, record the exact theorem/equation/page in research/SOURCES.md and claims.json. If the locator for M-004 cannot be pinned from a Tier-1 source: keep M-004 at `numerically-supported` in math/EVIDENCE_LOG.md and word the manuscript "consistent with the Turaev–Viro state-space dimension (k+1)² (see [TV92, Rob95, BK10])" plus the numerical Observation — never as a cited theorem. Same rule for M-008 (fall back to numerically-supported wording).

## D-011 Security scan
Command: `pip-audit -r requirements.lock --progress-spinner off` (T-062). If it reports a vulnerability: upgrade the affected pin to the lowest fixed version, re-run the full suite; if a numerical package upgrade changes any result by more than its tolerance, halt with BLOCKED.md. (Planning already moved pytest 8.3.3 → 9.0.3 for PYSEC-2026-1845.)

## D-012 Red-phase exceptions
T-061 (secret scan) and T-062 (dependency audit) are environment guards independent of the implementation and pass in the red phase by design. All other tests failed cleanly against the stubs (NotImplementedError or AssertionError) — tests/red_phase_report.txt.

## D-013 Evidence log
math/STATEMENTS.md is frozen (targets). Evidence-class changes during implementation are recorded in `math/EVIDENCE_LOG.md` (created in S-001, updated from S-002 on; not frozen): `M-###: <old> → <new>, evidence: <path/commit>`. Upgrades require the evidence named in Rule 7; downgrades also go to DEVIATIONS.md with the wording change.

## D-014 Git policy
Work on branch `impl-tv-remediation` (from the plan branch head). Commit after every step with message `S-###: <title>` + the attribution line in HANDOFF.md ("Commit attribution") — fixed text, used verbatim regardless of which model executes the step (if the executing environment mandates its own attribution lines, add them in addition); push after every step (`git push -u origin impl-tv-remediation`). Never force-push. Never commit tokens; the credential is provided via `GIT_ASKPASS` or an extraheader built from `$GITHUB_TOKEN_QG` at call time.

## D-015 Figures and values
Only `scripts/make_figures.py` writes `figures/F-*.pdf|meta.json`; only `scripts/make_values.py` writes `manuscript/generated/*.tex` (values.tex + table_*.tex). Both read `results/*.json` via `read_result`. Macro names: `\valTolSpec, \valTolProj, \valMaxIdemErrMin, \valMaxSymErrMin, \valLegacyEfiveKfour, \valLegacyTableIKfour, \valGammaLegacy, \valGammaLegacySE, \valBetaLegacy, \valGammaKplusTwo, \valLegacyThreeParamA, \valLegacyThreeParamASE, \valLegacyThreeParamB, \valNtwoByTwoKthree, \valNthreeByTwoKthree, \valLegacyMinEigMax, \valMaxDevSpec, \valLegacyMinAbsE, \valZenodoDOI` (plus any further `\val[A-Za-z]+` needed; letters only). `\valZenodoConceptDOI` is emitted from `release/zenodo_concept_doi.txt` (written by S-010), else as the text `(concept DOI unavailable)`. `\valZenodoDOI` is emitted from `release/zenodo_doi.txt` if that file exists, else as the text `(version DOI not assigned: Zenodo v2 not yet published)`.

## D-016 Result-pivot rules (Rule 8, 3.2)
- **Projector invariant fails** (any of T-030..T-037) after the implementation matches D-003/D-004 literally: compare against the spike code on the same case; if the spike passes and the implementation fails → fix the implementation. If the spike also fails on a new case → record the case in DEVIATIONS.md, do not tune tolerances, **halt at G-001** with the failing case (headline at risk).
- **Proof attempt fails**: not applicable (all M-### to be `proved` are proved at planning); if a reviewer later finds an error, downgrade per Rule 7 and update dependents; halt at G-001 if it affects M-007.
- **Convergence/precision**: if float64 vs mp50 disagree beyond 1e-12 (T-006) → switch the affected 6j evaluation to mp50 and re-run; never loosen tolerance.
- **Result contradicts expectation** (e.g. dim ker ≠ (k+1)² anywhere): record, do not alter the method to force agreement, halt at G-001 with a pivot proposal.
- **X-001 outcome**: see math/EXPLORATION.md switching rule; either way proceed to G-001.

## D-017 Prior art discovered during implementation
If a source is found that already publishes a correction of the v1 paper or claims the opposite result: halt and write BLOCKED.md.

## D-018 Venue limit exceeded
If CK-14 (> 20 pages) fails: move material to `manuscript/supplement.tex` in the priority order of manuscript/OUTLINE.md.

## D-019 Engineering forks
- Dependency install fails: retry once with `--no-cache-dir`; if a wheel is unavailable for the platform, use Python 3.11 on x86_64 Linux (ENVIRONMENT.md); otherwise BLOCKED.md.
- chktex unavailable (no apt/sudo): try `conda install -c conda-forge chktex` or a TeX Live `tlmgr install chktex`; if still unavailable, record in DEVIATIONS.md and run T-082 in S-016 on a machine that has it; do not halt earlier steps.
- Performance target missed (T-063/T-064): profile; optimise the hot loop per D-003/D-004 templates; if still missed after one optimisation pass, record in DEVIATIONS.md and continue (performance is not a correctness criterion) unless the 40 CPU-h total budget would be exceeded → BLOCKED.md.
- API returns an unexpected shape (scipy/numpy): the reproduction environment uses the exact pins of requirements.lock (runtime deps in pyproject are ranged, R-006); treat as a bug in our code.

## D-020 Zenodo and external actions (G-002)

**Revision (2026-09-23, human decision "Option 1"):** the agent-driven API flow below is **superseded**
for the actual Zenodo/GitHub publish actions. Rationale: (1) this implementer's sandbox cannot reach
`zenodo.org`/`sandbox.zenodo.org` or `api.github.com` over the network at all — an organization egress
policy block, confirmed directly (DEVIATIONS.md S-001-D1, S-017-D1), not a token problem — so the
scripted flow literally cannot run from here regardless of tokens supplied; (2) the human account owner
already publishes to Zenodo directly (it is where the v1 record came from) and will execute the actual
publish themselves via the Zenodo/GitHub web UIs, which needs no rehearsal. **S-017 (sandbox dry run)
is therefore marked not applicable** (DEVIATIONS.md S-017-D1, resolved) — its rehearsal existed only to
de-risk the API script below, which is no longer what executes the real publish.

The new S-019 division of labour: the implementer *prepares* every artifact and piece of text a human
needs to publish by hand, and *verifies* the result afterward; the human performs every actual Zenodo
and GitHub write.
1. **Human, via the Zenodo web UI:** open record `10.5281/zenodo.20395773`, start "New version". This
   creates a draft that inherits v1's files. On the draft's edit-metadata screen, click "Reserve DOI"
   (this is the web-UI equivalent of the API's `prereserve_doi`; it reserves the DOI without publishing)
   and report the reserved DOI back in-session.
2. **Implementer:** insert that DOI into `CITATION.cff`, `README.md` and the manuscript (macro
   `\valZenodoDOI` via `scripts/make_values.py`); `make pdf`; run
   `pytest -q -m "not slow and not figures and not network"`; commit `S-019: insert DOI`; rebuild
   `dist/tvtorus-repro-v0.1.0.zip`; run the same checks D-020 always required (`CITATION.cff` contains
   the DOI string, `release/zenodo_doi.txt` present in the zip, `make_values.py --stdout` matches
   `manuscript/generated/values.tex`); diff against the G-002-approved commit (only `CITATION.cff`,
   `README.md`, `manuscript/generated/values.tex`, `manuscript/main.pdf` may differ, and only by the DOI
   string) — same acceptance criteria as the old S-019 step 3, just checked before handing files over
   rather than before an API call. Hands the human `main.pdf` and the rebuilt zip (`SendUserFile`, or the
   manual-upload package pattern if a connected folder isn't in play), plus the exact metadata text: CK-17
   fields from `release/zenodo_metadata.json` (title, creators, description including the CK-19 AI-use
   statement, license — confirm the real v1 license, the file's placeholder is not real — and
   `related_identifiers`), and, if a GitHub release is approved, the proposed release notes and
   `v0.1.0` tag name.
3. **Human, via the GitHub web UI (only if G-002 approved it):** create release `v0.1.0` on the DOI
   commit, as a draft first if a Zenodo/GitHub sequencing check is wanted, upload the zip, paste the
   prepared release notes (with the AI-use statement, CK-19), publish.
4. **Human, via the Zenodo web UI:** on the reserved-DOI draft, **delete every file inherited from
   v1** (critical — v1's `paper.pdf` must never be re-published under the v2 DOI, same precaution the
   API flow always required) before uploading anything; upload `main.pdf` and the zip; paste in the
   metadata text from step 2, including `isSupplementedBy` pointing at the actual GitHub release URL
   once it exists (omit that relation if GitHub was not approved); publish. Report the published DOI
   and record URL back in-session.
5. **Implementer:** confirm the published DOI equals the one reserved and inserted in step 2 (if not,
   something went wrong — do not treat the record as final without asking the human to check by hand);
   record DOI, concept DOI and the human-reported file list in `release/zenodo_record.txt`; if G-002 Q4
   approved editing v1's (and the k=16 addendum's) description, prepare that withdrawal text for the
   human to paste via the Zenodo UI's edit screen (same `edit`/`publish` action pair, done by hand) rather
   than calling the API.

`scripts/zenodo_publish.py` (written in S-017) is kept in the repo as an optional tool the human can run
themselves from a machine with real Zenodo network access and their own `ZENODO_SANDBOX_TOKEN`/
`ZENODO_TOKEN`, but is no longer a required part of S-019's critical path, and nothing in this project
depends on it having been exercised.

---

**Original decision (2026-09-2x planning), preserved for reference — describes the API-driven flow the
revision above supersedes:**

Before G-002: dry run on sandbox.zenodo.org with `ZENODO_SANDBOX_TOKEN` (create a deposition, upload files, set metadata, and publish on the sandbox to validate the whole flow; sandbox DOIs use the 10.5072 test prefix and are not real records). After G-002 `proceed`: `POST https://zenodo.org/api/deposit/depositions/<latest_version_id>/actions/newversion`, follow `links.latest_draft`, replace files, set metadata (CK-17), publish. The latest version id is read from `GET https://zenodo.org/api/records/20395773` (`links.latest` / versions). Before G-002, an authenticated read-only `GET https://zenodo.org/api/deposit/depositions/<latest_id>` confirms the token owner can edit the record (ownership check; result in the G-002 bundle). In the new-version draft, delete every inherited file (`DELETE .../files/<file_id>`) before uploading the v2 files, so v1's paper.pdf is never re-published as v2. Sandbox dry run (S-017) must exercise the same path: publish a dummy v1 on sandbox, then newversion → delete inherited files → upload → publish. Order in S-019: reserve the Zenodo DOI in the draft → insert it and commit → GitHub release on that commit (if approved) → upload and publish on Zenodo (so `isSupplementedBy` points to an existing release; if GitHub is not approved, omit that relation). Before S-019 the human confirms (G-002 Q5) that the GitHub→Zenodo integration webhook is OFF for qualitycoding/qg (to avoid a second concept DOI). After publishing v2 (if approved, G-002 Q4): edit the metadata description of v1 (and of the k=16 addendum record, if found) to begin with "CORRECTED/WITHDRAWN CLAIMS — see version 2: <DOI>" via the `edit`/`publish` actions on the published deposition. After G-002: the new-version draft is created with `"prereserve_doi": true` in its metadata; the reserved DOI (`metadata.prereserve_doi.doi`) is written into CITATION.cff, README.md and the manuscript, files are rebuilt, uploaded to the draft, then published (S-019). GitHub release tag `v0.1.0` is created by S-019 if approved; the Codeberg mirror and any arXiv submission are human actions listed in the G-002 bundle.

## D-021 k=16 addendum (A-003)
S-010 locates the addendum via `GET https://zenodo.org/api/records?q=creators.name:"G.H.S.C. Research"&all_versions=true`, the same with `"G. H. S. C. Research"`, `q="k=16" AND "Turaev"`, and (read-only, authenticated with ZENODO_TOKEN, A-019) `GET https://zenodo.org/api/deposit/depositions?all_versions=true` listing the owner's depositions, records IDs/DOIs/file hashes in `research/addendum_k16.md`, compares its claims with C-021, and adds an erratum paragraph E4 to the manuscript. If not found: record "not found" and let G-001 decide.

## D-023 Quoting withdrawn legacy claims (T-090)
Withdrawn v1 values and phrases (the list in T-090: "0.895", "IR-regulated", "curvature-induced gap", "breathing mode", "topological condensate", "(k+1)-fold") may appear in main.tex **only** inside the `legacyquote` environment. `preamble.tex` defines it as an inline-capable environment: `\newenvironment{legacyquote}{\itshape}{}` (no paragraph break), so it can be used mid-sentence, e.g. in the Abstract: "We withdraw the claim of v1 that the gap scales as \begin{legacyquote}$\Delta_{\rm phys}\propto\Lambda^{0.895}$\end{legacyquote}". Never assert these phrases in the authors' own voice. Approved wording for ranges is "for each k = a, …, b" / "for k = a, …, b"; phrasings that generalise beyond computed cases ("for all/every/any k", "for all positive integers k", "for any value of k", "∀k", "independently of k") are forbidden outside cited statements — T-090 catches the common forms and the S-014/S-016 Opus review checks the rest.

## D-024 Secret handling (R-001, R-029)
Tokens are read from the environment only. HTTP calls send them in the `Authorization: Bearer` header, never as `?access_token=` query parameters; exceptions from HTTP libraries are caught and re-raised with URLs and headers redacted before anything is printed or written. Git authentication: `export GIT_AUTH_HEADER="Authorization: Basic $(printf 'x-access-token:%s' "$GITHUB_TOKEN_QG" | base64 -w0)"` then `git --config-env=http.https://github.com/.extraheader=GIT_AUTH_HEADER …` (verified in the planning sandbox); fallback `GIT_ASKPASS=tools/git_askpass.sh`. The token never appears in a process argv; never `set -x`. Before every push: `python -m pytest -q tests/test_security.py::test_T061_no_secrets_committed` (pattern scan of tracked files and full history) and `python tools/scan_env_secrets.py` (literal and base64 values of the secret env vars in all files, history, release/, logs/; exit 1 on any hit). Error logs saved under release/ or logs/ must be passed through the same redaction. If a secret is ever committed: stop, do not push, `git reset` the local commit, write BLOCKED.md naming the token variable (not its value) so the human can revoke it.

## D-025 Results must come from the released code (R-002)
Any change under `src/` after S-009 (except `src/tvtorus/_commit.txt`, which is never edited) invalidates `results/`: re-run S-009 (and S-011 if tents/explore code changed) before S-013. S-016 recomputes the configs counts, legacy, minimal_k2_12, lattice_staircase, lattice_tents and explore_x001 (not lattice_tents_optional, whose `computed` flags are compared only) into `/tmp/recompute/` from the fresh clone, each wrapped in `tools/timed.py`, and compares with `python tools/compare_results.py results /tmp/recompute` (written in S-016: compares every numeric payload field with D-007 tolerances; exit 1 on any difference); any difference → fix, rerun S-009, return to G-001 if a headline number changed.

## D-026 Wording limits (R-013, R-018)
Claims are restricted to computed cases: "for k = 2, …, 12" (never "for all k", "for every k", "any finite Λ" — enforced by T-090). The main result is stated as: spec(H_min) lies within the measured deviation \valMaxDevSpec of {0, 1} with multiplicities (k+1)² and C(k+3,3) − (k+1)², and, since P is (numerically) the TV cylinder projector, Lemma 1 makes the gap exactly 1 whenever P is an exact projector. The note says explicitly that (i) P_T is the TV cylinder amplitude by construction (D-003), in a positive-weight gauge that agrees with the TV-normalised tents up to a diagonal ±1 change of basis (spectrum-invariant; checked on T_{2×2}, k=1 by T-036), and its identification with the TV state space rests on the cited TV gluing axioms; the mapping-class-group action is not computed; (ii) only the kernel of a constraint operator is physical; its nonzero eigenvalues depend on normalisation (f(H) has the same kernel) and are not energies; (iii) the label set L_k includes half-integer spins (SU(2)_k, not SO(3)_k). Title: "Correction to '…': Turaev–Viro projector Hamiltonians on the torus have integer spectra".

## D-027 Cited inputs in `proved` proofs (author ruling, 2026-12-26)
Author's answer "Yes" to: "May *proved* results cite published theorems whose exact statement has been read and checked?" (`plan/DECISION-BRIEF-42.md`, Q13, option B.) A proof in `Math/Proofs/` may be `proved` under Rule 7 while citing a published theorem, provided the theorem is from a Tier 1 source (D-010), its exact statement was read at the recorded locator, its hypotheses are checked in the note, and it is named in the `Math/EVIDENCE_LOG.md` row. A theorem on which the cited source itself relies is covered by citing the source's own theorem. D-010 is unchanged.

## D-028 Agent reviews count as adversarial proof review (author ruling, 2026-12-26)
Author's answer "Yes" to: "Do the agent reviews count as 'adversarial proof review' under your Rule 7?" The reviews recorded in `Math/reviews/`, made by fresh agent instances that did not write the proof, meet the "adversarial proof review (2A.4)" of Rule 7. A verdict accept-with-fixes counts once the fixes are applied.

Neither ruling changes an evidence class by itself: each change remains a separate decision of the author (#42).

## D-029 DLMF is a Tier 1 source (author ruling, 2026-12-26)
Author's answer: yes, accept. The NIST Digital Library of Mathematical Functions counts as Tier 1 under D-010, cited by equation number and release or access date. It is used for Sears' transformation, DLMF 17.9.14 (`Math/Proofs/BE-specialisation.md`).

## D-030 Computer-assisted proofs of finite statements (author ruling, 2026-12-26)
Author's answer: yes, checks in exact or interval arithmetic may be recorded as *proved (computer-assisted)*. This applies to a statement about finitely many cases, when a written reduction in `Math/Proofs/` shows that the computation decides the statement, the computation is exact or uses rigorous enclosures (no unverified floating point), code and results are committed with provenance, and the reduction has passed adversarial review (D-028). The label is written out in full wherever the class is given, and the software relied on is named.

## D-031 Preliminary versions (author ruling, 2026-12-26)
Author's answer: "Preliminary version is only ok if there is no final version". Where a final (published) version exists, a theorem is cited from it, after it has been read; a preliminary version may be recorded as a lead, not as the source. It was asked about Bakalov-Kirillov (preliminary version of May 2000; published AMS 2001), which is therefore not a source until the book is read. Reading taken here: the clause of D-010 on arXiv versions whose journal reference matches the published paper is unchanged.

## D-032 Wording after the general proofs (amends D-023 and D-026; author authorisation, 2026-12-26)
Authorisation: "Yes draft the manuscript update as a pr" (2026-12-26), in reply to a question that named the change to D-023, D-026 and the frozen test T-090; takes effect when the pull request is merged. A statement of class `proved` may be stated in the manuscript in the range for which it is proved, with the lower bound written out: "for every k ≥ 1", "for every k ≥ 2". A bare "for every k" and any phrase of that kind about Λ stay forbidden (T-090). Numerical statements stay restricted to the computed cases. The main result is Theorem 1 (M-010), no longer conditional on a numerical check that P is a projector; the computed spectra are reported as confirmation. X-001 is stated as a Conjecture. The caveats on normalisation and on the physical meaning of the kernel are unchanged.

## D-022 Default rule (unanticipated situations)
Choose the most reversible option that does not expand scope, log it in `DEVIATIONS.md` with rationale, and continue — **unless** it touches frozen tests, security, data integrity, a public interface, research integrity, or (upward) a statement's evidence class, in which case halt and write `BLOCKED.md`.

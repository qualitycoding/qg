# Assumption & Premise Audit (protocol Phase 4.7), pass 1

Run `v1tn-20261108T210247Z`, branch `gen-20261108T210247Z-v1-tn-gap-correction` at `6cf7122`. Audited 2026-11-20 by a
fresh-context agent that did not author the plan. Stance: assume each item is wrong and try to prove it.

**Scope (4.7.1).** A-101..A-132 and SC-1..SC-12 (`plan/ASSUMPTIONS.md`); the premises behind D-101..D-128
(`plan/DECISIONS.md`; **D-127 does not exist** anywhere in the repository or its history, so it has no row); the 9 claims
in `research/claims.json` whose confidence is `single-source` (C-122, C-123, C-143, C-151, C-152, C-153, C-160) or `inferred`
(C-124, C-144); and the premises that the frozen tests `tests/test_edgeflip.py`, `test_v1_gaps.py`, `test_results_v2.py`,
`test_figures_v2.py`, `test_manuscript_v2.py`, `test_release.py` and their fixtures rely on without stating them (rows TP-01..TP-35).

**Method (4.7.2).** Every probe ran in this sandbox on 2026-11-20 with `/home/user/qg/.venv` (CPython 3.11.18,
`env_matches_lock` True against `requirements.full.lock` `c80431ba…`). Probe scripts and outputs are in the session
scratchpad, not in the repository. Each probe took less than 5 minutes. The repository was not modified except for this file.
The probes:

* **P-A, Edge-Flip structure:** an independent rebuild of F_a, F_b, F_c from `tvtorus.qgroup.SU2k` (the SP-03 formula), checked for k = 1..20.
  It checked symmetry, involution, the projector test, eigenvalues, pairwise commutators, the kernel count with its separation, the gap and its multiplicity, λ_min and λ_max.
  For k = 1..12 it also checked P_min (`cylinder_projector`) in both conventions: commutators, the kernel residual and dim(ker ∩ im P_min).
* **P-B, legacy script:** `legacy/calc-for-k-16.py` run with only `k_val` replaced, for k = 3, 4, 6, 12, 16. Compared with P-A entrywise.
* **P-C, v1 checks:** a three-point continuum solver, `legacy_hamiltonian` spectra for k = 3..12, checksums, and a grep of all 6 revisions of the legacy history.
* **P-D, live services:** the Zenodo API (records, versions, relation vocabulary), the Codeberg API, PyPI, arXiv abstract pages and PDF, and `git ls-remote` of the pinned GitHub Actions. Python 3.11.18 was looked up in the actions/python-versions manifest.
* **P-E, frozen guard and network tests:** the expected-green subset (T-113..T-117, T-136, T-144, T-145, T-221..T-225, T-228) and the network tests T-120 and T-121 in `.venv`: 15 passed.
  The earlier fast suites (`test_qgroup`, `test_lattice`, `test_projectors`, `test_legacy`, `-m "not slow"`): 109 passed.
* **P-F, regeneration:** the earlier configs `legacy`, `counts` and `lattice_staircase` regenerated in `.venv` and compared with the committed results using `tools/compare_results._diff`.
* **P-G, timing:** the general staircase projector (`assume_symmetric=False`) on T_{2×1} at k = 1, 2, 3 and on T_{2×2} at k = 1.
* **P-H, pdftitle:** a pdfLaTeX build of the preamble with a UTF-8 `pdftitle` containing "(k+1)²", read back with `pdfinfo`.
* **P-I, renderings:** the technical note pages 1–2 and v1 page 5 (Table II), rendered and read visually.

**Verdicts (4.7.3):** `confirmed` (with what was checked), `falsified`, or `unverifiable`.

**Totals: 116 items. 98 confirmed, 7 falsified, 11 unverifiable.**

| Group | Rows | Confirmed | Falsified | Unverifiable |
|---|---|---|---|---|
| A-101..A-132 | 32 | 30 | 2 | 0 |
| SC-1..SC-12 | 12 | 9 | 1 | 2 |
| D-101..D-128 (D-128 split into a and b; no D-127) | 28 | 19 | 3 | 6 |
| Claims (single-source or inferred) | 9 | 7 | 0 | 2 |
| Frozen-test premises TP-01..TP-35 | 35 | 33 | 1 | 1 |

---

## 1. Verdict table

### 1.1 Assumptions A-101..A-132

The intake answers marked H or D (the human's own reply) are recorded only as the planner's summary in
`.checkpoints/state.json` (`intake_parameters.answers`: "Defaults to all items; 1′,2′,4′(a),8′ adopted"). The human's
words themselves are not in the repository. For preference items the verdict therefore rests on that record plus every
checkable fact the item contains (see §4, cross-cutting note 1).

| ID | Premise (one sentence) | Falsifying evidence | What was checked | Verdict |
|---|---|---|---|---|
| A-101 | The two inputs are Zenodo 10.5281/zenodo.20395773 (v1) and 10.5281/zenodo.20524252, the latter titled "High-Precision Spectral Analysis of the Local Edge-Flip Hamiltonian at k=16" and extending v1. | Record titles or DOIs differ, or there is no relation between the records. | Zenodo API, both records: the DOIs and titles match; 20524252 has `isSupplementTo` 10.5281/zenodo.20395773. state.json holds the intake record. | confirmed |
| A-102 | v1 `paper.pdf` at legacy `3d5890d` has sha256 `d14e3e68…` and an empty text layer; `note 1.pdf` has the stated md5 and sha256 and image formulae; both are inputs under test. | Hash mismatch; v1 has a text layer; the TN formulae are text. | P-C: the bundle's paper.pdf sha256, md5 and size match, and so does the TN md5/sha256 (462134 B). pdftotext gives v1 10 characters over 10 pages and the TN 2927 characters, with no formula text (rendered pages show the formulae as images). `research/original_v1_materials/paper_2026-05-26_print.pdf` exists. | confirmed |
| A-103 | Every shortcoming gets exactly one verdict (covered / partly covered / not covered) with named evidence. | A register row has no verdict, or several, or lacks a resolution. | `tools/gap_counts.py --json`: 47 rows, `missing_resolution` [] and `no_verdict` []. One row (G-T14) uses "covered (no gap)", a non-gap marked as such, which is acceptable. | confirmed |
| A-104 | The deliverable extends `manuscript/main.tex` and keeps its evidence chain, with a Supplemental Material part. | main.tex or its frozen tests and generated values are missing. | main.tex (461 lines), `manuscript/generated/`, the frozen T-080..T-090 and the build all exist. state.json records option 4′(a). | confirmed |
| A-105 | v1, the TN and the legacy code are never edited. | The plan writes to legacy files or the inputs. | D-119 patches `k_val` in memory only. T-203 and T-131 pin the script sha256 (`f401b284…`, re-hashed). The TN and v1 hashes are unchanged (P-C). | confirmed |
| A-106 | The required corrections of PRL_REVIEW §3 (P1–P11, C1–C4, D1–D2) are in scope. | A §3 item is missing from the register. | All 17 items map to G-R01..G-R17 in `research/GAP_REGISTER.md`. | confirmed |
| A-107 | The profiles are math + computational + software + publication; no statement needs `formally-checked`. | A statement is classed formally-checked. | `plan/PROFILE.md`; grep of STATEMENTS and EVIDENCE_LOG finds no `formally-checked`. | confirmed |
| A-108 | The venue is a new Zenodo version of 20395773 with a link to 20524252, no venue page limit (≤ 20 pages self-imposed), and arXiv as the fallback. | No versioning exists; a limit exists; no fallback category. | API: 20395773 has a single version and concept 20395772. The two existing records use unrelated formats (the TN is a browser print of an HTML page), so no template or limit is enforced. CHECKLIST names gr-qc. Owner access is a separate premise (C-151, unverifiable). | confirmed |
| A-109 | An optional v2 notice on 20524252 can be prepared, behind G-002. | 20524252 has a different owner, or versions already exist. | API: both records have owner id 1662957; 20524252 has one version (1.0). | confirmed |
| A-110 | The byline is "G. H. S. C. Research"; the Zenodo creator and CITATION.cff spelling is "G.H.S.C. Research"; no ORCID. | The records use another spelling. | API: creators `G.H.S.C. Research` on both records. The TN PDF byline reads "G. H. S. C. Research" (P-I). T-086 checks the byline and T-151 the creator. | confirmed |
| A-111 | AI assistance is disclosed and no generative-AI imagery is used. | The figures come from an image generator. | The figures come from `scripts/make_figures.py` (matplotlib; pdffonts DejaVu and Cm). T-148 checks the statement. | confirmed |
| A-112 | Code is MIT and text and figures are CC BY 4.0. | The licence files differ. | `LICENSE` (MIT) and `LICENSE-text` (CC BY 4.0) were read. The v1 record's licence is `cc-by-4.0` (API). | confirmed |
| A-113 | Deposits wait at G-002. | A plan step uploads before G-002. | The `release` marker is deselected in `make test` (D-122). S-114 a7–a8 run after G-002, and D-115 has the human perform the deposit. | confirmed |
| A-114 | Reproducibility is "within the existing tolerances (1e-10 relative on spectra)". | The existing tolerances are not 1e-10 relative. | The existing tolerances (history D-007, `math/NOTATION.md` τ_num) are: τ_num = 1e-10 **absolute** on matrix entries, eigenvalue equalities **1e-9**, identical-run 1e-12, 1-vs-2 threads 1e-10. `tools/compare_results.py` (D-118) uses **1e-9 absolute**. No existing tolerance is "1e-10 relative on spectra". | **falsified** |
| A-115 | The plan runs on 4 cores and 15 GB, at ≤ 4 CPU-h per run and ≤ 40 CPU-h in total. | The container is smaller; a planned run exceeds the budget. | `nproc` gives 4 and `free -g` 15 GiB total. Earlier per-config CPU-h are ≤ 0.36 (history `cpu_hours.tsv`). P_min at k = 12 took 232 s (P-A), so the edgeflip task with tv to k = 13 needs about 15 min. explore_x001 needs 6.5 GB, under the 9 GB limit (60 % of 15 GB). | confirmed |
| A-116 | The project is a hobby; redistributable references are preferred. | — (preference) | state.json intake record; nothing contradicts it. | confirmed |
| A-117 | The tags exist in the stores' taxonomies; the intake proposals do not; `domain:quantum-gravity` covers TV lattice models. | A tag is missing from its store, or a proposal tag exists. | `/home/user/knowledge/TAXONOMY.md` and `/home/user/lessons/TAXONOMY.md`: every listed tag exists. The two intake proposals exist in neither, and `domain:quantum-gravity` is defined as stated. `domain:technical-writing` exists only in the lessons taxonomy and is used only by lesson files (`lessons/*.md`). No knowledge item uses it. | confirmed |
| A-118 | The stores were read at `9934bb5` (Lessons) and `af4c545` (knowledge) and are written only at G-003. | Different HEADs. | `git rev-parse HEAD` of both clones returns exactly these SHAs. | confirmed |
| A-119 | TeX Live and the pinned wheels are installed for planning verification. | pdflatex is missing or the venv does not match the lock. | pdflatex, latexmk, chktex, pdffonts and pdfinfo are present. `_env_lock_info()` gives (`c80431ba…`, True). `pip freeze` equals the lock except for the editable tvtorus. | confirmed |
| A-120 | The generation branch was created from the default branch at `cd9d7af`. | Another parent, or another default-branch head. | The first branch commit `b6180e6` has parent `cd9d7af`. `git ls-remote --symref origin HEAD` resolves to `gen-20260921T161309Z-…` at `cd9d7af`. | confirmed |
| A-121 | The writing is British English (lesson L-20261102T232000Z). | The lesson does not exist. | The lesson exists at `lessons/lessons/domain-technical-writing/L-20261102T232000Z-…`. Note: the ID is also used by an unrelated lesson in `domain-language-learning`, so the ID alone is ambiguous. | confirmed |
| A-122 | The supported platform is Linux x86-64, CPython 3.11, pinned OpenBLAS wheels. | Another BLAS or Python. | `.venv` is 3.11.18; `numpy.show_config()` gives scipy-openblas 0.3.31; machine x86_64. | confirmed |
| A-123 | Edge-Flip spectra for k ≤ 16 (N ≤ 969) are dense-diagonalisable in seconds. | The k = 16 runtime is minutes. | P-A: k = 16 full checks took 0.56 s and k = 20 took 2.4 s. P-B: the legacy k = 16 run took 1.2 s. | confirmed |
| A-124 | There is no network service and no secrets in code; the only credential is the Zenodo token used by the human. | A secret is committed. | A grep for token, PAT and key patterns over the tracked text files found only pattern definitions (`tests/test_security.py`, protocol). `tools/scan_env_secrets.py` reports no secret environment variables. | confirmed |
| A-125 | Releases are a Zenodo new version plus a git tag; the version goes 0.1.0 (unreleased) to 0.2.0. | 0.1.0 was released or tagged. | `git tag` is empty; CHANGELOG says "[0.1.0] — unreleased"; pyproject and `__version__` are already 0.2.0 (D-109 bump). | confirmed |
| A-126 | No maintenance is promised beyond errata. | — (preference) | state.json intake record; nothing contradicts it. | confirmed |
| A-127 | The TN claims 2k+2 zero modes, a "parity-doubled torus vacuum", a 3-fold triplet, the gap values, "gap collapse" and "existence of the gap is robust". | The TN does not make these claims. | P-I: rendered TN p.1–2 contain each phrase. Table 1 zero-modes are 8, 10, 14, 26, 34, i.e. 2(k+1). | confirmed |
| A-128 | The target statements are in `math/STATEMENTS.md`; none is formally checked. | — | M-010..M-019 are present; no `formally-checked` class. | confirmed |
| A-129 | Eigenvalues are compared within 1e-10 relative (1e-10 absolute below 1); zero modes are counted by the D-110 rule. | The tests or tools use another tolerance regime. | Every new frozen test compares spectra **absolutely** with TAU_NUM = 1e-10 (T-204: spec ≤ 6 + 1e-10; T-212 and T-130: gaps within 1e-10 absolute). The regeneration comparison (D-118) uses 1e-9 absolute. Nothing in the code or tests implements "1e-10 relative". The D-110 part holds. | **falsified** |
| A-130 | OMP_NUM_THREADS=1 is used for reproducibility runs, as in the existing package. | Results were made with other thread counts. | Committed results show `omp_num_threads` "1", except `explore_x001` (None), which S-108 a4 regenerates with `OMP_NUM_THREADS=1`. | confirmed |
| A-131 | The contribution is a correction only; the existing note already disclaims novelty. | main.tex claims novelty. | main.tex l.28 "does not claim novelty"; T-086 CK-12. | confirmed |
| A-132 | The archive is Zenodo; the existing note already has an availability statement. | No such section. | main.tex l.427 `\section*{Code and Data Availability}`. | confirmed |

### 1.2 Success criteria SC-1..SC-12 (premise: the criterion is measurable by the named evidence, and that evidence holds)

| ID | Premise | Falsifying evidence | What was checked | Verdict |
|---|---|---|---|---|
| SC-1 | T-136 measures one verdict and a resolution per shortcoming. | The tool accepts rows without a verdict. | `tools/gap_counts.py` exits 0 on 47 rows; T-136 passed (P-E). | confirmed |
| SC-2 | Each gap row in `plan/TRACEABILITY.md` §2 (and in `research/GAP_REGISTER.md`) names the test, result or paragraph that closes it. | A row names a closure that does not exist in this plan. | G-R02 names "S-005", G-R09 "S-008 edit" and G-R16 "S-009 equivalent". Those are the **earlier run's** step IDs (D-108 reserves S-001..S-019 for that run). This plan closes these gaps in **S-103** (P2, P9) and **S-108** (D1). | **falsified** |
| SC-3 | T-200..T-213, T-226 and T-130 measure the operator characterisation. | The premises of these tests are false. | TP-02..TP-12 and TP-24 are all confirmed. k = 13 is under TP-25. | confirmed |
| SC-4 | T-220..T-225, T-227, T-228 and T-131 measure the TN checks. | Test premises are false. | TP-14..TP-19 confirmed. | confirmed |
| SC-5 | T-110..T-117, T-120 and T-121 measure the further v1 gaps. | Test premises are false. | TP-20..TP-23 confirmed; T-120 and T-121 pass live (P-E). | confirmed |
| SC-6 | T-132..T-134, T-137, T-138 and D-118 measure locked, clean, unchanged results. | The provenance fields are absent or the comparison tool is unfit. | TP-26..TP-29 confirmed; `.venv` 3.11.18 matches the lock. The D-118 premise itself is in §1.3. | confirmed |
| SC-7 | T-080..T-090, T-140..T-150 and T-160..T-163 measure build, length and checklist. | The named tests do not exist. | They exist (T-089 was never allocated in the earlier run; the range is still covered). CHECKLIST has CK-01..CK-32. T-086 checks pages ≤ 20 and abstract ≤ 1920 characters (the current abstract is 1390). | confirmed |
| SC-8 | EVIDENCE_LOG and T-145 measure the wording against the evidence class. | No log or test. | Both exist; T-145 passed (P-E). | confirmed |
| SC-9 | CI (GitHub Actions on the private repository `qualitycoding/qg`), or the logged fallback, can run green including the network tests. | Actions are disabled or out of minutes; the network tests fail. | The network tests pass from this sandbox (P-E). The action pins and Python 3.11.18 resolve (D-124). Whether Actions are enabled and funded for the private repository could not be checked: the GitHub API for the repository was refused in this session. | unverifiable |
| SC-10 | T-151, T-152 and GATE-G-002 measure the deposit package and the absence of early external action. | The tests do not exist. | They exist with the `release` marker; T-151's notice premise is in TP-33. | confirmed |
| SC-11 | `make test` measures that the earlier frozen tests still pass, and they pass now. | An earlier test fails in the locked env. | P-E: 109 earlier fast tests pass in `.venv`. `research/spikes/baseline_suite_py313.out`: 148 passed (full suite, 3.13). SP-08: 38 passed. Earlier test files are byte-identical to `cd9d7af`. | confirmed |
| SC-12 | The lessons and knowledge reach the stores after G-003. | No push access to `qualitycoding/Lessons` or `knowledge`. | Push permission for the stores could not be probed (repository-permission API refused in this session; S-000 checks push only for `qg`). | unverifiable |

### 1.3 Decisions D-101..D-128 (premises, including rejected alternatives)

| ID | Premise | Falsifying evidence | What was checked | Verdict |
|---|---|---|---|---|
| D-101 | The earlier records were moved unchanged with `git mv`; no code or test reads a moved path; an orphan branch would cut the evidence chain. | A rename is modified; a test reads `plan/` or `premortem/`. | `git show b6180e6 -M`: 44 renames, all `R100`. Grep of tests, src, scripts, tools and Makefile: only planning tools read `plan/`, and no test does. | confirmed |
| D-102 | The intake tags are absent from both taxonomies; `domain:quantum-gravity` covers TV lattice models. | Tag present or definition differs. | As A-117. | confirmed |
| D-103 | The TN stored in the repository is the unmodified CC BY 4.0 record file. | Hash or licence mismatch. | md5/sha256 match (P-C); API licence `cc-by-4.0`. | confirmed |
| D-104 | Pinned `legacy.bundle` @ `3d5890d` equals live Codeberg `main`. | The live head moved. | Codeberg API on 2026-11-20: `main` = `3d5890d0…` (2026-06-01); the commit list matches the 6 bundle revisions; T-120 passed. | confirmed |
| D-105 | A Tier-1 locator for TV = RT(Z(C)) and Z(C) ≅ C ⊠ C̄ can be pinned only from the published sources (PM 322 monograph, JPAA). Otherwise M-004 stays numerically supported. | The published sources can be read, or do not contain the result. | arXiv is now reachable. TV-paper arXiv v5: Thm 11.1 (TV_C = τ_{Z(C)}), Thm 11.2 and Lemma 11.3 (state-space dimensions, Σ = S¹×S¹ case). Müger math/0111205 abstract (JPAA 180 (2003) 159–219): (iii) #simples Z(C) = dim of the torus state space; (v) Z(C) ≃ C ⊠ C̃ for modular C. Both are Tier 2. DOI 10.1007/978-3-319-49834-8 (Springer) resolves at doi.org, but link.springer.com is unreachable, so the published theorem numbers could not be read. | unverifiable |
| D-106 | doi.org, arxiv.org (and info/export), sandbox.zenodo.org, api.crossref.org, api.datacite.org and help/about/developers.zenodo.org are unreachable from the sandbox, so literature and DOI checks fall back. | Any of these answers. | 2026-11-20: **doi.org answers 302** (to zenodo.org) and **arxiv.org/abs/… answers 200**; full PDFs download (72-page TV preprint). export.arxiv.org, sandbox.zenodo.org, crossref, datacite, help/developers/about.zenodo.org and info.arxiv.org still fail (000). | **falsified** |
| D-107 | Production runs in `.venv` with 3.11.18 and the lock; planning spikes ran on 3.13. | `.venv` is not 3.11.18 or does not match the lock. | `.venv/bin/python -V` gives 3.11.18; `env_matches_lock` True. | confirmed |
| D-108 | The ID namespaces of the two runs are disjoint, and kept files cite earlier IDs only as earlier-run references. | This run's files use earlier-run IDs as their own. | The namespace definition is consistent. The violation found (gap rows naming S-005, S-008, S-009 as this run's steps) is recorded under SC-2. | confirmed |
| D-109 | The plan changed hash-locked files only by appending: `git diff cd9d7af -- <file>` shows no removed line except STATEMENTS' topological-order line, and earlier tests and fixtures are unchanged. | A removed or edited line in OUTLINE, CHECKLIST, SPEC, NOTATION or pyproject. | `git diff cd9d7af`: STATEMENTS has 1 removed line (as stated). **CHECKLIST has 2** (CK-17 relations and CK-19 GitHub-release text rewritten in place). **OUTLINE has 2** (working-title line and Back-matter row rewritten). **pyproject has 1** (`version = "0.1.0"` replaced). NOTATION and SPEC have 0. Earlier tests and fixtures are unchanged (diff shows additions only). | **falsified** |
| D-110 | Kernel counts below 1e-8 are separated by ≥ 1e6; the planning minimum is 8.96e12. | Separation < 1e6, or the minimum differs. | P-A: the separation at k = 20 is 8.956e12, the minimum over k = 1..20. mp50 counts for k = 2..6 are equal (TP-10). | confirmed |
| D-111 | Tier-1 locators for q-6j orthogonality and symmetry (KR89, CFS95) may not be obtainable; there is a fallback. | The sources are accessible, or contradict M-008. | The books are not reachable through any channel tried. M-008 and M-011 are numerically consistent (F_x² = I to 2e-14, P-A). | unverifiable |
| D-112 | The general staircase path handles T_{2×2}; N = 528 at k = 2; component-seeded gauge propagation exists in T-036; the bounded attempt is either feasible or recorded as "not computed". | The path fails on T_{2×2}, N differs, or T-036 lacks seeding. | `lattice_staircase.json` has the T_{2×2}, k = 1 record (N = 32). `lattice_tents.json` k = 2, 2×2 gives N = 528. `tests/test_projectors.py` l.100–108 seeds and propagates the signs. P-G: T_{2×2}, k = 1 takes 17.8 s. | confirmed |
| D-113 | The Vidal reference "cannot be verified from the planning sandbox", so it is removed. | The reference can be verified. | arxiv.org/abs/2108.13425 (2026-11-20): "Partition function of the Levin-Wen model", **sole author J. Vidal**, Phys. Rev. B 105, L041110 (2022), DOI 10.1103/PhysRevB.105.L041110. The reference is verifiable, and "et al." is wrong, as the referee suspected. | **falsified** |
| D-114 | The combined paper fits ≤ 20 pages after the run's supplementary-move list, keeping ≥ 5 proofs. | The built PDF exceeds 20 pages after every permitted move. | The current PDF has 10 pages. The added E5–E7 and S1–S3 have not been written yet, so this cannot be checked before S-112. | unverifiable |
| D-115 | Zenodo metadata uses licence `cc-by-4.0`, type publication/preprint, creator "G.H.S.C. Research", concept DOI 10.5281/zenodo.20395772 and relations `isNewVersionOf` / `references` / `isSupplementedBy`; `make_values.py` reads `release/zenodo_doi.txt` and `zenodo_concept_doi.txt` (l.423). | The v1 record or the Zenodo vocabulary differ; the script reads other files. | API: v1 licence cc-by-4.0, resource type publication/preprint, creator spelling and concept DOI 20395772 all match. `/api/vocabularies/relationtypes` lists isnewversionof, references, issupplementedby and isreferencedby. `scripts/make_values.py` l.423–424 read exactly those files. The web-UI "Reserve DOI" flow could not be re-checked (help.zenodo.org blocked); it is human-performed at G-002. | confirmed |
| D-116 | The owner can publish a v2 of 20524252, or edit its related identifiers, after the paper's deposit. | Another owner, or no edit or version rights. | Same owner id (1662957) on both records (API). Whether the human operating G-002 controls that account, and the edit and version mechanics (help.zenodo.org), could not be checked. | unverifiable |
| D-117 | The earlier frozen tests pass and stay authoritative. | An earlier test fails. | As SC-11. | confirmed |
| D-118 | Regenerating every earlier result in the locked env reproduces the committed files within 1e-9 (ints exact) under `compare_results.py`. | Any difference. | P-F: `legacy`, `counts` and `lattice_staircase` regenerated with no difference. `minimal_k2_12` did not finish within the 250 s probe limit. `lattice_tents` and `explore_x001` were not run (memory and time). The S-000 lock upgrade changes only certifi, filelock, msgpack and pillow, none of them numeric. | unverifiable |
| D-119 | `calc-for-k-16.py` contains `k_val = 16` exactly once; 600 s per k is ample; the script runs under `.venv`. | Several occurrences; a timeout; import errors. | Count = 1. P-B ran k = 3..16 under `.venv` in ≤ 1.2 s each. | confirmed |
| D-120 | The interfaces and record fields are computable; the `reproduced` rule gives the expected comparison; minimal and lattice records carry full `levels`. | A field cannot be computed; the levels are partial. | P-B: the `reproduced` rule gives True only for k = 16 (1 of 5). All 18 minimal, staircase and tents records have level multiplicities summing to N. The stub docstrings match the test calls (keys `commutator_F_P`, `gauge`, `dim_kernel_in_tv`, …). | confirmed |
| D-121 | The macro sources exist and give the intended values. | A source field is absent or wrong. | `counts.json` k = 3 `formula` = 20, 5600, 288000. `legacy.json` k = 3: N − Σ eig = −3.1495. TN OLS gives β = 1.8731 (SE 0.1190, R² 0.9880) and the reproduced gaps give 1.9636 (SE 0.2678, R² 0.9471). γ = 1.4366, γ_SE = 0.0595. | confirmed |
| D-122 | The markers `network`, `release`, `slow` exist and the selection command is valid. | A marker is undefined. | `pyproject.toml` markers include all of them. | confirmed |
| D-123 | The Edge-Flip suite costs about 30 min and the earlier suite about 13 min; three independent constructions pin the values. | Much cheaper (so mutation would be affordable); fewer constructions. | Baseline full suite 766 s (3.13). P-A suggests the Edge-Flip tests are dominated by P_min to k = 11 (≈ 270 s cached), so 30 min is an upper bound. Three constructions agree (P-A, P-B, SP-05). The opt-out rationale holds. | confirmed |
| D-124 | The action SHAs equal their tags; Python 3.11.18 is available on ubuntu-24.04; the CI design is coherent. | A SHA or tag mismatch; the version is unavailable. | `git ls-remote`: checkout v7.0.1 = `3d3c42e5…`, setup-python v7.1.0 = `6d4fd22b…`, upload-artifact v7.0.2 = `cf430e03…`. The actions/python-versions manifest lists 3.11.18 linux 24.04 x64. Actions availability is under SC-9. | confirmed |
| D-125 | The decision rules rest on existing artefacts (SP-03 fixture, reviewed proofs of M-011, M-012 and M-017, the pip-audit route). | A referenced artefact is missing. | `math/proofs/M-011,012,017.md` exist; EVIDENCE_LOG records the reviews. pip-audit on the proposed lock (2026-11-20) reports no known vulnerabilities. | confirmed |
| D-126 | The earlier human ruling made X-001 a Conjecture, and the manuscript later used an Observation. | The ruling differs. | history `GATE-G-001.md` l.249–259 ("Q2 - conjecture"); main.tex l.225 `\begin{observation}…\label{conj:x001}`. | confirmed |
| D-128a | The gauge check at k = 2 on T_{2×2} is expected to exceed the 2 CPU-h budget, giving "not computed (budget)". | It is feasible within 2 h. | P-G: k = 1 on T_{2×2} takes 17.8 s. Even the plan's own N³ model gives (528/32)³ × (3/2)⁴ × 17.8 s ≈ 112 h, far above 2 h. | confirmed |
| D-128b | The S-109 extrapolation "time ∝ N³ × interior-labelling count" estimates the run time safely. | The measured growth is faster than the model. | P-G on T_{2×1}: k = 1→2 measured ×388 against a model ×205. k = 2→3 measured ×110 against a model ×66. This reads "interior labellings" as (k+1)^V. The model underestimates by 1.7–1.9×, the unsafe direction, but "interior-labelling count" is not defined precisely enough to settle it. | unverifiable |

### 1.4 Claims with confidence `single-source` or `inferred`

| ID | Premise | Falsifying evidence | What was checked | Verdict |
|---|---|---|---|---|
| C-122 | Two theta-graph spines of the torus related by a flip are dual to one-vertex triangulations sharing two edges, so a flip changes the triangulation. | A counter-example in the combinatorics. | Derived directly: a one-vertex torus triangulation has V = 1 and F = 2, so E = 3 (χ = 0). Its dual is the theta graph (2 trivalent vertices, 3 edges). A diagonal exchange replaces one edge and keeps two. The cited survey (arXiv math/0405250, Matveev complexity, LMS LN 329) does not address this, so the claim stands on derivation, not on its source. | confirmed |
| C-123 | An F-move is a change of basis between coupling bases with 6j coefficients. | The F-matrices are not orthogonal changes of basis. | P-A: each F_x is a real orthogonal symmetric matrix (F² = I to 2e-14) assembled from q-6j symbols. This is the standard definition, consistent with the cited LQG lectures (arXiv 2201.09143, CJP 99 (2021) 601). | confirmed |
| C-124 | No closed form or interpretation of z(k) is established here; the paper offers none. | The paper asserts one. | z(k) = 1,4,2,8,3,12,4,16,5,23,6,24,8,30,8,34,9,39,11,40 (P-A); no simple formula fits (even k: 2k up to k = 8, then 23 at k = 10). OUTLINE and STATEMENTS offer no closed form. As worded ("not established here") it is true. | confirmed |
| C-143 | Turaev–Virelizier (arXiv:1006.3501 v5, 2013) prove TV_C = RT_{Z(C)} for spherical fusion C; theorem numbers not pinned. | The abstract or theorem says otherwise. | arXiv abs: v5 dated 24 Jun 2013, and the abstract states exactly this. The PDF gives Theorem 11.1 (invariants), Theorem 11.2 (TQFT isomorphism) and Lemma 11.3 (equal state-space dimensions; the torus case is needed). The "arXiv unreachable" part of the claim's note is superseded (D-106). | confirmed |
| C-144 | Balsam (arXiv:1010.1222) proves TV = RT(Z(C)) independently; Müger (2003): for modular C, Z(C) = C ⊠ C̄. | The abstracts say otherwise. | Balsam's abstract: "the next step in the proof that Z_TV,C = Z_RT,Z(C), namely that the theories give the same 3-manifold invariants". This is enough for dim 𝓗(T²) = Z(T²×S¹). Müger math/0111205 (JPAA 180 (2003) 159–219), abstract (v): "if C is already modular then Z(C) ≃ C ⊠ C̃". | confirmed |
| C-151 | The owner of a Zenodo record, or an account the owner has granted edit or manage access, can create a new version; the human deposits at G-002. | The human's account is not the owner and has no access. | Both records have owner id 1662957 (API). The Zenodo help pages are blocked, and whether the G-002 human controls that account cannot be checked. | unverifiable |
| C-152 | arXiv forbids AI authorship, requires disclosure of use, and requires endorsement for a first submission. | The policy pages say otherwise. | info.arxiv.org is unreachable (000); only the knowledge-store item is available. This is the fallback venue only. | unverifiable |
| C-153 | Zenodo imposes no manuscript template; the existing note uses the article class. | Zenodo enforces a template. | The two existing records were accepted in unrelated formats: v1 is a 10-page paper and the TN is a 2-page browser print of an HTML page (P-I). `manuscript/preamble.tex` uses article. | confirmed |
| C-160 | No prior study of an "edge-flip Hamiltonian" 3I − ΣF_x on the theta graph was found; no novelty is claimed. | A prior study is found. | arXiv full-text search for "edge-flip hamiltonian" (2026-11-20) returns "no results". The paper claims no novelty (A-131). | confirmed |

### 1.5 Premises the frozen tests silently rely on

| ID | Test(s) / fixture | Premise | Falsifying evidence | What was checked | Verdict |
|---|---|---|---|---|---|
| TP-01 | conftest TAU_NUM | 1e-10 absolute leaves margin for N ≤ 1771 identities. | Errors of order 1e-11 or more. | P-A: involution error ≤ 2.0e-14 and symmetry error ≤ 4.4e-16 (k ≤ 20). | confirmed |
| TP-02 | T-200/T-200s | F_x are real symmetric involutions with eigenvalues ±1 and ‖F²−F‖ ≥ 1, for k = 1..20. | Any violation. | P-A: ‖F²−F‖_max = 2.0 for every k. | confirmed |
| TP-03 | T-201 | Every pair commutes at k = 1; every pair has a commutator entry ≥ 1 for k = 2..20. | An entry < 1. | P-A: k = 1 gives 0; minimum over k ≥ 2 is 1.1587 (k = 20). | confirmed |
| TP-04 | T-202 | Legacy convention: [F_a, P] and [F_b, P] ≤ 1e-10 for all k; [F_c, P] ≤ 1e-10 at k ≤ 2 and ≥ 0.2 for k = 3..10. | F_c commutator < 0.2. | P-A: F_c commutators 0.435, 0.354, 0.369, 0.345, 0.346, 0.308, 0.295, 0.305 (k = 3..10); F_a and F_b ≤ 1.4e-15. | confirmed |
| TP-05 | T-229 | In the D_c convention every commutator is ≤ 1e-10 and ker dims are unchanged (k = 1..11). | Any > 1e-10. | P-A: ≤ 1.2e-15. | confirmed |
| TP-06 | T-230 + `edgeflip_sp07_gauge.json` | dim(ker ∩ im P_min) equals the fixture in both conventions and is < ker for k ≥ 2. | A mismatch. | P-A recomputed independently: legacy 1,3,1,4,1,3,1,3,1,3,1 and D_c 1,3,1,4,1,4,1,4,1,7,1. These equal the fixture; all < ker for k ≥ 2. | confirmed |
| TP-07 | T-203, `zenodo_inputs.json` sha | The legacy H equals tvtorus H_TN to 1e-12, entrywise and in spectrum, and the script sha is pinned. | Difference > 1e-12. | P-B against P-A: max entry difference 3.3e-14 and spectrum 2.7e-14 (k = 16); sha256 `f401b284…` equals the fixture. | confirmed |
| TP-08 | T-204 | H = 2ΣQ_x and spec ⊂ [−1e-10, 6 + 1e-10]. | Out of range. | P-A: λ_min ≥ −1.75e-14 and λ_max ≤ 6 + 9e-15. | confirmed |
| TP-09 | T-205 | `admissible_basis` triples are closed under label permutation and H commutes with S₃. | Commutator > 1e-10. | P-A probe: ≤ 8.9e-16 for k = 1, 2, 3, 4, 7, 8. | confirmed |
| TP-10 | T-210/T-210b + `edgeflip_sp03.json` | z(k) equals the fixture with separation ≥ 1e6; z = 2(k+1) only at k ∈ {14, 16}; mp50 counts equal. | A mismatch. | P-A: all 20 values equal the fixture; minimum separation 8.96e12; the iff holds; mp50-rounded matrices give 4, 2, 8, 3, 12 for k = 2..6. | confirmed |
| TP-11 | T-211 | For k = 2..10 the kernel residual is ≥ 0.2, dim(ker ∩ TV) < ker, and tv_rank = (k+1)². | Residual < 0.2. | P-A: minimum residual 0.7265 (k = 3); trace(P_min) = (k+1)². | confirmed |
| TP-12 | T-212, T-226 | Gap and multiplicity equal the fixture (multiplicity 3 for even k and k = 1, 2 for odd k ≥ 3); odd-k gaps exceed both neighbours. | Any violation. | P-A: gap difference 0.0 for every k; multiplicities and parity peaks hold for k = 3..19. | confirmed |
| TP-13 | T-206, T-213, T-227, T-112 | The helper contracts in the stub docstrings are consistent with the assertions. | A contradiction between the docstring and the test. | Read: count_kernel's separation and inf rules, ols_loglog and three_point_continuum validation all match. | confirmed |
| TP-14 | T-220 | The legacy script reproduces Table 1 only at k = 16. | Another row reproduced, or k = 16 not reproduced. | P-B: k = 3, 4, 6, 12 give zero modes 2, 8, 12, 24 and gaps 0.381966, 0.090687, 0.051184, 0.016762 (all differ). k = 16 gives 34 and 0.010145 (equal). | confirmed |
| TP-15 | T-221, T-117 | The legacy history has ≥ 6 revisions; only `calc-for-k-16.py` builds the flips; k_val is 16; there is no eigsh, ARPACK, Lanczos or Regge; the only 6j JSON is `6j_table_k4.json`; the 2×2 builder is not runnable. | A hit. | P-C: 6 revisions; grep matches only that file; `sparse_csr_matrix_builder.py` uses the undefined names `np`, `Quantum6jCalculator`, `generate_constrained_basis` and `vertices`. | confirmed |
| TP-16 | T-222, T-223 | The TN N values are C(k+3,3); the two k = 16 output files disagree; `calc-eig-k-16.py` defines nothing. | Otherwise. | Files read; the asserted strings are present. | confirmed |
| TP-17 | T-224, T-225 | The OLS and γ values stated in the tests. | Different values. | Recomputed (D-121 row). The margins |0.119 − 0.06| = 0.059 > 0.05 and |0.988 − 0.999| = 0.011 > 0.01 hold, though the second is narrow. | confirmed |
| TP-18 | T-228 | legacy `get_6j` at k = 2 gives a nonzero value on the inadmissible tuple; it agrees with SU2k on the admissible one. | Otherwise. | Probe: −0.70711 against SU2k 0; on the admissible tuple the difference is 2.2e-16. | confirmed |
| TP-19 | `tn_published.json` | It is transcribed correctly from the TN. | Any value differs. | P-I: Table 1, β 1.88 ± 0.06, R² 0.999, γ 1.44 ± 0.03, parent 0.90, E_{34..36} and 10⁻¹⁵ all match the rendered pages. | confirmed |
| TP-20 | `legacy_published.json` Table II; T-110, T-111 | V, E, N and Δ_num are as printed; the three-point solutions are as asserted. | A transcription error; a different solution. | P-I v1 p.5 matches. P-C: ratio 0.75333 < ln4/ln6 = 0.77371. Unique α = −0.127329 with c < 0 and D_∞ = 0.465833. Basis readings give D_∞ 0.387909 and 0.389768. | confirmed |
| TP-21 | T-113, T-114 | H_leg(3) has no |E| < 1e-8; H_leg has negative eigenvalues for k = 3..12; `minimal_k2_12` k = 3 ker = 16. | Otherwise. | P-C: min |E| at k = 3 is 0.0394; λ_min < 0 for every k; ker = 16. | confirmed |
| TP-22 | T-115, T-116, T-121 + `zenodo_inputs.json` | The local and live checksums are as recorded. | A mismatch. | P-C and the live API (2026-11-20): all md5 values, sizes and sha256 values match; T-121 passed. | confirmed |
| TP-23 | T-120 | Codeberg main = `3d5890d`. | The head moved. | Live 2026-11-20 (D-104). | confirmed |
| TP-24 | T-130 (k = 12) | At k = 12 the `tv` and `tv_dc` blocks satisfy the asserted bounds. | A bound fails. | P-A k = 12 (232 s): legacy F_c commutator 0.269, residual 1.0, ker ∩ TV 3 < 24; D_c commutators ≤ 1.0e-15, ker ∩ TV 4 < 24, rank 169. | confirmed |
| TP-25 | T-130 (k = 13) | At k = 13 the same bounds hold (D_c dim 2, as the round-1 probe P1 is reported to show). | A bound fails at k = 13. | Not computed: P_min at k = 13 needs about 460 s, more than the 5-minute probe limit. Round-1 probe P1 itself measured only k ≤ 10, and the "4, 2" figures for k = 12, 13 have no committed output. | unverifiable |
| TP-26 | T-133 | Every record of minimal, staircase and tents carries the full spectrum in `levels`. | Multiplicities sum < N. | All 18 records: Σ multiplicities = N, with level 0 multiplicity = ker_dim. | confirmed |
| TP-27 | T-134 | Staircase records hold `case` as a dict including {k: 1, Lx: 2, Ly: 2}. | Another format. | `results/lattice_staircase.json` was read. | confirmed |
| TP-28 | T-132 | Provenance carries `software.python` and the thread counts as the string "1". | Other types or keys. | The committed provenance keys and values were read; the regeneration covers explore_x001 (S-108 a4). | confirmed |
| TP-29 | T-138 | `compare_results` flags one-sided keys and float changes > 1e-9; record 0 of minimal has `gap`. | Otherwise. | `tools/compare_results.py` `_diff` was read; `gap` is present. | confirmed |
| TP-30 | T-153, T-154 | pdfLaTeX with hyperref writes UTF-8 "(k+1)²" and ‘…’ into the PDF Title with no "Token not allowed" warning. | The title is mangled or the warning appears. | P-H: `pdfinfo` gives `Title: Correction ‘test’ of the technical note: dimension (k+1)² and ≠`; no such warning in the log. | confirmed |
| TP-31 | T-161 | In the `pdffonts` output, column −5 is "emb". | Another layout. | pdffonts on F-001 and F-002: `… yes yes yes 19 0`. | confirmed |
| TP-32 | T-151 | The live records' facts: licence cc-by-4.0, subtype preprint, creator "G.H.S.C. Research", relation names. | The records differ. | Zenodo API and relation vocabulary (D-115 row). | confirmed |
| TP-33 | T-151 docstring | "the optional note notice … (`release/tn_notice.json`, same checks)": the test checks the notice metadata. | The body never reads the notice. | The test body reads only `release/zenodo_metadata.json`. This is already known as R-188 and is mitigated by an inline assertion in PLAN S-114 a2. The docstring still claims a check it does not make. | **falsified** |
| TP-34 | T-136 | The register has ≥ 45 rows. | Fewer. | 47 rows. | confirmed |
| TP-35 | T-231 | `results/gauge_t2x2_k2.json` exists in every outcome, including "not computed". | Not written on the budget branch. | PLAN S-109 a2 writes it with `computed: false`; the Done-when requires the file. | confirmed |

---

## 2. Falsified items: evidence and consequences

Each falsified item needs, under 4.7.4, a lesson (`kind:wrong-assumption`), a knowledge item and an amendment `D-###`
through 2E.4. The IDs are left for the planner to assign; this audit does not edit the registers.

### F-1. D-106: doi.org and arxiv.org are reachable (not blocked)
* **Evidence:** on 2026-11-20 from this sandbox, `curl https://doi.org/10.5281/zenodo.20395773` returns 302 (to zenodo.org),
  and `https://arxiv.org/abs/1006.3501` returns 200 with the abstract page. `https://arxiv.org/pdf/1006.3501v5` downloads (72 pages).
  export.arxiv.org, info.arxiv.org, sandbox.zenodo.org, api.crossref.org, api.datacite.org, help/developers/about.zenodo.org and
  link.springer.com still fail.
* **Depends on it:** D-105, D-111 and D-113 (the fallbacks were chosen because the literature was unreachable); C-143 ("arXiv
  unreachable" in its note); G-R02, G-R05 and G-R09; S-103 (literature locators); the network-test channel of D-106(a), since T-083 DOI
  resolution can now run locally; Q4 at G-001 (asks the human for locators the implementer can now look up).
* **Consequence:** the plan still works, because S-000 a4 re-probes doi.org and arxiv.org. But S-103's expected outcome ("fallback") is
  now unlikely for the Tier-2 step. arXiv v5 gives Thm 11.1, Thm 11.2 and Lemma 11.3. Müger's JPAA abstract (iii) states the torus
  state-space dimension directly, which is a stronger and simpler citation route for M-004. The Tier-1 published versions
  (Springer PM 322, Elsevier JPAA) remain unreachable, so M-004 still cannot become `cited` without them under D-105's rule.
  Amend D-106 to record the current reachability, and re-plan S-103 to use the arXiv texts to locate the published theorem numbers.

### F-2. D-113: the Vidal reference is verifiable
* **Evidence:** arXiv:2108.13425 abstract page: "Partition function of the Levin-Wen model", sole author **J. Vidal**; journal
  reference Phys. Rev. B 105, L041110 (2022); DOI 10.1103/PhysRevB.105.L041110. "Vidal et al." (main.tex l.240) is wrong.
* **Depends on it:** D-113's choice (remove the sentence and the claim it supports), S-112, T-146 (still satisfied either way),
  G-R05, CK-27.
* **Consequence:** the removal is no longer forced. The premise of the rejected alternative ("verify and move to refs.bib") is
  now met for the bibliographic data. Whether the paper supports the specific H_loc multiplicity claim still needs a reading of
  its content. Amend D-113: either reinstate it as `\cite{Vidal2022}` with a `note` "verified 2026-11-20 via arxiv.org abs page"
  (the format T-146 requires) after reading the relevant section, or keep the removal as a deliberate scope choice rather than a
  forced one.

### F-3. D-109: the amendment of hash-locked files was not append-only
* **Evidence:** `git diff cd9d7af --` shows removed or rewritten lines in `manuscript/CHECKLIST.md` (CK-17: relation list changed to
  "references 10.5281/zenodo.20524252; isSupplementedBy … only after G-002 Q7=public"; CK-19: "and the GitHub release notes" removed).
  It also shows them in `manuscript/OUTLINE.md` (working-title line relabelled; Back-matter row rewritten to drop GitHub and Codeberg) and in
  `pyproject.toml` (`version = "0.1.0"` replaced). D-109 claims "no removed line except STATEMENTS' topological-order line".
* **Depends on it:** the integrity argument for the earlier freeze (D-109, D-117: earlier hash-locked artefacts amended only by
  appending); `tests/FROZEN_MANIFEST.sha256` (regenerated, so the hashes no longer reveal the in-place edits); the Phase 5 final
  consistency check; any reviewer who relies on D-109's sentence. No earlier test reads the edited rows: T-086 encodes its own checks,
  and CK-17 and CK-19 are manual.
* **Consequence:** low technical impact. The edits themselves are sensible and follow pre-mortem findings R-123 and R-185. But a
  decision record misstates what changed in frozen files. Amend D-109 to list the in-place edits explicitly (CK-17, CK-19, OUTLINE
  working title and Back matter, pyproject version) with their reasons, and re-run the cold read on that paragraph.

### F-4. A-114: the "existing tolerance" is not "1e-10 relative on spectra"
* **Evidence:** the earlier run's D-007 (history) and `math/NOTATION.md` set τ_num = 1e-10 **absolute** on matrix entries,
  eigenvalue equalities at 1e-9, identical-run reproducibility at 1e-12, and 1-vs-2 threads at 1e-10. `tools/compare_results.py`
  (used by D-118) applies 1e-9 absolute to every float.
* **Depends on it:** A-129 (derived "from A-114"); D-118 (whose 1e-9 contradicts A-114's 1e-10); any manuscript reproducibility
  sentence that quotes the tolerance; SC-6.
* **Consequence:** low. The frozen tests are self-consistent and stricter, but the assumption register states a tolerance regime
  nothing implements. A reader reproducing results could expect relative 1e-10 agreement and see 1e-9-level differences reported as
  conforming. Correct A-114 to read "τ_num = 1e-10 absolute for identities and new spectral comparisons; 1e-9 absolute for
  regeneration of earlier results (D-007, D-118)".

### F-5. A-129: eigenvalues are compared absolutely, not "1e-10 relative"
* **Evidence:** T-204 (`ev.max() <= 6 + TAU_NUM`), T-212 and T-130 (`abs(gap − ref) <= TAU_NUM`), and T-203 (spectrum ≤ 1e-12
  absolute) are all absolute. No test or tool computes a relative eigenvalue difference.
* **Depends on it:** the same as F-4, plus `math/NOTATION.md` and any statement of the comparison rule in the paper's Methods or SM.
* **Consequence:** low; correct the wording together with F-4.

### F-6. SC-2: gap rows name steps that do not exist in this plan
* **Evidence:** `research/GAP_REGISTER.md` and `plan/TRACEABILITY.md` §2 (generated from it): G-R02 "Pin locators … at **S-005**",
  G-R09 "**S-008** edit; check DOI or drop", G-R16 "Regenerate … (**S-009** equivalent)". By D-108, S-001..S-019 are the earlier
  run's steps. In this plan the closures are S-103 (referee P2, P5, P9) and S-108 (D1).
* **Depends on it:** SC-2 (TRACEABILITY §2 is its measure); T-136 does not detect it (it checks only that a resolution is non-empty);
  the Phase 5 check "every traceability row is complete"; S-RETRO's re-run of SC-1 and SC-2.
* **Consequence:** low to medium. An implementer following the register would look for non-existent steps. The closure of P9 is
  correct only because S-103's heading lists it. Fix the three rows in GAP_REGISTER (S-005 → S-103; S-008 → S-103; S-009 → S-108),
  regenerate TRACEABILITY with `tools/build_traceability.py`, and consider adding a check to `tools/gap_counts.py` that every
  `S-\d+` cited is a step heading in `plan/PLAN.md`.

### F-7. TP-33: T-151's docstring claims a notice check the body does not perform
* **Evidence:** the T-151 docstring says "the optional note notice exists if the human chose it at G-002 (release/tn_notice.json,
  same checks)", but the body reads only `release/zenodo_metadata.json`.
* **Depends on it:** D-116, CK-31, SC-10 and TRACEABILITY §3 (generated from the docstrings, so it advertises the check).
* **Consequence:** already recorded as R-188 (Low) and mitigated by the inline assertion in PLAN S-114 a2, so the deposit is protected.
  The residual issue is that traceability generated from docstrings claims coverage that does not exist (the same pattern as R-161
  and R-165). Record the corrected fact. A docstring change needs a TEST_CHALLENGE under 2E.4, or the TRACEABILITY §3 row for T-151
  should carry an explicit note "notice checked by S-114 a2, not by T-151".

---

## 3. Unverifiable items: proposed mitigations (to become R-### under 4.7.5)

| Item | Why unverifiable here | Proposed mitigation (test, gate or decision rule) |
|---|---|---|
| SC-9 (CI on the private repository) | The GitHub repository-permission and Actions API was refused in this session. | Already partly covered by the D-124 fallback (30-min no-start counts as "no CI"; local run with committed logs). Add to S-000: one read of `mcp__github__actions_list` for the repository; record "Actions enabled: yes/no" before S-102, so the fallback is chosen up front rather than after a 30-min wait. |
| SC-12 (push to Lessons and knowledge stores) | Store push permission was not probed; S-000 checks push only for `qg`. | Gate rule: add an S-000 action `git push --dry-run` (or `mcp__github__get_file_contents` plus a permission read) for `qualitycoding/Lessons` and `qualitycoding/knowledge`. If refused, record it in DEVIATIONS and plan S-KNOW as a human-applied patch at G-003. |
| D-105 (Tier-1 locators for M-004) | link.springer.com and Elsevier are unreachable; only the arXiv (Tier 2) texts are. | Keep D-105's fallback. Re-plan S-103 to record the arXiv locators (TV v5 Thm 11.1 and Lemma 11.3; Müger abstract (iii) and (v)) as the "locate" step. G-001 Q4 should ask the human specifically for the PM 322 and JPAA 180 theorem numbers, giving the arXiv numbers as pointers. The decision rule is unchanged: no `cited` without a published locator. |
| D-111 (KR89, CFS95 locators) | The books are not reachable. | Keep the Observation fallback; T-200 (numerical F² = I for k = 1..20) is the gate. Add KR89 and CFS95 to the same G-001 Q4 request. |
| D-114 (≤ 20 pages achievable) | The content is not written yet. | The existing rule (D-114, frozen T-086) is the gate. Add a cheap early check: after S-111, build a skeleton with the generated table and the SM proofs and record its page count before S-112 prose, so a move decision is taken early. |
| D-116 and C-151 (owner and edit rights on both Zenodo records) | help.zenodo.org is blocked, and it is unknown whether the G-002 human controls owner id 1662957. | Gate question at G-002: "Confirm you are logged into the Zenodo account that owns 10.5281/zenodo.20395773 and 20524252 (both show owner id 1662957) and that 'New version' and 'Edit' are offered on both records." If not, fall back to a new record with `isNewVersionOf`/`references` relations, and record the deviation. |
| D-118 (regeneration of minimal, tents and explore) | Exceeds the 5-minute probe limit. | The existing halt rule (any difference halts at G-001) is the mitigation. Add the P-F observation (legacy, counts and staircase identical under 3.11.18) to S-108's expected-outcome note. |
| D-128b (extrapolation model) | "Interior-labelling count" is not defined, and under the (k+1)^V reading the model underestimated growth 1.7–1.9× (P-G). | Decision rule for S-109: define the count in `scripts/gauge_check.py`, apply a ×3 safety factor to the estimate, and wrap any started computation in a hard wall-clock limit of 2 CPU-h (`timeout`), recording "not computed (budget)" on expiry. The outcome is unaffected for T_{2×2}, k = 2 (estimate ≈ 112 h). |
| C-152 (arXiv AI and endorsement policy) | info.arxiv.org is unreachable. | Fallback venue only. CK-18 already defers endorsement to G-002; add "re-read the arXiv policy pages if the arXiv route is chosen" to the G-002 arXiv branch. |
| TP-25 (T-130 at k = 13) | P_min at k = 13 needs about 460 s, beyond the probe limit; no committed spike output exists for k = 12 or 13. | k = 12 is now confirmed (TP-24). For k = 13: run a one-off probe at S-104 or S-106 before the production run (as R-161's mitigation intends) and record its output under `research/spikes/sp07_gauge/` (k = 12, 13). If it fails, apply the result-pivot rule or set `tv_k_max` = 12 through 2E.4. |

---

## 4. Cross-cutting notes

1. **Intake record.** The human's intake reply is stored only as the planner's paraphrase in `.checkpoints/state.json`. Every H and D
   assumption ultimately rests on it. Recommend that the G-001 bundle restate the H and D answers (A-101..A-121) for one-line human
   confirmation. This needs no plan change beyond a bundle item.
2. **Hosts.** The caller's brief described arxiv.org, doi.org and help.zenodo.org as blocked. In this sandbox on 2026-11-20 only
   help.zenodo.org is blocked (see F-1). S-000 a4 re-probes, so the plan adapts at execution time, but the decisions written on the
   "blocked" premise should be amended now (F-1, F-2).
3. **Register numbering.** D-127 was never allocated (no occurrence in the files or `git log -S`). It is not a defect in itself, but the
   Phase 5 consistency check should not expect it.
4. **Lesson-ID collision.** `L-20261102T232000Z` names two different lessons in the Lessons store. Cite it with its slug.
5. **Source quality of two confirmed claims.** C-122 and C-123 are true, but their recorded sources (a Matveev-complexity survey and
   LQG lecture notes, read only as search snippets) do not support them. They are confirmed here by derivation and computation, not
   by their sources.

## 5. Re-audit (4.7.7)

Falsified items F-1 (D-106) and F-2 (D-113) are load-bearing for S-103 and the evidence class of M-004. F-3..F-7 are
documentation or traceability corrections. After the amendment, re-audit the changed set: D-105, D-106, D-109, D-113, A-114,
A-129, the GAP_REGISTER rows G-R02, G-R09 and G-R16, and TRACEABILITY. That is pass 2 of a maximum of 3.

---

## Pass 2 (changed set)

Run `v1tn-20261108T210247Z`, branch `gen-20261108T210247Z-v1-tn-gap-correction` at `fb6c3fa` (amendment D-129). The audit
was started on 2026-11-20 and finished on 2026-11-25 by a fresh-context agent that wrote neither the plan nor pass 1. After a
container restart every host probe was run again on 2026-11-25; the results matched the 2026-11-20 probes. The stance was
adversarial. Scope (4.7.7): the items D-129 changed or added: D-105, D-106, D-109, D-113 (as amended by D-129), A-114, A-129,
SC-2 (G-R02, G-R09, G-R16 and `plan/TRACEABILITY.md` §2), the T-151 docstring against its body, C-164, C-165, R-220..R-230,
S-000 action 6b, the factor 2 in S-109 action 1, and source-register rows 43–46. The repository was not modified except for this
section. Probes ran in `/home/user/qg/.venv` (CPython 3.11.18), each in under 5 minutes, with scripts and downloads in the
session scratchpad. The probes:

* **Q-A, hosts (2026-11-25):** arxiv.org/abs answers 200 for 1006.3501, math/0111205 and 2108.13425, and arxiv.org/pdf/1006.3501v5
  answers 200. doi.org answers 302 for 10.5281/zenodo.20395773, 10.1103/PhysRevB.105.L041110, 10.1016/S0022-4049(02)00248-7 and
  10.1007/978-3-319-49834-8. The following return 000: export.arxiv.org, info.arxiv.org, link.springer.com,
  linkinghub.elsevier.com, www.sciencedirect.com, journals.aps.org, link.aps.org, help.zenodo.org, sandbox.zenodo.org,
  api.crossref.org and api.datacite.org. doi.org **content negotiation** (`Accept: application/vnd.citationstyles.csl+json`)
  redirects to api.crossref.org, and the proxy refuses that with a 403.
* **Q-B, arXiv pages:** the title, authors, journal-ref, DOI, submission history and the `abs-license` link were read from each abstract page.
  The TV v5 PDF (72 pages) was converted with `pdftotext`, and the statements of Thm 11.1, Thm 11.2 and Lemma 11.3 were read.
* **Q-C, repository:** `git diff cd9d7af` was run on the six hash-locked files and on `tests/`. Further checks:
  * `sha256sum -c tests/FROZEN_MANIFEST.sha256` gives every line OK.
  * `tools/build_traceability.py` was run on a `git archive` copy, and its output is byte-identical to the committed TRACEABILITY.
  * `tools/check_source_register.py` exits 0. `tools/gap_counts.py --json` reports 47 rows, none missing.
  * pytest T-080 and T-086 pass (2 tests).
  * The tolerance literals in the tests, NOTATION, `tools/compare_results.py` and `src/tvtorus/edgeflip.py` were grepped.

**Totals (pass 2): 28 items. 22 confirmed, 6 falsified, 0 unverifiable.**

| Item | Premise (one sentence) | Falsifying evidence | What was checked | Verdict |
|---|---|---|---|---|
| D-105 (with D-129 (1)) | arXiv texts are Tier 2 and only locate theorems. The published versions (PM 322, JPAA 180) cannot be read, so M-004 stays `numerically-supported`. | A published version is readable from the sandbox. | Q-A: doi.org redirects to link.springer.com (PM 322) and linkinghub.elsevier.com (JPAA). Both, and sciencedirect, return 000. The D-105 Tier rule is unchanged. | confirmed |
| D-106 (as corrected by D-129 (1)) | doi.org and arxiv.org are reachable. help.zenodo.org, info/export.arxiv.org, sandbox.zenodo.org, Crossref, DataCite and link.springer.com are blocked. | Any host behaves otherwise. | Q-A on 2026-11-25: exactly as stated. **Caveat:** doi.org gives only the redirect target (DOI existence). Metadata by content negotiation goes through api.crossref.org, which is blocked (403). So S-103 action 5 (KR89 DOI title check via doi.org with `Accept: csl+json`) will take its "unreachable → drop the doi field" branch. T-083 still needs api.crossref.org and api.datacite.org (`tests/test_manuscript.py` l.49), so R-212 stands. The D-106 paragraph itself still reads "doi.org, arxiv.org … are blocked" and has no pointer to D-129. | confirmed |
| D-109 (amended) | In the hash-locked files, only the edits it lists (CK-17, CK-19, OUTLINE working title and back-matter row, pyproject version) were made in place; "every other change appends"; earlier tests and fixtures are unchanged; earlier tests that read these files still pass. | `git diff cd9d7af` shows a removed line not in the list. | Q-C: CHECKLIST has 2 removed lines (CK-17, CK-19). OUTLINE has 2 (working title, back matter). pyproject has 1. NOTATION and SPEC have 0. **STATEMENTS has 1 removed line (the topological-order line, replaced in place), which is not in the correction's list.** The amendment also deleted the original sentence that named this exception. The paragraph still opens with "changes them only by appending (… the regenerated topological order line …)", which its own correction contradicts. All other parts hold: every `tests/` change is an addition (`test_release.py` is new in this run); no earlier test reads CHECKLIST, OUTLINE or pyproject; T-080 and T-086 pass. | **falsified** |
| D-113 (amended by D-129 (2)) | The Vidal reference is verifiable (single author), but the sentence is still removed because the claim it supports (that the H_loc multiplicities follow from the Levin–Wen spectrum) has not been checked. | The applicability has been checked, or S-112 and T-146 do not implement the removal. | Q-B: the abstract (any anyon theory, any trivalent graph on any orientable surface) fits the general description in main.tex l.240–242. main.tex l.243–244 itself says the applicability to the H_loc construction is not confirmed. S-112 action 5 deletes the clause and its dependent clause. T-146 permits reinstatement only via refs.bib with a dated `verified` note. The D-113 paragraph still says "cannot be verified" with no pointer to D-129, and G-R05 still says "Verify … else remove", while D-129 removes the sentence regardless. | confirmed |
| A-114 (corrected) | The existing tolerances are absolute: τ_num = 1e-10 on matrix entries **and eigenvalues in tests**, and 1e-9 for result comparison. | An existing test compares eigenvalues at a tolerance other than 1e-10. | `math/NOTATION.md` l.37 defines τ_num as 1e-10 "on matrix entries unless a test states otherwise". l.35 counts gap multiplicity within **1e-9**. The earlier frozen tests compare eigenvalues at **1e-9**: `tests/test_projectors.py` l.44, l.46, l.75 (T-032 and the staircase spectrum) and `tests/test_exploration.py` l.24. This run's T-203 uses 1e-12. compare_results uses 1e-9 (correct). The "absolute" part of the correction is right. The "eigenvalues in tests = 1e-10" part is wrong for the existing tests. | **falsified** |
| A-129 (corrected) | This run's tests compare eigenvalues within 1e-10 absolute (τ_num), and result files are compared within 1e-9 absolute. Zero modes follow D-110. | A new test or tool uses another regime. | T-204, T-212 and T-130 use 1e-10 absolute. T-203 uses 1e-12, which is within the bound. `compare_results.TOL` = 1e-9. D-110 is unchanged. Note: `edgeflip.gap_tn` groups the gap multiplicity at `tau_mult = 1e-9` (src l.48), which A-129 does not mention. | confirmed |
| SC-2 (G-R02, G-R09, G-R16; TRACEABILITY §2) | Each gap row names a closure that exists in this plan. | A row names a step or test that is absent. | G-R02 → S-103, whose heading names referee P2. G-R09 → S-103 action 5, which exists and is the KR89 DOI check. G-R16 → S-108 (regenerate everything) and T-132, whose docstring cites G-R16. The regenerated TRACEABILITY is identical to the committed file. No `S-0xx` other than S-000 remains in GAP_REGISTER or TRACEABILITY. | confirmed |
| T-151 docstring vs body | The docstring lists exactly what the body asserts. | The docstring claims a check the body does not make. | The docstring lists v2, CC-BY-4.0/cc-by-4.0, isNewVersionOf …773, a relation to …252, preprint and the creator spelling; the body asserts exactly these 7 conditions. The notice pointer to S-114 action 2 is accurate: action 2 holds the licence and relation assertion. The manifest is OK. | confirmed |
| C-164 (content) | TV arXiv v5 states TV_C = RT_{Z(C)} (Thm 11.1, Thm 11.2, Lemma 11.3). The Müger abstract states that Z(C) is modular, that #simples of Z(C) = dim of the torus state space, and that Z(C) ≃ C ⊠ C̃ for modular C. | The numbering or the statements differ. | Q-B: Thm 11.1 gives \|M\|_C = τ_{Z(C)}(M) for dim C ≠ 0. Thm 11.2 gives the TQFTs isomorphic. Lemma 11.3 gives equal dimensions for every closed surface, with only S¹×S¹ needed. Müger abstract: (iii) Gelfand–Kazhdan, #simples of Z(C) = dim H_{S¹×S¹} of the triangulation TQFT; (iv) modular; (v) Z(C) ≃ C ⊠ C̃. Journal-ref JPAA 180, 159–219 (2003). | confirmed |
| C-165 (content) | arXiv:2108.13425 has the single author J. Vidal and was published as Phys. Rev. B 105, L041110 (2022). | A different author list or journal-ref. | Q-B: Authors "J. Vidal"; journal-ref and DOI as stated; doi.org 302 → link.aps.org. | confirmed |
| C-164, C-165 `sources[].accessed` | The sources were read on the recorded date. | The recorded date is one on which the source could not be read. | `research/claims.json` gives `"accessed": "2026-11-08"` for all three new sources. On that date arXiv was blocked (D-106, register row 28 "arXiv page unreachable"). They were read on 2026-11-20 (locator text; register rows 43–45). Cause: `tools/build_claims.py` hard-codes `A = "2026-11-08"` in `s()`. The wrong date propagates into `knowledge/K-20261108T230244Z-…` and `K-20261108T230245Z-…` (`accessed: 2026-11-08`), which S-KNOW pushes to the store. | **falsified** |
| R-220 | The SC-9 controls exist: the D-124 fallback and the 30-min no-start rule in S-113. | The controls are absent. | PLAN S-113 action 1 (30 min → "no CI", D-124 fallback) and action 2 (local `make test`, `make test-network`, logs committed). | confirmed |
| R-221 | S-000 a6b records read and push access, and S-KNOW has a bundle fallback. | The controls are absent. | PLAN S-000 6b exists. S-KNOW has "If attaching or pushing still fails: `git bundle create` …". (See the S-000 6b row for the remarks.) | confirmed |
| R-222 | Controls: the fallback wording (T-145), G-001 Q4 and C-164. | The controls are absent. | T-145 branch 2 (`tests/test_manuscript_v2.py` l.81), GATES G-001 Q4 and the allowed response `Q4=keep-fallback\|supply-locators`, and C-164 all exist. | confirmed |
| R-223 | D-111 states M-011 as an Observation with the proof as a remark. | The control is absent. | The D-111 text says exactly this. | confirmed |
| R-224 | D-114 has a move order and a five-proof floor, and otherwise BLOCKED. | The control is absent. | The D-114 text says this (T-086, T-143, `BLOCKED.md`). | confirmed |
| R-225 | The human performs the deposits, and G-002 records the outcome. | The control is absent. | D-115, GATES G-002 "Branches" (the record is verified through the API, or the human confirms, in `GATE-G-002.md`). The risk is accepted. Weaker than pass 1's proposal: G-002 does not ask the human to confirm they control owner id 1662957. | confirmed |
| R-226 | The S-108 comparison is the check, and any difference halts at G-001. | The control is absent. | S-108 action 5 and "On failure: comparison differences → halt at G-001"; D-125 "A regenerated earlier result differs". | confirmed |
| R-227 | S-109 a1 applies a factor of 2, and the outcome ("not computed", budget) is unchanged. | The factor is absent or too small. | The factor 2 is in PLAN S-109 a1 (see the S-109 row). | confirmed |
| R-228 | The arXiv route is a fallback only, with a manual G-002 item. | The control is absent. | CK-18 ("manual, G-002") exists. The G-002 gate has no arXiv question and no response that selects the arXiv route, so the item would surface only through `revise`. The risk is accepted (Low). | confirmed |
| R-229 | The mitigation is "result-pivot rule (D-125): a failing bound halts with TEST_CHALLENGE, not an edit", traced to T-130 and S-106. | The named controls do not cover a failing T-130 TV-block bound at k = 13. | D-125's result-pivot rules cover "a production value differs from the planning reference (SP-03 fixture: z(k), gap, multiplicity)". S-106 "On failure" covers only "a value differs from SP-03". The T-130 `tv`/`tv_dc` bounds at k = 13 are in neither (the SP-07 fixture stops at k = 11). The control that actually halts is PLAN convention 7 (l.32–34: TEST_CHALLENGE when a frozen test is involved), which R-229 does not name. Pass 1's proposed pre-production k = 13 probe was not adopted. | **falsified** |
| R-230 | G-001 bundle item 8 asks for a one-line confirmation of the intake answers. | The item is absent. | GATES G-001 item 8 exists. The G-001 "Allowed responses" have no token for this confirmation, so a bare `proceed` leaves it implicit. | confirmed |
| S-000 action 6b | S-000 checks read access to the Lessons and knowledge stores and records whether push is offered, feeding the S-KNOW fallback. | The action is absent or cannot establish what it records. | It is present (PLAN l.67). The session repository tool can attach with push access, so the information is obtainable. Two remarks: `git ls-remote` proves read access only (push must come from the attach result), and 6b is listed **before** action 6. | confirmed |
| S-109 action 1, factor 2 | The model underestimated measured growth by 1.7–1.9×, so a factor of 2 makes the estimate conservative. | The measured under-estimate is > 2, or the factor changes the branch. | Pass 1 P-G: k = 1→2 gave ×388 measured against ×205 modelled (1.89), and k = 2→3 gave ×110 against ×66 (1.67). Both are under 2. The estimate (≈ 2 × 112 h) is far above the 2 CPU-h budget, so the branch is unaffected. Two remarks: the ratio was measured on T_{2×1}, not T_{2×2}, and the "else compute" branch has no wall-clock limit. | confirmed |
| Source row 43 (TV arXiv) | Licence: "arXiv.org perpetual non-exclusive licence (arXiv abstract page, read)". | The abstract page shows another licence. | `abs-license` → `licenses/nonexclusive-distrib/1.0/`. v5 is dated 2013-06-24. | confirmed |
| Source row 44 (Müger arXiv) | Licence: "arXiv.org perpetual non-exclusive licence (abstract page, read)". | The abstract page shows another licence. | `abs-license` → **`licenses/assumed-1991-2003/`** (the licence arXiv assumes for submissions before 2004), not `nonexclusive-distrib/1.0`. The row also carries the same text in `knowledge/K-20261108T235900Z-…` row 44. | **falsified** |
| Source row 45 (Vidal arXiv) | Licence: "arXiv.org perpetual non-exclusive licence (abstract page, read)"; version v1. | The abstract page shows another licence or version. | `abs-license` → **`creativecommons.org/licenses/by/4.0/`** (CC BY 4.0). The current version is **v2** (2022-01-20, "published version"), which carries the journal-ref the row relies on. C-165's source also says "v1". | **falsified** |
| Source row 46 (doi.org) | doi.org was reachable on 2026-11-20 (HTTP 302) and blocked on 2026-11-08. | doi.org does not answer. | Q-A on 2026-11-25: 302 for four DOIs. The remark under D-106 applies (redirect only; metadata goes through blocked Crossref). | confirmed |

### Falsified items in pass 2: evidence and consequences

The 4.7.4 IDs (L-, K- and amendment D-) are left for the planner to assign. None of these six items is load-bearing for a
result, a statement's evidence class or an external action. All of them are documentation or provenance defects of Low severity.

**P2-F1. D-109 (amended) omits the STATEMENTS replacement and contradicts itself.**
* **Evidence:** `git diff cd9d7af -- math/STATEMENTS.md` removes "Topological order: M-001, … M-007. No cycles." and adds the
  regenerated line. D-129 rewrote the sentence that recorded this exception, and the new text says "every other change appends".
  The paragraph's first sentence still says the files are changed "only by appending".
* **Consequence:** D-109 now misstates a frozen-file change again. This is a recurrence of the pass-1 F-3 pattern and of lesson
  `L-20261120T120100Z-record-claims-not-matching-edits`.
* **Correction:** add "STATEMENTS' topological-order line was replaced (regenerated)" to the list of in-place edits, and change
  "only by appending" to "by appending, except the in-place edits listed below".

**P2-F2. A-114 (corrected) states the eigenvalue tolerance of the existing tests as 1e-10. It is 1e-9.**
* **Evidence:** `tests/test_projectors.py` l.44, 46, 75 and `tests/test_exploration.py` l.24 use 1e-9. NOTATION l.37 restricts
  τ_num to matrix entries, and l.35 uses 1e-9 for multiplicities.
* **Consequence:** low. Nothing implements A-114; it is descriptive. A Methods sentence copied from it would misstate the earlier
  regime.
* **Correction:** use the wording "τ_num = 1e-10 absolute on matrix entries; eigenvalue equalities 1e-9 absolute in the earlier
  tests and for gap multiplicities, 1e-10 (T-204, T-212, T-130) and 1e-12 (T-203) in this run's tests; 1e-9 absolute between
  result files (D-118)".

**P2-F3. The `accessed` dates of C-164 and C-165 are wrong, and the error has spread to two knowledge items.**
* **Evidence:** `research/claims.json` records 2026-11-08 for sources that were first readable and read on 2026-11-20. The
  builder's constant `A` causes this, and `claims_to_knowledge` carries the date into K-…230244Z and K-…230245Z.
* **Consequence:** the provenance in the store would state that arXiv was read on a day D-106 records it as blocked. The Appendix B
  `source.accessed` field is wrong in two items bound for the shared store.
* **Correction:** give `s()` an `accessed` override, set it to 2026-11-20 for these three sources, and regenerate claims.json and
  the two K-items.

**P2-F4. R-229 names a control (D-125 result-pivot, S-106 "On failure") that does not cover its risk.**
* **Evidence:** D-125's rule and S-106 "On failure" are scoped to SP-03 values (z, gap, multiplicity). The T-130 `tv`/`tv_dc` bounds
  at k = 13 are not SP-03 values.
* **Consequence:** low. Convention 7 still forces a halt with a TEST_CHALLENGE, so no edit-to-pass path exists. But the register
  points the implementer to the wrong rule.
* **Correction:** cite convention 7 (PLAN l.32–34) and 2E.4 in R-229. Optionally adopt pass 1's mitigation: probe k = 13 before
  the S-106 production run and record it under `research/spikes/sp07_gauge/`.

**P2-F5 and P2-F6. Source rows 44 and 45 record a licence that is not the one on the abstract page.**
* **Evidence:** the Müger page shows `assumed-1991-2003`, and the Vidal page shows CC BY 4.0. Both rows say "arXiv.org perpetual
  non-exclusive licence (abstract page, read)". Row 45 and C-165 also give v1, while the page now serves v2.
* **Consequence:** low for use, because the permitted use "quote briefly with attribution" holds under both licences. But the
  register asserts that the pages were read when they were not read fully. This is a **recurrence** of lesson
  `L-20261109T000500Z-register-licence-and-identity-not-fully-read` (Medium; its prevention rule is "read the whole terms page
  before writing a licence cell").
* **Correction:**
  * Fix the licence cells (and the row 45 version) in `research/SOURCES.md` and in the source-register knowledge item.
  * Re-run `tools/check_source_register.py`.
  * Record the recurrence: increment `occurrences` or add a lesson with `recurrence_of`.

### Further observations (no verdict; for the amendment)

1. **The risk table is broken.** `premortem/RISK_REGISTER.md` has a blank line (l.87) between R-212 and R-220. In Markdown this
   ends the table, so R-220..R-230 render as headerless text rather than register rows. Delete the blank line. No tool parses the
   file, so only rendering and human reading are affected.
2. **Stale text remains elsewhere.** D-106, D-113, C-143 ("arXiv unreachable … theorem number NOT pinned"), R-104 and R-106
   ("arXiv unreachable") and G-R05 ("Verify … else remove") keep the superseded premise without a pointer to D-129. D-129 appends
   the correction, as D-108 and D-109 style requires, but a reader of those paragraphs alone gets the old premise. Add
   "(superseded in part by D-129)" pointers.
3. **doi.org reachability is narrower than "DOI checks can run".** As the D-106 row notes, content negotiation goes through
   api.crossref.org. S-103 action 5 will therefore drop the KR89 `doi` field even though the DOI resolves (302 to
   worldscientific.com). If keeping a correct DOI matters, compare the redirect target with the publisher's KR89 page instead.
   Otherwise accept the drop.
4. **Pass 3.** None of the pass-2 falsified items is load-bearing (4.7.7 triggers a re-audit only for load-bearing falsified items),
   so pass 3 is not required by the protocol. The corrections above are register and wording fixes. If they are applied through a
   further D-### amendment, a cold read of the changed paragraphs is enough. Pass 3 (the last) remains available if the planner
   chooses.

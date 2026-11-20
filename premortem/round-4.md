# Pre-mortem round 4 (protocol Phase 4)

Run `v1tn-20261108T210247Z`, branch `gen-20261108T210247Z-v1-tn-gap-correction` at `21238fe` (clean tree).
Conducted by a fresh-context Opus agent that did not author the plan and did not run rounds 1–3. Read:
`HANDOFF.md`, `plan/PROFILE.md`, `plan/PLAN.md` (all steps and conventions), `plan/DECISIONS.md` (D-104, D-110..D-128),
`plan/GATES.md`, `plan/ENVIRONMENT.md`, protocol Global Rules and Phase 4, `research/GAP_REGISTER.md`,
`research/claims.json` (every `single-source`, `inferred`, `corroborated` claim), `research/PRIOR_KNOWLEDGE.md`
(checklist), `math/STATEMENTS.md`, `math/EVIDENCE_LOG.md`, `manuscript/OUTLINE.md`, `manuscript/CHECKLIST.md`,
`manuscript/main.tex` (title, abstract, availability, AI section), `manuscript/preamble.tex`, `figures/SPEC.md`,
frozen tests `tests/test_{edgeflip,results_v2,manuscript_v2,release,security,provenance_ops,v1_gaps}.py`,
`conftest.py`, the stubs in `src/tvtorus/edgeflip.py`, `src/tvtorus/provenance.py`, `Makefile`, `pyproject.toml`,
`.gitattributes`, `.gitignore`, both locks, `release/zenodo_metadata.json`, `CITATION.cff`,
`premortem/RISK_REGISTER.md`, `premortem/round-1.md`..`round-3.md`.

Nothing in the repository was changed except this file and rows R-180.. of `premortem/RISK_REGISTER.md`.
Read-only probes (Appendix A) used `.venv` (CPython 3.11.18), `curl` through the session proxy and the GitHub MCP
read tools.

---

## 0. Check of the round-3 mitigations (and earlier) against the files now

`sha256sum -c tests/FROZEN_MANIFEST.sha256`: every line OK. Red phase (probe A6): 196 failed, 14 passed, as
documented in `tests/red_phase_report_v2.txt`.

| Risk | Mitigation recorded | In the files? | Closes the risk? |
|---|---|---|---|
| R-160 | abstract math rule (S-112 a1), fail-closed converter (S-114 a3b), T-153 forbids `^`/`_` and checks each abstract macro value, G-002 Q6 side-by-side | Yes (PLAN l.305, l.409; `test_T153_deposit_text`; GATES Q6) | Yes. T-153's macro check is consistent with the rule: only plain-text macros (integers, lists, "14 and 16") can stand outside math, and every sci-notation macro would need math (and could not pass T-153, which forbids `\`); the rule and the test agree |
| R-161 | T-130 checks `tv_dc` to k = 13 | Yes | Yes (commutators ≤ TAU_NUM, rank, dims < ker_dim); exact dims at 12, 13 come from data, as E5 prints them from the file |
| R-162 | full-lock audit at S-113 a1b | Yes; command verified (probe A1: runs, exit 1) | **Detection yes, timing no**: the audit finds 59 advisories *today* and runs only after every result exists → **R-182** |
| R-163 | GATES Q4 / "Tag and merge" name commit A | Yes | Yes |
| R-164 | `research/PRIOR_KNOWLEDGE.md export-ignore`; `plan/reference` kept as public Apache-2.0 | Yes (S-114 a3b; GATES Q8); `qualitycoding/skills` LICENSE is Apache-2.0 (probe A7) | Yes; residue: `.checkpoints/state.json` lists private lesson slugs (Low, R-190) |
| R-165 | T-151 asserts `cc-by-4.0` | Yes for `zenodo_metadata.json` | **Partly**: the notice metadata (`release/tn_notice.json`) is still unchecked although R-165 named it → R-188 (Low) |
| R-166 | SPEC F-004 D_c only; STATEMENTS M-015 | Yes | Yes |
| R-167 | licence sentence in the description | Yes (S-114 a3b) | Yes |
| R-168 | S-109 a1b commit before run | Yes | Yes |
| R-169 | stale wording | GATES Q9, STATEMENTS, `stale_phrases.txt` fixed | **Partly**: C-151 token sentence, D-123 "≈ 13 min", S-106 a2 "< 30 min", CHECKLIST CK-17/CK-19 (GitHub release) remain → R-190 (Low) |
| R-170 | C-143, C-144 heuristic | Yes | Yes |
| R-120..R-158 | as recorded in rounds 1–3 | Spot-checked: D_c docstring, T-202/T-229/T-230, T-137 archive branch, T-156, P_min cache, σ_max residual, `release/src_manifest.json` step, export-ignore lines, a7 commit-then-archive | Yes |

Concept DOI and licence of the v1 record re-checked live (probe A2): conceptdoi `10.5281/zenodo.20395772`,
licence `cc-by-4.0`, resource type **preprint**, creators `G.H.S.C. Research`; the note's record: concept
`20524251`, `isSupplementTo` 20395773. Codeberg `main` is still `3d5890d` (probe A3). T-130's legacy-gauge
residual bound (≥ 0.2) holds at k = 11..13 because σ_max ≥ the max entry (0.89–0.92, round-1 P1).

---

## 1. Simulation

### 1a. Incident report — software (6 months after release, 2027-05)

**Summary.** The paper, archive and Zenodo record are public. Two weeks before G-002 the run stalled for four days
at S-113; after release a reader found that the record's archive is not the one hashed in `GATE-G-002.md`, and a
security scanner flags the archive's lock. Nothing deviated from the plan.

**Timeline.**
1. *S-102 → S-112.* Every commit is pushed (convention 2) and every push runs both CI jobs
   (`on: [push, …]`, no concurrency group). The repository is private and user-owned (probe A4); private runs are
   billed against the account's monthly minutes. Around S-REVIEW the account's minutes run out: new runs are
   created but their jobs never start. The runs are not "absent" (the D-124 fallback trigger) and not green
   (S-113 Done-when). The implementer writes `BLOCKED.md` (R-185).
2. *S-113.* After the minutes reset, the `network` job is red: a new advisory was published for a package that
   `pip-audit -r requirements.lock` resolves to its current version (T-062). D-125 says "upgrade the pin if every
   frozen test stays green, else record a risk at G-002"; S-113's Done-when still requires "both jobs green", and
   its On-failure says "fix the cause (never the workflow's strictness)". Neither branch completes the step →
   `BLOCKED.md` again (R-181). (The same happens if the owner pushes a README notice to the Codeberg legacy
   repository: T-120 fails, D-104 says "record and keep the pinned bundle", S-113 says "green".)
3. *S-113 a1b.* The full-lock audit reports 59 advisories in pillow 12.3.0, filelock 4.0.1, certifi 2026.7.22
   and msgpack 1.2.2 (probe A1 shows they are present today). Following D-125 the implementer upgrades the four
   pins, re-runs `make venv` and `make test` (green: T-050 builds fresh provenance), and continues. Every
   `results/*.json` still records `env_lock_sha256 = c80431…` and `env_matches_lock: true` for a lock that is no
   longer shipped; T-132 reads the stored flag and passes; no test compares the results' lock hash with the
   shipped lock (R-182).
4. *G-002 / deposit.* The human reserves the DOI, the implementer finishes S-114 a7 (commit A, zip, re-test,
   hashes in `GATE-G-002.md`). The human then fills the Zenodo form by hand from `release/zenodo_metadata.json`:
   the description field is a rich-text editor and the file holds HTML, so the record first shows literal
   `<p>` tags (fixed by re-typing); "Resource type" is set to *Journal article* because D-115 says
   `publication_type: article` (R-183). The human uploads `main.pdf` and `tvtorus-repro-v0.2.0.zip` from the
   download folder, where the a4 archive (built before the DOI was filled) has the same name as the final one.
   S-114 a8's verification fetches `https://zenodo.org/api/records/<id>`, sees that the record exists and is
   published, and records success (R-180).
5. *Month 3.* A reader unpacks the deposited zip: `manuscript/generated/values.tex` still says "(version DOI not
   assigned …)" and its `make test-release` fails T-152. Zenodo files cannot be replaced after publication; the
   fix is a v3 with a new DOI, and the wrong v2 stays citable.

**Root causes.** The deposit is the plan's only irreversible action, yet its post-condition is the record's
existence, not its content. CI completion criteria were written for a world where every red network test is
fixable by the implementer. The audit of the shipped lock was placed after the results instead of at environment
setup (lesson L-20261009T140003Z recurs). CI cost on a private repository was never estimated.

### 1b. Incident report — math / computational / publication (12 months after deposit, 2027-11)

**Summary.** The combined correction was submitted to an overlay journal for mathematical physics after deposit.
No mathematical statement was found false; the referees accept E1–E7. The editor asks for a minor revision
on wording about the note's Table 1, on the record's resource type, and on the provenance of the dependency lock.
One record correction (metadata edit) and one archive v3 were needed.

### 1c. Simulated referee report 1 (mathematical physics, TQFT / lattice models)

| # | Finding | Severity |
|---|---|---|
| R1.1 | E6 and the abstract say the note's Table 1 rows for k < 16 "are not produced by its code". What the authors show is that the published script, run with `k_val` changed and nothing else, does not reproduce them, and that the printed zero-mode column equals 2(k+1) exactly. "Not produced by" asserts how the numbers were made; restate as "not reproduced by". | minor (wording, R-186) |
| R1.2 | The gauge-invariance check of the D_c intersection dimension covers k ≤ 10 (1024-element parity family) and k ≤ 3 exhaustively; E5 prints k ≤ 13. The sentence in E5 is accurate as written; please keep the range explicit in the figure caption too. | remark |
| R1.3 | M-011 has a written proof but appears as an Observation because the 6j orthogonality relation is "not cited with a locator". For a textbook identity this reads oddly; cite any standard source you have read or present the proof as a Remark. | minor (unchanged from R-138) |
| R1.4 | The TV-sector kernel counts in the D_c convention (1,3,1,4,1,4,1,4,1,7,1,4,2) suggest commutant structure; "not investigated" is acceptable for a correction. | remark (R-127) |

Recommendation: minor revision.

### 1d. Simulated referee report 2 (reproducibility and record hygiene)

| # | Finding | Severity |
|---|---|---|
| R2.1 | The deposited zip is not the archive described in the record: its `values.tex` has a DOI placeholder and its own release test fails; the record page's md5 for the zip differs from the one in the authors' gate log. The authors' "verification" only checked that the record existed. | major (record) |
| R2.2 | Every result file records `env_lock_sha256 = c80431…`, but the archive's `requirements.full.lock` hashes differently (pillow 13.0.0 etc.). Which environment produced the results? | minor |
| R2.3 | The DataCite resource type is *JournalArticle* although the text says the work was not peer reviewed; v1 was a preprint. | minor |
| R2.4 | The record of the technical note (10.5281/zenodo.20524252) carries no notice and no link to this correction; readers of that record cannot find it. | minor (authors' choice) |

Recommendation: major revision of the record (R2.1); the paper itself is acceptable.

### 1e. Editor's decision letter

Dear authors, the referees accept the mathematical content. Before acceptance: (i) the deposited archive must be
the one your release tests passed on — please deposit a corrected version and explain the discrepancy (R2.1);
(ii) align the dependency lock with the results' provenance or state which lock produced them (R2.2); (iii) set
the record's resource type to preprint (R2.3) and reword the Table 1 statement (R1.1). **Decision: major
revision (record), minor revision (paper).**

---

## 2. Lens-by-lens findings (IDs as in `premortem/RISK_REGISTER.md`)

### 2.1 Technical correctness
- **R-184 (Medium)** — S-114 a1 copies `deposit_title.txt` / `deposit_description.html` into
  `release/zenodo_metadata.json`; S-114 a7 regenerates the deposit text (DOI fill, `Q6=<corrections>`,
  `Q7=public`) but never re-runs a1. T-153 compares the metadata **title** with the file, not the description, so
  a stale `metadata.description` passes every release test, and D-115 tells the human to take the metadata from
  that file.
- Stubs, D-120 and T-130/T-131/T-137 are mutually consistent; `count_kernel`'s documented edge cases match the
  tests; `three_point_continuum`'s α grid stays inside binary64 range for V up to 288000 (|α| ≤ 50 → ≤ 1e273).
  `ker_dim_from_H` (eigenvalues < 1e-8) and the SVD count (σ < 1e-8 ⇔ λ < 5e-17, since SᵀS = 2H for involutions)
  agree because the smallest nonzero eigenvalue is ≥ 6.8e-3 (SP-03).

### 2.2 Dependency and supply-chain drift
- **R-182 (Medium, likelihood H)** — the shipped `requirements.full.lock` has 59 known vulnerabilities now
  (probe A1: pillow 12.3.0 ×42, filelock 4.0.1 ×14, certifi 2026.7.22, msgpack 1.2.2; fixed versions 13.0.0,
  4.2.1, 2026.10.18, 1.2.3 exist with cp311/py3 wheels, probe A5), while T-062's audit of `requirements.lock` is
  clean. The plan audits the shipped lock only at S-113 a1b, after S-108 has produced every result. D-125's
  upgrade branch then leaves every result's `env_lock_sha256` pointing at a lock that is not shipped; T-132 passes
  on the stored flag, T-050 on fresh provenance, and nothing compares the two. Recurrence of lesson #40
  (L-20261009T140003Z, Medium: "run pip-audit on the final lock before treating the environment as done").
- **R-181 (High)** — see §3.

### 2.3 Invalid research assumptions
| Claim | Verdict | Risk |
|---|---|---|
| C-150 (corroborated) | concept DOIs re-checked live (probe A2) | — |
| C-151 (single-source) | "the deposit token is an implementer credential" still contradicts D-115 | R-190 (Low) |
| C-143, C-144 | heuristic, not cited in the paper unread | — |
| C-122, C-123, C-124, C-152, C-153, C-160 | unchanged; wording safe | R-127, R-106 stand |
| Unstated: the human can enter metadata and upload the right files without a content check | not supported by any control | R-180 |
| Unstated: CI minutes are unlimited for this repository | repository is private and user-owned (probe A4); no estimate in the plan | R-185 |

### 2.4 Implementer misinterpretation
- **R-181 (High)** — S-113 Done-when vs D-104/D-125 (§3).
- **R-184 (Medium)** — a7 does not re-run a1.
- **R-187 (Low)** — abstract budget: T-086 counts LaTeX source (≤ 1920 characters). The current abstract is
  1392 characters; wrapping its eight math expressions as R-160 requires adds ≈ 215, and the OUTLINE's
  technical-note content (DOI, z(16) = 34 = 2(k+1) at k = 14, 16 only, three non-commuting involutions, Table 1
  rows) ≈ 350 more → ≈ 1960. The implementer must cut existing text with no stated priority.

### 2.5 Integrity (Rule 9)
- **R-180 (High)** — the deposited files and record metadata are never compared with what the release tests ran
  on (§3).
- **R-186 (Medium)** — "not produced by its code" (OUTLINE abstract and E6 rows, GATES G-001 Q1 "not reproduced"
  is fine) asserts more than the evidence (a re-run of the published script with one textual change); lesson
  #4 (L-20261009T193611Z, High: use only the verb the evidence allows). A referee objection, not a false
  statement.

### 2.6 Past lessons
| Lesson | Gap now | Risk |
|---|---|---|
| #5 L-20261009T193608Z (external-state sentences need a command output) | "verify via API" checks existence, not content | R-180 |
| #40 L-20261009T140003Z, #42 L-20261009T123010Z (audit the final lock at setup) | full-lock audit after results | R-182 |
| #4 L-20261009T193611Z (verb per evidence) | "not produced by its code" | R-186 |
| #13 L-20261107T201002Z (stale wording) | C-151, D-123, S-106, CK-17, CK-19 | R-190 |
| #62 L-20261107T201005Z, R-134 class | private lesson slugs in `.checkpoints/state.json` ship | R-190 |
All other checklist items: applied or N/A as recorded in rounds 1–3.

### 2.7 Scale and performance
No new risk. S-106 ≈ 50 min detached; S-108 explore_x001 6.5 GB ≤ 60 % of 16 GB.

### 2.8 Security
- Workflow has no `permissions:` block; on a user-owned repository the default `GITHUB_TOKEN` may be read/write
  while the job installs unhashed pins from PyPI (`requirements.full.lock` has no hashes). Folded into R-185's
  mitigation (`permissions: contents: read`).
- R-182 (advisories in shipped pins; the code is an offline numerical library and pillow only writes PDFs, so
  exposure is low).
- T-061 archive mode also scans the checked-out `legacy/` tree: probe A8 finds no secret pattern there.

### 2.9 Operational realities
- **R-180**, **R-185**.
- **R-191 (Low)** — the note's record stays unflagged unless the human answers `deposit-notice`; no default or
  recommendation, and the metadata-only edit route (add `isReferencedBy` <paper DOI> to 20524252 without a new
  version) is not offered.

### 2.10 CI platform coverage
- **R-185 (Medium)** — CI minutes/quota and concurrency on a private repository (§2.9); the matrix itself
  (ubuntu-24.04, waivers in D-124) is unchanged. The GitHub MCP read tool reaches the Actions API (probe A4: zero
  runs so far); `gh api …/actions` is refused by the session proxy, so steps must keep using the MCP tools.

### 2.11 Mathematical correctness (conventions, hypotheses, edge cases)
No new risk. Re-checked: D_c F_a D_c = F_a and D_c F_b D_c = F_b hold exactly because D_c depends only on c and
F_a, F_b keep c; `tv_overlap`'s D_c definition (`(-1)**(c // 2)`, twice-spin) equals (−1)^{⌊j_c⌋}; M-017's ratio
bounds; "edges in the same ratios" (E = 3V on a torus triangulation); z(k) = 2(k+1) exactly at k ∈ {14, 16} in
the SP-03 fixture; the note's own-table OLS (probe A9: β = 1.8731, SE 0.1190, R² = 0.9880, γ = 1.4366, SE(γ) =
0.0595 — matches OUTLINE E6 and M-009).

### 2.12 Numerical validity
No new risk (see 2.1).

### 2.13 Reproducibility
R-180 (deposited zip ≠ tested zip), R-182 (results' lock ≠ shipped lock).

### 2.14 Compute budget
Unchanged; the D-125 re-run after a late change is ≈ 2 CPU-h, within A-115.

### 2.15 Novelty and prior art
No new risk (R-127, C-160 unchanged).

### 2.16 Rigour as perceived by referees
R-186; R-138 residue (M-011 as Observation) unchanged at Medium.

### 2.17 Presentation
R-187 (abstract budget), R-190.

### 2.18 Venue policy (licensing, data availability, AI disclosure, record metadata)
- **R-183 (Medium)** — D-115 sets `publication_type: "article"` (Zenodo "Journal article", DataCite
  `JournalArticle`) for a non-peer-reviewed correction whose earlier version is a preprint (probe A2). A misstated
  publication status in the scholarly record, beside a text that says the reviews were AI-simulated.
- **R-188 (Low)** — notice metadata licence and relations unchecked.
- **R-189 (Low)** — creator spelled "G. H. S. C. Research" (T-151, CITATION.cff) while both existing records use
  "G.H.S.C. Research"; the new version would list a differently spelled creator.
- AI disclosure: T-148/T-153 require "Claude" and "not peer review"; the current AI section says "do not
  constitute peer review", which S-112 a5 must rewrite (it is listed there; T-148 enforces it).

### 2.19 Archive completeness
R-180 (the archive actually deposited is unverified). Excluded store texts: R-164 closed; residue in R-190.

---

## 3. Mitigations for the High risks (proposed; apply through the plan, then the 3.6 cold read)

**R-180 (High) — the irreversible deposit has an existence-only post-condition.**
Evidence: PLAN S-114 a8: "verify via `https://zenodo.org/api/records/<id>` (or record the human's confirmation
verbatim)"; GATES "Uploads": "the human uploads exactly the PDF and archive whose sha256 values S-114 action 7
records" — an instruction without a check. The API exposes `files[].checksum` as `md5:<hex>` (T-121 uses it) and
every metadata field, so a content check is cheap. The a4 archive and the a7 archive have the same file name.
Published Zenodo files cannot be replaced (a fix costs a new version and DOI); metadata can be edited.
1. `plan/PLAN.md` S-114 a4: build the first archive as `dist/tvtorus-repro-v0.2.0-predoi.zip` (the final name is
   used only in a7; a4b unzips `../tvtorus-repro-v0.2.0-predoi.zip`), so the pre-DOI archive cannot be uploaded
   by mistake.
2. `plan/PLAN.md` S-114 a7, after the hash check, append: "Record in `GATE-G-002.md` for both files the byte size
   (`stat -c %s`) and md5 (`md5sum`) next to the sha256."
3. `plan/GATES.md` "Uploads", append: "Before pressing Publish the human compares the file names and sizes shown
   in the Zenodo draft with `GATE-G-002.md`. The description is entered in the editor's source/HTML mode, or
   from the plain-text form the bundle shows."
4. `plan/PLAN.md` S-114 a8, replace the verification sentence by: "After publication run
   `.venv/bin/python tools/verify_zenodo_record.py <id>` (new, written in this action, committed before use): it
   fetches `https://zenodo.org/api/records/<id>` and asserts files = {`main.pdf`-name: `md5:<md5 of
   manuscript/main.pdf>`, `tvtorus-repro-v0.2.0.zip`: `md5:<md5 of dist/…zip>`}; `metadata.title` =
   `release/deposit_title.txt`; HTML-stripped, whitespace-normalised description = the same transform of
   `release/deposit_description.html`; `metadata.license.id` = `cc-by-4.0`; `metadata.version` = `v2`;
   resource type as D-115; `related_identifiers` ⊇ D-115's; `conceptdoi` = `10.5281/zenodo.20395772`. It exits
   non-zero naming each mismatch; output to tracked `logs/S-114-zenodo-verify.txt`. A metadata mismatch → the
   human edits the record (G-002 `revise`); a file mismatch → stop, record it in `GATE-G-002.md` and ask the human
   whether to publish a corrected version. If zenodo.org is unreachable, the human's confirmation must quote the
   md5 values and title shown on the record page, and the implementer compares those." Same for the notice on
   `deposit-notice`.

**R-181 (High) — S-113/S-114 cannot complete when a network test fails for an external reason the plan already
handles elsewhere.**
Evidence: S-113 Done-when "both jobs green for HEAD"; On-failure "fix the cause (never the workflow's
strictness)"; D-104 (T-120 moved head → record, keep bundle, add a sentence); D-125 pip-audit rule ("else record
a risk at G-002"); S-114 a5 and a7 "wait for CI" reuse S-113 action 1. T-062 resolves transitive dependencies to
current versions, so a new advisory turns the `network` job red without any change in the repository; the
Codeberg owner is the paper's author and may update `main`.
1. `plan/PLAN.md` S-113 Done-when, replace by: "job `test` green for HEAD; job `network` green, **or** every
   failing test in it is one of: T-120 with a D-104 entry in `DEVIATIONS.md` and the paper sentence D-104
   requires; T-062 with the D-125 pip-audit record (upgrade attempted and its test result, or the risk entry for
   G-002); T-083/T-121 failing on an unreachable host or a changed external record, recorded with the failure line.
   Each such failure is listed by test ID in `EXECUTION_LOG.md` and in the G-002 bundle. No test is skipped,
   deselected or marked xfail; the workflow is not changed."
2. Same wording in S-114 a5 and a7 ("wait for CI … per S-113 Done-when") and in GATES G-002 bundle ("results of
   T-120/T-121 (network) from CI" → "… and any accepted network failure under S-113's Done-when, with its
   record").

---

## 4. Counts

| Severity | New risks (R-180..R-191) |
|---|---|
| Critical | 0 |
| High | 2 (R-180, R-181) |
| Medium | 5 (R-182, R-183, R-184, R-185, R-186) |
| Low | 5 (R-187, R-188, R-189, R-190, R-191) |
| **Total** | **12** |

Round result: 0 Critical, 2 High → plan hardening (§3), Phase 3.6 cold read, then pre-mortem round 5 (the last
permitted round, 4.5). Neither High needs a frozen-test change: both are plan and gate text plus one new
non-frozen tool, so no unfreeze is required. R-182 (likelihood H) should ride on the same amendment because the
advisories exist now and the fix is cheapest before S-104.

---

## Appendix A. Probes (read-only)

**A1 — audits.** `env PATH=.venv/bin:$PATH pip-audit --strict -r requirements.full.lock --no-deps --disable-pip
--progress-spinner off` → exit 1, "Found 59 known vulnerabilities in 4 packages": pillow 12.3.0 (42, fix
13.0.0), filelock 4.0.1 (14, fix 4.0.9/4.2.1), certifi 2026.7.22 (2, fix 2026.10.18), msgpack 1.2.2 (1, fix
1.2.3). `pip-audit -r requirements.lock` → "No known vulnerabilities found", exit 0. `requirements.full.lock`:
44 lines, no hashes, sha256 `c80431ba…` = every committed result's `env_lock_sha256`.

**A2 — Zenodo API.** 20395773: conceptdoi 10.5281/zenodo.20395772, licence cc-by-4.0, resource type
publication/preprint, creators `G.H.S.C. Research`, files paper.pdf, accompanying_files.tar.gz. 20524252:
conceptdoi 10.5281/zenodo.20524251, version 1.0, licence cc-by-4.0, creators `G.H.S.C. Research`,
`isSupplementTo` 10.5281/zenodo.20395773.

**A3 — Codeberg.** `branches/main` commit `3d5890d0be619a4ccccbb0b7a00733a7fdd3cf28` (T-120 would pass today).

**A4 — GitHub.** `gh api repos/qualitycoding/qg` → visibility private, owner type User, default branch
`gen-20260921T161309Z-tv-spectral-gap-remediation`. `gh api …/actions/permissions` → refused by the session proxy
(403). `mcp__github__actions_list list_workflow_runs` → `total_count: 0` (the MCP route works; no workflow has
ever run).

**A5 — PyPI fixed versions.** pillow 13.0.0 (cp311 manylinux x86_64 wheel, requires ≥ 3.11), filelock 4.2.1
(py3 wheel), certifi 2026.10.18 (py3 wheel), msgpack 1.2.3 (cp311 manylinux x86_64 wheel).

**A6 — red phase.** `pytest -q tests/test_{edgeflip,v1_gaps,results_v2,figures_v2,manuscript_v2,release}.py -m
'not network'` → 196 failed, 14 passed, 2 deselected (21 s); `git status --porcelain` empty afterwards.

**A7 — protocol licence.** `qualitycoding/skills` LICENSE is Apache-2.0 (raw file fetch); `plan/reference/README.md`
records the copy and licence.

**A8 — T-061 archive-mode scan of `legacy/`** with the frozen SECRET_PATTERNS: 0 hits.

**A9 — note's Table 1 OLS** (`tests/fixtures/tn_published.json`): β = 1.87313, SE 0.11901, R² = 0.98803;
γ = (1+β)/2 = 1.43657, SE(γ) = 0.05951.

**A10 — abstract length.** Current abstract source: 1392 characters (T-086 limit 1920 on the whitespace-normalised
source).

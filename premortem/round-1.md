# Pre-mortem round 1 (protocol Phase 4)

Run `v1tn-20261108T210247Z`, branch `gen-20261108T210247Z-v1-tn-gap-correction` at `29256df`. Conducted by a
fresh-context Opus agent that did not author the plan. Read: `HANDOFF.md`, `plan/*.md`,
`research/GAP_REGISTER.md`, `research/claims.json` (all 46 claims; the 7 `single-source` and 2 `inferred` ones
individually), `research/PRIOR_KNOWLEDGE.md` (checklist and per-lesson table) and this run's six lessons,
`math/STATEMENTS.md`, `math/EVIDENCE_LOG.md`, `math/NOTATION.md`, `manuscript/OUTLINE.md`,
`manuscript/CHECKLIST.md`, `manuscript/main.tex`, `manuscript/preamble.tex`, `figures/SPEC.md` (F-003, F-004),
`premortem/RISK_REGISTER.md`, the frozen tests (`tests/test_{edgeflip,v1_gaps,results_v2,figures_v2,
manuscript_v2,release,manuscript,security}.py`, `conftest.py`), the stubs (`src/tvtorus/edgeflip.py`),
`src/tvtorus/cli.py`, `src/tvtorus/provenance.py`, `scripts/make_values.py`, `Makefile`, `.gitattributes`,
`release/zenodo_metadata.json`, `plan/cold-read/pass-5*.md` and the earlier run's `DEVIATIONS.md` (S-011-D1).

Nothing in the repository was changed except this file and the new rows of `premortem/RISK_REGISTER.md`.
Four read-only probes were run; their scripts live outside the repository (session scratchpad) and their full
text and output are reproduced in Appendix A so that they can be re-run:

- **P1** (gauge spike): builds F_a, F_b, F_c exactly as the `flip_operators` docstring specifies (with
  `tvtorus.qgroup.SU2k`, `admissible_basis(minimal_torus(), k)`) and P_min = `cylinder_projector(minimal_torus(), k)`,
  and measures the commutators per x, and after a diagonal ±1 change of basis.
- **P2**: `pdftotext -f 1 -l 1 manuscript/main.pdf -` (the extraction S-114 action 1 prescribes).
- **P3**: a minimal pdfLaTeX document with `\hypersetup{pdftitle={… (k+1)^2}}` (the S-112 action 1 instruction),
  then `pdfinfo` and `pdftotext`.
- **P4**: `gh api repos/qualitycoding/qg --jq '.private,.visibility'`.

---

## 1. Simulation

### 1a. Incident report — software (6 months after release, 2027-05)

**Summary.** The `tvtorus` 0.2.0 package and its Zenodo reproducibility archive are, from the outside, broken.
Nothing was done wrong relative to the plan.

**Timeline.**
1. *Release day.* The human deposits the paper and `dist/tvtorus-repro-v0.2.0.zip`. The DataCite title reads
   "… and the torus ground space has dimension (k+1)2" and the description reads "… has kernel dimension
   (k + 1) (not v1's k+1) …" with a stray "2" one sentence earlier (Section 3, R-121). Indexers (OpenAIRE,
   Google Scholar, ORCID-linked profiles of readers who cite it) copy the garbled metadata.
2. *Week 2.* A reader downloads the archive, runs `make venv legacy test` as the README says. Three
   parametrisations of T-137 fail (`git diff` needs a `.git` directory; the archive has none). The reader reports
   "the frozen suite is red on the published archive" (R-124).
3. *Week 3.* The same reader follows the paper's "accompanying GitHub repository" link: 404, because
   `qualitycoding/qg` is private (probe P4) (R-123). The only code route that works is the Zenodo zip, whose own
   suite is red.
4. *Month 2.* The reader opens `research/addendum_k16.md` and `manuscript/REFEREE-sim.md`, both cited by path in
   the paper: the first was moved to `history/…` by D-101, the second is `export-ignore` in `.gitattributes` and is
   not in the zip at all (R-125).
5. *Month 3.* A Pillow (matplotlib dependency) advisory lands; the CI `network` job (`pip-audit`, T-062) turns
   red on every re-run; the Codeberg owner pushes a README fix to `main` and T-120 fails for good (R-133). No
   maintenance is promised (A-126), so the repository shows a failing CI badge indefinitely.
6. *Month 4.* A reader tampers with nothing but asks why the reproduction checks the legacy script's sha256
   against the file it just ran (T-131/T-203): the integrity check is circular (R-132).

**Root causes.** Release metadata derived from rendered PDF text (S-112 a1, S-114 a1); no archive-mode run of the
suite before deposit; data-availability statement points to a private repository; frozen T-137 has no archive
branch while the earlier T-061 does; network tests pinned to mutable third-party state.

**What would have prevented it.** R-121, R-123, R-124, R-125 mitigations below (a deposit text source of truth with a
frozen release test, an archive-mode test run inside S-114, a G-002 visibility question, a path-existence test).

### 1b. Incident report — math / computational / publication (12 months after deposit, 2027-11)

**Summary.** The combined correction itself needed an erratum. Its central characterisation of the technical
note's operator — "the flips F_x do not commute with the Turaev–Viro projector P_min for 3 ≤ k ≤ 13, and not all
zero modes are TV states (dim(ker H_TN ∩ im P_min) = 3, 1, 4, 1, 3 at k = 2..6)" (E5, Observation 4,
Observation 6, F-004 diamonds) — was shown by a reader to be a **basis-convention artefact**.

**What the reader showed (reproduced in this round, probe P1).** With the matrices exactly as the plan
specifies:

- F_a and F_b commute with P_min *without any change* at every k = 1..10 (max entry 0.000, i.e. ≤ 1e-15);
  only F_c fails (max entry 0.29–0.44). M-013's wording "no F_x commutes with P_min" is therefore false; the frozen
  T-202 and the plan's `tv_overlap` return the **maximum** over x and could not detect this (lesson
  L-20261108T230000Z, "pattern claims computed by code", recurs in a different form).
- With the diagonal sign change D = diag((−1)^{⌊j_c⌋}) (in twice-spin labels: `(-1)**(c//2)`), all three
  D F_x D commute with P_min to ≤ 1.4e-15 for every k = 1..10. P_min itself is computed in the "positive-weight
  gauge" (existing caveat (i) of `main.tex`); F_x in the Racah–Wigner normalisation. The commutator is not
  invariant under such sign changes; the two matrices were compared in different conventions.
- dim(ker H_TN ∩ im P_min) depends on the convention: in the commuting gauge it is 1, 3, 1, 4, 1, **4**, 1, **4**,
  1, **7** for k = 1..10, against the plan's 1, 3, 1, 4, 1, **3**, 1, **3**, 1, **3** in the raw convention.
  The gauge-invariant facts (z(k), gap, multiplicities, F_x² = I, H_TN ⪰ 0, z(16) = 34 ≠ 289, pairwise
  non-commutation of the F_x) survive; the statements about the relation to the TV projector do not.
- Interpretation the paper missed: in a suitable sign convention the single-edge flips (an F-move followed by the
  identification of the flipped triangulation with the original) **preserve the TV state space**, as F-moves
  composed with a homeomorphism should. The note's operator is still not a constraint whose kernel is the TV
  space (its kernel contains non-TV vectors in either convention, and z(k) ≠ (k+1)²), but the paper's Remark
  "has no stated relation to one" and the title clause "the published operators are not Turaev–Viro
  constraints" were read by referees as stronger than the evidence.
- The TV-sector part of the kernel (1, 3, 1, 4, 1, 4, 1, 4, 1, 7) jumps at k = 10, the level of the E6
  exceptional SU(2) modular invariant; a referee pointed to Cappelli–Itzykson–Zuber and asked why the paper
  asserted that no interpretation of z(k) is known (C-124, `inferred`) (R-127).

**Consequences.** Erratum to the correction (Observation 4 and 6, F-004, the E5 Remark, G-T01 wording), a new
Zenodo version, and loss of credibility of a paper whose purpose is to correct a record. Frozen tests T-202
(and the `tv` block of T-130/T-211 values) encoded the artefact, so the suite was green throughout.

**Root cause.** An unexamined research assumption: that F_x (from the note's script) and P_min (from `tvtorus`)
are written in the same basis convention. No claim in `research/claims.json` states it; no spike or review in
this run mentions "gauge" for the F_x/P_min comparison (search of `research/rounds/*.md`, `math/proofs/*.md`,
spike sources: no hit), although the earlier run had already met exactly this ±1-gauge issue for P_T vs tents
(T-036, history `DEVIATIONS.md`).

### 1c. Simulated referee report 1 (mathematical physics, TQFT)

*Manuscript:* "Correction to 'Spectral gap of the Hamiltonian constraint …' and its Edge-Flip technical note:
the published operators are not Turaev–Viro constraints, and the torus ground space has dimension (k+1)²".

Summary: The paper corrects two records. The v1 part (E1–E4, E7) is careful and largely convincing; Lemma 5
(three-point interpolation, M-017) is correct and neat. The Edge-Flip part (E5–E6) has a convention problem
that undermines its main qualitative claim.

| # | Finding | Severity |
|---|---|---|
| R1.1 | Observation 4 states that F_x do not commute with P_min for 3 ≤ k ≤ 13. The labelling basis has a sign freedom per basis vector; P_min is in a positive-weight gauge (your caveat (i)), F_x in the Racah–Wigner one. I find that F_a and F_b commute with P_min as written, and that conjugating by (−1)^{⌊j_c⌋} makes F_c commute too. Please state commutation in a convention-independent way (existence of a diagonal unitary D), or drop the observation. | fatal as stated |
| R1.2 | Observation 6 and the open diamonds of Fig. F-004 report dim(ker H_TN ∩ im P_min); this number is convention-dependent (it changes at k = 6, 8, 10 under the sign change above). Report it in the convention in which the flips preserve im P_min, explain why that convention is natural, and say that it is a choice. | major |
| R1.3 | The Remark (M-016) says the operator "has no stated relation" to the TV model. In the commuting convention the flips are symmetries of the TV state space (F-move plus edge identification); H_TN restricted to im P_min is a sum of projectors onto the −1 eigenspaces of three TV symmetries, and its kernel there is the space of flip-invariant TV states. The title's "not Turaev–Viro constraints" is defensible only in the sense "kernel ≠ TV space"; please say exactly that. | major |
| R1.4 | The TV-sector kernel dimensions jump at k = 10 (E6). Is the flip-invariant subspace of 𝓗_TV(T²) ≅ End(V_k) related to the commutant of the modular (or extended modular) group representation, i.e. the Cappelli–Itzykson–Zuber analysis? Do not assert that nothing is known (if the text does). | minor |
| R1.5 | M-004 is stated in the title as a fact ("has dimension (k+1)²") while the body (per your evidence log) only says "consistent with" a dimension you could not cite with a locator. The fact is standard (TV = RT of the Drinfeld centre; Z(C) ≅ C ⊠ C̄ for modular C); either cite it properly or soften the title. | minor |
| R1.6 | F_x² = I is stated as an Observation for k = 1..20 because the q-6j orthogonality relation is not "cited with a locator". It is textbook (Kirillov–Reshetikhin; Carter–Flath–Saito). Pin it; it is odd to present a standard identity as numerical evidence. | minor |
| R1.7 | Observation 4's "pairwise do not commute" is supported (per the data availability) by a maximum over the three pairs; report each pair. | minor |

Recommendation: major revision.

### 1d. Simulated referee report 2 (computational reproducibility)

| # | Finding | Severity |
|---|---|---|
| R2.1 | The Zenodo record's title says "(k+1)2" and its description says "kernel dimension (k + 1) (not v1's k+1)". For a correction whose point is (k+1)² versus k+1 versus 2(k+1), the record metadata states the withdrawn values. Fix the metadata before anything else. | fatal (record) |
| R2.2 | The archive's `make test` fails (T-137 needs git). The paper says every result is reproducible from the archive. Either make the suite pass on the archive or say which tests need a clone. | major |
| R2.3 | The availability section points to `github.com/qualitycoding/qg`, which returns 404. | major |
| R2.4 | Two archive paths cited in the text do not exist in the archive (`research/addendum_k16.md`, `manuscript/REFEREE-sim.md`). | minor |
| R2.5 | "Re-run at 50 digits" (D-110 / `precision="mp50"`) evaluates only the 6j symbols at 50 digits; the SVD stays in binary64. If the paper says the counts were confirmed at 50 digits, it must say which computation (the planning spike did a full 50-digit SVD for k ≤ 8; the production code does not). | minor |
| R2.6 | `table_edgeflip` and the macros are generated, but Observation 6's intersection dimensions, the "k ≤ 13" ranges and the commutator magnitudes are not in the generated macro list; please confirm none is typed. | minor |
| R2.7 | The legacy-reproduction integrity check hashes the script it has just run; it cannot detect a modified script. Compare against a constant recorded with the pinned commit. | minor |

Recommendation: major revision.

### 1e. Editor's decision letter

Dear authors,

Both referees value the v1 part of the correction. Both identify problems that must be fixed before the record
can stand as a correction: (i) the Edge-Flip analysis compares matrices written in different sign conventions,
so Observations 4 and 6, Fig. F-004's TV-overlap markers and the Remark on the operator's relation to the TV
model must be restated convention-independently (R1.1–R1.3); (ii) the deposit metadata misstates the headline
dimension (R2.1); (iii) the code is not available through the stated route and the archive's own test command
fails (R2.2, R2.3). The remaining points are minor. **Decision: major revision.** A corrected version will be
re-reviewed by the same referees.

---

## 2. Lens-by-lens findings

Severities per Global Rule 4; likelihood L/M/H. IDs refer to the rows added to `premortem/RISK_REGISTER.md`.

### 2.1 Technical correctness
- **R-120 (Critical)** — convention-dependent comparison of F_x with P_min (§1b, probe P1).
- **R-126 (Medium)** — `tv_overlap` and T-201/T-202 aggregate by maximum, so "every pair / no x" wording is
  unsupported; the P_min clause was in fact false (folded into R-120); the pairwise F_x clause is probably true
  but untested per pair.
- **R-132 (Medium)** — `run_legacy_edgeflip`'s `script_sha256` is compared (T-131, T-203) with the sha256 of the
  very file that ran; S-ADVERSARIAL's expected behaviour "a modified `calc-for-k-16.py` → T-131 fails" is false.
- `count_kernel`, `ols_loglog`, `three_point_continuum` interfaces: no defect found; T-110 expected values
  (α = −0.127329, D_inf = 0.465833) and M-017's monotonicity (d/dα ln r = [h(α ln 4) − h(α ln 6)]/α with
  h(t) = t/(eᵗ − 1) decreasing) check out.

### 2.2 Dependency and supply-chain drift
- **R-133 (Medium)** — after release, `pip-audit` (T-062) and the live-state tests T-120 (Codeberg head) and T-121
  (Zenodo file schema) make CI red without any change on our side; A-126 promises no maintenance.
- Pins (Python 3.11.18, numpy 2.4.4, scipy 1.17.1, actions by SHA) are verified in `plan/ENVIRONMENT.md`; no
  further drift risk above Low found. The legacy script runs under the locked numpy/scipy (SP-01).

### 2.3 Invalid research assumptions (every `single-source` and `inferred` claim)

| Claim | Kind / confidence | Load-bearing | Verdict in this round | Risk |
|---|---|---|---|---|
| C-122 (flip of a theta spine changes the triangulation) | mathematical, single-source, Tier 3 search snippet | no | Plausible and standard, but the `cited` class it carries cannot be met by a search snippet (Rule 7: Tier 1 with locator). If E5 cites it, it would cite an unread source (L-20261009T092004Z). Use it as `heuristic` wording only. | R-138 |
| C-123 (F-move = change of basis between two coupling bases) | mathematical, single-source (Tier 3 snippet; CFS95 not opened) | no | True as mathematics, and in fact it undercuts the paper's reading: an F-move composed with the identification of the two triangulations is expected to preserve the TV space — which probe P1 confirms in a suitable convention. The Remark (M-016) must be rewritten. | R-120 |
| C-124 (no closed form or interpretation of z(k) known) | inferred | no | Doubtful: the TV-sector part of the kernel (probe P1, commuting convention) is 1, 3, 1, 4, 1, 4, 1, 4, 1, 7 for k = 1..10, with a jump at k = 10 (E6 modular invariant). Do not state "unknown"; state "not investigated here". | R-127 |
| C-143 (TV = RT(Z(C)), theorem not pinned) | single-source, Tier 2 | yes | Unchanged: D-105 fallback is sound, but the new title asserts the dimension as fact (Rule 7 mismatch). | R-131 |
| C-144 (Balsam; Müger Z(C) ≅ C ⊠ C̄) | inferred, from the AI referee | no (for this run) | The *existing* main.tex already states Z(SU(2)_k) ≅ SU(2)_k ⊠ conj in the X-001 heuristic paragraph without a read source. | R-138 |
| C-151 (Zenodo new-version permissions) | single-source | yes | Already R-105 (human deposits). No new risk. | — |
| C-152 (arXiv AI policy, endorsement) | single-source | no | Fallback venue only; R-106 stands. | — |
| C-153 (Zenodo imposes no template) | single-source (repository file) | no | Acceptable; Zenodo has no template requirement. | — |
| C-160 (no prior study of the edge-flip operator) | novelty, single-source search | no | The operator itself is plausibly unstudied, but its TV-sector kernel is plausibly the known flip/modular-invariant commutant (see C-124). The paper claims no novelty, so only the wording risk remains. | R-127 |

**Unstated assumption found (load-bearing):** that F_x and P_min share one basis convention. Not in any claim;
falsified by probe P1 (R-120).

### 2.4 Implementer misinterpretation (R-113 re-read of S-108, S-111, S-112)
The three post-pass-5 amendments were re-read literally:

1. **`pdftitle` (S-112 a1, consumed by S-114 a1) — not confirmed; it fails when executed literally.** The
   instruction "`(k+1)^2` written `(k+1)^2`" inside `\hypersetup{pdftitle=…}` produces hyperref's warning "Token
   not allowed in a PDF string" and the `^` is dropped: `pdfinfo` Title = "… has dimension (k+1)2" (probe P3).
   T-081 does not look for that warning. S-114 a1 then copies this string into `metadata.title`. → **R-121
   (Critical)**. The same S-114 action builds the description from `pdftotext`, which on the current PDF yields
   "… Hmin = I − PTmin on the / 2 / minimal one-vertex torus triangulation has kernel dimension (k + 1) (not v1's
   k+1) …" (probe P2): the headline (k+1)² becomes (k+1). The boundary rule "line before the first section
   heading" is also ambiguous (pdftotext emits "1" and "Introduction" on separate lines).
2. **`\valGaugeMaxResidual` (S-111 a2) — confirmed with one Low residue.** Owner, source file, format and the
   `computed: false` text are now explicit. `_sci` output (`…\times 10^{…}`) needs math mode while D-128's sentence
   is written as running text; a build failure would be visible (T-080), so Low (R-136).
3. **Memory multiplier (S-108 a4) — confirmed with one Low residue.** Explicit and decidable. The 4.3 GB figure is
   the anon-RSS at the moment the earlier first attempt was OOM-killed under contention (history `DEVIATIONS.md`
   S-011-D1), i.e. a lower bound on the peak, not the measured peak of the successful run (R-135, Low; a 15 GB
   container has margin, and a kill is visible).

Other misinterpretation risks found while re-reading:
- **R-122 (High)** — S-104 a2 (≈ 10 min), S-106 a2 (≈ 20–30 min, single atomic write, no per-k cache by D-120)
  and S-108 a4 (explore_x001 ≈ 25 min from scratch; edgeflip again) are written as foreground commands; the
  agent's foreground call limit is 600 s. The plan gives no rule for detached runs, polling, or resumption of
  the new task. The planner's own lesson L-20261108T220000Z (recorded in this run) and store lesson
  L-20261009T192617Z would recur.
- S-108 action 4 versus D-125's "`src/` changes after S-108" rule: the re-run list omits rebuilding the tracked
  `manuscript/main.pdf`; harmless if G-002 is `deposit` (S-114 a7 rebuilds), stale if `hold` (Low; noted, no row).

### 2.5 Integrity (Rule 9)
- **R-130 (Medium)** — numbers the paper needs but D-121 does not generate (intersection dimensions of
  Observation 6, commutator magnitudes, the `k ≤ 13`/`k ≤ 20` ranges as results, the multiplicity pattern);
  S-112 a2 says "every number via a D-121 macro", T-085 only scans `%BEGIN-RESULTS…%END-RESULTS` and the
  Supplemental Material is after `%END-RESULTS`.
- **R-121** also has an integrity face: the deposit description would present a number (k+1) that no result
  supports.
- No fabrication or cherry-picking path found; all table values are generated from `results/` and fixtures.

### 2.6 Past lessons (every lesson in `research/PRIOR_KNOWLEDGE.md` and this run's `lessons/`)
All 68 checklist items and every row of the per-lesson table were read. The table's applications or N/A
justifications hold, except for the following, where the plan would let the recorded mistake recur:

| Lesson | Severity | Gap | Risk |
|---|---|---|---|
| L-20261108T220000Z (this run) / L-20261009T192617Z | Medium | Production runs > 600 s with no slicing or detached-run rule; the new task has no per-k output | R-122 |
| L-20261108T230000Z (this run) "compute every only/never/for-all claim with code" | High | "No F_x commutes with P_min" was read from a maximum over x; false | R-120, R-126 |
| L-20261009T193608Z "every sentence asserting an external state must cite a command output" | High | Availability section asserts a GitHub location that is private (probe P4) | R-123 |
| L-20261009T193607Z "debug text leaked into published PDF" (intent: validate generated published text) | High | Deposit title/description are not validated text; garbled metadata | R-121 |
| L-20261009T193611Z "wording per evidence class" | High | Title asserts M-004 (numerically-supported, fallback wording) and an interpretive claim as fact | R-131 |
| L-20261009T193609Z "safe-direction rounding + a unit test" | Medium | `_sci` has no round-down mode for `\valEfMinSeparation`; no unit test for the new bound macros | R-129 |
| L-20261009T193610Z "never type a number" | Medium | Numbers outside D-121 have no owner | R-130 |
| L-20261009T092004Z "never cite unread sources" | Medium | C-122/C-123 snippets and C-144 (Müger) | R-138 |
| L-20261015T090000Z / L-20261107T201005Z (publication of repository content; ask what is public) | High / Low | `git archive HEAD` publishes `research/prior-lessons/` (texts from the private Lessons store, naming other private projects), `history/`, `lessons/`, `knowledge/`; not an explicit G-002 question | R-134 |
| L-20261107T201002Z "stale wording after amendments" | Medium | OUTLINE back-matter row still says "Codeberg mirror"; STATEMENTS says "review pending" for M-012/M-017 while EVIDENCE_LOG says accepted | R-137 |
| L-20261009T193613Z "memory pre-flight" | Medium | Pre-flight figure is a lower bound (see 2.4) | R-135 |

The Critical lesson L-20261106T010000Z (blind audio references) is correctly N/A. All other lessons: applied as
stated or correctly N/A (audio, OBD, CFD, ephemeral-platform and token lessons).

### 2.7 Scale and performance
- Edge-Flip k ≤ 20 (N ≤ 1771) is dense and fast; the TV block for k ≤ 13 adds the cylinder projector (probe P1:
  k = 10 took 60 s including all checks). Within A-115. Only issue: call-limit handling (R-122).
- `make test` now includes the slow Edge-Flip tests (T-200s, T-210/T-212 to k = 20, T-203/T-220 legacy runs),
  which roughly doubles CI time; no limit is hit (GitHub job limit 6 h). Low; no row.

### 2.8 Security
- The legacy script is executed (`exec` of a patched source) and its output unpickled; inputs are a pinned
  bundle in the repository; temporary files are created by our wrapper. Low (S-REVIEW covers). The integrity
  check of that script is circular (R-132).
- Disclosure of private-store content in the public archive (R-134).
- T-061 scans for secrets in the archive mode; no new secret path found.

### 2.9 Operational realities
- No deployment. After release: red CI from external drift (R-133); unreachable code link (R-123); failing
  archive suite (R-124). A-126 (no maintenance) means each stays visible.
- G-002 is the only human control on the deposit metadata; the bundle renders `zenodo_metadata.json` as a table,
  but a garbled "(k+1)2" in a long title is easy to miss (R-121).

### 2.10 CI platform coverage
- Intake platform: Linux x86-64 only (A-122); ARM/libc/oldest-toolchain waivers in D-124 are adequate.
- Gap: no CI (or step) runs the suite in **archive mode** (unpacked `git archive`, no `.git`), which is how the
  deposited artefact is used (R-124). Runner label `ubuntu-24.04` pinned; no drift risk above Low.

### 2.11 Mathematical correctness (hypotheses, edge cases, conventions; every M-### below target)
- **Convention:** R-120 (F_x vs P_min sign convention). Affects M-013 (P_min clause: false as worded), M-015
  (intersection dimensions convention-dependent), M-016 (Remark's content), G-T01 wording, F-004, T-202.
- **M-004** current `numerically-supported` < target `cited`: fallback wording is correct in the body, but the new
  title states the dimension unconditionally (R-131).
- **M-008** current `numerically-supported` < target `cited`, hence **M-011** stays below target `proved`
  (Observation for k = 1..20). Acceptable per D-111, but a referee will find it odd (R-138, Medium).
- **M-012, M-017**: `proved` (reviews accepted); STATEMENTS still says "review pending" (R-137, Low).
- **M-014, M-018**: hypotheses fine; the "only at k = 14, 16" claim is computed by T-210 (good). Edge case k = 1
  (gap 6, multiplicity 3) is explicitly covered.
- **M-017**: hypotheses D₁ > D₂ > D₃ > 0 and V = (1, 4, 6) verified; proof correct (2.1).
- **M-010**: "up to basis permutation" in STATEMENTS, entrywise in T-203; the basis orders coincide (SP-02), so
  only wording.

### 2.12 Numerical validity
- **R-128 (Medium)** — `precision="mp50"` evaluates the 6j symbols at 50 digits and rounds to float64; the SVD
  and the eigensolver stay in binary64. D-110's fallback ("re-run at mp50") and S-106's result-pivot re-run are
  therefore not independent precision checks (they reproduce essentially the same float64 matrix); C-121's
  "50-digit arithmetic gives the same counts for k ≤ 8" was a full mpmath SVD in SP-03, which the production
  code does not repeat. A wording risk if the paper says "confirmed at 50 digits".
- Thresholds: τ_ker = 1e-8 with separation ≥ 9e12 (SP-03) is robust; τ_mult = 1e-9 against gaps ≥ 6.8e-3 fine;
  τ_num = 1e-10 with observed errors ~1e-15 fine. Conditioning of the intersection computation is fine, but its
  *meaning* is convention-dependent (R-120).

### 2.13 Reproducibility
- Archive-mode failure of T-137 (R-124); dangling archive paths (R-125); private code link (R-123).
- Results reproducibility within tolerance (A-114) is well controlled (D-118, T-132..T-138).

### 2.14 Compute budget
- Total planned compute ≈ 2–4 CPU-h including one D-125 re-run; far below 40 CPU-h. No row.

### 2.15 Novelty and prior art
- R-127 (Medium): structure of the TV-sector kernel likely known (modular-invariant/commutant literature); the
  paper must not claim "unknown".
- The correction claims no novelty (CK-12); no loss-of-novelty risk.

### 2.16 Rigour as perceived by referees
- R-120 (fatal as stated), R-131, R-138 and R-126 as in the referee reports.

### 2.17 Presentation
- Figure–text mismatch: F-004's open diamonds plot a convention-dependent quantity, and the caption requirement
  "the zero modes are not all TV states" is phrased as a fact about the operator (R-120).
- Overclaiming beyond evidence class: title (R-131).
- Notation: the Zenodo title will contain a grave accent and an apostrophe (`` `Spectral … ' ``) from the
  pdfTeX quotes (cosmetic; part of R-121's mitigation, which replaces the title source).

### 2.18 Venue policy
- AI disclosure: T-148 plus the description paragraph (CK-19); adequate. Licences: v1 record CC BY 4.0 verified
  (R7 review), note CC BY 4.0 (C-102), code MIT — consistent with D-115. Data availability: R-123 (private
  repository). Citation accuracy: R-138 (unread sources), D-113 removal of Vidal handled by T-146.

### 2.19 Archive completeness
- R-124, R-125 (missing paths; `.gitattributes` `export-ignore` removes `manuscript/REFEREE-sim.md`, which the
  paper cites as the review trail in "Use of AI Tools"), R-134 (over-inclusion of private-store material).

---

## 3. Mitigations for Critical and High risks (proposed; to be applied by the planning agent through 2E.4, then the
Phase 3.6 cold read re-runs)

**R-120 (Critical) — F_x vs P_min convention.**
1. `research/`: new spike `research/spikes/sp07_gauge/run.py` (probe P1, Appendix A) and claim C-163: "F_a, F_b
   commute with P_min for k = 1..13; D = diag((−1)^{⌊j_c⌋}) makes D F_x D commute with P_min for all x; dim(ker
   H_TN ∩ im P_min) in that convention = …". Run a bounded literature check (CIZ 1987; F-move/mapping-class action
   on 𝓗_TV(T²)) and record it.
2. `math/STATEMENTS.md`: narrow **M-013** to "the F_x pairwise do not commute (each pair, k = 2..20)" and, as a new
   **M-019** (numerically-supported): "F_a, F_b commute with P_min; F_c commutes with P_min after the sign change
   D_c = diag((−1)^{⌊j_c⌋}) (k = 1..13); without it, max |[F_c, P_min]| ≥ 0.2 for k ≥ 3 (convention-dependent)".
   Restate **M-015** in the D_c convention (ker H_TN = (ker ∩ im P_min) ⊕ (ker ∩ ker P_min), dimensions generated)
   and add "the decomposition is stated in the convention in which the flips preserve im P_min". Rewrite **M-016**
   (heuristic): "an F-move followed by the identification of the flipped triangulation is a symmetry of the TV
   state space in a suitable sign convention; H_TN is not a constraint whose kernel is 𝓗_TV (its kernel contains
   vectors outside it and z(k) ≠ (k+1)²)".
3. `src/tvtorus/edgeflip.py` docstring (D-120): `tv_overlap(k, …, gauge="none"|"c-floor")` returning per-x
   commutators `commutator_F_P = {"a","b","c"}` and per-pair `commutator_F_F`; the CLI record stores both
   conventions.
4. Frozen tests (TEST_CHALLENGE route, 2E.4): replace T-202's "max ≥ 0.2 for k ≥ 3" by T-202′ (per x, raw: F_a, F_b
   ≤ τ_num; F_c ≥ 0.2 for 3 ≤ k ≤ 10) and add **T-229** (D_c-conjugated commutators ≤ τ_num for k = 1..13, in
   production records via T-130); add **T-230** (`dim_kernel_in_tv` in the D_c convention equals the spike
   reference). Red-verify against stubs, re-freeze.
5. `manuscript/OUTLINE.md` E5 row, `figures/SPEC.md` F-004 (diamonds from the D_c convention, caption names the
   convention), `research/GAP_REGISTER.md` G-T01 wording, `plan/GATES.md` G-001 Q1 text ("not all zero modes are TV
   states" → "the kernel is not contained in the TV space in the convention where the flips preserve it").
6. Title in OUTLINE: replace "the published operators are not Turaev–Viro constraints" by "neither published
   operator's kernel is the Turaev–Viro state space" (narrowed claim).

**R-121 (Critical) — deposit title and description garble the headline number.**
1. `plan/PLAN.md` S-112 a1: replace the `pdftitle` sentence with: "set `pdftitle` to the same title written with
   `\texorpdfstring{$(k+1)^2$}{(k+1)²}` in `\title` and the UTF-8 character ² in `pdftitle` (no `^`); after the
   build, `pdfinfo manuscript/build/main.pdf | grep '^Title:'` must contain `(k+1)²`".
2. New tracked source of truth `release/deposit_title.txt` and `release/deposit_description.html`, written in
   S-112 from the LaTeX abstract by hand-free conversion: `scripts/make_values.py --deposit-text` converts the
   abstract with a fixed mapping (`${(k+1)}^2$` → `(k+1)²`, `\Hmin` → `H_min`, macros expanded from
   `values.tex`, `--` → `–`), so no PDF text extraction is used. S-114 a1 reads these files instead of
   `pdfinfo`/`pdftotext`.
3. New frozen release test **T-153** (Phase 2): `metadata.title` equals `deposit_title.txt` and the PDF Title;
   both contain `(k+1)²`; neither title nor description matches `\(k ?\+ ?1\) ?2(?![\d²])` or the pattern
   `kernel dimension \(k ?\+ ?1\)(?!²)`; description contains `(k+1)²`, both DOIs and the AI paragraph.
4. Extend the manuscript build check (new frozen **T-081b**): `main.log` contains no "Token not allowed in a PDF
   string".
5. `plan/GATES.md` G-002 bundle: show title and first 300 characters of the description verbatim on their own
   lines, with a checkbox question Q6 "Do title and description state (k+1)² correctly?".

**R-122 (High) — runs longer than the 600 s call limit.**
1. `plan/PLAN.md` Execution conventions, new item 11: "A command whose estimate exceeds 300 s runs detached:
   `nohup env … > logs/<label>.log 2>&1 &` (or the agent tool's background mode), its PID in `logs/<label>_pid.txt`
   (ignored), and is polled every 60 s until `tools/timed.py` has appended its row; a run that disappears without
   a row is re-run once, then `BLOCKED.md`."
2. D-120 amendment: the `edgeflip` task streams one JSON line per k to `results/edgeflip_k1_20.json.partial.jsonl`
   and supports `--resume` (records identical; single final atomic write unchanged); S-106 a2 and S-108 a4 use
   `--resume` on restart. For `explore_x001` in S-108 a4 use the existing `--resume --max-steps 1` slices.
3. S-104 a2: split into `-m "not slow"` and `-m slow` invocations, each detached per item 11.

**R-123 (High) — code availability points to a private repository.**
1. `plan/GATES.md` G-002: new Q6 "The repository `qualitycoding/qg` is private (probe recorded in
   `GATE-G-002.md`). Make it public before the deposit, or cite only the Zenodo archive?" with responses
   `public` / `archive-only`.
2. S-112 a10 and D-115: the Code and Data Availability section names the archive file
   `tvtorus-repro-v0.2.0.zip` in this record as the primary route; the GitHub URL and the `isSupplementedBy`
   identifier are included only if `gh api repos/qualitycoding/qg --jq .visibility` returns `public` at S-114 a7
   (record the output in `GATE-G-002.md`).
3. Frozen release test **T-155**: if `main.tex` or `zenodo_metadata.json` contains `github.com/qualitycoding/qg`,
   `release/repo_visibility.txt` (written from the command above) reads `public`.

**R-124 (High) — the deposited archive fails its own test command.**
1. S-114 new action 4b: `rm -rf dist/check && mkdir -p dist/check && unzip -q dist/tvtorus-repro-v0.2.0.zip -d
   dist/check && make -C dist/check venv legacy test`; must pass; its log goes to `logs/archive-mode-test.log` and
   into the G-002 bundle.
2. TEST_CHALLENGE for T-137 (planner, 2E.4): add the archive branch already used by T-061 — when `ROOT/.git` is
   absent, check instead that `release/src_manifest.json` (sha256 of every `src/tvtorus/*.py` at each result's
   `git_commit`, written in S-114 a4 from git) matches the shipped `src/` files. Red-verify, re-freeze.

---

## 4. Counts

| Severity | New risks (R-120..R-138) |
|---|---|
| Critical | 2 (R-120, R-121) |
| High | 3 (R-122, R-123, R-124) |
| Medium | 11 (R-125, R-126, R-127, R-128, R-129, R-130, R-131, R-132, R-133, R-134, R-138) |
| Low | 3 (R-135, R-136, R-137) |
| **Total** | **19** |

R-113 (existing): **not confirmed mitigated** — amendment 1 (`pdftitle`) fails when executed literally (probe
P3); carried by R-121. Amendments 2 and 3 are confirmed with Low residues R-136, R-135.

Round result: 2 Critical and 3 High → the plan is hardened (Section 3), Phase 2 machinery runs for the new and
changed tests and statements, the cold-read gate re-runs, and pre-mortem round 2 follows.

---

## Appendix A. Probe scripts and outputs (read-only; run with the repository's `.venv`)

### P1 — `gauge_check_k.py` (essentials)
```python
import numpy as np, scipy.linalg as sl
from tvtorus.lattice import minimal_torus, admissible_basis
from tvtorus.qgroup import SU2k
from tvtorus.projectors import cylinder_projector
def flips(k):  # exactly the flip_operators docstring (twice-spin labels)
    B = admissible_basis(minimal_torus(), k); s = SU2k(k); N = len(B)
    F = [np.zeros((N, N)) for _ in range(3)]
    for i, (a, b, c) in enumerate(B):
        for j, (a2, b2, c2) in enumerate(B):
            if (b2, c2) == (b, c): F[0][i, j] = np.sqrt(s.dim(a)*s.dim(a2))*float(s.sixj(b, c, a, b, c, a2))
            if (a2, c2) == (a, c): F[1][i, j] = np.sqrt(s.dim(b)*s.dim(b2))*float(s.sixj(a, c, b, a, c, b2))
            if (a2, b2) == (a, b): F[2][i, j] = np.sqrt(s.dim(c)*s.dim(c2))*float(s.sixj(a, b, c, a, b, c2))
    return B, F
for k in range(1, 11):
    B, F = flips(k); P = np.asarray(cylinder_projector(minimal_torus(), k), float); N = len(B)
    d = np.array([(-1) ** (t[2] // 2) for t in B], float)          # D_c = diag((-1)^floor(j_c))
    Fg = [d[:, None] * f * d[None, :] for f in F]
    raw = [np.abs(f @ P - P @ f).max() for f in F]; gau = max(np.abs(f @ P - P @ f).max() for f in Fg)
    def kint(Fs):
        H = 3*np.eye(N) - sum(Fs); w, V = np.linalg.eigh(H); K = V[:, w < 1e-8]
        s_ = np.linalg.svd((np.eye(N) - P) @ K, compute_uv=False)
        return K.shape[1], int((s_ < 1e-8).sum()), np.abs(P @ K - K).max()
    print(k, N, raw, gau, kint(F), kint(Fg))
```
An exhaustive search over all 2¹⁹ diagonal ±1 matrices at k = 3 (N = 20) found 128 sign changes that make all
three commutators vanish (best residual 8.9e-16); a search over parity features found D_c = (−1)^{c//2} to work
for k = 3..6 (residual 1.4e-15), and the table below confirms it for every k = 1..13 (the whole `tv_k_max` range).

| k | N | rank P | raw max\|[F_a,P]\|, [F_b,P], [F_c,P] | D_c max over x | z(k) | dim(ker ∩ im P) raw | dim(ker ∩ im P) in D_c | max\|PK − K\| raw / D_c |
|---|---|---|---|---|---|---|---|---|
| 1 | 4 | 4 | 0, 0, 0 | 0 | 1 | 1 | 1 | 0.00 / 0.00 |
| 2 | 10 | 9 | 0, 0, 0 | 5.6e-16 | 4 | 3 | 3 | 0.25 / 0.25 |
| 3 | 20 | 16 | 0, 0, 0.435 | 8.9e-16 | 2 | 1 | 1 | 0.45 / 0.50 |
| 4 | 35 | 25 | 0, 0, 0.354 | 1.4e-15 | 8 | 4 | 4 | 0.60 / 0.58 |
| 5 | 56 | 36 | 0, 0, 0.369 | 5.6e-16 | 3 | 1 | 1 | 0.68 / 0.68 |
| 6 | 84 | 49 | 0, 0, 0.345 | 7.8e-16 | 12 | 3 | **4** | 0.76 / 0.74 |
| 7 | 120 | 64 | 0, 0, 0.346 | 1.1e-15 | 4 | 1 | 1 | 0.79 / 0.79 |
| 8 | 165 | 81 | 0, 0, 0.308 | 7.8e-16 | 16 | 3 | **4** | 0.83 / 0.83 |
| 9 | 220 | 100 | 0, 0, 0.295 | 1.2e-15 | 5 | 1 | 1 | 0.86 / 0.86 |
| 10 | 286 | 121 | 0, 0, 0.305 | 1.4e-15 | 23 | 3 | **7** | 0.88 / 0.88 |
| 11 | 364 | 144 | 0, 0, 0.289 | 1.2e-15 | 6 | 1 | 1 | 0.89 / 0.89 |
| 12 | 455 | 169 | 0, 0, 0.269 | 1.0e-15 | 24 | 3 | **4** | 0.91 / 0.91 |
| 13 | 560 | 196 | 0, 0, 0.244 | 1.2e-15 | 8 | 1 | **2** | 0.92 / 0.92 |

("0" = below 5e-16.) z(k) and the raw intersection dimensions reproduce SP-03 and R5 exactly, which confirms that
the probe builds the same matrices as the plan. Not all zero modes lie in im P_min in either convention
(residual ≥ 0.25 for k ≥ 2), so that qualitative statement survives; the commutation statement and the
intersection dimensions do not.

### P2 — `pdftotext -f 1 -l 1 manuscript/main.pdf -` (excerpt, line breaks as emitted)
```
canonical, correctly normalised Turaev–Viro projector Hamiltonian Hmin = I − PTmin on the
2
minimal one-vertex torus triangulation has kernel dimension (k + 1) (not v1’s k+1), matching the Turaev–Viro state-space dimension of the torus, at each computed k = 2, . . . , 12.
```

### P3 — `\hypersetup{pdftitle={… has dimension (k+1)^2}}`, pdfTeX 1.40.25 / TeX Live 2023
```
Package hyperref Warning: Token not allowed in a PDF string (Unicode):
Title:           … and the torus ground space has dimension (k+1)2
```
and `pdftotext` of `$(k+1)^2$` in the abstract: `(k + 1)2`.

### P4 — `gh api repos/qualitycoding/qg --jq '.private,.visibility'`
```
true
private
```

# Assumptions (A-###)

Source column: `H` = answered by the human at intake (2026-11-08); `D` = proposed default adopted because
the human replied "Defaults"; `P` = resolved by the planner after intake (Global Rule 2).

## Intake (Phase 0.3)

| ID | Assumption | Source |
|---|---|---|
| A-101 | **Goal.** Read the v1 paper (Zenodo `10.5281/zenodo.20395773`) and the technical note that extends it (Zenodo `10.5281/zenodo.20524252`, "High-Precision Spectral Analysis of the Local Edge-Flip Hamiltonian at k=16"); read every artefact in this repository; decide for each shortcoming of either document whether the repository's code and records already cover it; patch every gap that is not covered; and produce **one paper** that addresses the shortcomings of both documents. | H |
| A-102 | **Inputs under test.** (a) v1 `paper.pdf` from `legacy.bundle` (commit `3d5890d`, sha256 `d14e3e68…`), with the 2026-05-26 print in `research/original_v1_materials/` as a cross-check, read by OCR where its text layer is empty; (b) the technical note `note 1.pdf` from record 20524252 (md5 `36c9a78f0a0d41fdb1b528a88517cbbd`, sha256 `79eb752a835a71a9077c2ca4dc4ddc31d599ba28df1340482e00873a27ffc1c2`), whose formulae are images and are read from rendered pages; (c) the legacy code both rely on, including the k=16 Edge-Flip scripts in `legacy.bundle`. All three are inputs under test, never results of this project. | H (1′) |
| A-103 | **What counts as a gap.** Every claim, derivation, definition, number or figure in either document that is wrong, unsupported, unreproducible or missing, plus every item of `review/PRL_REVIEW.md` §3. Each gap receives exactly one verdict: `covered` (existing code or note resolves it, with the evidence named), `partly covered`, or `not covered`. | H (2′) |
| A-104 | **Deliverable.** One paper that corrects both records, built by **extending the existing correction note** `manuscript/main.tex` (option 4′a). It keeps the existing evidence chain (frozen tests, generated values, figures) and adds the analysis of the technical note's Edge-Flip operator. Proofs and long tables go into a Supplemental Material part of the same document. | H (4′a) |
| A-105 | **Patching scope.** Code, results, proofs and tests are patched on the implementation branch. The v1 paper, the technical note and the legacy code are never edited: they stay frozen as inputs under test. | D (3) |
| A-106 | **Referee-report fixes.** The required corrections of `review/PRL_REVIEW.md` §3 (paper P-items, code C-items, data D-items) are part of the patching. | D (5) |
| A-107 | **Profiles** `math` + `computational` (implies `software`) + `publication`. Flags: `math.exploration=false`, `software.deploys=false`, `audio=false`, `courseware=false`. No statement requires `formally-checked` status. | D (6, 7) |
| A-108 | **Venue.** Primary: Zenodo, as a new version of the v1 record `10.5281/zenodo.20395773`, with a related-identifier link to `10.5281/zenodo.20524252`. Fallback: an arXiv preprint (`article` class; category chosen in research). The venue imposes no page limit; this plan keeps the paper, Supplemental Material included, to ≤ 20 pages (CK-14, frozen T-086, D-114). Proofs and long tables in a Supplemental Material part. | H (8′) |
| A-109 | **Optional notice for the technical note.** The plan also prepares a short version 2 of record 20524252 that points to the combined paper. Both deposits are external actions behind gate `G-002`; nothing is uploaded during planning or implementation without sign-off. | H (8′) |
| A-110 | **Authors.** Paper byline "G. H. S. C. Research" (frozen T-086); Zenodo creator and `CITATION.cff` "G.H.S.C. Research" (the spelling of both existing records, R-189, changed at S-114); no ORCID. | D (9), P |
| A-111 | **AI disclosure.** AI assistance is disclosed in an acknowledgements/methods statement. No generative-AI imagery anywhere. | D (10) |
| A-112 | **Licences.** Code MIT (`LICENSE`); manuscript text and figures CC BY 4.0 (`LICENSE-text`). | D (11) |
| A-113 | **Deposit.** The plan prepares the deposit package only; every Zenodo or arXiv upload waits at `G-002`. | D (12) |
| A-114 | **Precision and reproducibility.** IEEE double precision; reproducibility within the existing absolute tolerances: τ_num = 1e-10 on matrix entries (NOTATION); 1e-9 for eigenvalue equality and multiplicity counting in the earlier tests (e.g. `tests/test_projectors.py`) and for result comparison (`tools/compare_results.py`, D-118); the new tests use 1e-10 on entries and listed eigenvalue values; not bitwise (corrected after both 4.7 audit passes). | D (13) |
| A-115 | **Hardware and budget.** This 4-core, 15 GB container (or an equivalent the implementer records). At most 4 CPU-hours per run and 40 CPU-hours in total; anything larger stops at a gate. | D (14) |
| A-116 | **Project nature** `hobby`. Redistributable references preferred; private references allowed under Rule 15. | D (15) |
| A-117 | **Subject and tags.** Subject: correcting the Turaev–Viro torus spectral-gap records (v1 and the Edge-Flip technical note). Tags: `domain:quantum-gravity`, `domain:technical-writing`, `tech:python`, `tech:numpy`, `tech:latex`, `tech:zenodo`, `tech:pytest`, `tech:git`; subjects `subject:turaev-viro-torus-state-space`, `subject:legacy-code-audit`, `subject:edge-flip-hamiltonian` (new), `subject:zenodo-versioning`. Intake proposed `domain:topological-quantum-field-theory` and `subject:turaev-viro-torus-spectrum`; neither is in the store taxonomy, and `domain:quantum-gravity` is defined there to cover Turaev–Viro lattice models, so the existing tags are used instead (D-102). | D (16), P |
| A-118 | **Stores.** Lesson store `qualitycoding/Lessons` (read at `9934bb560768cc56b25513e53cae2f743c7b9ef5`); knowledge store `qualitycoding/knowledge` (read at `af4c5457afd41f2ae8f0d05b184380650f15ddf4`). Both attached to the session; pushed to only at `G-003`. | D (17) |
| A-119 | **Planning tooling.** TeX Live and the pinned Python wheels are installed in the planning sandbox so that commands and pins can be verified (1.3.6). | D (18) |
| A-120 | **Branch.** Generation branch `gen-20261108T210247Z-v1-tn-gap-correction`, created from the default branch at `cd9d7af`. The plan is pushed there; nothing is merged or executed. | D (19) |
| A-121 | **Writing.** British English throughout (lesson L-20261102T232000Z). | D (20) |

## Software intake (0.3.2)

| ID | Assumption | Source |
|---|---|---|
| A-122 | Users: readers and referees who rerun the paper's numbers. Supported platform: Linux x86-64 with CPython 3.11 and the pinned OpenBLAS wheels (as the existing package). No mobile platforms; no Windows or macOS support claimed. | P |
| A-123 | Performance targets: every new computation in the paper finishes within the A-115 budget on the A-122 platform; the Edge-Flip spectra at the technical note's levels (k ≤ 16, N ≤ 969 as the note states) are dense-diagonalisable in seconds. | P |
| A-124 | Threat model: no network service, no secrets in code; the only credential is the Zenodo token used by the human or at `G-002`. Data are public and non-personal. | P |
| A-125 | Release channel: Zenodo new version plus a git tag on the default branch; semantic versioning continues from `0.1.0` (unreleased) to `0.2.0`. | P |
| A-126 | Maintenance: none promised after deposit beyond answering an erratum. | P |

## Mathematical intake (0.3.3)

| ID | Assumption | Source |
|---|---|---|
| A-127 | Research question: are the claims of the technical note (zero-mode count 2k+2, the "parity-doubled torus vacuum", the 3-fold triplet, the gap values, "gap collapse", "existence of the gap is robust") true for the operator its code builds, and what does that operator have to do with the Turaev–Viro torus? Hypothesis: none fixed; outcomes follow Rule 8 result-pivot rules. | P |
| A-128 | Target statements are those listed in `math/STATEMENTS.md` by this run; none is formally checked. | P |

## Computational intake (0.3.4)

| ID | Assumption | Source |
|---|---|---|
| A-129 | Double precision; eigenvalues compared within 1e-10 absolute in tests (τ_num) and 1e-9 absolute between result files (corrected after the 4.7 audit); zero modes counted with the threshold rule recorded in `plan/DECISIONS.md`. | P (from A-114) |
| A-130 | Target hardware as A-115; thread count `OMP_NUM_THREADS=1` for reproducibility runs, as the existing package. | P |

## Publication intake (0.3.5)

| ID | Assumption | Source |
|---|---|---|
| A-131 | Intended contribution: a single correction of both records, showing which claims fail and why, with reproducible code; no claim of new physics (the existing note already says so). | P |
| A-132 | Archive target Zenodo (A-108); preprint optional (A-108 fallback). Availability statement as in the existing note, updated for the new version. | P |

## Success criteria (0.3.1; measurable; traced in `plan/TRACEABILITY.md`)

| ID | Criterion | Measured by |
|---|---|---|
| SC-1 | Every shortcoming of v1, the technical note and the referee report has exactly one verdict and a resolution in `research/GAP_REGISTER.md`. | T-136 |
| SC-2 | Every `not covered` or `partly covered` gap is closed by a passing test, a regenerated result, or a manuscript paragraph named in its row. | TRACEABILITY §2 complete; tests listed pass |
| SC-3 | The note's operator is characterised at production level: involutions, PSD sum, non-commutation, kernel dimensions k = 1..20, TV overlap, gap structure. | T-200..T-213, T-226, T-130 |
| SC-4 | The note's Table 1, code and statistics are checked against its own code. | T-220..T-225, T-227, T-228, T-131 |
| SC-5 | The further v1 gaps (continuum fit, verification claims, conditioning, missing code, input identities) are checked. | T-110..T-117, T-120, T-121 |
| SC-6 | Every committed result is produced in the locked Python 3.11 environment from a clean tree, after the last `src/` change, and earlier results are unchanged within tolerance. | T-132..T-134, T-137, T-138, D-118 |
| SC-7 | One paper builds with pdflatex, ≤ 20 pages, satisfying CK-01..CK-16 and CK-20..CK-30. | T-080..T-090, T-140..T-150, T-160..T-163 |
| SC-8 | Every mathematical statement is worded to its evidence class. | `math/EVIDENCE_LOG.md`, T-145, S-REFEREE |
| SC-9 | CI (or the logged fallback) is green on the release candidate, network tests included. | S-113 |
| SC-10 | The deposit package is complete and no external action happens before G-002. | T-151, T-152, `GATE-G-002.md` |
| SC-11 | Every earlier frozen test still passes. | `make test` (T-001..T-095, `test_prl_review.py`) |
| SC-12 | The run's lessons and knowledge items reach the stores after G-003. | S-KNOW done-when |

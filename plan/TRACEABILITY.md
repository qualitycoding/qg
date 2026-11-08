# Traceability (2E.1)

## 1. Success criteria → evidence

| SC | Tests / statements | Steps |
|---|---|---|
| SC-1 | T-136 | planning; S-RETRO re-runs |
| SC-2 | §2 below | all delivery steps |
| SC-3 | T-200..T-213, T-226, T-130; M-011..M-015, M-018 | S-104, S-106 |
| SC-4 | T-220..T-225, T-227, T-228, T-131; M-010 | S-104, S-105 |
| SC-5 | T-110..T-117, T-120, T-121; M-017 | S-104, S-000, S-113 |
| SC-6 | T-132..T-134, T-137, T-138 | S-107, S-108 |
| SC-7 | T-080..T-090 (earlier), T-140..T-150, T-160..T-163 | S-111, S-112 |
| SC-8 | T-145; EVIDENCE_LOG; S-REFEREE | S-103, S-112, S-REFEREE |
| SC-9 | CI jobs `test`, `network` (all tests incl. network) | S-102, S-113 |
| SC-10 | T-151, T-152; GATE-G-002.md | S-114 |
| SC-11 | T-001..T-095, tests/test_prl_review.py | every step (make test) |
| SC-12 | S-KNOW done-when | S-KNOW |

## 2. Gap → resolution (rows of `research/GAP_REGISTER.md`)

| Gap | Verdict at cd9d7af | Closed by |
|---|---|---|
| G-V01 | covered | Main Result, M-007, T-030..; `results/minimal_k2_12.json`. |
| G-V02 | covered | E1, M-006, `tests/test_legacy.py`. |
| G-V03 | covered | E2, C-131. |
| G-V04 | covered | E3, M-009. |
| G-V05 | covered | E3 (three-parameter fit macro values). |
| G-V06 | covered | E4, M-003. |
| G-V07 | not covered | SP-04 (C-135). New statement M-017, new erratum E7, test T-110..T-112. |
| G-V08 | partly covered | E1 covers the operator; the false verification claims are not named. E7 sentence + T-113. |
| G-V09 | not covered | E7 sentence citing M-006 values; T-114. |
| G-V10 | partly covered | E2 covers the averaging; the interpretive claims and the unreported Hellinger/KL values are not named. E7 sentence; no new computation (nothing to reproduce). |
| G-V11 | partly covered | E4 covers the table's entries; the absent symmetry code is not named. E7 sentence. |
| G-V12 | partly covered | E2 says an unreleased formulation exists; E7 names the lattice gap explicitly. |
| G-V13 | covered | E4, K-…194004. |
| G-V14 | covered | Conclusions; E1–E3. Re-checked wording only. |
| G-V15 | covered | refs.bib MT92; P2 adds TV–RT reference (G-R02). |
| G-T01 | not covered | SP-02, SP-03 (C-112..C-117, C-120). New M-010..M-015; E5; tests T-200..T-215. |
| G-T02 | not covered | SP-02, SP-03 (C-116, C-121). M-014 (numerically-supported, list), E5, F-004, T-210. |
| G-T03 | not covered | SP-01, SP-02 (C-110, C-111). E6, table T-ef, tests T-220..T-222. |
| G-T04 | partly covered | E4 (last paragraph) records the inconsistency but calls the script post-publication and outside v1; it does not know the note exists. E6 rewrites it as a note c |
| G-T05 | not covered | SP-04 (C-125, C-126). E6, T-224. |
| G-T06 | partly covered | M-009 proves the identity; the paper does not apply it to the note. E6 applies it; T-225. |
| G-T07 | not covered | E5/E6 text; no computation. |
| G-T08 | not covered | SP-02, SP-03 (C-119). F-003 (gap vs k, both parities), E6, T-226. |
| G-T09 | not covered | SP-02 (C-118). E5 sentence; T-212. |
| G-T10 | not covered | M-012 (proved). E5 sentence. |
| G-T11 | not covered | C-128. E6 sentence. |
| G-T12 | not covered | C-161. E5 sentence. |
| G-T13 | not covered | As G-T03. |
| G-T15 | not covered | E6 footnote; T-228. |
| G-T14 | covered (no gap) | M-003, T-020.. . Stated in E6 for balance. |
| G-R01 | not covered (title unchanged) | New title covering both records (OUTLINE §0). |
| G-R02 | not covered | Pin locators (Turaev–Virelizier; Balsam; Müger) at S-005; arXiv blocked in planning (D-105); M-004 upgrade rule. |
| G-R03 | not covered | Supplemental Material §S1 (formulae); option (b) k = 2 gauge check on T_{2×2} as bounded step with decision rule (D-112). |
| G-R04 | partly covered (caption fixed; CHANGELOG and the ruling stil | Human ruling at G-001 of this run (question Q3). |
| G-R05 | not covered | Verify via Zenodo-reachable channels or human at gate; else remove the sentence (D-113). |
| G-R06 | not covered | Supplemental Material §S2 proofs (Prop. 1, Lemmas 1–2, new M-012, M-017). |
| G-R07 | open at `cd9d7af`; **closed by this run's research**: Zenodo | Quote both checksums in the paper (E-intro). |
| G-R08 | covered (fixed on prl-review) | — |
| G-R09 | not covered | S-008 edit; check DOI or drop. |
| G-R10 | not covered | Regenerate `lattice_staircase.json` with `assume_symmetric=False` (bounded), update caveat. |
| G-R11 | not covered (expected before G-002) | Filled at G-002 from reserved DOI. |
| G-R12 | covered (fixed + tests) | — |
| G-R13 | covered (parameter added) | Used by G-R10. |
| G-R14 | not covered | Production records add `ker_dim_from_H`; test. |
| G-R15 | covered | — |
| G-R16 | not covered | Regenerate all results in the locked Python 3.11 env from a clean tree (S-009 equivalent), provenance test. |
| G-R17 | not covered | `make legacy` target; README requirements. |

## 3. Test → requirement (generated from the frozen test docstrings)

| Test | Function | Requirement / claim / statement / gap | SC | Producing step |
|---|---|---|---|---|
| T-200 | `tests/test_edgeflip.py::test_T200_flips_are_involutions_not_projectors` | M-011, C-113, G-T01 | SC-3 | S-104 |
| T-200s | `tests/test_edgeflip.py::test_T200s_flips_are_involutions_slow` | M-011 | SC-3 | S-104 |
| T-201 | `tests/test_edgeflip.py::test_T201_flips_do_not_commute` | M-013, C-114 | SC-3 | S-104 |
| T-202 | `tests/test_edgeflip.py::test_T202_flips_vs_tv_projector` | M-013, C-115 | SC-3 | S-104 |
| T-203 | `tests/test_edgeflip.py::test_T203_legacy_script_is_H_TN` | M-010, C-112 | SC-3 | S-104 |
| T-204 | `tests/test_edgeflip.py::test_T204_sum_of_projectors_psd` | M-012, C-120, G-T10 | SC-3 | S-104 |
| T-205 | `tests/test_edgeflip.py::test_T205_s3_covariance` | C-118, G-T09 | SC-3 | S-104 |
| T-206 | `tests/test_edgeflip.py::test_T206_input_validation` | interface D-120 | SC-3 | S-104 |
| T-210 | `tests/test_edgeflip.py::test_T210_kernel_dimension` | M-014, C-116, C-121, G-T02 | SC-3 | S-104 |
| T-210b | `tests/test_edgeflip.py::test_T210b_kernel_dimension_mp50` | C-121 | SC-3 | S-104 |
| T-213 | `tests/test_edgeflip.py::test_T213_count_kernel_separation_rule` | D-110, Rule 14 | SC-3 | S-104 |
| T-211 | `tests/test_edgeflip.py::test_T211_zero_modes_not_tv_states` | M-015, C-117, G-T01 | SC-3 | S-104 |
| T-212 | `tests/test_edgeflip.py::test_T212_gap_and_multiplicity` | M-018, C-118, C-119, G-T09 | SC-3 | S-104 |
| T-226 | `tests/test_edgeflip.py::test_T226_gap_parity_alternation` | M-018, C-119, G-T08 | SC-3 | S-104 |
| T-220 | `tests/test_edgeflip.py::test_T220_note_table_not_reproduced` | C-111, G-T03 | SC-4 | S-104 |
| T-221 | `tests/test_edgeflip.py::test_T221_no_code_below_k16` | C-110, G-T03, G-T13 | SC-4 | S-104 |
| T-222 | `tests/test_edgeflip.py::test_T222_basis_dimensions` | M-003, G-T14 | SC-4 | S-104 |
| T-223 | `tests/test_edgeflip.py::test_T223_k16_outputs_disagree` | C-129, G-T04 | SC-4 | S-104 |
| T-224 | `tests/test_edgeflip.py::test_T224_note_regression_statistics` | C-125, C-126, G-T05 | SC-4 | S-104 |
| T-225 | `tests/test_edgeflip.py::test_T225_note_gamma_is_identity` | M-009, C-127, G-T06 | SC-4 | S-104 |
| T-227 | `tests/test_edgeflip.py::test_T227_ols_validation` | interface D-120 | SC-4 | S-104 |
| T-228 | `tests/test_edgeflip.py::test_T228_legacy_get6j_misses_integer_sum_check` | C-162, G-T15 | SC-4 | S-104 |
| T-140 | `tests/test_manuscript_v2.py::test_T140_title_and_records` | CK-20, CK-21, referee P1 | SC-7 | S-112 |
| T-141 | `tests/test_manuscript_v2.py::test_T141_new_erratum_paragraphs` | CK-22 | SC-7 | S-112 |
| T-142 | `tests/test_manuscript_v2.py::test_T142_new_numbers_are_macros` | CK-23, Rule 9 | SC-7 | S-112 |
| T-143 | `tests/test_manuscript_v2.py::test_T143_supplemental_material` | CK-24, referee P3, P6 | SC-7 | S-112 |
| T-144 | `tests/test_manuscript_v2.py::test_T144_note_claims_only_quoted` | CK-25, Rule 9 | SC-7 | S-112 |
| T-145 | `tests/test_manuscript_v2.py::test_T145_m004_wording_matches_evidence_class` | CK-26, referee P2, D-105 | SC-7 | S-112 |
| T-146 | `tests/test_manuscript_v2.py::test_T146_vidal_reference` | CK-27, referee P5, D-113 | SC-7 | S-112 |
| T-147 | `tests/test_manuscript_v2.py::test_T147_checksums_quoted` | CK-28, referee P7 | SC-7 | S-112 |
| T-148 | `tests/test_manuscript_v2.py::test_T148_ai_statement` | CK-29, A-111 | SC-7 | S-112 |
| T-149 | `tests/test_manuscript_v2.py::test_T149_data_availability` | CK-30 | SC-7 | S-112 |
| T-150 | `tests/test_manuscript_v2.py::test_T150_pdf_text_clean` | lesson L-20261009T193607Z | SC-7 | S-112 |
| T-151 | `tests/test_release.py::test_T151_zenodo_metadata` | CK-17, CK-31, A-108 | SC-10 | S-114 |
| T-152 | `tests/test_release.py::test_T152_dois_filled` | CK-32, referee P11 | SC-10 | S-114 |
| T-130 | `tests/test_results_v2.py::test_T130_edgeflip_results` | M-012..M-015, M-018; C-113..C-121 | SC-3/SC-4 | S-106 |
| T-131 | `tests/test_results_v2.py::test_T131_legacy_edgeflip_results` | M-010, C-111, C-129 | SC-3/SC-4 | S-105 |
| T-132 | `tests/test_results_v2.py::test_T132_locked_clean_provenance` | G-R16, referee D1 | SC-6 | S-108 |
| T-133 | `tests/test_results_v2.py::test_T133_ker_dim_from_H` | G-R14, referee C3 | SC-6 | S-108 |
| T-134 | `tests/test_results_v2.py::test_T134_staircase_symmetry_measured` | G-R10, referee P10 | SC-6 | S-108 |
| T-135 | `tests/test_results_v2.py::test_T135_test_setup_documented` | G-R17, referee D2 | SC-11 | S-101 |
| T-136 | `tests/test_results_v2.py::test_T136_gap_register_complete` | A-103 | SC-1 | planning (passes) |
| T-137 | `tests/test_results_v2.py::test_T137_src_not_newer_than_results` | lesson L-20261009T193614Z | SC-6 | S-108 |
| T-138 | `tests/test_results_v2.py::test_T138_compare_results_ignore_key` | D-118 | SC-6 | S-107 |
| T-110 | `tests/test_v1_gaps.py::test_T110_no_positive_exponent_for_vertices_or_edges` | M-017, C-135, G-V07 | SC-5 | S-104 |
| T-111 | `tests/test_v1_gaps.py::test_T111_basis_dimension_reading` | C-135, G-V07 | SC-5 | S-104 |
| T-112 | `tests/test_v1_gaps.py::test_T112_three_point_validation` | interface D-120 | SC-5 | S-104 |
| T-113 | `tests/test_v1_gaps.py::test_T113_v1_verification_claims_false` | C-136, G-V08 | SC-5 | S-104 |
| T-114 | `tests/test_v1_gaps.py::test_T114_v1_conditioning_premise_false` | C-137, G-V09 | SC-5 | S-104 |
| T-115 | `tests/test_v1_gaps.py::test_T115_v1_pdf_identity` | C-104, G-R07 | SC-5 | S-104 |
| T-116 | `tests/test_v1_gaps.py::test_T116_tn_pdf_identity` | C-101, A-102 | SC-5 | S-104 |
| T-117 | `tests/test_v1_gaps.py::test_T117_no_lattice_or_symmetry_code_in_legacy` | C-140, C-141, G-V11, G-V12 | SC-5 | S-104 |
| T-120 | `tests/test_v1_gaps.py::test_T120_live_legacy_head` | C-103 | SC-5 | S-000, S-113 |
| T-121 | `tests/test_v1_gaps.py::test_T121_zenodo_checksums_live` | C-104, C-101 | SC-5 | S-000, S-113 |

Earlier tests T-001..T-095 keep their earlier traceability (`history/run-tvrem-20260921T161309Z/plan/TRACEABILITY.md`) and all map to SC-11.

## 4. Statements → deliverable location

| M | Location in the combined paper |
|---|---|
| M-001..M-009 | as earlier (Lemmas 1–2, Proposition 1, Main Result, E1, E3), proofs in Supplemental §sm:proofs |
| M-010 | E5 first sentence (operator identification) |
| M-011 | E5 Lemma 3 or Observation 3 (D-111); proof in §sm:proofs |
| M-012 | E5 Lemma 4; proof in §sm:proofs |
| M-013 | E5 Observation 4 |
| M-014 | E5 Observation 5, F-004, Table S3 |
| M-015 | E5 Observation 6, F-004 |
| M-016 | E5 Remark |
| M-017 | E7 Lemma 5; proof in §sm:proofs (or archive, OUTLINE priority 3) |
| M-018 | E6 Observation 7, F-003, Table S3 |

## 5. Figures → location

| F | Location | Producing step | Test |
|---|---|---|---|
| F-001, F-002 | Results (as earlier) | S-111 regenerates | T-070..T-073 |
| F-003 | E6 | S-111 | T-160..T-163 |
| F-004 | E5 | S-111 | T-160..T-163 |

## 6. Manuscript claims → evidence

Every paragraph-level claim is mapped in `manuscript/OUTLINE.md` (earlier table and the run v1tn section). S-REFEREE re-checks each against its evidence ID.

## 7. CI platform mapping (3.9)

| Platform (A-122) | CI job | Waiver |
|---|---|---|
| Linux x86-64, CPython 3.11.18, OpenBLAS wheels | `test`, `network` on `ubuntu-24.04` (S-102) | — |
| Linux ARM64 | none | D-124 (no ARM support claimed) |
| libc variant (musl) | none | D-124 (no native code) |
| Oldest toolchain | none | D-124 (exact lock, no supported range) |
| Windows, macOS, mobile | none | not supported (A-122); mobile N/A (PROFILE) |

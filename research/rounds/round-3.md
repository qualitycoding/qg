# Research round 3 (2026-11-08): R5 adversarial pass, proof reviews, corrections

## R5 — adversarial pass (fresh Opus agent; report `research/rounds/R5-adversarial.md`, code and outputs in
`research/spikes/sp05_r5_checks/`)
- A third, fully independent construction of H_TN (own mpmath Racah formula, no `z > k` break, neither
  tvtorus nor legacy code) agrees with the legacy script and SP-02. At 50 digits: k = 3, 4, 6 give kernels 2,
  8, 12 and gaps (3−√5)/2, 0.0906870888…, 0.0511836052….
- **Falsified: C-116** ("2(k+1) only at k = 16"). z(14) = 30 = 2·15. Corrected everywhere (claims, gap
  register G-T02, round-2 log, M-014, T-210); the corrected statement is computed by
  `research/spikes/sp03_kernel_robust/pattern.py` (output: k ∈ {14, 16}). Lesson
  L-20261108T230000Z-pattern-claim-read-off-list-by-eye.
- **Weakened, wording changed:** C-113 (≤ 2e-14 up to k = 20), C-117 (not *all* zero modes are TV states:
  dim(ker ∩ im P_min) = 3, 1, 4, 1, 3, 3 at k = 2, 3, 4, 5, 6, 8), C-118 (S3 commutator ≤ 2e-15), C-121
  (separation ≥ 9e12), C-141 (`sparse_csr_matrix_builder.py` exists but is not runnable), C-142 (P4 beyond
  caption and P7 were open at `cd9d7af`), C-151 (Zenodo sharing lets granted accounts create versions —
  from the reviewer's knowledge, unverified: remains single-source → R-105).
- **Strengthened / new facts:** C-111 — ten alternative constructions × nine gap/threshold readings reproduce
  none of the note's rows k < 16, and every printed zero-mode count equals 2(k+1) exactly; C-125 — the
  printed "± 0.06" equals SE(γ) = 0.0595; C-129 — `calc-eig-k-16.py` also uses `np` without importing it;
  C-135 — V = linear size (1, 2, 3) also yields an exact α > 0 interpolation (Δ∞ = 0.385); C-136 —
  Tr(P_leg) = −3.1495 at k = 3.
- Survive unchanged: C-101, C-102 (licence rests on record metadata only — the PDF says "© 2026"), C-104,
  C-110, C-112, C-114, C-115, C-119, C-120, C-126, C-127, C-130..C-134, C-137, C-143, C-150.

## 2A.4 proof reviews, round 1 (fresh Opus reviewers, one per proof)
- M-011 accept-with-fixes (wording of the triad list, explicit F_b/F_c renaming, F Fᵀ = I, F_x ≠ I for all
  k, sum-range bookkeeping). New fact: legacy `get_6j` lacks the integer-sum check (C-162, G-T15, T-228).
- M-012 accept-with-fixes (remark 1 causal claim corrected with the 120° reflection counterexample;
  remark 3 needs v ≠ 0; symmetry flagged as essential).
- M-017 accept-with-fixes (α < 0 remark; rounding robustness; general V). Found that `continuum.out` had no
  saved script (lesson L-20261108T224500Z; `continuum.py` saved, output regenerates identically).
- Fixes applied; round-2 reviews with new reviewers launched.

## R3 — synthesis after this round
- New load-bearing claims: none (C-162 is not load-bearing).
- Confidence changes: C-116 falsified and corrected (a downgrade event) → **not saturated**; round 4 runs.
- Unresolved contradictions: none.
- Single-source load-bearing claims remaining: C-143 (TV = RT(Z(C)) theorem locator; D-105, R-104), C-151
  (Zenodo version permissions; human acts at G-002; R-105).

## Sources checked
| Source | URL / DOI | Accessed | Outcome | Reason |
|---|---|---|---|---|
| Zenodo help: manage versions | https://help.zenodo.org/docs/deposit/manage-versions/ | 2026-11-08 | unreachable | proxy 403 |
| Zenodo help: related works | https://help.zenodo.org/docs/deposit/describe-records/related-works/ | 2026-11-08 | unreachable | proxy 403 |
| Zenodo developers documentation | https://developers.zenodo.org/ | 2026-11-08 | unreachable | proxy 403 |
| Legacy repository bundle (R5 and reviewers) | legacy.bundle @ 3d5890d | 2026-11-08 | used | all six commits inspected |

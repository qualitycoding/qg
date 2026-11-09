# Evidence log (D-013)

Current evidence class of every M-###, copied from math/STATEMENTS.md "Current" column at plan freeze (2026-09-21). Updated as steps produce or upgrade evidence; each entry records the step and rationale for any change.

| ID | Class | Since | Rationale |
|---|---|---|---|
| M-001 | proved | S-001 (initial, from plan freeze) | Complete proof in math/proofs/M-001.md, passed adversarial review (2A.4). |
| M-002 | proved | S-001 (initial, from plan freeze) | Complete proof in math/proofs/M-002.md, passed adversarial review. Depends on M-001. |
| M-003 | proved | S-001 (initial, from plan freeze) | Complete proof in math/proofs/M-003.md, passed adversarial review. Depends on Verlinde formula (C-009, cited Ver88). |
| M-004 | numerically-supported (k=2..4) | S-002 | D-010 fallback applies: TV92 (author-page PDF, Theorem 1.3.A/§2.3) establishes triangulation-independence but not an explicit (k+1)² dimension formula; BK10 is Tier 2 (preprint only) and its general TV=RT(Z(C)) statement is itself an open conjecture (proven only for the modular case, in a form not directly a dimension count); Rob95 UNOBTAINABLE (paywalled). No Tier-1 locator gives the exact (k+1)² formula as a cited theorem, so M-004 stays `numerically-supported`, worded per D-010: "consistent with the Turaev–Viro state-space dimension (k+1)² (see [TV92, Rob95, BK10])" plus the numerical Observation (T-020..T-024, T-030..T-033) — never as a cited Theorem. Full locator detail: research/SOURCES.md, research/claims.json (C-001). |
| M-005 | numerically-supported (full computed set) | S-012 | Production runs complete: `results/minimal_k2_12.json` (T_min, k=2..12), `results/lattice_staircase.json` (T_{2×1} k=1,2; T_{2×2} k=1), `results/lattice_tents.json` (T_{2×2} k=1,2,3; T_{3×3} k=1) all confirm idempotence/symmetry to <1e-10 (mostly <1e-15) and rank (k+1)². The T_{2×2} k=1 staircase/tents gauge-agreement sub-check (T-036) had a frozen-test algorithm bug (single-seed gauge search on a graph with 4 components), fixed under explicit human ruling at G-001; `tests/test_projectors.py::test_T036_tents_product_and_Hloc[1-2-2]` now passes (residual ~4.6e-16). Full analysis: TEST_CHALLENGE.md (RESOLVED), DEVIATIONS.md S-008-D1. D-006's optional extensions (T_{2×2} k=4, T_{3×2} k=3) were **not computed** (out of memory constructing the sparse tent projectors even for the smaller case; DEVIATIONS.md S-009-D1) — M-005's evidence class does not depend on them, but this is disclosed at G-001. |
| M-006 | numerically-supported | S-001 (initial, from plan freeze) | Erratum statement; target unchanged (numerically-supported). |
| M-007 | numerically-supported (k=2..12, full computed set) | S-009 | `results/minimal_k2_12.json` production run confirms spec(H_min) = {0 (mult (k+1)²), 1 (mult C(k+3,3)-(k+1)²)} to <1e-10 for every k=2..12; combined with M-001 (P is genuinely a projector, proved) this gives the minimal-torus gap exactly 1 for every computed k, not merely a numerical approximation to it. |
| M-008 | numerically-supported | S-002 | D-010 fallback applies: KR89 (paywalled conference proceedings) and CFS95 (book, no free copy) both UNOBTAINABLE this session — no Tier-1 full-text locator pinned. M-008 stays `numerically-supported`; the q-Racah formula, orthogonality and tetrahedral symmetry it depends on (C-004) are independently verified numerically to ~3e-15 (research/spikes/spike_counting_and_6j_identities.out) and by tests/test_qgroup.py (T-001..T-010). Full detail: research/SOURCES.md, research/claims.json (C-004). |
| M-009 | proved | S-001 (initial, from plan freeze) | Complete proof in math/proofs/M-009.md, passed adversarial review. |

Conjecture X-001: numerically-supported on all 6 computed cases (S-011, results/explore_x001.json, math/EXPLORATION.md Outcome). **G-001 Q2 ruling: stated as a Conjecture** in the manuscript (human response, 2026-09-22), with the citation caveat that no prior published statement was found in the S-011 literature search (research/NOVELTY.md).

## Run v1tn-20261108T210247Z (plan freeze 2026-11-09)

| ID | Class | Since | Rationale |
|---|---|---|---|
| M-010 | numerically-supported | planning (SP-01, SP-02, R5) | Legacy script and two independent rebuilds agree (spectra ≤ 2e-14); entrywise check is T-203 at S-104. |
| M-011 | numerically-supported (k = 1..20, error ≤ 2e-14) | planning | Written proof accepted (reviews M-011-r1 accept-with-fixes → fixed, M-011-r2 accept) but relies on M-008 orthogonality, which is `numerically-supported`; D-111 sets `proved` only if S-103 pins M-008 to `cited`. |
| M-012 | proved | planning | Proof accepted (M-012-r1 accept-with-fixes → fixed, M-012-r2 accept). No external dependency. |
| M-013 | numerically-supported | planning (SP-02; R5 to k = 20) | Observation; production T-201, T-202. |
| M-014 | numerically-supported | planning (SP-03; R5) | Corrected after R5 (2(k+1) at k = 14 and 16). Production T-210. |
| M-015 | numerically-supported | planning (SP-02; R5 intersection dims) | Wording: not all zero modes are TV states. Production T-211. |
| M-016 | heuristic | planning | Remark only. |
| M-017 | proved | planning | Proof accepted (M-017-r1, -r2 accept-with-fixes → fixed; M-017-r3 accept). |
| M-019 | numerically-supported | planning (SP-07, pre-mortem round 1) | Sign-convention observation; production T-202, T-229. M-013 narrowed to pairwise non-commutation and M-015 restated in both conventions (R-120). |
| M-018 | numerically-supported | planning (SP-03) | Observation; production T-212, T-226. |

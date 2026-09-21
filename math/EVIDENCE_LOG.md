# Evidence log (D-013)

Current evidence class of every M-###, copied from math/STATEMENTS.md "Current" column at plan freeze (2026-09-21). Updated as steps produce or upgrade evidence; each entry records the step and rationale for any change.

| ID | Class | Since | Rationale |
|---|---|---|---|
| M-001 | proved | S-001 (initial, from plan freeze) | Complete proof in math/proofs/M-001.md, passed adversarial review (2A.4). |
| M-002 | proved | S-001 (initial, from plan freeze) | Complete proof in math/proofs/M-002.md, passed adversarial review. Depends on M-001. |
| M-003 | proved | S-001 (initial, from plan freeze) | Complete proof in math/proofs/M-003.md, passed adversarial review. Depends on Verlinde formula (C-009, cited Ver88). |
| M-004 | numerically-supported (k=2..4) | S-002 | D-010 fallback applies: TV92 (author-page PDF, Theorem 1.3.A/§2.3) establishes triangulation-independence but not an explicit (k+1)² dimension formula; BK10 is Tier 2 (preprint only) and its general TV=RT(Z(C)) statement is itself an open conjecture (proven only for the modular case, in a form not directly a dimension count); Rob95 UNOBTAINABLE (paywalled). No Tier-1 locator gives the exact (k+1)² formula as a cited theorem, so M-004 stays `numerically-supported`, worded per D-010: "consistent with the Turaev–Viro state-space dimension (k+1)² (see [TV92, Rob95, BK10])" plus the numerical Observation (T-020..T-024, T-030..T-033) — never as a cited Theorem. Full locator detail: research/SOURCES.md, research/claims.json (C-001). |
| M-005 | numerically-supported (T_min k=2..12 via spike S-07; lattice subset) | S-001 (initial, from plan freeze) | Target: numerically-supported over the full set once S-006/S-008/S-009 complete. |
| M-006 | numerically-supported | S-001 (initial, from plan freeze) | Erratum statement; target unchanged (numerically-supported). |
| M-007 | numerically-supported (k=2..12 via spike S-07 + M-001) | S-001 (initial, from plan freeze) | Target: numerically-supported via production runs (S-009), with M-001 giving exactness once P is verified a projector. |
| M-008 | numerically-supported | S-002 | D-010 fallback applies: KR89 (paywalled conference proceedings) and CFS95 (book, no free copy) both UNOBTAINABLE this session — no Tier-1 full-text locator pinned. M-008 stays `numerically-supported`; the q-Racah formula, orthogonality and tetrahedral symmetry it depends on (C-004) are independently verified numerically to ~3e-15 (research/spikes/spike_counting_and_6j_identities.out) and by tests/test_qgroup.py (T-001..T-010). Full detail: research/SOURCES.md, research/claims.json (C-004). |
| M-009 | proved | S-001 (initial, from plan freeze) | Complete proof in math/proofs/M-009.md, passed adversarial review. |

Conjecture X-001: undecided (S-011, verdict at G-001).

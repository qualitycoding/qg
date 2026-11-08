# Research round 4 (2026-11-08): saturation check

Purpose: round 3 falsified C-116 (a confidence event), so a further full round is required (termination
criteria: saturation = a round with no new load-bearing claims, no downgrades, no unresolved contradictions).

## R1–R2 — what this round re-examined
- Every claim weakened or corrected in round 3 was re-derived by code, not by reading:
  - C-116 / M-014: `research/spikes/sp03_kernel_robust/pattern.py` → `pattern.out`: z(k) = 2(k+1) for
    k ∈ {14, 16}; z(k) = (k+1)² for no k ≤ 20; minimum separation 8.96e12.
  - C-113: involution error ≤ 2e-14 to k = 20 (R5 `tvtorus_checks_*.out`; review M-011-r2 rebuild).
  - C-117: dim(ker H_TN ∩ im P_min) = 3, 1, 4, 1, 3, 3 (k = 2, 3, 4, 5, 6, 8) (R5 `intersection.out`).
  - C-135: four readings of V (vertices, edges, printed/correct basis dimensions, linear size) — SP-04
    `continuum.out` + R5 `stats.out`.
- Proof reviews: M-011 accepted (round 2), M-012 accepted (round 2), M-017 round 3 in progress (interval
  roundings only; mathematics accepted twice).
- Locked environment verified: `make venv` (CPython 3.11.18, `requirements.full.lock`) → `env_matches_lock`
  True (`research/spikes/sp06_locked_env/`), which makes referee item D1 closable by regeneration (D-107).

## R3 — synthesis
- New load-bearing claims this round: **none**.
- Confidence downgrades this round: **none** (all round-3 corrections re-verified unchanged).
- Unresolved contradictions: **none**.
- **Saturation reached.** Rounds run: 4 (minimum 3, maximum 6).

## Claims below the bar after the last round (→ risk register, Phase 4)
| Claim | Confidence | Why it cannot reach `corroborated` here | Risk / handling |
|---|---|---|---|
| C-143 (TV = RT(Z(C)) theorem locator) | single-source | arXiv and the publisher are unreachable from the planning sandbox | R-104; D-105 implementer step S-103 pins the locator or keeps the fallback wording (T-145) |
| C-144 (Balsam; Müger) | inferred | as above | R-104 (same) |
| C-151 (who can create Zenodo versions) | single-source | Zenodo help/developer pages blocked | R-105; the human performs the deposit at G-002 |
| C-152 (arXiv policy, fallback venue only) | single-source | arXiv blocked | R-106; G-002 question |
| C-122 (theta-graph flips change the triangulation) | single-source | snippet only | wording-only (M-016 is `heuristic`, Remark) |
| C-124 (no closed form for z(k)) | inferred | no source | Remark wording "we know of no formula" |
| C-160 (no prior art for the operator) | single-source | one search | NOVELTY rating unaffected (correction) |

## Sources checked
| Source | URL / DOI | Accessed | Outcome | Reason |
|---|---|---|---|---|
| PyPI (via pip, locked install in `.venv`) | https://pypi.org/ | 2026-11-08 | used | `requirements.full.lock` installs on CPython 3.11.18 |

## R7 — source register (closing step of the research loop)
- Compiled: `knowledge/K-20261108T235900Z-source-register-tv-torus-correction.md` (42 sources: 19 used,
  4 corroborating, 7 not relevant, 12 unreachable; 25 with an unknown or no stated licence — mostly blocked
  hosts and search hits). Working list: `research/SOURCES.md` (generated from the register).
- Step 3 review (fresh agents): pass 1 (`R7-review.md`, 13 rows + 9 unreachable re-checks) found rows 7 and
  11 wrong → corrected (lesson L-20261109T000500Z); pass 2 (`R7-review-pass2.md`, 8 rows) found row 23's
  numpy licence incomplete → corrected; pass 3 (`R7-review-pass3.md`, 6 rows) found **no discrepancies**.
- Step 4 completeness: `python tools/check_source_register.py` exits 0 (register = logs ∪ SOURCES ∪ claims).
- `confidence: verified` set. Research loop complete.

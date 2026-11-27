# RESPONSE-sim-v2.md: response to REFEREE-sim-v2.md

Step: S-REFEREE (plan/PLAN.md), response document. To be filled in by the implementer, not by the referee. Each
numbered point of `manuscript/REFEREE-sim-v2.md` (R1.1–R1.12, R2.1–R2.10, Ed.1–Ed.3) gets one row. The row is
marked **Fixed** with its commit, or **Rejected** with a reason.

| ID | Severity | Status (Fixed / Rejected) | Commit | Change made, or reason for rejection |
|---|---|---|---|---|
| R1.1 | Major | Fixed | S-REFEREE fix commit | Title, Observation 5, legends of F-002 and F-004: the projector *rank* (k+1)² is what was computed (k ≤ 13); 289 at k = 16 is called the formula value. |
| R1.2 | Major | Fixed | same | Abstract, E5 remark and Conclusions give "among k ≤ 20" and "not contained in the TV space for 2 ≤ k ≤ 13". |
| R1.3 | Major | Fixed | same | Introduction states the actual ranges (k ≤ 12 TV side; k ≤ 20 note operator; TV comparison k ≤ 13). |
| R1.4 | Major | Fixed | same | E5 opens with a `legacyquote` of the note's claims (printed values through new macros from `tests/fixtures/tn_published.json`); sentences for G-T07, G-T09 (odd-k multiplicity already in the gap Observation; S₃ covariance stated as test-suite-checked), G-T10, G-T12, G-T14 added. |
| R1.5 | Minor | Fixed | same | (a)–(d): F_c at k = 1, 2; "with P_min"; D_c changes only F_c; similarity vs kernel subspace; residual minimum via macro `valEfMinKernelResidual`. |
| R1.6 | Minor | Fixed | same | Lemma reworded; α < 0 branch in the Lemma and S2; rounding-box sentence; STATEMENTS M-017 row notes the general version. |
| R1.7 | Minor | Fixed | same | "independently predicts … all six match" replaced by a statement of the recorded multiplicities without a claimed prediction. |
| R1.8 | Minor | Fixed | same | "not computed within the computational budget". |
| R1.9 | Minor | Fixed | same | E6 states that the `get_6j` defect does not affect H_TN and that the note's N are correct. |
| R1.10 | Minor | Fixed (legend); caption point rejected | same | F-002 legend now "lattices". The caption's staircase source is plotted (both lattice results feed the square markers), so the source list stays. |
| R1.11 | Minor | Fixed | same | Process wording removed, "(see Data availability)" and "§ 3" removed, P_min defined. |
| R1.12 | Minor | Fixed | same | "roughly as k²" removed. |
| R2.1 | Major | Fixed | same | E1 and S1 say the braces are the legacy routine's value (no integer-sum check); the numbers describe the matrix the code builds. |
| R2.2 | Major | Fixed | same | E6 defines "reproduced" (zero modes below 10⁻⁷; first eigenvalue above 10⁻⁵ minus the lowest) and contrasts the construction script's own printout. |
| R2.3 | Major | Fixed | same | Printed β, R², γ quoted in E5's legacyquote; E6 states SE(γ) = SE(β)/2, that the printed R² does not follow from the table, and the E3 caveat on OLS errors. |
| R2.4 | Major | Fixed | same | The entrywise agreement is quoted through `valEfMaxLegacyHDiff`; the broken "checks below / §" pointer removed. M-010 wording ("same basis order") is already used in the text. |
| R2.5 | Minor | Fixed | same | Ranges tied to the test suite where the values are not stored (non-commutation, 50-digit check for 2 ≤ k ≤ 6, positive-weight control). |
| R2.6 | Minor | Fixed | same | Observation 1 and "Lattice cases" narrowed to the cases and quantities recorded. |
| R2.7 | Minor | Fixed | same | δ factor for edges off the star added; product weight renamed ω. |
| R2.8 | Minor | Fixed (placeholders deferred) | same | Fixtures named; commit 3d5890d stated to post-date v1. DOI placeholders (`valZenodoDOI`, `valZenodoConceptDOI`) remain until S-114 fills them after G-002 (T-152 checks it). |
| R2.9 | Minor | Fixed | same | `\emergencystretch`, aligned flip equations; remaining overfull boxes are at most 3.4 pt. |
| R2.10 | Minor | Fixed | same | k = 1 residual and component count quoted through macros; "run's budget" replaced. |
| Ed.1 | Major | Partly fixed | same | Process wording removed; DOI placeholders are filled at S-114 (release step), not before G-002. |
| Ed.2 | — | Not for the implementer | — | Authorship line is a standing decision for the human at G-002. |
| Ed.3 | — | Observed | — | T-140, T-142, T-144, T-145, T-157, T-231 pass; no frozen test changed. |

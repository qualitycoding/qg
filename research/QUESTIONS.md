# Question tree

Status: A = answered (claim IDs), R = residual risk. Every leaf names what it informs.

## Math
- Q-M1 What is dim of the TV torus state space for SU(2)_k? → A: (k+1)² (C-001) → M-004, T-030/031, manuscript §3.
- Q-M2 What is the spectrum of H = I − P for a genuine projector? → A: {0,1}, gap 1 (C-003) → M-001, T-032.
- Q-M3 What is the spectrum of H_loc = Σ_v (I − P_v) with commuting projectors? → A: integers in {0..V} (C-002) → M-002, T-036.
- Q-M4 How many admissible labellings does a torus triangulation with F triangles have? → A: Σ_j S_{0j}^{-F} (C-009) → M-003, T-020..022.
- Q-M5 Is there a genuinely k-dependent, reportable spectral quantity? → open → X-001 (exploration, S-010), G-001.
- Q-M6 Which Λ(k) relation, if any, may the note state? → A: only as heuristic context (C-016) → manuscript §1 wording.

## Computational
- Q-C1 Correct quantum-integer convention? → A: [n]=sin(nπ/(k+2))/sin(π/(k+2)) (C-004, C-005) → T-001..003.
- Q-C2 How to build the minimal-torus projector correctly? → A: staircase TV cylinder amplitude (C-011) → D-003, S-006.
- Q-C3 How to build local vertex projectors on refined lattices? → A: TV-normalised tent (C-025); naive tent fails (C-012) → D-004, S-008.
- Q-C4 Is 2×2, k=3 (N=5600) within budget? → A: yes, ~95 s in the spike (C-025) → S-008.
- Q-C5 Is 3×2, k=3 (N=288000) within budget? → R: untested; sparse only → D-006 fallback, R-register.
- Q-C6 Which legacy numbers can be reproduced from legacy code? → A: Table III yes; Table I, II no (C-006..C-010) → S-005, erratum §5.

## Software
- Q-S1 Pinned environment and install path? → A: plan/ENVIRONMENT.md (C-024).
- Q-S2 Threat model? → A: offline numerical library; risks are secret leakage in commits and supply chain → T-060..062.

## Publication
- Q-P1 Zenodo versioning mechanics? → A: newversion action, sandbox first (C-019) → S-017, G-002.
- Q-P2 arXiv AI/authorship/endorsement rules? → A: C-020 → CHECKLIST.
- Q-P3 Prior art / novelty of the corrected content? → A: anticipated as physics; contribution rescoped to a correction (C-017, C-018, research/NOVELTY.md, D-001).
- Q-P4 Exact theorem/page locators for C-001, C-002, C-004, C-009 citations? → R: not verified during planning (full texts inaccessible) → S-002 pins them; decision rule D-010.

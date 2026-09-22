# Novelty & prior-art log (R2b)

## Queries (2026-09-21)
| # | Query / action | Database | Result |
|---|---|---|---|
| 1 | "Turaev-Viro Hamiltonian constraint torus spectral gap" | web search (breadth agent) | no paper claiming a non-integer k-dependent gap |
| 2 | "Towards the Turaev-Viro amplitudes from a Hamiltonian constraint" | APS / arXiv | BDG14 (closest prior art on TV Hamiltonian constraints) |
| 3 | "Levin-Wen string-net ground state degeneracy torus Drinfeld center" | web / APS | LW05, LLB21: commuting projectors, GSD = #anyons of Z(C) |
| 4 | "Turaev-Viro codes Hamiltonian commuting projectors" | arXiv | KKR10 |
| 5 | "quantum gravity kinematics extended TQFT cosmological constant" | arXiv | DG17 |
| 6 | "three-dimensional loop quantum gravity physical scalar product" | arXiv | NP05 |
| 7 | "Turaev-Viro invariants extended TQFT Drinfeld center" | arXiv | BK10 |
| 8 | forward/backward chase from BDG14 and LLB21 abstracts | arXiv listing pages | no contradicting result found |
Zenodo search for the legacy author's other records was robots-blocked (see A-003).

## Rating
- **Legacy headline (k-dependent Λ-scaling gap): `anticipated` and false.** Standard theory (LW05, KKR10, LLB21) implies an exactly integer spectrum for commuting-projector TV/Levin–Wen Hamiltonians; the minimal-torus Hamiltonian has gap exactly 1.
- **Corrected content (degeneracy (k+1)², unit gap, counting formula): `anticipated`** — all are known or direct corollaries of known results.
- **Contribution as rescoped (D-001): a correction/erratum plus a verified, reproducible reference implementation.** No novelty is claimed; the manuscript must say so explicitly (CHECKLIST item CK-12). Under this rescoping the `anticipated` rating is not a High risk (resolved by rescoping per R2b).

## X-001 literature check (S-011, R-012, 2026-09-22)
| # | Query | Database | Result |
|---|---|---|---|
| 9 | "Levin-Wen model partition function torus excitation gap" | web search | Vidal et al., *Partition function of the Levin-Wen model*, arXiv:2108.13425 / PRB 105, L041110 (2021): computes energy-level degeneracies for any input anyon theory on any surface via Wilson lines, but (per its abstract and the fetched summary) does not state a k-dependent smallest-gap dichotomy of the kind X-001 describes. |
| 10 | "string-net spectrum excitation gap Fibonacci SU(2)_k" | web search | No paper found stating an integer-valued vertex-only excitation gap that is 2 for the "doubled semion"-type k=1 case and 1 for k>=2. |
| 11 | "Turaev-Viro code Hamiltonian spectrum torus gap" | web search | KKR10 (already on file, C-002/M-008) and its Fibonacci-code follow-ups (e.g. arXiv:2012.04610) discuss code distance/thresholds, not this specific vertex-Hamiltonian integer-gap statement. |

**Conclusion:** no prior published statement of X-001 (gap(H_loc) = 2 for k=1, = 1 for k in {2,3}, on the computed lattices) was found by any available search this session. Per math/EXPLORATION.md's switching rule, this is reported as an Observation/Conjecture (never a Theorem, Rule 7) with the citation caveat "not found in a search of the literature performed at S-011" rather than a claim of priority (a full literature search was not exhaustively possible from this sandbox — see the network-access notes in research/addendum_k16.md).

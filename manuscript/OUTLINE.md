# Manuscript outline (every claim → evidence ID)

Working title (D-026): **"Correction to 'Spectral gap of the Hamiltonian constraint in 2+1D quantum gravity with positive cosmological constant': Turaev–Viro projector Hamiltonians on the torus have integer spectra"**
Byline: G. H. S. C. Research (A-006). Class: `article`, 11pt, a4paper (A-014). Files: `manuscript/main.tex`, `manuscript/preamble.tex`, `manuscript/refs.bib`, `manuscript/generated/values.tex`.
Numbers in results blocks (`%BEGIN-RESULTS` … `%END-RESULTS`) come only from `\val…` macros (T-085, T-088).

| § | Paragraph-level claim | Evidence | Wording constraint |
|---|---|---|---|
| Abstract | We withdraw the Λ^0.895 gap claim of v1; for k = 2,…,12 the correct minimal-torus spectrum is {0,1} with ground-space dimension (k+1)²; legacy numbers were produced by a non-projector operator / not by the code. | M-007, M-006, C-007, M-004 | "withdraw" explicit (CK-06); the withdrawn exponent appears only inside `legacyquote` (D-023); no novelty claim |
| 1 Introduction | TV state sums relate to Euclidean 3D gravity with Λ>0 (context only). | C-016 (heuristic) | Remark-level; no Λ(k) formula stated as fact |
| 1 | This note corrects v1 and does not claim novelty; the results follow from known TQFT facts. | NOVELTY.md, C-017, D-001 | CK-12 |
| 2 Setup | Labels, quantum integers, 6j, D², admissibility. | M-008, C-004, C-022, C-023 | cite KR89/CFS95 with pinned locators (S-002) |
| 2 | Triangulations T_min and T_{Lx×Ly}; basis dimension formula Σ_j S_{0j}^{−F}; values 20, 5600, 288000. | M-003 (Proposition 1, proved), T-020..T-022 | Proposition with proof sketch |
| 2 | TV cylinder projector (staircase) and TV-normalised vertex projectors; Hamiltonians H_min, H_loc. | D-003, D-004, C-011, C-025 | define precisely; cite TV92, KKR10, LW05 |
| 3 Results | Lemma 1 (projector ⇒ gap exactly 1), Lemma 2 (commuting projectors ⇒ integer spectrum). | M-001, M-002 (proved) | Lemma |
| 3 | Observation 1: P_{T_min} (k=2..12) and lattice projectors are symmetric idempotents of rank (k+1)² within \valTolProj. | M-005, T-030/031/033/035/036/037, results/*.json | "Observation", numerical with error bound |
| 3 | Main result: for k = 2,…,12, spec H_min lies within \valMaxDevSpec of {0 ×(k+1)², 1 ×(C(k+3,3)−(k+1)²)}; by Lemma 1 the gap is exactly 1 whenever P is an exact projector. Fig. F-001. | M-007, M-001, F-001 | D-026 wording; computed k only; no "scaling" language |
| 3 | dim ker = (k+1)² agrees with TV theory (TV = RT of the Drinfeld centre); the v1 value k+1 is the Chern–Simons count. Fig. F-002. | M-004 (cited), F-002 | cite TV92/Rob95/BK10 with locators |
| 3 | Refined lattices: H_loc spectrum integer; observed gaps (table of \val macros; every observed gap, multiplicity and dim ker in §3–§5 is a \val macro or generated table entry, never a typed integer — the "e.g." values in §5 are illustrative only, R-046). | M-002, C-026, X-001 outcome (G-001) | X-001 only as Conjecture/Observation per G-001 decision |
| 4 Erratum | E1: the v1 operator (single 6j matrix element) is not a projector; H_leg has negative eigenvalues and no zero modes (k=3..12). | M-006, T-041/042, F-001 | numerical |
| 4 | E2: v1 Table I values are not produced by the released code (k=4: code gives \valLegacyEfiveKfour vs published); spectra_data.csv holds 2× Table I; Table III reproduced only as eigenvectors of H_leg. | C-007, C-008, T-043/044/046 | quote v1 text only inside `legacyquote` (T-090) |
| 4 | E3: γ = (1+β)/2 is an identity given the definitions (Lemma 3); the 3-parameter fit gives b = \valLegacyThreeParamB, A = \valLegacyThreeParamA ≠ 0. | M-009, C-013, C-014, T-047 | Lemma 3 (proved) |
| 4 | E4: v1 Table II dimensions 1152 and 39304 impossible (correct 5600, 288000); 6j generator uses wrong quantum integers; 6j_table_k4.json entries wrong; k=16 addendum script uses a different operator and contradicts itself. | C-010, C-005, C-015, C-021, S-010 (research/addendum_k16.md) | numerical facts; legacy and corrected numbers via `\val…` macros generated from results/legacy.json (`payload.published`) and results/counts.json, inside `%BEGIN-RESULTS`/`%END-RESULTS` |
| 5 Conclusions | The minimal-torus gap equals 1 for every computed k (2,…,12); lattice H_loc gaps are integers (observed values reported in the §3 table, e.g. 2 at k=1 and 1 at k=2,3 if S-011 confirms); no power-law or Λ-scaling of any gap exists for these commuting-projector Hamiltonians (Lemma 2, which applies whenever the P_v are commuting projectors — verified numerically for the computed cases; the general statement rests on the cited TV/Levin–Wen commuting-projector property, C-002); only the kernel of a constraint operator is physical and nonzero eigenvalues depend on normalisation. | M-001, M-002, A-016, D-026 | no "mass"/"breathing mode" language (T-090) |
| Back matter | Code and data availability (Zenodo concept DOI `\valZenodoConceptDOI` and version DOI `\valZenodoDOI`, labelled as such; GitHub; Codeberg mirror; legacy.bundle in the archive); Use of AI tools (incl. that referee reports during development were AI-simulated and are not peer review); Competing interests (none); Licences, written literally as "Text: CC-BY-4.0 (\url{https://creativecommons.org/licenses/by/4.0/}); code: MIT License"; versions, commit hashes and record numbers in `\texttt{}` or `\val` macros (T-085). | A-002, A-004, A-007, A-012 | CK-02..CK-04, CK-09, CK-10, CK-19 |

## Supplementary-move priority (if > 20 pages, CK-14)
1. Move E4 details (6j JSON entries, k=16 addendum) to `manuscript/supplement.tex`.
2. Move refined-lattice level tables.
3. Move proof of Proposition 1 (keep statement).

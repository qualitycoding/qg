# Manuscript outline (every claim → evidence ID)

Working title of the earlier run (D-026; superseded by the run v1tn title below): **"Correction to 'Spectral gap of the Hamiltonian constraint in 2+1D quantum gravity with positive cosmological constant': Turaev–Viro projector Hamiltonians on the torus have integer spectra"**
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
| Back matter | Code and data availability (Zenodo concept DOI `\valZenodoConceptDOI` and version DOI `\valZenodoDOI`, labelled as such; the deposited archive, with legacy.bundle; a GitHub URL only after G-002 Q7=public, R-123); Use of AI tools (incl. that referee reports during development were AI-simulated and are not peer review); Competing interests (none); Licences, written literally as "Text: CC-BY-4.0 (\url{https://creativecommons.org/licenses/by/4.0/}); code: MIT License"; versions, commit hashes and record numbers in `\texttt{}` or `\val` macros (T-085). | A-002, A-004, A-007, A-012 | CK-02..CK-04, CK-09, CK-10, CK-19 |

## Supplementary-move priority (if > 20 pages, CK-14)
1. Move E4 details (6j JSON entries, k=16 addendum) to `manuscript/supplement.tex`.
2. Move refined-lattice level tables.
3. Move proof of Proposition 1 (keep statement).

## Run v1tn-20261108T210247Z: one paper correcting both records (amendment D-109; A-104)

**Title (replaces D-026's working title; referee P1):** "Correction to 'Spectral gap of the Hamiltonian
constraint in 2+1D quantum gravity with positive cosmological constant' and its Edge-Flip technical note:
neither published operator's kernel is the Turaev–Viro state space, whose dimension is (k+1)² at every computed level" (narrowed after
pre-mortem R-120/R-131; M-004's wording follows its evidence class in the body).

| § | Paragraph-level claim | Evidence | Wording constraint |
|---|---|---|---|
| Abstract | Adds: the technical note's k = 16 zero-mode count 34 = 2(k+1) and its exponent are withdrawn; its operator is a sum of three non-commuting involutions, not a constraint; its Table 1 rows k < 16 are not reproduced by its published script. Cites both DOIs. | M-011, M-012, M-014, C-111 | ≤ 1920 characters (CK-01); "withdraw" (CK-06) |
| 1 Introduction | Two records are corrected: v1 (DOI …773) and the technical note (DOI …252, isSupplementTo v1). Checksums of both PDFs. | C-101, C-104, CK-28 | |
| 2 Setup | Defines Θ, F_x, H_TN, Q_x as in NOTATION. | C-112, M-010 | Never calls H_TN a Hamiltonian constraint |
| 4 Erratum E4 (edit) | The k = 16 script is the technical note's code (not "outside v1's claims"); details move to E5/E6. | C-110, C-129 | |
| 4 Erratum E5 (new) | The note's operator: F_x are involutions (Lemma 3 or Observation 3), H_TN = 2ΣQ_x ⪰ 0 exactly (Lemma 4); the F_x do not commute pairwise (Obs. 4); F_a, F_b commute with P_min as built and F_c only after the sign change D_c (Obs. 4b, M-019); z(k) list, = 2(k+1) only at k = 14, 16; z(16) = 34 ≠ 289 (Obs. 5, F-004); not all zero modes are TV states (Obs. 6); no refinement exists; remark on F-moves as basis changes (M-016, Remark). | M-010..M-016, F-004, T-200..T-213 | evidence-class wording per Rule 7; "Observation" for numerical |
| 4 Erratum E6 (new) | The note's numbers: Table 1 rows k < 16 not reproduced (table generated from `results/legacy_edgeflip.json`); printed zero-mode column equals 2(k+1) exactly; two k = 16 output files disagree; OLS on its own table gives β = 1.873 ± 0.119, R² = 0.988 (printed ± 0.06 equals SE(γ)); γ = (1+β)/2 by Lemma (M-009); gap alternates with parity (Obs. 7, F-003); "high precision" applies only to 6j evaluation; legacy get_6j omits the integer-sum check (footnote). | C-111, C-125..C-129, C-162, M-009, M-018, F-003, T-220..T-228 | numbers only via macros |
| 4 Erratum E7 (new) | Further v1 gaps: continuum interpolation (Lemma 5, M-017; readings of V; zero residual dof); III.D verification claims false (Tr P_leg = −3.15, rank 16); III.E conditioning premise false; §V interpretations rest on a non-PSD operator and unreported Hellinger/KL values; no runnable lattice code or symmetry table. | M-017, C-135..C-141, T-110..T-117 | |
| 5 Conclusions | Adds the technical note to the withdrawn claims. | E5–E7 | |
| Supplemental Material (new, inside the same PDF) | S1 matrix elements of P_T, P_v, P_leg, F_x; S2 proofs (Prop. 1, Lemmas 1–5 as their classes allow); S3 full tables (z(k), gap_TN(k) for k = 1..20; Table 1 comparison). | M-001..M-003, M-009, M-011, M-012, M-017; referee P3, P6 | ≤ 20 pages total (CK-14) |

### Supplementary-move priority for this run (applied before the earlier list if > 20 pages)
1. S3 full tables → `results/` and the archive README (the paper keeps k ≤ 12 rows).
2. S1 matrix elements of P_leg (already in the archive code) → archive.
3. Proof of Lemma 5 (M-017) → archive `math/proofs/M-017.md`, statement kept.
4. Then the earlier priority list above.

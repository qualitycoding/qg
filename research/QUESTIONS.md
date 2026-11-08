# Question tree (R1)

Each leaf names what it informs. Leaves marked ✔ are answered in the round named; the answer is the claim cited.

## Q1 Inputs and provenance `[All]`
- Q1.1 ✔(r1) Which bytes are the technical note, and is the record versioned? → A-102, D-103 — C-101, C-102
- Q1.2 ✔(r1) Does the live legacy repository differ from `legacy.bundle` @ `3d5890d`? → D-104, T-1xx provenance tests — C-103
- Q1.3 ✔(r1) Which code produced each row of the note's Table 1? → gap G-T03, §Erratum E5 — C-110, C-111
- Q1.4 ✔(r1) Under what licence may the note be stored and quoted? → A-102, R7 — C-102

## Q2 The Edge-Flip operator `[math, computational]`
- Q2.1 ✔(r1) What operator does `calc-for-k-16.py` build? (basis, matrix elements, normalisation) → M-010, NOTATION — C-112
- Q2.2 ✔(r1) Are the single-edge terms projectors, involutions, or neither? → M-011, M-012, T-2xx — C-113
- Q2.3 ✔(r1) Do the three terms commute with each other and with the TV projector P_min? → M-013, E5 — C-114, C-115
- Q2.4 ✔(r1/r2) What is dim ker H_TN for k = 1..20, and does it equal 2(k+1)? → M-014, gap G-T02 — C-116
- Q2.5 ✔(r1/r2) Are the zero modes TV ground states (inside im P_min)? → M-015, gap G-T01 — C-117
- Q2.6 ✔(r1) Is the first excited level 3-fold for every k (the "S3 triplet")? → gap G-T09 — C-118
- Q2.7 ✔(r1) Are the gaps monotone in k? → gap G-T08, F-003 — C-119
- Q2.8 ✔(r2) Is positive semidefiniteness a theorem for this operator (independent of the 1e-15 floor)? → M-012 — C-120
- Q2.9 ✔(r2) Is the zero-mode count stable under the numerical threshold (is k=10's 23 real)? → D-110 threshold rule, T-2xx — C-121
- Q2.10 ✔(r2) Do the edge-flip moves, as F-matrices, map between bases of different triangulations, and what does using them as operators on one label space mean? → §Erratum E5 wording, M-016 — C-122, C-123
- Q2.11 (r3) Is the zero-mode count a known invariant (e.g., mapping-class invariants of the labelling space)? → wording only (Remark); exploration is out of scope (A-107) — C-124

## Q3 The note's statistics `[computational, publication]`
- Q3.1 ✔(r1) Does OLS on the note's own Table 1 give β = 1.88 ± 0.06, R² = 0.999? → E6 — C-125
- Q3.2 ✔(r1) Does OLS on the reproduced gaps give the same? → E6 — C-126
- Q3.3 ✔(r1) Does γ = (1+β)/2 again follow from the scaling identity M-009? → E6 — C-127
- Q3.4 ✔(r2) Is "gap collapse as Λ → 0" supported by the reproduced data (odd/even structure)? → E6 — C-119

## Q4 The v1 paper `[math, computational, publication]`
- Q4.1 ✔(r1) Which v1 claims does the existing correction note already address (E1–E4, Main Result)? → gap register verdicts — C-130..C-134
- Q4.2 ✔(r2) Which v1 claims are not addressed (continuum extrapolation Δ∞(3) = 0.388, verification claims III.D, conditioning claim III.E, breathing-mode criteria, unreleased lattice code, Fig. 4/5)? → E7, new tests — C-135..C-141
- Q4.3 ✔(r2) Is a three-parameter fit through three points an exact interpolation (zero residual degrees of freedom)? → M-017 — C-136

## Q5 Referee report items `[All]`
- Q5.1 ✔(r1) Which `review/PRL_REVIEW.md` §3 items are already fixed on the default branch? → gap register — C-142
- Q5.2 ✔(r2) Is TV_C = RT_{Z(C)} for spherical fusion categories a published theorem with a locator (P2)? → M-004 upgrade to `cited` — C-143, C-144

## Q6 Publication `[publication]`
- Q6.1 ✔(r2) Zenodo: can a new version of 20395773 carry a related identifier to 20524252, and can the note's record be versioned independently? → G-002 bundle, CK items — C-150, C-151
- Q6.2 ✔(r2) arXiv: which category, licence options and AI policy apply to the fallback? → A-108, CHECKLIST — C-152, C-153
- Q6.3 ✔(r2) Supplemental Material within one PDF on Zenodo: any constraint? → OUTLINE priority order — C-154

## Q7 Prior art `[math, publication]`
- Q7.1 ✔(r2) Has an edge-flip / F-move "Hamiltonian" on the theta graph or one-vertex torus been studied, and is its kernel known? → NOVELTY, Remark wording — C-160, C-161

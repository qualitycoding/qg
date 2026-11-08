# Research round 2 (2026-11-08): structure, robustness, statistics, v1 coverage, literature, venues

## R1 additions
Question tree extended with Q2.8–Q2.11, Q3.4, Q4.2–Q4.3, Q5.2, Q6, Q7 (`research/QUESTIONS.md`).

## R2/R6 — computations
- **SP-03** (`research/spikes/sp03_kernel_robust/`): kernel of H_TN as the null space of
  [I−F_a; I−F_b; I−F_c] by SVD, k = 1..20; separation between zero and nonzero singular values ≥ 9e12;
  50-digit arithmetic agrees for k ≤ 8. dim ker = 1, 4, 2, 8, 3, 12, 4, 16, 5, 23, 6, 24, 8, 30, 8, 34, 9,
  39, 11, 40 (k = 1..20). 2(k+1) only at k = 14 and k = 16 (an earlier draft said "only at k = 16"; corrected after R5, lesson L-20261108T230000Z). Gap and multiplicity per k recorded (C-116, C-118, C-119,
  C-121). Run time ≈ 20 min, streamed per level.
- **SP-04** (`research/spikes/sp04_statistics/`): OLS on the note's own Table 1 β = 1.873 ± 0.119,
  R² = 0.988 (note: 1.88 ± 0.06, 0.999); γ fit = (1+β)/2 exactly (C-125, C-127). v1 continuum model: no
  solution with α > 0 for V = vertices or edges; V = basis dimension gives Δ∞ = 0.3879 (correct dims) or
  0.3898 (printed dims); zero residual degrees of freedom (C-135). A first attempt with a bracketing
  root-finder failed (lesson L-20261108T214500Z).
- **v1 coverage**: `manuscript/main.tex` E1–E4 and Main Result checked line by line against v1's claims
  (C-130..C-134). The k = 16 script appears in E4's last paragraph as a post-publication addendum outside
  v1; the earlier run never found the note (Zenodo API was blocked then; `history/…/research/addendum_k16.md`).
- **Legacy file inventory** over every commit (`git ls-tree -r` for all 6 commits): no lattice code, no
  ARPACK call, no 6j lookup table or symmetry code, no Edge-Flip code for k < 16 (C-110, C-140, C-141).
- **Zenodo file identity**: v1's served `paper.pdf` md5 equals `legacy.bundle`'s; served tarball md5 equals
  the human-supplied tarball (C-104, C-105) — closes referee item P7.
- **Referee report status** (C-142): §3 items checked against files.

## R2b — novelty and prior art (`research/NOVELTY.md`)
Two web searches (TV–RT equivalence; F-move Hamiltonian on the theta graph). The paper is a correction and
claims no novelty; rating recorded there.

## R3 — synthesis
- Contradiction: the note's Table 1 versus its own code (C-111). Resolved as a finding (G-T03), not a
  research question.
- Single-source load-bearing: C-143 (TV = RT(Z(C)) theorem locator) — arXiv unreachable; D-105 sets the
  implementer step and fallback wording. C-151 (Zenodo ownership of new versions) — second source sought in
  round 3.
- Version mismatch: planning on Python 3.13 vs production 3.11 (D-107); spikes are evidence for the plan,
  production numbers come from the locked 3.11 environment.
- Hypothesis mismatch: none (no cited theorem is applied outside its hypotheses; M-004 needs modularity of
  SU(2)_k, which holds — Müger's Z(C) ≅ C ⊠ C̄ hypothesis "C modular" is satisfied, but the reference is
  unverified, C-144).

## R4 — depth
- Legacy operator definition read from source (C-112) and re-implemented independently (SP-02 agreement
  ≤ 2e-14).
- C-122/C-123 (meaning of an F-move) are wording-only, not load-bearing; kept below `corroborated` and used
  only in a Remark.

## Sources checked
| Source | URL / DOI | Accessed | Outcome | Reason |
|---|---|---|---|---|
| arXiv abstract 1006.3501 (WebFetch) | https://arxiv.org/abs/1006.3501 | 2026-11-08 | unreachable | DNS blocked in session |
| arXiv abstract 1010.1222 (WebFetch) | https://arxiv.org/abs/1010.1222 | 2026-11-08 | unreachable | DNS blocked in session |
| Web search: Turaev–Virelizier two approaches | search engine results | 2026-11-08 | used | existence, abstract, versions, monograph (C-143) |
| Turaev, Virelizier, *On two approaches to 3-dimensional TQFTs* | https://arxiv.org/abs/1006.3501 | 2026-11-08 | used | via search snippet only (C-143) |
| Turaev, Virelizier, *Monoidal Categories and Topological Field Theory*, PM 322 (Birkhäuser 2017) | https://www.bokus.com/bok/9783319498348/monoidal-categories-and-topological-field-theory | 2026-11-08 | corroborating | bibliographic listing via search |
| Web search: F-move Hamiltonian theta graph | search engine results | 2026-11-08 | used | no prior art found (C-160) |
| Martelli, complexity of 3-manifolds (survey) | https://arxiv.org/pdf/math/0405250 | 2026-11-08 | corroborating | theta-graph flips (snippet, C-122) |
| Quantum Geometry II lecture notes | https://arxiv.org/pdf/2201.09143 | 2026-11-08 | corroborating | F-move as basis change (snippet, C-123) |
| curver documentation, EdgeFlip | https://curver.readthedocs.io/en/master/generated/curver.kernel.moves.EdgeFlip.html | 2026-11-08 | not relevant | surface-curve software |
| flipper documentation, EdgeFlip | https://flipper.readthedocs.io/en/dev/generated/flipper.kernel.moves.EdgeFlip.html | 2026-11-08 | not relevant | surface-curve software |
| Gauge theories labelled by three-manifolds | https://arxiv.org/pdf/1108.4389 | 2026-11-08 | not relevant | search hit only |
| Dagstuhl STACS 2015 flip-graph paper | https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.STACS.2015.197 | 2026-11-08 | not relevant | geometric flip graphs |
| arXiv 1407.1525, 1111.3515 (search hits) | https://web3.arxiv.org/pdf/1407.1525 ; https://www.arxiv.org/pdf/1111.3515 | 2026-11-08 | not relevant | search hits only |
| Knowledge store items (R0) | qualitycoding/knowledge @ af4c545 | 2026-11-08 | used | loaded in R0; not counted as sources (R0.5) |
| `review/PRL_REVIEW.md` (this repository) | review/PRL_REVIEW.md | 2026-11-08 | used | referee items (C-142, C-144) |

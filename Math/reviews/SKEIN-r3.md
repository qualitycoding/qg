# Review SKEIN, round 3 — fresh Sonnet reviewer (issue #39)

Reviewer model: Claude Sonnet 5.6, 2026-12-25. Item: `Math/Proofs/skein-normalisation.md`, branch `research-skein-c1-be` (draft PR #67),
commit `77c71f30255eb8b55f49e6e58204b37ba0501ce8` (CI `build` and `test`: success). Round 2 (`SKEIN-r2.md`, PR #72, not on main) reviewed
`ba6830e`. Sections 8.1-8.7 are new and were reviewed as a new proof.

## Verdict

**accept-with-fixes (minor).** I found no error in Sections 8.1-8.7 and no gap in the proof of Theorem E or of dim Q(T^2) = (k+1)^2.
One thing is missing before issue #16 / M-007 is covered: the note proves A^2 = A and rank A, not that the repository's `P_{T_min}` is
**symmetric**, and it does not write out the passage from A to `P_{T_min}` (G1; both are short and are supplied below, not yet in the note).

**Is rank P_{T_min} = (k+1)^2 proved for every k >= 1? Yes**, as a written proof conditional on exactly these cited inputs:

1. Wenzl's recursion / Jones-Wenzl idempotents (FNWW Theorem 2.15) and the tensor-ideal property of negligible morphisms (Chen 5.2.2);
2. Masbaum-Vogel Theorems 1 and 2 (theta and tetrahedron networks);
3. the Kauffman bracket braiding (invariance under Reidemeister II, III) and the value of the coloured Hopf link (FNWW (3.5));
4. Theorem I of `projector-identification.md` (A = G P_T G), the repository's own reviewed draft, not an external theorem.

It uses no TV92 theorem, no Balsam-Kirillov, no Mueger, no (C1), and nothing from PR #66. Idempotence is proved, not assumed. With G1
added, `P_{T_min}` is real symmetric idempotent of that rank for all k. The evidence class is the author's decision.
(For k = 1 the rank equals N = 4, so P is the identity and M-001's hypothesis r < N fails; M-007 starts at k = 2, where this does not arise.
M-007 as frozen says k = 2..12; "all k" would be a stronger statement.)

For triangulated tori, dim = (k+1)^2 is in addition conditional on TV92 1.4.A, 2.1.A, 2.2.A, 4.2-4.4, 5.1, 6.2.A, 7.2, and through 6.2.A on
the Matveev-Piergallini theorem (not read by anyone here). Delta-complex lattices with a side <= 2 still need PR #66 for idempotence.

## Round-2 findings

| finding | status | check |
|---|---|---|
| G1 (torus count rested on BK10 Lemmas 3.5, 3.6) | resolved | the BK10 argument is gone; the new Section 8 uses neither; the dependence of BK10 4.4(2)-(4) is stated in Sections 7 and 10 |
| N1 ("the M-004 count holds for exactly...") | resolved | sentence removed |
| N2 (cited-input list) | resolved | Theorem 3.4 listed; Theorem 2.1 no longer an input (but see N3 below) |

The other changes since `ba6830e` (status line, Section 0, source table, modularity bullet, EVIDENCE_LOG entry, two scripts, one test) are
consistent with what I checked.

## Errors

None found.

## Gaps

**G1 (Sections 0, 8.1, 8.7; relative to issue #16 / M-007, not to Theorem E).** Theorem E concerns the (E1) matrix A. The repository's
operator is D-003's `P_T` (positive d, plain 6j). Section 8.7 says only "related by Theorem I ... under that theorem's hypotheses", and
symmetry appears nowhere. Proposed addition:

* `T_min` is closed, connected, orientable and satisfies (b) (edge c is the long edge of both triangles, a and b of neither), so
  Theorem I gives `A = G P G`, `G = diag(+-1)`; hence `P^2 = P`, rank P = rank A.
* P is real. A is symmetric: with U = (a,b,c), L = (b,a,c), the map (vertex i, level l) -> (2-i, 1-l), U <-> L, is an automorphism of the
  staircase which exchanges the bottom and top copy of each edge and fixes the vertical and diagonal edge names (it permutes the six
  tetrahedra; checked exactly, `A_check.py`, `automorphism_swaps_ends`). G is invariant under the 24 symmetries and the interior weights
  are unchanged, so A = A^T, hence P = P^T.

**G2 (Section 8.6, minor).** Two hypotheses are used without being said. (a) TV92 6.1 defines a simple 2-skeleton as a simple spine of M
with open balls removed; for the Delta-complexes W, W_min add that the complement of X is the disjoint union of the open stars of the
vertices, each an open cone on a 2-sphere (W a manifold), so X is such a spine. "The local picture is that of a triangulation, strata are
open cells" alone does not say this. (b) Lemma 4.4.C (bubble move) needs **irreducibility** of the initial data, besides (\*\*\*) (its
statement prints (\*\*); its proof uses (\*\*\*)). Irreducibility is in TV92 Theorem 7.2; the note never mentions it.

## Citations

| source | how read by me | finding |
|---|---|---|
| TV92 (author's copy) | **READ**, rendered journal pp. 867-872, 877-885, 888-889 | (1)-(5), (\*)-(\*\*\*), 1.4.A, 2.1-2.3 (Phi_W, Q(F) = C(F)/Ker Phi_id, independence of triangulation p. 872), simple polyhedra and (6) p. 879, 4.4.A-C, 5.1.A, 6.1, 6.2.A-B, (15), w_i, w, Theorem 7.2 are as the note uses them. (15) is the repository's tau with the same face order and the same quadruples; w_i = i^{2i}[2i+1]^{1/2} = `dg_v`; w^2 = D^2; (3), (5) are (E1). |
| MV | **READ**, rendered pp. 363-364 only (rounds 1, 2 read more) | Theorems 1, 2 agree with (F2), (F3) |
| Matveev; Piergallini; Kirillov-Reshetikhin | NOT READ | cited inside TV92 |
| FNWW, Chen, BK10, DG | NOT READ in this round (round 2 read them) | the Hopf link value and `S^2 = D^2 I` I checked by hand: `<Hopf(1,1)> = [4]`, and the sine sum |

Note for whoever briefed this review: the sign of the bracket S-matrix is (-1)^{m+n}[(m+1)(n+1)], as the note has it, not (-1)^{mn}.

## Line-by-line check of Section 8 (all found correct)

* **8.1, operator.** V = 1: D^-2 from the two copies of the vertex; boundary edges v, interior v^2 = Delta. Inadmissible symbols vanish and
  every face lies in a tetrahedron. TV92 (5) has the same weights.
* **8.2.** The E are a basis (Proposition 2). Delta_z v v* is the channel idempotent. Lemma E1: the three applications of Theorem B and the
  factors Delta_u/Delta_u, Delta_w/Delta_w, 1/Delta_r are right. Unit: correct.
* **8.3.** Types of beta, K, g and the hexagon are right. rho multiplicative: correct. Lemma E2: I redid the braiding rearrangement; it
  yields `(1_m c^{-1}_{j,x})(M_{m,x} 1_j)(1_m c_{j,x})`, the loop slides off j by Reidemeister II without kinks, and only m = 0 survives.
  E3: surjective because every matrix unit is hit; `card P(a,a')` equals `sum_{x,u} N N` by (i,j) = (x,u). So rho is an isomorphism, with all
  normalisations (Delta_i, D^2) non-zero for labels <= k. No semisimplicity of T is assumed.
* **8.4.** tau0 on products, its symmetry, the dual basis (orthogonality with admissible outer triples) and lambda_ij: correct.
* **8.5.** Both uses of E1, and the identification of the w-sum with (TV-BE) (four faces of STPQ, STQR, STRP, SPQR, TPQR): correct.
  Transposition conventions are harmless (A is symmetric). L is invertible and RL = diag(Delta_a). M(1_ij) = 1_ij and im M lies in the span
  of the 1_ij, so M^2 = M without any prior idempotence: **not circular**; rank = trace = (k+1)^2.
* **8.6.** Phi_id idempotent by gluing and relative invariance; rank = trace = state sum of the closed complex (the vertex and edge weights
  glue correctly); Delta-complex closed manifolds handled through (6) and 6.2.A. Correct, up to G2.
* **8.7.** Honest about PR #66 for small lattices.

## Nits

- **N1** (8.2). Say that t'.t = 0 when the middle labels differ. The letters T (tube algebra) collides with the triangulation T.
- **N2** (8.6). (\*\*\*) need not come from (FUS) of the draft M-005: TV92 proves it itself, (17)-(18).
- **N3** (Section 10 item 4). Add TV92 2.1.A, 4.2, 7.2 to the TV92 inputs.
- **N4** (8.7, third bullet). Say that `T_min` and the lattices satisfy Theorem I's hypotheses.
- **N5** (status line, 8 header). Record this review.

## Independent checks

`review/checks/skein-r3/`; run with `PYTHONPATH=src` from the repository root. None of the author's Section 8 code is used. The route differs
from the note's script: rho_ij is computed from F-moves and the bracket half-twists (not from diagrams, and to k = 6 rather than 3).

| script | repository code | result |
|---|---|---|
| `tube_check.py 6` (own q-6j in mpmath, 50 digits; A and its conjugate) | `cylinder_projector`, `admissible_basis` | rho multiplicative for the E1 product (<= 4e-50); dim T = sum (dim V)^2 = 4, 12, 28, 57, 104, 176; rho invertible (smallest singular value >= 0.76, float SVD); block identities lie in H. Its `P_fixes_vectors` column used a guessed sign gauge and is **not** meaningful for k >= 2; `A_check.py` replaces it. Controls: same crossing on both i and j keeps multiplicativity but rank drops (2, 3, 4 at k = 1, 2, 3); plain 6j destroys multiplicativity (error 2) |
| `A_check.py` (k = 1..6) | `SU2k.sixj`, `cylinder_projector`, `admissible_basis` | own A from the six tetrahedra of D-003 (float): A = G P_{T_min} G with signs G, A = A^T, A^2 = A, rank = trace = 4, 9, 16, 25, 36, 49; the (k+1)^2 vectors L rho^{-1}(1_ij) are fixed by A and independent (all <= 2e-15); end-swapping automorphism exact |
| `lambda_check.py` (k = 1..6) | none beyond `tube_check.py` | tau0 = sum (Delta_i Delta_j / D^2) Tr rho_ij on every basis element (<= 4e-16) |
| `tv_axioms.py` (k <= 4) | `SU2k` | TV92 (\*), (\*\*), (\*\*\*) typed from pp. 867-868 hold with tau (<= 2e-14) |

At `77c71f3`: `tests/test_torus_rank.py`, `test_skein_tl.py`, `test_mv_proof.py`: 11 passed; frozen manifest all OK; merges cleanly with main.

## What would still be needed before the author could consider `proved`

1. Add G1 to the note (or cite it here) and have that paragraph looked at; G2 for the triangulated-tori statement.
2. The author decides whether `proved` may rest on MV Theorems 1, 2, the bracket facts and the draft Theorem I (and, for triangulated tori,
   TV92 with Matveev-Piergallini) as cited inputs.
3. Delta-complex lattices with a side <= 2: PR #66 or a reading of TV92 6.4.

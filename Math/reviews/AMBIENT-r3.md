# Review AMBIENT, round 3 — fresh Sonnet reviewer (issue #39)

**Item.** `Math/Proofs/ambient-space-sources.md` at `8d0180de232e8c46a17395432d725d42e0dded09` (branch `fix-39-r2`, draft PR #60),
with `scripts/check_general_T_projector.py`, `results/ambient_general_T.json` and the new test. Round-2 review: `AMBIENT-r2.md` (commit `50c2f74`).

**Verdict: accept-with-fixes (minor).** The mathematics of the fix is correct and the counterexample reproduces. Two statements in the
changed text are wrong: the review status of PR #46 and the test count.

## Round-2 findings
| finding | status |
|---|---|
| Error 1 (idempotence for general T is false, not open; scope (A)) | resolved |
| Nit 1 (commit reviewed by PROJID-r1) | partly: both commits are named, but the accompanying sentence is false (error 1 below) |
| Nit 2 (lattice evidence incomplete) | resolved: cases checked against the three results files |
| Nit 3 (G1 = G2 sufficient, not necessary) | resolved: the iff is correct |

## Errors
1. **Step 3: "review PROJID-r1, PR #51, ... was of the earlier commit `2824ffc` and the fixes are not re-reviewed".** False.
   `PROJID-r2.md` (PR #57) reviewed `524096b`, the very head the note names. It was merged before this fix commit and is in the tree of
   `8d0180d`. It found Theorem I false as literally stated without connectedness and orientability, and showed how to prove h = g.
   PR #46 is now at `e9061b6`, which applies this: Theorem I assumes T closed, connected, orientable and satisfying (b); (a) follows from (b);
   G1 = G2 is proved. So "that draft records it as computed, not proved" is also out of date, and the hypotheses as listed omit
   connected and orientable (harmless for tori). **Fix:** cite PROJID-r2 and `e9061b6` (its round-2 fixes not re-reviewed), say that the draft
   now proves h = g, and add that idempotence for tori satisfying (b) then follows only conditionally on its open inputs (C1), (C2).
2. **Section 3: "`tests/test_ambient_space.py` (...; 10 passed)".** The fix adds two parametrised tests; the file now gives 12 passed.
   **Fix:** 12, and mention the split-torus test in the list.

## Gaps
1. `Math/NOTATION.md`, row 𝓗_TV(T²): "realised on any triangulation T as im P_T ⊂ 𝓗_T; its dimension is independent of T". The note's own
   counterexample refutes this for the D-003 P_T (rank 16, not 9, at k = 2). The file is in the frozen manifest, so it must not be edited by an
   agent. **Fix:** record the contradiction in the note (or `DEVIATIONS.md`) for the author.

## Citations
No source locator changed.

## Nits
1. Section 0: being a symmetric idempotent is necessary for (A) with this P_T, not sufficient (identification with A_N remains convention
   item 3). "restricted to triangulations on which ..." could say "at most to".

## Independent checks (`review/checks/notes-r3/`)
* `check_split.py`: own q-6j and own D-003 sum written from `plan/DECISIONS.md`; no repository code in either. Split torus, k = 1, 2:
  max|P−Pᵀ| = 0.500, 0.265; max|P²−P| = 0.250, 0.243; trace 2.00, 2.50; rank 4, 16. Agrees with `cylinder_projector` to 1.1e-16.
  Controls T_{2x1} and T_min pass.
* Same script, TV state sum with DG (E1) weights (v_j = (−1)^j √d_j, G = i^{−Σn}·6j): on the split torus it **is** a symmetric idempotent of
  trace 4 and 9. So the failure belongs to the D-003 formula, not to the triangulation, as the note says.
* By hand: the split is a consistently ordered torus (every edge in two triangles, χ = 0); it violates both (a) and (b).
  A H A = A iff H = 1 on im A, for A an orthogonal projector and H = diagonal ±1: correct.
* `pytest tests/test_ambient_space.py`: 12 passed. Frozen manifest OK. CI on `8d0180d`: `test` and `build` succeeded.

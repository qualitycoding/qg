# TEST_CHALLENGE: T-036, case (k=1, Lx=2, Ly=2) — gauge-search sub-check

**Status:** open, carried to G-001 per D-016. The frozen file `tests/test_projectors.py` has **not**
been modified, skipped, xfailed, or weakened. `sha256sum -c tests/FROZEN_MANIFEST.sha256` still reports
`tests/test_projectors.py: OK`.

## Item

`tests/test_projectors.py::test_T036_tents_product_and_Hloc[1-2-2]`, specifically the block guarded by
`if (k, Lx, Ly) == (1, 2, 2):` (lines ~71–85), which searches for a diagonal ±1 gauge `S` such that
`diag(S) @ Pst @ diag(S) == Q` (`Q = ∏ P_v` from `vertex_projectors`, `Pst = cylinder_projector`), and
asserts the residual is `< TAU_NUM`.

## Evidence

**1. The implementation matches D-003 and D-004 literally.** `research/reviews/S-006-review.md` checks
`cylinder_projector` against D-003 argument-by-argument; the tent formula in
`src/tvtorus/projectors.py::vertex_projectors` is a line-for-line translation of D-004's stated formula
and of `research/spikes/spike_tent_tv_convention.py` (the `(-1)^t · dim(t)` prefactor, the per-triangle
`i^{-Σ6 labels} · sixj(...)` factor, and the `edge_weight` product all correspond term for term; verified
by inspection, not just by the passing unit tests below).

**2. `T-035`, and the non-gauge assertions inside `T-036`, all pass** for `(1,2,2)`: `Q` is symmetric
idempotent with `rank = (k+1)^2 = 4`, `H_loc` has the correct integer spectrum and kernel dimension. Only
the `(1,2,2)`-specific gauge-search block fails.

**3. Per D-016, the reference spike code was run independently of `tvtorus`** (not just re-reviewed):
`research/spikes/spike_r5_tv_lib.py` + the tent formula from `spike_tent_tv_convention.py` (inlined) for
`Q`, and `research/spikes/spike_staircase_cylinder_lattice.py::run` (which itself imports
`spike_tv_cylinder_projector.setup` and `spike_tent_vertex_projectors.{lattice,basis_states}`) for `Pst`,
on `(k=1, Lx=2, Ly=2)`. Both are idempotent (`|Q²−Q|`, `|Pst²−Pst| ~1e-16`) with `Tr = 4`. Applying the
**exact single-seed greedy algorithm from the frozen test** to this fully independent pair reproduces the
identical failure: `max|diag(S) Pst diag(S) − Q| = 0.24999999999999944` — the same number, to full
precision, as with the `tvtorus` translation. This rules out a translation bug: the discrepancy is a
property of the reference construction plus the test's search algorithm, not of `src/tvtorus`.

**4. Root cause: the basis splits into 4 disconnected components under the "both `Pst[i,j]` and `Q[i,j]`
non-negligible" adjacency relation**, each of size 8 (for `N=32`):
```
[0, 4, 10, 14, 17, 21, 27, 31]
[1, 5, 11, 15, 16, 20, 26, 30]
[2, 6, 8, 12, 19, 23, 25, 29]
[3, 7, 9, 13, 18, 22, 24, 28]
```
The frozen test's search seeds only `S[0]=1` and propagates via `abs(Pst[i,j]) > 1e-9` from
already-assigned rows; once propagation stalls it force-sets every still-unassigned entry to `+1`
(`S[S == 0] = 1`). This is correct only if the whole basis is one connected component. Here, three of
the four components (24 of the 32 basis states, everything except the component containing index 0) are
never reached by propagation and are blanket-assigned `+1`, which is not in general the sign pattern
those components need relative to each other — e.g. within component `[3,7,9,13,18,22,24,28]`,
`Q[3,7] = -0.125` while `Pst[3,7] = +0.125`, i.e. entries `3` and `7` need **opposite** signs, but the
blanket default gives both `+1`.

Separately, the search condition also omits `abs(Q[i,j]) > 1e-9` (checking only `Pst`), so in principle a
tiny floating-point residual in `Q` at a location where `Pst` is not small could also produce a
noise-driven sign; this was not the proximate cause here (the failing entries have `|Q|=|Pst|=0.125`,
not noise-level) but is a second latent gap in the same block.

**5. A valid diagonal ±1 gauge does exist.** Coloring each of the 4 components independently by BFS
(assign `S[0]=1` in whichever component contains it; for each further component, seed its own first
node to `+1` — any relative sign between components is valid since both `Pst` and `Q` vanish across
component boundaries) gives a globally consistent `S` (0 frustrated edges among all `(i,j)` with both
`|Pst[i,j]|>1e-9` and `|Q[i,j]|>1e-9`) with
`max|diag(S) Pst diag(S) − Q| = 4.58e-16` — machine precision, `~1e6×` inside `TAU_NUM = 1e-10`. This
holds for both the `tvtorus` matrices and the independent spike matrices (diagnostic scripts run this
session; not committed, since they are throwaway verification, not part of the deliverable — the
essential computation is reproduced in the proposed fix below).

## Conclusion

D-026's claim — "P_T … agrees with the TV-normalised tents up to a diagonal ±1 change of basis" — **is
true** for `(k=1, Lx=2, Ly=2)` and is now verified to machine precision. The frozen test's specific
single-seed gauge-search *algorithm* has a gap (doesn't handle a basis with more than one connected
component under the support relation) and reports a false failure. `src/tvtorus/projectors.py` requires
no change.

## Proposed fix (not applied — frozen file; for human/reviewer decision)

Replace the single-seed propagation with a per-connected-component version, e.g.:

```python
if (k, Lx, Ly) == (1, 2, 2):
    Pst = np.asarray(cylinder_projector(T, k))
    n = Q.shape[0]; S = np.zeros(n)
    for start in range(n):
        if S[start] != 0:
            continue
        S[start] = 1  # arbitrary seed sign for a new component; components never interact
        changed = True
        while changed:
            changed = False
            for i in range(n):
                if S[i] == 0:
                    continue
                for j in range(n):
                    if S[j] == 0 and abs(Pst[i, j]) > 1e-9 and abs(Q[i, j]) > 1e-9:
                        sg = np.sign(Q[i, j] / Pst[i, j])
                        assert sg != 0, f"gauge undefined at ({i},{j})"
                        S[j] = S[i] * sg; changed = True
    assert np.abs(np.diag(S) @ Pst @ np.diag(S) - Q).max() < TAU_NUM
```

This also adds the missing `abs(Q[i, j]) > 1e-9` guard (item 4, second paragraph). This is a proposal
only — the frozen file is not edited pending a human/reviewer ruling, per HANDOFF.md ("do not edit,
skip, xfail, or weaken it").

## Impact while open

`pytest -q tests/test_projectors.py` reports 1 failed (`test_T036_tents_product_and_Hloc[1-2-2]`) in the
otherwise-green suite; every other T-030..T-038 case, and the non-gauge assertions within this same
parametrization, pass. This is recorded in `DEVIATIONS.md` (S-008-D1) and carried to **G-001** per D-016
("halt at G-001 with the failing case") — it does not block S-009 onward, since M-002/M-005 (rank,
kernel dimension, integer spectrum) are independently established by the passing checks and do not rely
on this specific gauge-search block.

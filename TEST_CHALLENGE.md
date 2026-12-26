# TEST_CHALLENGE: T-036, case (k=1, Lx=2, Ly=2) — gauge-search sub-check

**Status: RESOLVED (2026-09-22).** Fixed under an explicit human ruling at Gate G-001 (`GATE-G-001.md`,
`proceed-with-rescope` response: *"Test challenge - ok, rewrite the test, analyse why the test was
originally written incorrectly and record the steps you should have taken so that the test would have
been correct from the outset."*). `tests/test_projectors.py` has been amended (per-component gauge search,
see "Fix applied" below); `tests/FROZEN_MANIFEST.sha256` has been regenerated for that one file only under
the same explicit authorization (this is normally a planning-only action per `tools/freeze.sh`'s own
comment — done here only because the human directly instructed the rewrite at the designed gate for
exactly this kind of ruling). Everything below "Fix applied" was written *before* the ruling and is kept
verbatim as the investigation record; "Fix applied" and "Root-cause-of-the-test-bug analysis" below are
new.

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

## Fix applied (2026-09-22, under G-001 human ruling)

Replaced the single-seed propagation with a per-connected-component version (exactly the code proposed
above, plus one additional sanity assertion) in `tests/test_projectors.py`:

```python
n = Q.shape[0]
S = np.zeros(n)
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
                    assert sg != 0, f"gauge undefined at ({i},{j}): Q and Pst both nonzero but sign is 0"
                    S[j] = S[i] * sg
                    changed = True
assert np.all(S != 0), "gauge search left some basis state unvisited by any component seed"
assert np.abs(np.diag(S) @ Pst @ np.diag(S) - Q).max() < TAU_NUM
```

Two changes from the original: (a) the search seeds **every** unvisited index, not just index 0, so it
finds an internally-consistent gauge within each connected component regardless of how many components
exist — this is strictly more general and costs nothing when there genuinely is only one component; (b)
the propagation edge now requires **both** `abs(Pst[i,j]) > 1e-9` and `abs(Q[i,j]) > 1e-9` (the original
checked only `Pst`), matching what the gauge relation actually needs; (c) an explicit
`assert np.all(S != 0)` turns "some state never got assigned" into an immediate loud failure instead of
letting a blanket `S[S==0]=1` default paper over it. Verified: `pytest -q
"tests/test_projectors.py::test_T036_tents_product_and_Hloc"` — all 3 parametrizations pass, including
`[1-2-2]`, with a residual `~4.6e-16` (matching the independent verification in item 5 above to the digit).
Full-file and full-suite reruns are recorded in `DEVIATIONS.md` S-008-D1 (resolution note).

## Root-cause-of-the-test-bug analysis (requested at G-001: why was this test wrong, and what should have
## produced a correct test from the outset?)

**Why it was wrong.** The gauge-search block was written as if finding *a* valid diagonal ±1 gauge were
always a single connected search from one arbitrary starting point — i.e., it silently assumed the graph
on basis states, with an edge wherever `Pst[i,j]` and `Q[i,j]` are both non-negligible, is connected. That
assumption was never stated, checked, or justified anywhere in the test; it also isn't true here (4
components of 8 states each, for `(k=1, Lx=2, Ly=2)`, `N=32`). Once propagation from the single seed
stalled, the remaining 24 states were defaulted to `+1` by `S[S==0]=1` — a *silent* fallback with no
signal that it had been invoked at all, let alone that the default sign it chose might be wrong for a
whole component. The test only caught the resulting error because of the strong final assertion
(`max|diag(S) Pst diag(S) − Q| < TAU_NUM`), which is good design — but the procedure feeding that
assertion its candidate `S` was the actual defect, and nothing in the test's own structure would have
caught a *smaller*, coincidentally-passing version of the same mistake (e.g. if the wrong default sign had
happened to still satisfy the tolerance on some other lattice/k case, the bug would have passed silently).

**Why the connectivity assumption was a plausible-looking but avoidable mistake.** `Pst` and `Q` are both
symmetric operators built from a lattice construction with discrete symmetry (translations/reflections of
the `2×2` torus lattice at `k=1`); operators built to respect a symmetry are, generically, reducible —
block-diagonal in a basis adapted to the symmetry's orbits — rather than acting irreducibly on the whole
space. A single connected component is the special case, not the default, for exactly this kind of
construction. The test conflated "a valid gauge always exists" (true, and the only claim D-026 actually
makes) with "a single greedy walk from one arbitrary seed always finds it" (an unrelated, much stronger,
and in this case false, algorithmic claim).

**Steps that would have produced a correct test from the outset:**

1. **Write graph-search code embedded in a test with the same rigor as production code**: state its
   precondition explicitly (e.g. a docstring/comment: "requires the Pst/Q support graph to be connected")
   *and* either prove that precondition for the specific case being tested, or — far simpler here — write
   the algorithm so it does not need the precondition at all. Seeding every unvisited node (the fix above)
   is not materially more code than seeding only index 0, is unconditionally correct whether the graph
   turns out to have one component or many, and has no meaningful runtime cost at this problem size. The
   generically-correct version should have been the first version written, not a special-cased patch
   discovered later.
2. **Never let a "some elements weren't determined" branch default silently.** `S[S==0]=1` hid exactly the
   information (24 of 32 states were never actually visited by the search) that would have flagged the bug
   immediately. Any such fallback in test infrastructure should either be removed (as done here, by making
   every state reachable by construction) or paired with an assertion that the fallback path was never
   taken, so an unmet assumption fails loudly and immediately rather than silently feeding a
   possibly-wrong value into a later numeric check.
3. **Before trusting a nontrivial algorithm written *for* a test, test the algorithm itself** against a
   small synthetic case with a known, hand-checkable answer (e.g. a toy 2-component block-diagonal
   `Pst`/`Q` pair with a known correct gauge) — this is the same "test your test helpers" discipline
   applied to production code, and would have caught the single-component assumption in isolation, before
   it was ever run against the real `(1,2,2)` data.
4. **Bring domain intuition to bear at test-design time, not only at debugging time.** The operators under
   test are built from a symmetric lattice construction; a test author reasoning from that structure
   (rather than treating `Pst`/`Q` as generic dense matrices) would have anticipated reducibility/multiple
   orbits as the default expectation, and designed the search to handle it rather than assume it away.
5. **Strengthen the frozen-test adversarial-review checklist** (plan 2E's review rounds, which this test
   passed before being frozen) to explicitly ask, for any test that embeds its own search/solver/heuristic
   algorithm rather than a single direct assertion: "does this algorithm's correctness depend on an
   unstated structural assumption about the specific inputs under test (connectivity, uniqueness,
   genericity, non-degeneracy, ...), and if so, is that assumption checked, proven, or made unnecessary by
   construction?" This specific gap should have been caught by that review process; it wasn't, and this
   question is the concrete addition that would have caught it.

## Impact (resolved)

`pytest -q tests/test_projectors.py` now passes all T-030..T-038 cases, including
`test_T036_tents_product_and_Hloc[1-2-2]`. `DEVIATIONS.md` S-008-D1 is updated with a resolution note;
`math/EVIDENCE_LOG.md`'s M-005 entry no longer needs to carry this as an open caveat.


# TEST_CHALLENGE: T-090, the ban on "for every k"

**Status: RESOLVED (2026-12-26), under author authorisation** ("Yes draft the manuscript update as a pr" (2026-12-26), in reply to a question that named the change to D-023, D-026 and the frozen test T-090).

- **Item:** `tests/test_manuscript.py::test_T090_no_withdrawn_claims_asserted`, first pattern.
- **Why:** the test was written when the results were numerical for k = 2..12. M-010 and M-011 are now proved for every k ≥ 2 and k ≥ 1.
- **Fix applied:** "for all/every/any/arbitrary k" is accepted only if followed at once by `\ge 1`, `\ge 2` (or `\geq`). The bare phrase, every phrase about Λ, "(k+1)-fold", "any finite" and the withdrawn v1 phrases are rejected as before.
- **Manifest:** only the `tests/test_manuscript.py` line changed (`61a1418d…` → `9249f539…`).

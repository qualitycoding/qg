# Review AMBIENT, round 2 — fresh Sonnet reviewer (issue #39)

**Item.** `Math/Proofs/ambient-space-sources.md` at `50c2f74` (branch `fix-39-notes`, draft PR #53). Round-1 reviewed commit:
`33574f114e3e1dbbf51178532ddfe0bee47e9202`. Round-1 review: `Math/reviews/AMBIENT-r1.md` (branch `review-39-x001-amb`, PR #48).

**Verdict: accept-with-fixes (minor).** Every round-1 finding is resolved or recorded as open. One sentence introduced by the fix
(and repeated in section 4) is inaccurate: idempotence of D-003's `P_T` on general triangulations is not merely open, it fails.

## Round-1 findings
| finding | status |
|---|---|
| Error 1 (M-001/M-005 cited for idempotence of P_T) | resolved: M-007 (certified k), M-001 described as conditional, numerical lattices match `results/lattice_staircase.json` |
| Gap 2.1 / nit 1 (Step 4 rests on the zero-extension convention) | resolved |
| Gap 2.2 (test not independent) | resolved; the description matches `tests/test_ambient_space.py` (10 passed) |
| Gap 2.3 (full-space operator definition) | resolved; row vanishing from the bottom factor and column vanishing from the top factor checked against the triads |
| Gap 2.4 (P_T = A_N not derived) | honestly recorded as open (convention item 3, section 4) |
| Nit 2 | nothing requested |
| Nit 3 (pointer to `SU2kFusionRules.lean`) | resolved |

## Errors
1. **Step 3, "for a general triangulation and general k it is open"; section 4, "OPEN: idempotence of P_T for triangulations other than
   T_min".** The premise (real symmetric idempotent) is false for some torus Delta-complexes of the kind the note covers. Take `T_min` and
   split one triangle from a new interior vertex (V=2, E=6, F=4, new vertex of degree 3). `cylinder_projector` then gives
   k=1: symmetry error 0.50, `max|P^2-P|` = 0.250, trace 2.00 (not 4), rank 4; k=2: 0.27, 0.243, 2.50 (not 9), rank 16
   (`check_general_T.py`; the control `T_{2x1}` passes). So `P_T` is not Z(Sigma x I) there, and statement (A) with this `P_T` cannot
   hold for an arbitrary triangulation in the sense of image = coimage of a symmetric idempotent. The draft the note cites already
   reports such failures (PROJID-r1 G5; draft PR #46, section 4: "`cylinder_projector` ... should not be used for other T").
   **Fix:** say that for general Delta-complexes idempotence (and symmetry) of the D-003 formula **fails** (give an example or cite
   PR #46 section 4 as pending), and that what is open is the case of triangulations satisfying that draft's conditions (a), (b)
   beyond the computed ones; scope (A) accordingly. Step 4 (vanishing on inadmissible labellings) is unaffected.

## Gaps
None new.

## Citations
The description of draft PR #46 matches its current head `524096b` (conditions on T; `P_T` = diagonal signs times A; `h = g` computed,
not proved). Round-1 source locators were not changed and I did not re-read them.

## Nits
1. PROJID-r1 reviewed `2824ffc`; PR #46 is now at `524096b` and says its fixes are not re-reviewed. "accept-with-fixes" could carry the commit.
2. The numerical evidence listed for larger lattices is incomplete: `results/m005_staircase_fast.json` also has staircase results for
   further cases (e.g. T_{2x1} at higher k, T_{2x2} k=2). Optional.
3. "idempotence of P_T would also need G1 = G2": equality is sufficient; what is needed is only G1 G2 = 1 on the image of A.

## Independent checks
Scripts and outputs in `Math/reviews/checks/notes-r2/`.

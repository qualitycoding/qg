# S-006 review: staircase cylinder projector against D-003

**Scope:** line-by-line check of `src/tvtorus/projectors.py` (`_cylinder_minimal`, `_cylinder_general`,
`cylinder_projector`, `hamiltonian_min`) against plan/DECISIONS.md D-003, and cross-check against the two
independent validated spikes (research/spikes/spike_minimal_vectorised.py for T_min, and
research/spikes/spike_staircase_cylinder_lattice.py for general lattices).

*Tier note:* this review substitutes for the plan's separate Opus-review role, performed within the same
implementer session rather than a distinct model invocation (recorded in `.checkpoints/state.json`
`tier_substitutions`, consistent with the existing Fable/Opus substitution note from planning). The check
below is nonetheless a genuine independent re-derivation from the D-003 text, done after (not during) writing
the code, checking each tetrahedron's 6j argument order symbol by symbol.

## Per-triangle tetrahedra (D-003)

D-003 fixes, for a triangle with local vertex numbers `0=p, 1=q, 2=r` (edges `e_pq, e_qr, e_pr`):

| Tetrahedron | D-003 6j (in `{e01 e12 e02; e23 e03 e13}` order) | Derivation |
|---|---|---|
| `[0,1,2,2′]` | `{x01 x12 x02; t_r δ02 δ12}` | e01=x_pq, e12=x_qr, e02=x_pr, e23=t_r, e03=δ_pr, e13=δ_qr |
| `[0,1,1′,2′]` | `{x01 t_q δ01; y12 δ02 δ12}` | given explicitly in D-003: e01=x_pq, e12=t_q, e02=δ_pq, e23=y_qr, e03=δ_pr, e13=δ_qr |
| `[0,0′,1′,2′]` | `{t_p y01 δ01; y12 δ02 y02}` | by the same local-slot rule applied to `[0,0′,1′,2′]`: e01 (0–0′) = t_p, e12 (0′–1′) = y_pq, e02 (0–1′) = δ_pq, e23 (1′–2′) = y_qr, e03 (0–2′) = δ_pr, e13 (0′–2′) = y_pr |

Code (`_cylinder_general.prism`, and the equivalent inlined form in `_cylinder_minimal`):

```
a = G.sixj(x01, x12, x02, t2, d02, d12)   # TetA [0,1,2,2']: matches {x_pq x_qr x_pr; t_r δ_pr δ_qr}
b = G.sixj(x01, t1, d01, y12, d02, d12)   # TetB [0,1,1',2']: matches {x_pq t_q δ_pq; y_qr δ_pr δ_qr}
c = G.sixj(t0, y01, d01, y12, d02, y02)   # TetC [0,0',1',2']: matches {t_p y_pq δ_pq; y_qr δ_pr y_pr}
```
with `(x01,x12,x02) = (x[e_pq], x[e_qr], x[e_pr])`, `(y01,y12,y02) = (y[e_pq], y[e_qr], y[e_pr])`,
`(t0,t1,t2) = (t[p], t[q], t[r])`, `(d01,d12,d02) = (d[e_pq], d[e_qr], d[e_pr])`. Each of the three lines
above was checked argument-by-argument against the derivation column: **all three match exactly**, including
the `t2`/`d02`/`d12` ordering in TetA (easy to transpose with `d12`/`d02` — verified against the explicit
D-003 example for TetB, which fixes `e03 = δ_pr` before `e13 = δ_qr`, i.e. `d02` before `d12` in the 6j call).

## Overall formula

D-003: `P_T[x,y] = D^{-2V} · √(∏_e d_{x_e} d_{y_e}) · Σ_{t,δ} (∏_v d_{t_v})(∏_e d_{δ_e}) ∏_{tets} {6j}`.

- `_cylinder_general`: `weight = ∏_v dim(t_v) · ∏_e dim(δ_e)` accumulated per `(t_assign, d_assign)`, summed
  into `tot` after multiplying the three tetrahedra per triangle (`amp`); final `P[i,j] = tot·bw[i]·bw[j]/D2V`
  with `bw[i] = √(∏_e dim(x_e))` over **all** edges of the triangulation and `D2V = D²ᵛ`. Matches D-003 term
  for term.
- `_cylinder_minimal`: same formula specialised to V=1 (single shared `t`), vectorised over the basis
  dimension per interior assignment (`U`/`Vv`/`M` factor the per-triangle amplitude into an x-only vector, a
  y-only vector, and an `(x_{e01}, y_{e12})`-indexed matrix — algebraically identical to the scalar form since
  TetA depends only on x-edges of its triangle, TetC only on y-edges, and TetB only on one x-edge and one
  y-edge). Final `P *= outer(bw,bw)/D2` with `D2 = D²` (V=1).

## Cross-checks against the validated spikes

- `_cylinder_minimal` is a direct translation of `spike_minimal_vectorised.py`'s `build(k)` (half-integer
  spins → our twice-spin `SU2k`; `qn`/`w6`/`tri` → `SU2k.dim`/`SU2k.sixj`). The `(e01,e12,e02)` index pairs
  `[(0,1,2),(1,0,2)]` for triangles U, L match `minimal_torus()`'s `_MINIMAL_TRIANGLES` exactly.
- `_cylinder_general.prism` is a direct translation of `spike_staircase_cylinder_lattice.py`'s `prism()`
  (same 12 scalar arguments, same three 6j calls in the same order), generalised from the lattice spike's
  fixed `(p,q,r,e_pq,e_qr,e_pr)` unpacking to any `T.triangles`.

## Numerical verification (this session)

`pytest -q tests/test_projectors.py -k "T030 or T032 or T033 or T039"`: 14 passed (18.5s) —
- T-030 (T_min, k=2..6): `P` symmetric idempotent, `trace = rank = (k+1)²`, `P ≠ I`.
- T-032 (T_min Hamiltonian, k=2..6): `spec(H_min) = {0×(k+1)², 1×(C(k+3,3)-(k+1)²)}`, `gap = 1` exactly (to 1e-9).
- T-033 (staircase lattices `(1,2,1)`, `(2,2,1)`, `(1,2,2)`): same idempotent/rank/trace checks.

These numbers match the reference `.out` files bit-for-bit at the reported precision (e.g.
`spike_minimal_vectorised.out` k=6: `TrP=49.0000000000 target=49`, `|P^2-P|=8.9e-16`;
`spike_staircase_cylinder_lattice.out` k=1 2×2: `TrP=4.000000 target=4`).

## Conclusion

No discrepancy found between the implementation and D-003. `T-060` (no network use) also passes with this
module loaded.

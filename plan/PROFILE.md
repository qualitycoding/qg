# Profile record (Rule 0)

Task: **Remediate the Turaev-Viro torus "spectral gap" paper and code** (Zenodo 10.5281/zenodo.20395773 v1; legacy code codeberg.org/ghsc-research/hamil-3-qg-pos-cosmo @ 3d5890d).

## Active profiles

| Profile | Active | Justification |
|---|---|---|
| `software` | yes (implied by `computational`) | A corrected, tested Python package `tvtorus` replaces the legacy scripts. |
| `math` | yes | The correction states theorems (projector spectrum, integer spectrum, counting formula) and cites the TV torus dimension. |
| `computational` | yes | Every reported number comes from exact diagonalisation / state sums whose correctness depends on computation. |
| `publication` | yes | Deliverables: a correction note (Zenodo new version, optional arXiv gr-qc), an erratum statement, and an archived reproducibility package. |

## Mode flags

| Flag | Value | Reason |
|---|---|---|
| `math.exploration` | `true` | Whether any well-defined, genuinely k-dependent spectral quantity worth reporting exists is unknown (A-011). Handled by 2A.0 and conjecture X-001. |
| `software.deploys` | `false` | No running service. The Zenodo deposit, arXiv submission and Codeberg mirror are publication/archive actions governed by gate G-002, not deployments. |

## Not-applicable (N/A) sections

- `plan/OPERATIONS.md` — requires `software.deploys` (false). Not created, not required.
- Rule 2B.3 "Deployment tests" — requires `software.deploys`. Not created.
- Rule 3.2 "Operational forks" (staging deploy / health check / monitoring alert) — requires `software.deploys`. Not written.
- Rule 3.4 bullet "`plan/OPERATIONS.md`" — N/A.
- Rule 3.5 bullet "pointer to `plan/OPERATIONS.md`" — N/A.
- Rule 2A.5 and `math/formal/` — formal checking not required (A-010). Not created.
- Phase 4 lens "software deployment 6-months-after scenario" is replaced by the `[software]` 6-months-after-release scenario applied to the released package (the lens itself stays applicable because `software` is active).

All other sections apply.

# Decisions (D-###), interfaces and decision rules

## Planning decisions

**D-001 — Earlier run's planning records moved to `history/`.** The layout of 1.1 reuses paths that the
previous run (`tvrem-20260921T161309Z`) already occupied (`plan/`, `research/` logs, `premortem/`,
`HANDOFF.md`, `.checkpoints/`). Those records were moved unchanged with `git mv` to
`history/run-tvrem-20260921T161309Z/` so that this run's artefacts sit at the protocol's paths and the
earlier records keep their history. Kept in place: `src/`, `tests/`, `scripts/`, `tools/`, `configs/`,
`results/`, `figures/`, `math/`, `manuscript/`, `release/`, `review/`, `legacy.bundle`,
`research/original_v1_materials/`. Rejected alternative: a fresh orphan branch, which would cut the
evidence chain the paper builds on. Checked: no code or test reads a moved path (search recorded in
`research/rounds/round-1.md`).

**D-002 — Store tags.** Use existing taxonomy tags (A-017) rather than the intake proposals
`domain:topological-quantum-field-theory` and `subject:turaev-viro-torus-spectrum`, which are not in either
store's `TAXONOMY.md`; `domain:quantum-gravity` is defined there to include Turaev–Viro lattice models.
One new subject tag, `subject:edge-flip-hamiltonian`, is added to the knowledge store's taxonomy at `S-KNOW`.

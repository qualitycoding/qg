# Profile record (Rule 0)

Run: `v1tn-20261108T210247Z`. Branch: `gen-20261108T210247Z-v1-tn-gap-correction`.
Protocol: *Hardened TDD, verification & pre-mortem planning protocol*, v3.15
(`qualitycoding/skills`, `protocols/planning-protocol.md` at `b110439`).

Task: plan the gap analysis of the v1 paper (Zenodo `10.5281/zenodo.20395773`) and the technical note that
extends it (Zenodo `10.5281/zenodo.20524252`) against the code and records in this repository; patch
every gap that is not yet covered; and produce **one paper** that corrects both records (A-104).

## Active profiles

| Profile | Why |
|---|---|
| `math` | The paper states mathematical results (ground-space dimension, spectrum of a projector, the Edge-Flip operator's spectrum and kernel) that need an evidence class each (Rule 7). |
| `computational` | Every corrected number is produced by code from committed results (spectra, zero-mode counts, gaps). Implies `software`. |
| `software` | Implied by `computational`: the `tvtorus` package gains an Edge-Flip module, tests and a CLI target. |
| `publication` | The deliverable is a manuscript and a Zenodo deposit package. |

## Mode flags

| Flag | Value | Why |
|---|---|---|
| `math.exploration` | `false` | The statements to be proved or refuted are already named by the two documents (A-106). New statements found necessary become proof obligations `M-###`. |
| `software.deploys` | `false` | Nothing is deployed or operated. The Zenodo deposit is a publication action behind `G-002`, not a deployment. |
| `audio` | `false` | No sound is produced. |
| `courseware` | `false` | No learner-scored material. |

## Environment class

`stable` (Claude cloud session; see `.checkpoints/state.json` `environment` and `research/rounds/round-1.md`).
`[ephemeral]` sections (1.5, the ephemeral parts of 3.4) are N/A.

## Not-applicable sections

| Section | Reason |
|---|---|
| 1.5 Ephemeral-environment protections | Environment class `stable`. |
| 2A.0 Exploration | `math.exploration = false`. |
| 2A.5 Formal checking | No statement requires `formally-checked` (A-107). |
| `math/formal/` | As above. |
| `math/EXPLORATION.md` (new entries) | As 2A.0. The file is kept from the previous run as history; this run adds nothing to it. |
| `plan/OPERATIONS.md` | `software.deploys = false`. |
| 2B.3 Deployment tests | `software.deploys = false`. |
| 3.9 items 5–6 (Android, iOS) | No mobile platforms at intake (A-121). |
| 3.10 Audio listening validation | `audio = false`. |
| 3.11 Learning-exercise pathway | `courseware = false`. |
| 3.4 `[software, if software.deploys]` runbook | `software.deploys = false`. |

## Records kept from earlier runs

The previous planning run (`tvrem-20260921T161309Z`) and its implementation are complete. Its planning
records (plan, research logs, pre-mortem, checkpoints, gate records, deviations, logs) were moved
unchanged to `history/run-tvrem-20260921T161309Z/` (D-101). The code (`src/`, `tests/`, `scripts/`,
`tools/`), the results, the figures, the mathematics (`math/`), the manuscript (`manuscript/`), the
release records (`release/`) and the review (`review/`) stay in place: they are the evidence this run
analyses and extends.

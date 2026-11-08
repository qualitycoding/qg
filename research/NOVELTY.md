# Novelty and prior-art search (R2b)

**Intended contribution (A-131):** a single correction of the v1 record and the technical note, showing
which claims fail and why, with reproducible code. No new physics is claimed.

## Queries
| # | Date | Database / engine | Query | Result |
|---|---|---|---|---|
| 1 | 2026-11-08 | Zenodo REST search | `creators.name:"G.H.S.C. Research"` and six variants (DOI strings, title words) | Found the technical note (record 20524252); no other record by the creators. |
| 2 | 2026-11-08 | Web search | Turaev Virelizier "On two approaches to 3-dimensional TQFTs" Drinfeld center Turaev-Viro Reshetikhin-Turaev theorem | TV = RT(Z(C)) for spherical fusion C is published (arXiv:1006.3501; monograph 2017). |
| 3 | 2026-11-08 | Web search | F-move Hamiltonian theta graph torus one-vertex triangulation edge flip quantum 6j kernel mapping class group invariants Levin-Wen | No work defining or analysing 3I − ΣF_x on the theta graph. Theta-graph flips relate adjacent one-vertex triangulations (Martelli survey). |
| 4 | (earlier run) | see `history/run-tvrem-20260921T161309Z/research/NOVELTY.md` | TV/Levin–Wen spectral gap; Hamiltonian-constraint TV | Prior art: BDG14, DG17, NP05; no non-integer TV gap claim. |

Forward and backward citation chasing: the closest works for the correction (TV92, LW05, KKR10, Ver88, MT92,
BDG14, DG17) were chased in the earlier run; nothing in this run changes them. The technical note cites no
literature.

## Rating
`incremental` for the correction as a whole (it corrects records; its mathematics is standard). The new
statements M-011..M-015 about the note's operator are elementary facts about a specific ad hoc operator,
reported as corrections, not as contributions. Not `anticipated`: no earlier correction of either record
exists (query 1).

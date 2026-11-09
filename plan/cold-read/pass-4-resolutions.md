# Cold read pass 4 — resolutions

| Item | Resolution |
|---|---|
| 1 | S-108 action 5 and D-118 also ignore `stdout_head` (wall-clock time in the legacy script's output). |
| 2 | S-112 action 11 rewrites caveat (i) with `\valMaxSymErrAll` after the P10 recomputation. |
| 3 | D-128 prescribes the Supplemental S1 sentence per gauge outcome and Q5 answer (new macro `\valGaugeMaxResidual` from `results/gauge_t2x2_k2.json`); S-112 action 12 applies it. |
| 4 | D-112/D-128: no new vectorised implementation in this run; S-109 uses `cylinder_projector(…, assume_symmetric=False)` with a stated extrapolation; G-001 Q5 asks about follow-up work. |
| 5 | Convention 1 prefix adds `PATH="$PWD/.venv/bin:$PATH"` (bare `python` in T-136/T-138 and make recipes resolves to the venv); every literal command updated. |

The pass-4 reader ran `ls plan/cold-read | head -2` once by mistake (two file names shown, no content read).

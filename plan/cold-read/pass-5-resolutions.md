# Cold read pass 5 (last allowed) — resolutions

| Item | Resolution |
|---|---|
| 1 | S-112 action 1 also sets `pdftitle` in `preamble.tex` to the new title (deposit title comes from PDF metadata). |
| 2 | S-111 action 2 adds `\valGaugeMaxResidual` (format and "not computed" text defined). |
| 3 | S-108 memory pre-flight: measured 4.3 GB for explore_x001 [2,3,2]; 10 × 8N² bytes for other cases; 60 % rule. |

Pass limit reached (3.6.3). Unverified-by-cold-read amendments are risk R-113, re-checked in pre-mortem round 1.
The pass-5 reader's `grep -rl` listed file names under plan/cold-read/ once (no content read).

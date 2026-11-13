# Cold read after pre-mortem round 1 — resolutions

| Item | Resolution |
|---|---|
| 1 | S-000 action 7 creates `logs/` and git-ignores `logs/*.log`, `logs/*.pid`, `results/*.partial.jsonl`; D-120: partial file deleted after the final write, deleted at start without `--resume`; S-108 re-runs `edgeflip_k1_20` without `--resume`. |
| 2 | Private-by-default: S-112 a10/a15 remove the GitHub URL; S-114 a3b writes `private`; a URL is added only after `Q7=public` (S-114 a7, D-115); G-002 response tokens for Q6–Q9 and the effect of `Q8=include` defined. |
| 3 | T-156 narrowed to repository paths with a known top-level directory and no glob (re-frozen); it remains red until S-112 a13 (REFEREE-sim.md). |

The reader ran `ls plan/cold-read` once (file names only).

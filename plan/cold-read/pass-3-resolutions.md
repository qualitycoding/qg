# Cold read pass 3 — resolutions

Note: the pass-3 reader opened pass-2 files before writing its list (recorded in pass-3.md); its items were
re-verified against the repository. Pass 4 is run by a fresh reader with strict independence.

| Item | Resolution |
|---|---|
| 1 | S-108 action 4 regenerates every result, including `legacy_edgeflip` and `edgeflip_k1_20`, at one commit (`make_figures.py` asserts one `git_commit` per figure). |
| 2 | Convention 9: memory limit from cgroup v2, then cgroup v1, then `/proc/meminfo`. |
| 3 | S-114 action 7: URL to `tree/v0.2.0`, `isSupplementedBy` tag URL (D-115), rebuild PDF and archive, commit, CI, tag — all before the human uploads. |
| 4 | GATES G-002 branches name S-114 actions 7 (fill, rebuild) and 8 (release tests). |
| 5 | S-112 outputs allow `\theoremstyle{remark}\newtheorem*{remark}{Remark}` in the preamble. |
| 6 | D-120: `stdout` removed; first 2000 characters kept as `stdout_head`. |
| 7 | D-121: all three V values for `valVoneDinfCorrect` from `results/counts.json` (cases (1,1), (2,2), (3,2) at k = 3). |

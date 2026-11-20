# Cold read after pre-mortem round 5 — resolutions

| Item | Resolution |
|---|---|
| 1 | S-108 a4: no commit between any runs of action 4 (incl. lattice_tents_optional); next commit is a5b. |
| 2 | verify tool gets `--only files`; S-114 a5b self-test downloads the v1 record files, checks fixture md5s, runs positive and three negative cases; unreachable host → self-test at a8. |

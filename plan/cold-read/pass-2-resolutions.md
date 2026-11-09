# Cold read pass 2 — resolutions

Planning-time test corrections (Test Challenge Rule, planning branch: fix, re-freeze, re-run the cold read):
| Item | Resolution |
|---|---|
| 1 | T-138 uses a probe key `zz_t138_probe` that no production record carries; still red before S-107. |
| 2 | T-134 reads `r["case"]` (the lattice record schema). |
| 3 | S-108 action 5b regenerates figures and values (T-072, T-088) after regeneration. |
| 5 | D-124: `fetch-depth: 0`. |
| 6 | D-124: `.venv/bin` appended to `$GITHUB_PATH`; Makefile exports `PATH` with `.venv/bin` (S-101). |
| 11 | D-114: never move a proof out if fewer than five `proof` environments would remain (T-143). |

Plan and interface amendments:
| Item | Resolution |
|---|---|
| 4 | S-108: `lattice_tents_optional` regenerated with `--mark-not-computed` only (both cases were not computed; never attempt the sparse build). |
| 7 | `kernel_dimension`, `gap_tn`, `tv_overlap` take `precision` (stub signatures and docstrings); D-120 says the CLI passes it. |
| 8 | D-105: arXiv = Tier 2, locate only; `cited` needs the published version; search bound named. |
| 9 | `tv_overlap` docstring defines both commutator maxima. |
| 10 | S-107: compare every file present in `committed_dir`; D-125 re-run recreates `results.before/` from git. |
| 12 | S-112 action 5 names both clauses to delete and how each sentence ends. |
| 13 | GATES/D-116: `deposit-notice` only with `deposit`, after the paper's deposit. |
| 14 | S-114: archive rebuilt and re-hashed after the DOI is filled. |
| 15 | S-114 action 1: plain-text title and description from `pdfinfo`/`pdftotext`. |
| 16 | S-112 action 10: untagged repository URL before G-002; `tree/v0.2.0` only if `tag` is approved. |
| 17 | S-000 action 7 and HANDOFF use the `parent_commit` header. |

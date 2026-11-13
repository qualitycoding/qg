# Cold read post-premortem-1 (protocol 3.6, HEAD 59bcf96)

Scope: HANDOFF.md, plan/PLAN.md (conventions 1-11, all steps), the last-commit changes, frozen tests, stubs, and
existing code. Only items that block zero-question execution are listed.

1. **Convention 11 / S-106 / S-108 action 3 / D-120 (untracked artefacts, partial-file lifecycle)**
   - Texts: convention 11 "`nohup sh -c '<command>; echo EXIT=$?' > logs/<step>-<name>.log 2>&1 & echo $! > logs/<step>-<name>.pid`";
     D-120 "The `edgeflip` task appends one JSON line per completed k to `<out>.partial.jsonl` and, with `--resume`, skips k already present; the final result is one atomic write";
     S-108 action 3 "Clean tree check: `git status --porcelain` prints nothing."
   - Why it blocks: (a) `logs/` does not exist in the repository and no step creates it before the first redirect
     (S-104 action 2), so the first detached command fails. (b) `.gitignore` ignores only `logs/*_run.log` and
     `logs/*_pid.txt`; the convention-11 files `logs/*.log` and `logs/*.pid`, and `results/edgeflip_k1_20.json.partial.jsonl`,
     stay untracked, so the whole-tree check in S-108 action 3 cannot print nothing. The plan does not say whether to
     commit, ignore or delete them. (c) D-120 does not say whether `.partial.jsonl` is deleted after the final write
     or truncated when `--resume` is absent. S-108 action 4 re-runs `edgeflip_k1_20` after S-106 has left a
     complete partial file; it does not say whether that run may use `--resume` (and so reuse S-106 records, which would
     break "every result shares one run") or must start clean. Frozen tests give no answer (the existing `.partial.json`
     of the CLI is unlinked on success; the jsonl has no equivalent rule).

2. **S-112 actions 10 and 15, S-114 actions 3b and 7, D-115, GATES G-002 Q7, T-155 (repository URL vs visibility)**
   - Texts: S-112 action 10 "replace `\url{https://github.com/qualitycoding/qg/tree/v0.1.0}` by `\url{https://github.com/qualitycoding/qg}`" versus
     action 15 "the GitHub URL appears only if `release/repo_visibility.txt` says `public` (T-155; set at S-114)";
     D-115 "`notes` names the release or, without one, the repository URL" (and S-114 action 7 adds the `tag` URL to `main.tex` and the metadata);
     frozen T-155: if `repo_visibility.txt` is `private`, neither `main.tex` nor `release/zenodo_metadata.json` may contain `github.com/qualitycoding/qg`.
     The committed `release/zenodo_metadata.json` currently has that URL in `related_identifiers` and `notes`; `main.tex` line 431 has it.
   - Why it blocks: (a) Actions 10 and 15 contradict each other. At S-112 the file does not exist (written at S-114)
     and the repository is private (R-123), so the implementer cannot decide whether to insert the URL. (b) With a
     private repository (the stated default), D-115's `notes` rule and the `tag` branch of S-114 action 7 both put the
     URL where T-155 forbids it; the plan does not say which wins (drop `notes` URL? skip the tag URL?). (c) Q7 answer
     `public` arrives after the PDF and archive are built; the plan has no branch saying to re-edit `main.tex`
     (Code and Data Availability), rebuild and re-hash, or to refuse. (d) S-114 action 3b says to determine visibility
     "via the GitHub tools", but names no tool that returns the private flag (the listed `mcp__github__*` tools have no
     repository-metadata getter), so how to set the file is undecided. (e) GATES "Allowed responses" for G-002 contain
     only `deposit`/`deposit-notice`/`tag`/`revise`/`hold`/`stop`; Q7 (`archive-only`|`public`), Q8 (keep excluded|include)
     and Q9 have no response token, and "Branches" does not say what Q8 = include does to `.gitattributes`.

3. **S-112 action 13 / frozen T-156 (paths in `\texttt{…}`)**
   - Text: "every repository path quoted in `\texttt{…}` must exist in the archive (T-156): replace `research/addendum\_k16.md` … and cite files such as `manuscript/REFEREE-sim.md` only if they are not export-ignored".
   - Why it blocks: T-156 treats as a path any `\texttt` content without a space and not starting `http`/`10.`/`arXiv:`/`Phys.` that contains `/` or ends in `.md/.json/.py/.tex/.bundle`, and asserts `ROOT/<path>` exists. The current `main.tex` has more failing items than the two named: `figure\_4\_breathing\_mode.py`, `figure\_5\_final\_scaling.py`,
     `generate\_6j\_symbols.py`, `6j\_table\_k4.json` (legacy-repository files, not at the root and not in the archive), `2026-05-26/27`,
     `codeberg.org/ghsc-research/hamil-3-qg-pos-cosmo`, `results/*.json`, `math/proofs/*.md`, and a bare `REFEREE-sim.md` (lines ≈ 296, 332, 384, 387, 395, 433, 438, 446).
     The plan prescribes a fix only for two; for the rest it is undecided whether to drop `\texttt`, rewrite as `\path`/`\emph`, or prefix a path
     (`legacy/…` is untracked and not in the archive, so a prefix cannot satisfy the test). T-156 then fails at S-112 action 7 with no sanctioned remedy.

Count: 3

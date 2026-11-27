# Adversarial review (S-ADVERSARIAL, protocol 3.8.2)

Reviewer: fresh-context adversarial reviewer. I did not write this code.
Target: branch `ccr-e10ac766-jko6y1` at `bcd513a` (S-REVIEW done). Scope: `src/tvtorus/edgeflip.py`,
`src/tvtorus/cli.py`, `src/tvtorus/provenance.py`, `scripts/make_values.py`, `tools/compare_results.py`,
configs and committed results.
Method: all experiments ran in `/tmp/adv` (scratch). No tracked file other than this one was changed. Nothing was
committed. Python was run as `env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 .venv/bin/python` (with the venv on
`PATH` where the legacy subprocess needed it).
Earlier findings in `reviews/CODE_REVIEW.md` are not repeated unless I found new evidence.

## 1. Expected behaviours checked (all held)

| Attack | Expected | Observed |
|---|---|---|
| 37 malformed configs: `k` empty, `[true]`, `[0]`, `[41]`, `[2,2]`, `[3,2]`, `[2.0]`, `["2"]`, `2`, `[1e400]`, `[NaN]`, huge int; `tv_k_max` `true`, 21, -1, 1.0, null, NaN, 1e400; `precision` `"float32"`, null, list, dict; `legacy_edgeflip` with k=21, a missing dir, no dir, the script file given as the dir; top-level list; bad JSON; `task` a list or dict | exit 2, `config error:` | all exit 2 with a `config error:` message |
| `run_legacy_edgeflip(2, "/nonexistent")` | `FileNotFoundError` | `FileNotFoundError: /nonexistent/calc-for-k-16.py` |
| Copy of `legacy/` with one appended comment line | `script_sha256` differs from `legacy_script_sha256` | `6c97648e…` vs pinned `f401b284…` (T-131 would fail) |
| Stub script that sleeps 30 s, `subprocess.run` monkeypatched to `timeout=2` | `RuntimeError` | `RuntimeError` after 2.0 s |
| NaN/inf to `ols_loglog` and `three_point_continuum`; length mismatch; fewer than 3 points; 4 points; equal V | `ValueError` | `ValueError` |
| `count_kernel` NaN, inf, empty, negative, `None`, strings | `ValueError` | `ValueError` (complex input gives `TypeError`) |
| `count_kernel([1e-9, 1e-4])` | `NumericalSeparationError` | raised |
| `flip_operators` with 0, 41, -1, `True`, `2.0`, `"2"`, `None`, `np.int64(2)` | `ValueError`/`TypeError` | as expected; also via `kernel_dimension`, `gap_tn`, `tv_overlap`, `run_legacy_edgeflip` |
| `tv_overlap` gauge `"DC"`, `None`, `["dc"]` | `ValueError` | `ValueError: unknown gauge` |
| Two concurrent `edgeflip` runs (k=1..10, one with `--resume`) on one `--out` | one complete file | one complete, valid result with k=1..10; no `.partial.jsonl` or `.tmp.*` left |
| `edgeflip --resume` with partial lines from `tv_k_max=0`, from `precision="mp50"`, and a truncated last line | stale lines ignored | k=1 and k=2 recomputed; truncated line skipped |
| `hamiltonian_tn` for k=1..20, 24, 28 | symmetric, finite, involutive flips | max asymmetry 5e-16, max involution error 2e-13 (k=28), all finite; mp50 vs float64 within 5e-15 (k=2, 5, 9) |
| `read_result` with a provenance key removed, or a truncated file | `ProvenanceError` | raised; `make_values.py` exits 1 with the message |

## 2. Confirmed breaks

### A-1 (High): `--resume` and `--mark-not-computed` in the older tasks reuse stale partial records across a config change, and across tasks

`src/tvtorus/cli.py:450-460` (`main`, generic step loop). CODE_REVIEW M-1 was fixed only for `edgeflip`
(fingerprinted `.partial.jsonl`). The `minimal`/`lattice`/`legacy`/`counts`/`explore` path reads
`<out>.partial.json` and reuses every record whose `k` (or case) matches. It does not compare the partial's
`provenance.params` or task with the current config. The final file is then written with the current `params`.

Reproduction (scratch):
```
cd /tmp/adv; PY="env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 /home/user/qg/.venv/bin/python"
echo '{"task":"minimal","k":[2,3,4],"max_dense_dim":5000,"tau_deg":1e-8}' > m1.json
echo '{"task":"minimal","k":[2,3,4],"max_dense_dim":5000,"tau_deg":0.5}'  > m2.json
echo '{"task":"legacy","k":[2,3,4]}' > m3.json
rm -f m_out.json*; $PY -m tvtorus run --config m1.json --out m_out.json --max-steps 2   # rc 4
$PY -m tvtorus run --config m2.json --out m_out.json --resume                          # rc 0
# -> provenance.params.tau_deg == 0.5, but records k=2,3 were computed with tau_deg = 1e-8
rm -f m_out.json*; $PY -m tvtorus run --config m1.json --out m_out.json --max-steps 1
$PY -m tvtorus run --config m3.json --out m_out.json --resume                          # rc 0
# -> a result labelled task "legacy" whose first record is a *minimal* record (keys N, eigenvalues, gap, idem_err ...)
```
Impact: the exit code is 0, and the provenance misstates how the records were computed, or for which task. I found
no evidence that a committed result was produced this way (T-132 shows clean-tree provenance, and S-108
regenerated without `--resume`), but the tool silently produces results with false provenance.
Fix: store a fingerprint in the partial file (task, every param except bookkeeping, package version and source
hash; see A-2). On `--resume`/`--mark-not-computed`, if it differs, discard the partial or exit 2 with
`config error: partial file was produced with a different config`.
Frozen test that should have caught it: none. T-054 covers only the happy path (same config). New test requested:
resume with a changed `tau_deg` and with a changed task must not reuse records.

### A-2 (Medium): the `edgeflip` resume fingerprint ignores code identity, and resumed records are not validated

`src/tvtorus/cli.py:309-339`. `_fingerprint` = `{"precision", "tv_k_max", "tvtorus": "0.2.0"}`.
`__version__` has been 0.2.0 since commit `2af01e1`. `src/tvtorus/edgeflip.py` has changed several times since
then (for example `bcd513a`, `1876efd`). Records computed by earlier code are therefore reused after a source
change. The final file then carries the *new* `git_commit`. D-120 and D-125 rely on "every record is recomputed at
S-108's commit", so this is a provenance hole. `_read_partial` also accepts any record shape:
```
cd /tmp/adv && env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 /home/user/qg/.venv/bin/python t4.py
# partial line {"fingerprint": <current>, "record": {"k": 3, "FAKE": true, "ker_dim": 999}} -> written to the
#   result as records[2], exit 0
# partial line with record {"k": 1.0, ...} -> reused for k=1 (1.0 == 1) and written as "k": 1.0
```
Fix: add `provenance._git_commit()` (refuse to resume when it ends in `-dirty` or differs) or a sha256 of
`src/tvtorus/*.py` to the fingerprint. Validate a reused record: `type(rec["k"]) is int`, the D-120 key set, and
`tv`/`tv_dc` present exactly when k ≤ tv_k_max.
Frozen test that should have caught it: none (no test exercises `edgeflip --resume`).

### A-3 (Medium): `three_point_continuum` raises `OverflowError`/`ZeroDivisionError`, or answers wrongly, on finite inputs

`src/tvtorus/edgeflip.py:280-330`. The docstring promises `ValueError` as the only error. `g(a)` and the `c`
computation use Python float `**`, which raises `OverflowError`; `np.errstate` does not apply to Python floats.
```
from tvtorus.edgeflip import three_point_continuum as t
t([1e-300, 1, 1e300], [3, 2, 1])        # OverflowError (34, 'Numerical result out of range')
t([1e100, 1e200, 1e300], [3, 2, 1])     # OverflowError
t([1, 1+1e-15, 1+2e-15], [3, 2, 1])     # ZeroDivisionError at c = (D1-D2)/(V1**-a - V2**-a)
t([1, 2, 4], [1.7e308, -0.5e308, -1.7e308])  # D1-D3 overflows to inf: ratio 0.0 (true ratio 0.647, inside
                                             # ratio_bounds (0.5, 1)), solutions [] -- silent wrong answer
```
Also, D not decreasing (for example `[1, 2, 3]`) is accepted without comment and returns `alpha = -1`. The docstring
states "D decreasing" as a precondition but does not check it (by the docstring this is allowed; noted, not counted).
Fix: compute `g` with `np.float64` arrays under `np.errstate`, or catch `OverflowError`/`ZeroDivisionError` per grid
point and skip that point. Reject a non-finite `D1-D3`/`D1-D2` and a zero denominator for `c` with `ValueError`
(or drop that root). Optionally rescale V by V1 and D by |D1-D3| before solving.
Frozen test that should have caught it: none. T-227 only covers `ols_loglog`.

### A-4 (Low): `run_legacy_edgeflip` does not check the script's output, and the CLI gives no warning for a non-pinned script

`src/tvtorus/edgeflip.py:207-251`, `cli.py:365-388`. The only checks are the shape of H and ascending `evals`.
Neither the length of `evals` nor its finiteness is checked, and NaN passes the ascending check. With a stub (or a
symlink `legacy_dir/calc-for-k-16.py -> stub`):
```
cd /tmp/adv && env OMP_NUM_THREADS=1 PATH=/home/user/qg/.venv/bin:$PATH /home/user/qg/.venv/bin/python \
   -m tvtorus run --config ll.json --out ll_out.json      # rc 0
# record: N 20, len(evals) 1, script_sha256 b5a892d1... (not the pinned f401b284...), no warning;
# NaN evals (leg_nan) also accepted with rc 0
```
T-131 catches a wrong sha and a wrong evals length in *committed* results, so no silent acceptance reaches the
paper. NaN `evals` would pass T-131. The CLI itself accepts anything.
Fix: require `len(evals) == N` and `np.isfinite(evals).all()` (else `RuntimeError`). Have the CLI print a warning
to stderr, or store `"script_pinned": false`, when `script_sha256` differs from
`tests/fixtures/zenodo_inputs.json`.

### A-5 (Low): `k` up to 40 is accepted, but k ≳ 30 cannot run, and `MemoryError` escapes as a traceback

`cli.py:57`, `cli.py:443`. Config validation allows k ≤ 40. At k=40, N=12341: the three dense flips need 3.4 GiB,
the stacked SVD needs another 3.4 GiB plus workspace, and `flip_operators` makes about 1.5 M 6j calls.
`MemoryError` is not in the caught list, so the user gets a traceback with exit 1. This contradicts the L-5
disposition ("known failures exit 1 with a message"), and there is no exit-3 path.
```
cd /tmp/adv; echo '{"task":"edgeflip","k":[40]}' > k40.json
(ulimit -v 2000000; env OMP_NUM_THREADS=1 .../python -m tvtorus run --config k40.json --out k40_out.json)
# numpy._core._exceptions._ArrayMemoryError traceback, rc 1
```
Fix: catch `MemoryError` and exit 3 like the other tasks. Optionally add a `max_dense_dim`-style budget.

### A-6 (Low): the legacy timeout does not kill grandchildren, and its message hard-codes 600 s

`edgeflip.py:228-233`. A legacy script that spawns a child process (`subprocess.Popen(["sleep","25"])`) times out
correctly (`RuntimeError` after 2 s with a short timeout), but the grandchild keeps running after
`run_legacy_edgeflip` returns (seen with `pgrep -af "sleep 25"`). The message always says "600 s".
Fix: `start_new_session=True`, and on timeout `os.killpg(proc.pid, SIGKILL)` (use `Popen` directly). Format the
timeout constant into the message. Make the timeout a module constant (for example `_LEGACY_TIMEOUT_S`) so a test
can lower it without monkeypatching `subprocess.run`.

### A-7 (Low): `count_kernel` does not validate `tol` or `min_separation`

`edgeflip.py:75-101`.
- `count_kernel([1e-12, 1], tol=nan)` returns `dim 0, smallest_nonzero_sv None`. Every value falls in neither
  class and disappears.
- `min_separation=nan` disables the separation check: `count_kernel([1e-12, 1e-6], min_separation=nan)` passes
  with separation 1e6.
- `tol <= 0` returns dim 0 silently.
- Also, `-0.0` is accepted and reported as `largest_zero_sv: -0.0`.

Fix: `ValueError` unless `tol` and `min_separation` are finite and > 0. Normalise `-0.0`.

### A-8 (Low): `ols_loglog` accepts degenerate and ill-typed input

`edgeflip.py:254-277`.
- `ols_loglog([[1,2],[3,4]], [1,2,3,4])` (2-D, silently ravelled), `["1","2","3"]` (strings) and
  `[True,2,3]` (bool) are all accepted.
- `ols_loglog([1, 1+1e-16, 1+2e-16], [1,2,3])` returns `beta = -3.4e15` with no warning (catastrophic
  conditioning).
- `ols_loglog([2,2,2,3], ...)` with only two distinct k values is accepted, and its standard error is
  meaningless.

Fix: require 1-D numeric (non-bool) input, at least 3 *distinct* k values, and a relative spread
`sxx / n > eps`.

### A-9 (Low): config and CLI hygiene

All of these were reproduced via `/tmp/adv/cfgtest.sh < cases.txt` and ad-hoc runs.
- Unknown keys are accepted silently (`{"task":"edgeflip","k":[1],"bogus_key":1}` gives rc 0, which hides typos
  such as `"tv_kmax"`).
- `legacy_edgeflip` accepts `precision` and `tv_k_max` without using them. `"tv_k_max":"x"` gives rc 0, and
  `--resume` is ignored silently.
- `tau_deg` is not validated for the older tasks. `"tau_deg":"x"` or `null` gives a `TypeError` traceback with rc 1,
  not rc 2.
- `--out` equal to `--config` overwrites the config with the result (rc 0).
- The output directory is checked only after all the computation. `legacy_edgeflip` with
  `--out /nonexistent/x.json` runs every k first.
- `legacy_dir` is resolved against the CWD. `configs/legacy_edgeflip.json` (`"legacy"`) gives a config error unless
  it is run from the repository root, and the provenance records only the relative string. Symlinks are followed
  (by design, D-119; the sha of the target is recorded).

Fix: reject unknown keys per task; validate `tau_deg` (finite, > 0); reject `out == config`; check that the parent
of `--out` is writable before computing; resolve `legacy_dir` and record the absolute path in the payload.

### A-10 (Low; new evidence for CODE_REVIEW L-3, accepted risk): `Infinity` in `results/edgeflip_k1_20.json` is silently corrupted by jq

`jq '.payload.records[0].separation' results/edgeflip_k1_20.json` prints `1.7976931348623157e+308`: jq 1.7
replaces `Infinity` with DBL_MAX instead of rejecting it. Node's `JSON.parse` throws. The accepted-risk rationale
("the documented reading is the Python json module") does not cover jq and other consumers of the published
deposit. Fix as in L-3: write `null` or `"inf"`, which needs a D-120 note and a T-130 amendment.

### A-11 (Low): `separation` cannot be reproduced across BLAS thread counts, so `compare_results.py` (absolute 1e-9) will flag it

`largest_zero_sv` is rounding noise (about 1e-15), so the ratio moves by about 2e12 between thread counts:
```
k=10: threads=1 separation 61334965768987.0 (= committed); threads=4 63452564375035.4
k=16: threads=1 22381806293506.6 (= committed);           threads=4 22643078311810.2
```
T-132 pins one thread, so committed results are consistent. A recomputation on another machine or BLAS will fail
`tools/compare_results.py results.before results` on `separation` (and possibly on `largest_zero_sv`).
Fix: add `--ignore-key separation --ignore-key largest_zero_sv` to the D-118 invocation, or compare with a relative
tolerance for these keys, or document it.

### A-12 (Low): `make_values.py` and `read_result` trust result contents

Reproduced with a copy of the tree in `/tmp/adv/repo` (`/tmp/adv/mv.py`). The baseline output is byte-identical to
`manuscript/generated/values.tex`.

| Corruption | make_values rc | Effect | Frozen guard |
|---|---|---|---|
| duplicate k=16 record with gap 0.5, ker_dim 7 appended | 0 | `valEfGapKsixteen` 0.500000, `valEfKernelList` changed, `valEfTwoKplusTwoKs` "14" | T-130 also builds `{k: r}` (last wins), so it would see only the altered record; caught only because the altered gap differs from SP03 |
| one `table_1_comparison` row dropped | 0 | `valTNrowsTotal` 4, `valTNrowsReproduced` 0 | T-131 (length check) |
| all `script_sha256` set to zeros | 0 | none | T-131 |
| `git_commit` "…-dirty", `env_matches_lock` false | 0 | none | T-132 |
| `params.tv_k_max` 0 but `tv` blocks present | 0 | none | none |
| k=16 missing / all separations inf / k as a string / `payload` a list | 1 | traceback (`KeyError`, `ValueError: min() arg is an empty sequence`, `TypeError`) instead of a message | — |

`read_result` validates only `provenance`. A missing or non-dict `payload` passes. Fix: in `make_values`, assert
unique k, the expected k set, `script_sha256 == pinned`, and a clean commit. Exit with a message instead of a
traceback. Have `read_result` require `payload` to be a dict. For duplicate keys, T-130 should assert
`len(records) == 20` (frozen; requires a TEST_CHALLENGE addition).

### A-13 (Low, plausible, not reproduced): race on `.partial.jsonl` between concurrent runs, and no fsync

`cli.py:351-361`: `if partial.exists(): partial.unlink()` is check-then-act. If two runs finish at about the same
time, the second `unlink` raises `FileNotFoundError`. That run then exits 1 *after* writing a correct result,
because the exception is caught and printed as an error. A run started without `--resume` also deletes the partial
of a run already in progress.
`write_result` has no `f.flush(); os.fsync()` before `os.replace`, so after a power loss the target can be empty.
A killed writer leaves `<out>.tmp.<pid>` behind. The two-run experiment in section 1 did not trigger the race.
Fix: `partial.unlink(missing_ok=True)`; fsync the temporary file (and the directory); optionally take an
`fcntl.flock` on `<out>.lock`.

## 3. Not a break (checked)

- `hamiltonian_tn` is symmetric only to rounding (≤ 5e-16, k ≤ 28). `eigvalsh` reads one triangle, and T-130's
  `sym_err ≤ TAU_NUM` holds.
- `count_kernel` on a scalar, nested lists or bools works by `ravel`/`float` conversion. Harmless.
- `"k_val = 16"` also matches `k_val = 160` (CODE_REVIEW L-6e). The pinned script does not contain it, and a
  modified script changes the sha.
- The pickle round-trip in `run_legacy_edgeflip`: the legacy script already runs arbitrary code with the user's
  rights (D-119). This adds no new trust boundary.

## 4. Summary: confirmed breaks, most severe first

1. **A-1 High**: older tasks' `--resume`/`--mark-not-computed` reuse stale partial records across a param or task
   change (exit 0, false provenance). No frozen test.
2. **A-2 Medium**: the `edgeflip` resume fingerprint ignores code changes (version fixed at 0.2.0), and resumed
   records are not validated (a fake record, or `k: 1.0`, is accepted).
3. **A-3 Medium**: `three_point_continuum` raises `OverflowError`/`ZeroDivisionError` instead of `ValueError` for
   extreme or near-equal V, and silently returns ratio 0 when `D1-D3` overflows.
4. **A-4 Low**: legacy output is not checked (evals length, NaN), and the CLI gives no warning for a non-pinned
   script sha (T-131 guards the committed results).
5. **A-5 Low**: k ≤ 40 is accepted but infeasible; `MemoryError` gives a traceback (no exit 3).
6. **A-6 Low**: the legacy timeout leaves grandchild processes running; the message hard-codes 600 s.
7. **A-7 Low**: `count_kernel` accepts NaN/non-positive `tol` and `min_separation` (values vanish, or the check is
   disabled).
8. **A-8 Low**: `ols_loglog` accepts 2-D, string and bool input, and degenerate or near-equal k.
9. **A-9 Low**: config hygiene: unknown keys, ignored keys for `legacy_edgeflip`, unvalidated `tau_deg`
   (traceback), `--out == --config`, late output-dir check, CWD-relative `legacy_dir`.
10. **A-10 Low**: `Infinity` in the committed result is silently turned into DBL_MAX by jq (new evidence on
    accepted L-3).
11. **A-11 Low**: `separation` is not reproducible across thread counts, so `compare_results` (absolute 1e-9) will
    flag it.
12. **A-12 Low**: `make_values`/`read_result` trust result contents (duplicate k gives wrong macros with rc 0;
    tracebacks on malformed payloads).
13. **A-13 Low (plausible)**: unlink race on `.partial.jsonl`; no fsync before `os.replace`.

Per PLAN S-ADVERSARIAL, A-1 (High) blocks S-114 until it is fixed with a test (TEST_CHALLENGE "addition") or
recorded as an accepted risk.

## Disposition (implementer)

| Break | Status | Where |
|---|---|---|
| A-1 (High) resume/`--mark-not-computed` reuse a partial file made with another config or task | Fixed: the partial file's recorded params must equal the current config, else exit 2 | `src/tvtorus/cli.py` (`main`) |
| A-2 (Medium) edgeflip fingerprint too weak, records not validated | Fixed: fingerprint includes a hash of every `src/tvtorus/*.py`; records must have exactly the expected keys and an int `k` | `cli.py` (`_fingerprint`, `_valid_record`) |
| A-3 (Medium) `three_point_continuum` overflow / near-equal V / D overflow | Fixed: logs for the bounds, np.float64 powers, `ValueError` for near-equal V and overflowing D differences, non-finite solutions dropped | `src/tvtorus/edgeflip.py` |
| A-4 legacy `evals` length/NaN; unpinned script hash | Length/finiteness now a `RuntimeError`; the unpinned hash is reported in the result and enforced by T-131 (accepted) | `edgeflip.py` |
| A-5 `k` up to 40 memory | `MemoryError` now exit 3 with a message | `cli.py` |
| A-6 child processes after timeout; fixed "600 s" | Fixed: new session, process-group kill, message uses the constant | `edgeflip.py` |
| A-7 `count_kernel` tol/min_separation | Fixed: validated | `edgeflip.py` |
| A-8 `ols_loglog` input kinds, near-equal k | Fixed: 1-D real numeric only; near-equal k rejected | `edgeflip.py` |
| A-9 config hygiene | Fixed for the new tasks: unknown keys rejected, `legacy_edgeflip` accepts only `task, k, legacy_dir`, `--out` must differ from `--config`, relative `legacy_dir` falls back to the repository root. Older tasks unchanged (accepted: not part of this run's scope) | `cli.py` |
| A-10 bare `Infinity` | Accepted risk (as L-3) | — |
| A-11 `separation` depends on thread count | Accepted risk: production runs use one thread (T-132); recomputations on another setting must use `--ignore-key separation` | — |
| A-12 `make_values.py` trusts results | Duplicate-k check added; other checks stay with T-130..T-132 | `scripts/make_values.py` |
| A-13 concurrent partial-file race, no fsync | Accepted risk (Low, not reproduced) | — |

Frozen-test additions requested for A-1, A-2 and A-3: `TEST_CHALLENGE.md` (Item: "addition"). The fixes were checked with the reproductions of this review; the run is not blocked on the addition.

# S-REVIEW: code review of `git diff ad3f049..HEAD -- src scripts tools Makefile .github`

Reviewer: fresh-context reviewer (did not write the code). Branch `ccr-e10ac766-jko6y1`, HEAD `bcc2222`.
Scope: `src/tvtorus/edgeflip.py`, `src/tvtorus/cli.py`, `scripts/make_values.py`, `scripts/make_figures.py`,
`scripts/gauge_check.py`, `tools/compare_results.py`, `Makefile`, `.github/workflows/ci.yml`, and the dependency
pins in `requirements.full.lock` (compared with pypi.org).

## What was run

- `pytest -q tests/test_edgeflip.py tests/test_results_v2.py -k 'T206 or T213 or T227 or T138 or T130 or T131 or T133'`: 9 passed.
- `pytest -q tests/test_edgeflip.py -k 'T203 or T229 or T230 or T210b'`: 32 passed (4 min). This covers the legacy subprocess path.
- Probes in a scratch directory (not committed):
  - the `edgeflip` CLI on k = [1, 2];
  - `--resume` with a truncated `.partial.jsonl` and with a stale `.partial.jsonl`;
  - six invalid configs;
  - `_floor_sig` / `_sci_floor` at boundary values;
  - `python -W error` compile of `scripts/make_figures.py`;
  - the PyPI JSON API for the latest version and known vulnerabilities of every pin.

## Summary

There are no Critical or High findings. The core numerics in `tvtorus.edgeflip` match the D-120 docstrings and
the D-110 separation rule. CLI validation behaves as D-120 specifies: all six bad configs exit 2 with a message.
The atomic final write (tmp file + `os.replace` via `write_result`) and the partial-file deletion follow R-122.
The legacy subprocess has no shell-injection surface. The issues below fall into three groups:
- data integrity on the `--resume` path;
- latent defects in the "safe-direction" rounding helpers;
- CI reliability, plus minor spec deviations and hygiene.

## Findings

### Medium

**M-1: `edgeflip --resume` silently reuses partial records computed under a different config; provenance then misstates them.**
`src/tvtorus/cli.py:315-337` (`_run_edgeflip`).

The `.partial.jsonl` lines carry no parameters. On `--resume`, any record whose `k` is in the new `cfg["k"]` is
reused without checks. The final file is then written with `params=cfg` of the *current* run.

Failure scenario (reproduced):
1. Write a partial line `{"k": 1, "N": 999, "note": "stale"}`, or run with `precision: "float64"` or `tv_k_max: 5`
   and interrupt.
2. Re-run with `--resume` and `precision: "mp50"` or `tv_k_max: 13`.
3. Exit 0. `payload.records[0]` is the stale record (N = 999, no `tv` block), while
   `provenance.params.precision == "mp50"`.

D-120 specifies "skips k already present", so this follows the spec. The resulting record set can still contradict
its own provenance, or be produced by an earlier code version. S-108 re-runs without `--resume`, which mitigates
this for the committed results.

Fix: write a header line holding `params` (and `git_commit`) to the partial file. On resume, discard the file
(or fail with exit 2) when the header differs.

Caught by a frozen test? Only indirectly. T-130 would fail for a missing `tv` block or a wrong N, but not for a
precision mismatch. No frozen test exercises `edgeflip --resume`; T-054 covers only the `minimal` task.

**M-2: The CI installs apt packages without `apt-get update`.**
`.github/workflows/ci.yml:26` and `:48`.

GitHub-hosted runner images ship a package index that can be days old. When Ubuntu mirrors rotate a TeX Live or
poppler package version, `apt-get install` fails with 404 "Unable to fetch some archives", and both jobs go red
for a reason unrelated to the code.

Fix: `sudo apt-get update && sudo apt-get install -y --no-install-recommends ...`.

Caught by a frozen test? No (this is CI infrastructure).

### Low

**L-1: The `_floor_sig` and `_sci_floor` "round DOWN" helpers can round UP, and `_sci_floor` can print a mantissa of 10.**
`scripts/make_values.py:333-348`.

The `+ 1e-9` added before `math.floor` breaks the documented guarantee "never above x". Probes:
- `_floor_sig(0.0299999999999)` gives `0.030`, which is above x.
- `_sci_floor(0.0299999999999)` gives `3\times 10^{-2}`, which is above x.
- `_sci_floor(9.99999999999e12)` gives `10\times 10^{12}`: a malformed mantissa, and above x.

The current data is unaffected (`valEfMinSeparation = 9\times 10^{12}`, `valEfMinKernelResidual = 0.72`,
`valEfMinCommFcLegacy = 0.24`), so this is latent. Note that `_sci(round_up=True)` deliberately subtracts an
epsilon, which is the safe direction for an upper bound. The floor helpers add one, which is the unsafe direction
for a lower bound.

Fix: drop the epsilon, or subtract it. Handle mantissa ≥ 10 by incrementing the exponent.

Caught by a frozen test? T-157 covers `valEfMinSeparation` only for the data actually committed. T-231 covers
`valEfMinCommFcLegacy`. Nothing covers `valEfMinKernelResidual`, and nothing exercises the helpers at boundaries.

**L-2: A truncated last line in `.partial.jsonl` makes `--resume` crash with a traceback.**
`src/tvtorus/cli.py:322-325`.

A kill during `_write_partial_line` (there is no fsync) can leave `{"k": 1, "N": 4`. Running `--resume` then
raises an uncaught `json.JSONDecodeError` (reproduced). The failure is loud, not silent, but it defeats the purpose
of resume.

Fix: skip, or truncate at, an unparsable final line. Optionally `os.fsync` after each line.

Caught by a frozen test? No.

**L-3: `results/edgeflip_k1_20.json` contains a bare `Infinity` token, which is not valid JSON per RFC 8259.**
The source is `cli.py:297` (`separation` from `count_kernel`), written by `json.dumps` with its default
`allow_nan=True`.

At k = 1, `largest_zero_sv == 0` gives `separation = inf`, as the docstring specifies. Python round-trips this
value, but strict parsers do not: JavaScript `JSON.parse`, `jq` in strict tools, and many JSON Schema validators
reject the published artifact.

Fix (needs a D-120 note): encode it as `null` or the string `"inf"` in the record. `make_values` already filters
with `math.isfinite`.

Caught by a frozen test? No. T-130 uses Python `json`.

**L-4: D-120 deviations in `ker_dim_from_H` for `minimal` and `lattice`.**
`src/tvtorus/cli.py:135`, `:162`, `:190`.

- D-120 says the value is "the multiplicity of the level 0 in the record's `levels`". The code instead runs a
  second full `eigvalsh(H)`. That is an extra O(N³) per record, and the two definitions can diverge if `levels`
  clusters with a different tolerance.
- D-120 says a record without `levels` gets *no* `ker_dim_from_H`. The sparse branch writes
  `"ker_dim_from_H": None`. A reader using `"ker_dim_from_H" in r` will treat the record as having the field.

Caught by a frozen test? T-133 (equality with `ker_dim` on the three dense files) passes. The sparse-branch
deviation is untested; T-133 does not read `lattice_tents_optional.json`.

**L-5: The new tasks silently ignore `--max-steps` and `--mark-not-computed`, and non-budget errors exit with a traceback.**
`src/tvtorus/cli.py:412-415`.

The `edgeflip` and `legacy_edgeflip` tasks return before the generic step loop. As a result:
- `--max-steps 1` runs every k, with no exit 4;
- `--mark-not-computed` is a no-op;
- `NumericalSeparationError`, `RuntimeError` or `MemoryError` propagate as tracebacks (exit 1) instead of the
  exit-3 resource handling of the other tasks.

Fix: reject these flags for these tasks with exit 2, or implement them.

Caught by a frozen test? No.

**L-6: Security and reproducibility hygiene of the legacy subprocess.**
`src/tvtorus/edgeflip.py:197-247` (`_WRAPPER`, `run_legacy_edgeflip`).

What is sound:
- The argument list involves no shell.
- `TemporaryDirectory` is mode 0700, so the pickle is written and read only inside a private directory.
- The 600 s timeout kills the child. `TimeoutExpired` and non-zero exits become a `RuntimeError` carrying the
  stderr tail.
- The pickle adds no trust boundary: the only code that can write `out.pkl` is the legacy script, and it already
  runs with full privileges by design (D-119).

Residual issues:
- (a) The child inherits the full `os.environ`, including `PYTHONPATH` and user site-packages. Running
  `sys.executable -I` would isolate it from the caller's environment, which improves reproducibility. The wrapper
  does not need its own directory on `sys.path`.
- (b) `open(sys.argv[1])` in the wrapper and `text=True` decoding of stdout use the locale encoding, while the
  patched file is written as UTF-8. Under a non-UTF-8 locale with non-ASCII text in the script or its output, an
  uncaught `UnicodeDecodeError` is raised. Fix: use `encoding="utf-8"`, plus `errors="replace"` for stdout.
- (c) `np.save`/`np.load(allow_pickle=False)` or JSON would remove the pickle entirely at no cost.
- (d) The docstring promises `evals` "ascending", but the code does not sort them. `_run_legacy_edgeflip` relies
  on `ev[0]` being the minimum and `above[0]` being the first level above 1e-5 (`cli.py:353-357`). The script uses
  `scipy.linalg.eigh`, so the values are ascending today, but nothing enforces it.
- (e) `src.count("k_val = 16") == 1` would also count `k_val = 160`. The pinned script does not contain that
  string.

Caught by a frozen test? T-203, T-220 and T-131 cover the happy path (all passed). None covers (a)–(e).

**L-7: CI hardening.**
`.github/workflows/ci.yml`.

What is sound:
- `permissions: contents: read` at workflow level.
- Actions pinned by full 40-hex SHA with version comments.
- The trigger is `push` to the one branch plus `workflow_dispatch`, with no `pull_request_target`, so there is no
  fork-PR secret exposure.

I could not verify that the SHAs correspond to the commented tags, because github.com is unreachable from the
review sandbox. That check is recommended once, outside the sandbox.

Minor issues:
- (a) `actions/checkout` uses the default `persist-credentials: true`. The job token therefore sits in
  `.git/config` while `make test` executes the legacy research script and all test code. The token is read-only,
  so the impact is low; add `persist-credentials: false`.
- (b) `strategy: fail-fast: false` without a matrix is a no-op.
- (c) The `network` job installs the full TeX Live, although only DOI-resolution and pip-audit tests carry the
  `network` mark. This costs several minutes for nothing.

Caught by a frozen test? No.

**L-8: `make legacy` does not verify the legacy tree.**
`Makefile:17`.

The recipe is `test -d legacy || git clone ...; git -C legacy checkout -q <sha>`. A pre-existing `legacy/` with
local edits to `calc-for-k-16.py` keeps those edits silently after checkout. A non-git `legacy/` directory fails
with a confusing message.

Caught by a frozen test? T-131 compares the file's sha256 with the pinned fixture, so modified content is caught
at test time, not at `make legacy`. The recipe could add `git -C legacy diff --quiet HEAD`.

**L-9: `tools/compare_results.py` has stale documentation and dead code, and a pre-existing NaN hole.**
`tools/compare_results.py:8-30`, `:40-41`, `:53-55`.

- The module docstring still describes the "six configs" and the `lattice_tents_optional` boolean check.
- `SIX` and `OPTIONAL` are now unused.
- The removed `computed`-is-bool check is superseded by the full comparison of that file, which is acceptable.
- Pre-existing, not introduced by this diff: `abs(float(a) - float(b)) > TOL` is False when either side is NaN,
  so NaN versus any number compares as equal. `three_point_continuum` can emit `ratio = nan`. Fix: compare with
  `math.isnan` explicitly.

The new behaviour matches D-118:
- `--ignore-key` drops the key at every depth on both sides, and is repeatable.
- A file missing from `recomputed_dir` is a problem (exit 1).
- An empty or missing `committed_dir` is a problem (exit 1).
- Extra recomputed files are ignored, as documented.

Caught by a frozen test? T-138 covers `--ignore-key` and float differences (passed). Nothing covers the NaN
case or the missing-file case.

**L-10: `scripts/gauge_check.py` deviates from D-112 and has nondeterministic output.**
`scripts/gauge_check.py:52`, `:63-69`.

What is correct:
- The gauge propagation matches T-036 (a +1 seed per connected component of the support graph where both
  matrices are above 1e-9; the residual is then measured, so conflicting signs are detected).
- The estimate formula matches the module docstring. The committed numbers are consistent: 2·(528/32)³·1.5¹⁶·16.2 s
  ≈ 9.6×10⁷ s.

Issues:
- (a) D-112 also requires a memory estimate before the run (abort above 60 % of 8 GB), and none is made. This had
  no effect here because the run was skipped on CPU budget.
- (b) The payload records measured CPU times (`estimate.cpu_s`, `k1_cpu_s`), so the file is not reproducible
  byte-for-byte or under `compare_results`. Close to the budget, the computed/not-computed decision itself depends
  on the machine.
- (c) `assert` is used for a runtime check; it is stripped under `python -O`.

Caught by a frozen test? T-231 reads `gauge_t2x2_k2.json` only when `computed` is true.

**L-11: `scripts/make_values.py` has formula-derived and hard-coded values.**
`scripts/make_values.py:399-401`, `:409`, `:423`, `:222`.

- `valTVdimKsixteen = (16 + 1) ** 2` comes from a formula. It is not read from `results/` or `fixtures`. The
  `tv_rank` check exists only for k ≤ 13 (`tv_k_max`), so the k = 16 value is unmeasured. Either state in the
  paper that it is the formula value, or source it from a computed `tv_rank`.
- The ranges `range(3, 14)`, `range(1, 14)` and `range(2, 14)` hard-code `tv_k_max = 13` instead of reading
  `provenance.params.tv_k_max`. With a smaller `tv_k_max`, the script fails with `KeyError`.
- The `valVonePlegTraceKthree` conditional uses two formulas for the same quantity.
- `legacy_edgeflip_table` formats `script_gap_first_above_1e-5` with `:.6f`, which raises `TypeError` when the
  value is `None`, a case `_run_legacy_edgeflip` allows.

The output is deterministic: macros are sorted, and figures use fixed PDF dates.

Caught by a frozen test? No, beyond the existing macro tests.

**L-12: Invalid escape sequence `\l` in a non-raw string.**
`scripts/make_figures.py:204` (`"... $k \leq 13$"`).

Python 3.11 emits a `DeprecationWarning`, Python 3.12+ a `SyntaxWarning`, and `python -W error` reports a
SyntaxError (reproduced). The rendered label is correct today, but this becomes an error in a future Python.

Fix: use an `r"..."` string.

Caught by a frozen test? No.

**L-13: Efficiency in `tvtorus.edgeflip` and `_edgeflip_record`.**
`src/tvtorus/edgeflip.py:63`, `:142`, `:170`; `cli.py:281-306`.

- Each k builds `flip_operators` five times: directly, then in `kernel_dimension`, `gap_tn`, and `tv_overlap` ×2.
- `with G._ctx()` is entered inside the innermost loop.
- `tv_overlap` calls `svd(..., full_matrices=True)` on a 3N×N stack. Only `Vt` (N×N, identical either way) is
  used, but this materialises U at 3N×3N. At k = 20 that is about 226 MB and much of the run time.
- `_PMIN_CACHE` ignores `precision` and is unbounded. At the library limit k = 40 (N = 12341), one entry is
  about 1.2 GB.

There is no correctness impact. Fix: use `full_matrices=False`, and build F once per k in the CLI.

Caught by a frozen test? T-229 timings (k = 11: 119 s) reflect the cost.

**L-14: `three_point_continuum` can return `alpha = ±50`, although the docstring specifies open intervals.**
`src/tvtorus/edgeflip.py:321-322`.

When `g(±50) == 0` exactly, the code appends the endpoint, contrary to the docstring's `(-50, 0) ∪ (0, 50)`.
This is practically unreachable. Covered by `tests/test_v1_gaps.py` only for interior roots.

## Dependencies (`requirements.full.lock` vs pypi.org, 2026-11-27)

- No pinned version has a known vulnerability in the PyPI `vulnerabilities` field (all 44 checked).
- The diff bumped certifi, filelock, msgpack and pillow.
- Newer versions compatible with Python 3.11 exist:
  - numpy 2.4.4 → 2.4.6
  - pandas 3.0.2 → 3.0.6
  - certifi 2026.10.18 → 2026.11.20
  - filelock 4.2.1 → 4.3.1
  - fonttools 4.65.0 → 4.69.1
  - msgpack 1.2.3 → 1.2.4
  - charset-normalizer 3.5.1 → 3.5.3
  - pytest 9.0.3 → 9.2.0
  - pluggy 1.6.0 → 1.7.0
  - platformdirs 4.11.11 → 4.14.8
  - packaging 26.3 → 26.4
  - CacheControl 0.14.4 → 0.15.0
  - markdown-it-py 4.2.0 → 4.3.0
  - iniconfig 2.3.0 → 2.3.1
  - cyclonedx-python-lib 11.12.0 → 11.13.0
  - py-serializable 2.1.0 → 2.2.0
  - tomli 2.4.1 → 2.5.0
  - matplotlib 3.10.9 → 3.11.2
  - mpmath 1.3.0 → 1.4.1
  - python-dateutil 2.9.0.post0 → 4.0.0 (major)
- numpy 2.5.x, scipy 1.18.x and contourpy 1.4.x require Python ≥ 3.12, so they are not applicable under the
  3.11 pin (T-132).
- Assessment: Low. These are informational, and the pins are reproduction pins. Bumping numpy, scipy or mpmath
  would invalidate T-132 and T-137 provenance unless every result is regenerated. Defer to the release step, and
  bump only the tooling (certifi, pytest, pip-audit stack) if desired.

## Untested paths (mapped against `tests/` and `plan/TRACEABILITY.md`)

| Path | Frozen test coverage |
|---|---|
| `edgeflip` CLI `--resume`, partial deletion, rerun without `--resume` (R-122) | none (T-054 is `minimal` only) |
| `edgeflip` / `legacy_edgeflip` config validation (exit 2) | none (T-206 checks the library only) |
| `run_legacy_edgeflip` error paths: missing script, `k_val` count ≠ 1, timeout, non-zero exit, shape mismatch | none |
| `_floor_sig`, `_sci_floor`, `valEfMinKernelResidual`, `valGaugeKoneResidual` | partial (T-157 and T-231 check other macros against committed data) |
| `gauge_check.py` computed branch, memory guard | none |
| `compare_results.py` missing-file and NaN cases | none (T-138 covers ignore-key and float diff) |
| sparse-record `ker_dim_from_H` | none (T-133 excludes `lattice_tents_optional`) |

## Findings that need a fix (most severe first)

1. **M-1**: on `--resume`, check the partial file's params (and commit) before reusing records (`cli.py:315-337`).
2. **M-2**: add `apt-get update` before `apt-get install` in both CI jobs (`ci.yml:26`, `:48`).
3. **L-1**: make the `_floor_sig` / `_sci_floor` floors truly round down, and handle mantissa 10 (`make_values.py:333-348`).
4. **L-3**: stop writing a bare `Infinity` into published JSON (`separation` at k = 1).
5. **L-2**: tolerate a truncated final partial line on `--resume` (`cli.py:322-325`).
6. **L-5**: reject `--max-steps` and `--mark-not-computed` for the `edgeflip` tasks, or implement them (`cli.py:412-415`).
7. **L-6 (b, d)**: use explicit UTF-8 in the wrapper and decode stdout tolerantly; sort `evals` or assert they are ascending (`edgeflip.py:197-247`).
8. **L-4**: omit `ker_dim_from_H` on sparse records, as D-120 says (`cli.py:162`).
9. **L-12**: use a raw string for the F-004 label (`make_figures.py:204`).
10. **L-7 (a)**: set `persist-credentials: false` on checkout.

Optional cleanup: L-6 (a, c, e), L-8, L-9, L-10, L-11, L-13, L-14, and the dependency patch bumps.

Note: per plan/PLAN.md, any `src/` fix after S-108 requires regenerating the affected results (T-137). Fixes 1, 2,
3, 6, 9 and 10 touch only `src/tvtorus/cli.py` paths that do not change committed values, or touch scripts and
CI; they still require the T-137 re-run if `src/` is edited. Fixes 4 and 8 change result contents.

## Disposition (implementer)

| Finding | Status | Where |
|---|---|---|
| M-1 resume without config check | Fixed: partial lines carry a fingerprint (precision, tv_k_max, package version); stale or truncated lines are ignored and recomputed | `src/tvtorus/cli.py` (`_fingerprint`, `_read_partial`) |
| M-2 `apt-get update` missing in CI | Fixed | `.github/workflows/ci.yml` |
| L-1 floor helpers could round up | Fixed (epsilon removed; committed values unchanged) | `scripts/make_values.py` |
| L-2 truncated partial line | Fixed with M-1 | `cli.py` |
| L-3 bare `Infinity` in `edgeflip_k1_20.json` | Accepted risk (Low): frozen T-130 asserts `separation >= 1e6` and a numeric value; the documented reading is the Python `json` module | — |
| L-4 sparse `ker_dim_from_H: None` | Fixed (key absent as D-120 says); second `eigvalsh` kept (gives the same count; T-133) | `cli.py` |
| L-5 unsupported flags, tracebacks | Fixed: exit 2 for `--max-steps`/`--mark-not-computed`; known failures exit 1 with a message | `cli.py` |
| L-6 encoding and ordering | Fixed: UTF-8 everywhere, ascending check on legacy `evals` | `src/tvtorus/edgeflip.py` |
| L-7a `persist-credentials` | Fixed | `ci.yml` |
| L-12 invalid escape | Fixed (raw string) | `scripts/make_figures.py` |
| compare_results stale constants, NaN | Fixed | `tools/compare_results.py` |
| gauge_check `assert` | Fixed (raises) | `scripts/gauge_check.py` |
| Other Low and optional items (`-I` and `np.save` for the legacy subprocess, `make legacy` integrity check, gauge_check memory estimate and timing in output, hard-coded k ranges, repeated flip construction, ±50 endpoints) | Accepted risks (Low): no effect on any reported number | — |

`src/` changed after S-108: the production results are regenerated before S-113 (D-125), after S-ADVERSARIAL.

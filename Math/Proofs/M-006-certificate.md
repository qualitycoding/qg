# M-006: interval-arithmetic certificate (issue #20)

Statement (frozen, `Math/STATEMENTS.md`): for k = 3,...,12, P_leg is not idempotent
(max |P^2 - P| >= 1) and H_leg = I - P_leg has a negative eigenvalue and no eigenvalue in
[-1e-8, 1e-8]. Evidence class **unchanged** (numerically-supported); this note records a rigorous
computer-assisted certificate for the finite computation. Code: `src/tvtorus/legacy_cert.py`; driver:
`scripts/certify_legacy.py`; result: `results/legacy_certificate.json` (provenance block as for all
results); test: `tests/test_legacy_certificate.py`. Re-run:
`PYTHONPATH=src python scripts/certify_legacy.py` (about 1 minute, <1 GB; needs `python-flint` 0.9.0,
not in the lock files).

## What exactly is certified

The legacy operator is defined by float64 code (`legacy/figure_4_breathing_mode.py`, reproduced
verbatim in `tvtorus.legacy`). Two objects are certified separately, for each k:

* **(A) `float64`**: the matrix that `tvtorus.legacy.legacy_operator` returns (the published code's
  mirrored upper-triangle matrix, and the un-mirrored "raw" matrix). Its entries are IEEE doubles, i.e. exact
  rationals, so every statement below is exact for *that* matrix; its SHA-256 is recorded
  (`float_sym_sha256`, `float_raw_sha256`) because a different libm could round `sin` differently. This is the
  object the erratum's numbers (E1) are about.
* **(B) `real`**: the real-arithmetic operator that the same expressions define, with q-angle = pi/(k+2)
  exact, every operation in arb ball arithmetic (192 bits; max entry radius about 1e-55). The port mirrors the
  legacy code branch by branch (basis order, admissibility test of `_delta_q`, the `int()` truncations, the
  alternating z-sum, the upper-triangle mirroring). The one place where real and float arithmetic differ
  is [n]! for n >= k+2, which contains [k+2] = sin(pi)/sin(pi/(k+2)) = 0 exactly (float64: about 1e-16 to
  1e-9). It occurs only in the numerator `_q_fact(z+1)` of the 6j sum, in 1 (k=3) to 2321 (k=12) terms,
  which the port sets to 0; the port verifies that no denominator can contain it and that every square-root
  radicand and every denominator is certified non-zero/positive (otherwise it raises). The float and real
  matrices agree to <= 5.4e-15 entrywise (reported, not used for rigour).

Both objects give the same conclusions; (A) is the literal legacy output, (B) shows the conclusions are
not rounding artefacts. Rigour of (A) is conditional only on the recorded matrix bytes; rigour of (B) rests on
arb's guaranteed enclosures (and `arb.pi`, `arb.sin`, `arb.sqrt`).

## Sub-claim 1: not idempotent
Compute R = P*P - P in ball arithmetic and pick the entry with the largest rigorous lower bound of |R_ij|
(`idem_sym`, `idem_raw`: entry index, ball, lower bound). Then max|P^2 - P| >= that bound. Certified lower
bounds range from 5.92 (k=3) to 254.76 (k=12) for the mirrored matrix and from 3.80 to 142.41 for the raw
formula, all >= 1 (each also matches the float64 `idem_err_*` in `results/legacy.json`). The raw matrix
is also rigorously non-symmetric (`raw_asymmetry_lower_bound` from 0.973 to 3.744; the E1 statement
that the raw formula is far from symmetric). A mirrored P_leg is symmetric, so non-idempotence means
P_leg is not an (orthogonal) projector.

## Sub-claim 2: negative eigenvalue
H = I - P_leg (mirrored) is exactly symmetric in (A) and symmetric by construction in (B) (same ball in
positions (i,j) and (j,i)). For any real vector v, v^T H v / v^T v >= lambda_min(H). Take v = the numerically
computed lowest eigenvector converted *exactly* to a ball vector (float -> arb is exact), evaluate the Rayleigh
quotient in ball arithmetic: its upper endpoint is a rigorous upper bound for lambda_min(H)
(`rayleigh_witness.lambda_min_upper_bound`), negative for every k, from -2.44 (k=3) to -54.87 (k=12) (all below
-0.1, the level the frozen test T-042 checks).

## Sub-claim 3: no zero modes (no eigenvalue in [-1e-8, 1e-8])
`arb_mat.inv` succeeds only if non-singularity is certified; the resulting enclosure of H^-1 gives
||H^-1||_2 <= sqrt(||H^-1||_1 ||H^-1||_inf) =: B rigorously. For symmetric H every eigenvalue satisfies
|lambda| >= 1/B. The certified lower bounds `no_zero_modes.min_abs_eigenvalue_lower_bound` lie between 3.8e-4
(k=10) and 2.6e-2 (k=4), thus all > 1e-8 (by at least 4 orders of magnitude); they are conservative compared with
the float minimum |E| (norm-based bounds), so the manuscript's `valLegacyMinAbsE` is not reproduced exactly;
only the weaker rigorous statement "min |E| >= bound" is certified.

## Caveats
* Floats are converted to double for storage/printing; `float(ball.lower())` rounds to nearest, which is
  immaterial against the margins above (>= 1 versus 5.9; 1e-8 versus 3.8e-4) but means the stored decimals
  are not themselves endpoints.
* The Rayleigh vector comes from floating-point `eigh`; any vector would give a valid bound, the better the
  vector the sharper.
* (A) is exact for the matrix the code produced on the recording platform; its being the same matrix as on
  the original author's machine is not claimed (the fingerprint lets a reader check theirs). (B) is
  platform-independent.
* Not certified: the particular numerical values of E5, E_{k+1}, the Table III probabilities (E2).

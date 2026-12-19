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
* The particular numerical values of E5, E_{k+1} and the Table III probabilities (E2) were not certified in issue #20; see "Issue #41 additions" below, where they are enclosed for object (A).

# Issue #41 additions (evidence class of M-006 unchanged: numerically-supported)

Code: `src/tvtorus/legacy_eig.py`; drivers `scripts/certify_legacy_eig.py`, `scripts/check_legacy_libm.py`; results
`results/legacy_eig_certificate.json`, `results/legacy_libm_check.json`; tests `tests/test_legacy_eig_certificate.py`.
Re-run: `PYTHONPATH=src python scripts/certify_legacy_eig.py` (about 1 minute, < 1 GB, needs python-flint) and
`PYTHONPATH=src python scripts/check_legacy_libm.py` (needs mpmath; about 1 minute).

## 1. Eigenvalue enclosures: E5, E_{k+1}, min|E|, Table III (object (A) only)

Object: H = I - P_leg, P_leg the mirrored float64 matrix (exact binary rationals), H formed *exactly* in ball
arithmetic (192 bits). `legacy_hamiltonian` instead rounds `np.eye - P` in float64 (<= 1.2e-16 per entry); the enclosures
below are for the exact I - P and agree with the float64 eigenvalues inside their widths (checked,
`contains_float_eigenvalues`). Object (B) was not treated (its enclosure would follow the same way; not needed for E1/E2,
which concern the code's output).

**Eigenvalues.** X = the float64 `eigh` eigenvector matrix (exact as balls). S = X^T X, M = X^T H X.
(i) Ostrowski: lambda_j(M) = theta_j lambda_j(H) with theta_j in [lambda_min(S), lambda_max(S)] within [1-eta, 1+eta],
eta >= ||S-I||_F. (ii) Weyl: |lambda_j(M) - d_(j)| <= eps, d_(j) the j-th smallest diagonal entry of M, eps >= ||M - diag M||_F.
Therefore lambda_j(H) in (d_(j) +- eps)/[1-eta, 1+eta] for every j, a rigorous enclosure *with the ordering*, so E5 = lambda_5 and
E_{k+1} = lambda_{k+1} (0-based, ascending, as in `cli.py`) are enclosed individually, and min|E| over all eigenvalues is
enclosed from both sides. (The float sort of the diagonal for choosing d_(j) is covered by an explicit slack of 4 ulp of
the largest |d|.) Results (`results/legacy_eig_certificate.json`, every enclosure also contains the float64 value
from `results/legacy.json`; displayed to 10 significant digits, true widths in the last column):

| k | N | min\|E\| enclosure | E5 | E_{k+1} | max width |
|---|---|---|---|---|---|
| 3 | 20 | [0.03936823541, 0.03936823541] | [0.5295106746, 0.5295106746] | [0.398499045, 0.398499045] | 7.6e-14 |
| 4 | 35 | [0.0541768623, 0.0541768623] | [-0.4738370254, -0.4738370254] | [-0.4738370254, -0.4738370254] | 1.2e-12 |
| 5 | 56 | [0.00847931521, 0.00847931521] | [-1.690102831, -1.690102831] | [-1.421742686, -1.421742686] | 2.1e-12 |
| 6 | 84 | [0.03375583322, 0.03375583322] | [-3.350829882, -3.350829882] | [-2.420881705, -2.420881705] | 7.4e-12 |
| 7 | 120 | [0.01057264175, 0.01057264175] | [-4.81493971, -4.81493971] | [-3.490463978, -3.490463978] | 1.7e-11 |
| 8 | 165 | [0.05410104357, 0.05410104357] | [-7.693256344, -7.693256344] | [-5.688443757, -5.688443757] | 5.2e-11 |
| 9 | 220 | [0.007247451002, 0.007247451007] | [-10.38448363, -10.38448363] | [-6.128417557, -6.128417557] | 7.8e-11 |
| 10 | 286 | [0.001180050445, 0.001180050449] | [-14.68739307, -14.68739307] | [-8.778227022, -8.778227022] | 4.7e-11 |
| 11 | 364 | [0.01954353396, 0.01954353397] | [-19.73968485, -19.73968485] | [-11.28403902, -11.28403902] | 7.4e-11 |
| 12 | 455 | [0.001048898021, 0.001048898027] | [-25.60050998, -25.60050998] | [-14.0953476, -14.0953476] | 7.3e-11 |

So min|E| is now enclosed to relative width 2e-12 (k=3) to 6e-9 (k=12) (the previous norm-based bounds were
3.8e-4 to 2.6e-2, within a factor of about 2 to 3 of the true minima but not near-exact), hence `valLegacyMinAbsE` (the minimum over k, attained at k = 12: about
1.0489e-31.0489e-3) is reproduced, and all |E| > 1e-8 (indeed > 1e-3). Every minimum eigenvalue is negative (certified,
upper endpoint < 0). The widths come from Frobenius-norm bounds and could be tightened further (e.g. by one Newton/refinement
step of X in higher precision); they are far below the printed digits (6 significant figures).

**Table III (k = 4).** The legacy code averages the squared components of the five lowest eigenvectors and takes the square of
eigenvector 5. These are diag(P_S)/5 and diag(P_{5}), P_S the spectral (Riesz) projector of H onto the five lowest
eigenvalues, P_{5} onto the eigenvalue index 5, which do not depend on the eigenvector basis once the eigenvalue groups are
separated. With T = X^{-1} H X = D + E (ball inverse): if the diagonal values D_i, i in S, are separated by delta from the
rest and 2||E||_F < delta, the Riesz projector of T satisfies ||P_T - P_D|| <= 2|S| ||E|| / (delta - 2||E||) (Kato contour
argument, contour = boundary of the union of discs of radius delta/2 about D_S), and P_H = X P_T X^{-1}. Certified gaps:
0.3915 (lowest five vs. the rest) and 0.2640 (index 5 vs. the rest). All 35 p_vac and p_exc values are enclosed with
width <= 1.1e-11 and contain the float64 values. The relative sign psi_i psi_ref (ref = largest amplitude; the global sign is
arbitrary, E2) is certified for 33 of 35 states and agrees with the float64 sign for all of them; the other two, (2,0,2) and
(2,2,0), have amplitude zero to rounding, so their sign is undecidable and the existing test (T-044) already excludes
zero-amplitude rows. What E2 asserts (the printed Table III probabilities are reproduced by the code to 4 d.p.) is
thereby certified for the exact I - P of the float matrix; the printed *published* values are those of
`tests/fixtures/legacy_published.json` and are compared in T-044, not here.

## 2. Platform dependence of certificate (A)

The matrix bytes are produced by IEEE-754 binary64 operations (+, -, *, /, sqrt, integer-to-float conversions, Python's
left-to-right `sum`) and by `np.sin` at arguments `i * q_angle` and `(2j+1) * q_angle` with `q_angle = np.pi/(k+2)`. The
only operation that is not required by IEEE-754 to be correctly rounded is `sin`. `scripts/check_legacy_libm.py` records every
argument passed to `np.sin` while `legacy_operator` runs for k = 3..12 (both `symmetrise` values): 76 distinct arguments (the
sqrt arguments, 868 distinct, need no check as sqrt is correctly rounded by IEEE-754). For each it compares `np.sin(scalar)`,
`math.sin` and the NumPy array code path against mpmath's sin of the exact binary argument at 200 bits rounded to nearest:
**all 76 are correctly rounded in all three paths** (glibc 2.39, NumPy 2.4.4, Python 3.11.18; AVX-512 CPU), the largest
error being 0.4904 ulp, and the true values are at least 0.0096 ulp away from any rounding midpoint. Finally, rebuilding all
twenty matrices with `np.sin` replaced by the mpmath correctly rounded value gives byte-identical matrices to those whose
SHA-256 is recorded in `results/legacy_certificate.json` (`matrices_identical_with_correctly_rounded_sin`).

**Precise condition.** The recorded bytes are reproduced on any platform that (a) evaluates +, -, *, /, sqrt in IEEE-754
binary64 with round-to-nearest-even and no extended precision or fused multiply-add contraction in the Python/NumPy scalar
paths used, and (b) returns the correctly rounded double for sin at those 76 arguments. A libm with maximal error < 1 ulp is
not enough in general; a libm correctly rounded (or with error small enough never to cross the rounding boundary at these
arguments) is. The condition is verified on the recording platform only; the original author's platform is not examined.
The eigenvector from `eigh` is not part of the certificate (only a witness/preconditioner), so LAPACK variation is
irrelevant to rigour. Certificate (B) has no such dependence.

**Proposed accepted residual (author to confirm; see DEVIATIONS.md):** "Certificate (A) is exact for the float64 matrices
whose SHA-256 values are recorded; these bytes are reproduced on any IEEE-754 binary64 platform whose sin is correctly
rounded at the 76 arguments listed in `results/legacy_libm_check.json` (verified for glibc 2.39 / NumPy 2.4.4). That the
author's original platform produced the same bytes is not verified."

## 3. Lattice tables

See the PR description and DEVIATIONS.md (L-41): generated checks extended from sizes <= 4 to <= 8 (Lean `decide`,
64 sizes); the Python mirror test now covers sizes <= 8. The correspondence between Python source text and the Lean
transcription remains syntactic.

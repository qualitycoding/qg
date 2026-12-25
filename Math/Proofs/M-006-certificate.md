# M-006: interval-arithmetic certificate (issue #20)

Statement (frozen, `Math/STATEMENTS.md`): for k = 3,...,12, P_leg is not idempotent
(max |P^2 - P| >= 1) and H_leg = I - P_leg has a negative eigenvalue and no eigenvalue in
[-1e-8, 1e-8]. Evidence class **unchanged** (numerically-supported); this note records a rigorous
computer-assisted certificate for the finite computation. Code: `src/tvtorus/legacy_cert.py`; driver:
`scripts/certify_legacy.py`; result: `results/legacy_certificate.json` (provenance block as for all
results); test: `tests/test_legacy_certificate.py`. The note has been reviewed in three rounds
(`Math/reviews/M-006-r1.md`, `-r2.md`, `-r3.md`; the last accept); the round-3 wording fixes have not been re-reviewed. Re-run:
`PYTHONPATH=src python scripts/certify_legacy.py` (about 1 minute, <1 GB; needs `python-flint` 0.9.0,
pinned in the lock files).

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

**Scope.** The three sub-claims below hold, with the same conclusions, for the *mirrored* matrix of (A) and for
the mirrored matrix of (B). For the raw (un-mirrored) matrix of (A) only non-idempotence and non-symmetry are certified: sub-claims 2
and 3 (Rayleigh quotient, bound on H^-1) and the enclosures of the issue #41 additions are stated and computed
for a symmetric H only. (A) is the literal legacy output; (B) shows that the conclusions are not rounding
artefacts. Rigour of (A) is conditional only on the recorded matrix bytes; rigour of (B) rests on
arb's guaranteed enclosures (and `arb.pi`, `arb.sin`, `arb.sqrt`).

## Sub-claim 1: not idempotent
Compute R = P*P - P in ball arithmetic and pick the entry with the largest rigorous lower bound of |R_ij|
(`idem_sym`, `idem_raw`: entry index, ball, lower bound). Then max|P^2 - P| >= that bound. Certified lower
bounds range from 5.92 (k=3) to 254.76 (k=12) for the mirrored matrix and from 3.80 to 142.41 for the raw
formula, all >= 1 (each also matches the float64 `idem_err_*` in `results/legacy.json`). The raw matrix
is also rigorously non-symmetric (for (B), `real.raw_asymmetry_lower_bound` from 0.973 to 3.744; for (A), `float_raw_asymmetry_max`,
the same to the digits shown, and a non-zero difference of doubles proves asymmetry; the E1 statement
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
||H^-1||_2 <= sqrt(||H^-1||_1 ||H^-1||_inf) =: B rigorously. (For any matrix A,
||A||_2^2 = rho(A^T A) <= ||A^T A||_1 <= ||A^T||_1 ||A||_1 = ||A||_inf ||A||_1. This is the standard bound usually
cited to Golub and Van Loan, *Matrix Computations*; we have not read that book and give no locator.) For symmetric H every eigenvalue satisfies
|lambda| >= 1/B. The certified lower bounds `no_zero_modes.min_abs_eigenvalue_lower_bound` lie between 3.8e-4
(k=10) and 2.6e-2 (k=4), thus all > 1e-8 (by at least 4 orders of magnitude); they are conservative compared with
the float minimum |E| (norm-based bounds), so these norm-based bounds do not reproduce the manuscript's `valLegacyMinAbsE`;
they certify only "min |E| >= bound". The eigenvalue enclosures of the issue #41 additions below are much sharper.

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

**Eigenvalues.** X = the float64 `eigh` eigenvector matrix (exact as balls). G = X^T X, M = X^T H X.
(i) Ostrowski: lambda_j(M) = theta_j lambda_j(H) with theta_j in [lambda_min(G), lambda_max(G)] within [1-eta, 1+eta],
eta >= ||G-I||_F. (ii) Weyl: |lambda_j(M) - d_(j)| <= eps, d_(j) the j-th smallest diagonal entry of M, eps >= ||M - diag M||_F.
Sources for the two inequalities: Weyl, |lambda_j(A+E) - lambda_j(A)| <= ||E||_2 for Hermitian A and E, as stated in
Theorem A.7 of arXiv:2404.03885 (read); the usual textbook locator, Horn and Johnson, *Matrix Analysis*, 2nd ed.,
Thm 4.3.1, is **unverified**. Ostrowski, for Hermitian A and nonsingular B: lambda_j(B A B^*) = theta_j lambda_j(A) with
|theta_j - 1| controlled by ||B^* B - I||_2, as stated in Theorem 16 (App. D.3) of arXiv:1909.06841 (read; here B = X^T,
and X X^T - I and X^T X - I have the same norm since X is square); the locator Horn and Johnson, Thm 4.5.9, is taken
second-hand from that paper and from arXiv:2404.03885 (remark after Thm A.8). We have not read Horn and Johnson.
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

The largest width over all k and all eigenvalues is 7.8e-11 (k = 9).

So min|E| is now enclosed to relative width 1.0e-12 (k=3) to 6.12e-9 (k=12) (the previous norm-based bounds were
3.8e-4 to 2.6e-2, smaller than the true minima by factors from 1.6 (k=3) to 3.4 (k=11)), hence `valLegacyMinAbsE` (the minimum over k, attained at k = 12: about
1.0489e-3) is reproduced, and all |E| > 1e-8 (indeed > 1e-3). Every minimum eigenvalue is negative (certified,
upper endpoint < 0). The widths come from Frobenius-norm bounds and could be tightened further (e.g. by one Newton/refinement
step of X in higher precision); they are far below the printed digits (6 significant figures).

**Table III (k = 4).** The legacy code averages the squared components of the five lowest eigenvectors and takes the square of
eigenvector 5. These are diag(P_S)/5 and diag(P_{5}), P_S the spectral (Riesz) projector of H onto the five lowest
eigenvalues, P_{5} onto the eigenvalue index 5, which do not depend on the eigenvector basis once the eigenvalue groups are
separated. Here "lowest five" and "index 5" refer to the ascending order of the eigenvalues of H (index 5 is the sixth
lowest), and both the identification and the error bound need proof.

*Setting.* T = X^{-1} H X = D + E (ball inverse), D = diag(T) real, E off-diagonal, ||E||_2 <= ||E||_F <= eps. T has the
(real) spectrum of H. S is a block of consecutive indices ({0,...,4} or {5}), L the indices below it, U those above.
Certified in ball arithmetic (`certified_table_iii` raises otherwise): D_l < D_i < D_u for all l in L, i in S, u in U, and
delta = min |D_i - D_j| (i in S, j not in S) > 2 eps.

*Counting and ordering.* T is in general **not** symmetric (nor is D + sE), so no Hermitian perturbation theorem is applied to it.
For s in [0,1] let T_s = D + sE. If T_s x = z x, x != 0, and z is not some D_i, then x = -(D - z)^{-1} sE x, so
dist(z, {D_i}) <= s ||E||_2 <= eps (the Bauer-Fike argument with the diagonal, hence normal, matrix D). Let Gamma_S be the boundary
of the union of the discs of radius delta/2 about the D_i, i in S (the D_i are real and the radii equal, so each component of the
union is simply connected). On Gamma_S, dist(z, spec D) >= delta/2 > eps, so p_s(z) = det(z I - T_s) has no zero on Gamma_S for any
s in [0,1]. By the argument principle the number of zeros of p_s inside Gamma_S, counted with algebraic multiplicity, is
(1/2 pi i) contour integral of p_s'(z)/p_s(z) dz. It is continuous in s and integer-valued, hence equals its value |S| at s = 0.
These |S| eigenvalues of T lie within eps of D_S. The block L is separated from its complement by at least delta: from S by the
definition of delta, and from U by 2 delta, since D_l < D_i < D_u. So the same argument gives exactly |L| eigenvalues within eps of
D_L, and likewise |U| within eps of D_U. Since max D_L + eps < min D_S - eps and max D_S + eps < min D_U - eps, and the spectrum of
T is real, the eigenvalues inside Gamma_S are exactly lambda_j, j = |L|, ..., |L|+|S|-1, in ascending order: lambda_0..lambda_4 for
S = {0..4} and lambda_5 for S = {5}. As an independent check the code also asserts that the Ostrowski-Weyl enclosures separate
lambda_4 < lambda_5 < lambda_6 (`lambda_4_5_6` in the results file: about -0.8653, -0.4738, -0.2099).

*Projector bound.* T = X^{-1} H X is similar to the real symmetric matrix H, hence diagonalisable: T = Y diag(lambda) Y^{-1}. Put
R_A(z) = (A - z)^{-1}. By Cauchy's integral formula applied to each 1/(z - lambda_j), P_T := -(1/2 pi i) contour integral of R_T over
Gamma_S equals Y diag(1 if lambda_j is inside Gamma_S, else 0) Y^{-1}, the projector onto the eigenspaces of T inside Gamma_S along
the others; likewise P_D = J_S (the diagonal indicator of S). On Gamma_S, ||R_D|| <= 2/delta, and R_T - R_D = -R_D E R_T with
||R_T|| <= ||R_D||/(1 - ||R_D|| ||E||) (Neumann series; ||R_D|| ||E|| <= 2 eps/delta < 1), so
||R_T - R_D|| <= 4||E|| / (delta (delta - 2||E||)). The length of Gamma_S is at most |S| pi delta. Hence

    ||P_T - J_S||_2 <= (1/2 pi) |S| pi delta . 4||E||/(delta (delta - 2||E||)) = 2|S| ||E|| / (delta - 2||E||),

which increases with ||E||, so eps may replace ||E||. Then P_H = X P_T X^{-1}, and every entry of P_H - X J_S X^{-1} is at
most ||X||_2 ||P_T - J_S||_2 ||X^{-1}||_2 <= ||X||_F ||X^{-1}||_F times the bound. H is symmetric, so P_H is the orthogonal
spectral projector; for S = {5} it has rank one, P_H = psi psi^T.

*Sources.* The argument above uses only the argument principle, Cauchy's integral formula and the Neumann series; it needs no
perturbation theorem for Hermitian matrices applied to T. An earlier version cited Thm A.14 and Lemma A.15 of arXiv:2404.03885 for
the contour representation; both are stated there for Hermitian matrices and are **not** relied on. Bauer-Fike (usually cited as
Stewart and Sun, *Matrix Perturbation Theory*, Thm IV.3.3, seen only as quoted in Thm A.11 of the same arXiv paper, **unverified**)
is proved inline for the case used. The Kato locators (*Perturbation Theory for Linear Operators*, Ch. I Sec. 5, Ch. II Sec. 1.4)
are **unverified** background: we have not read the book. `test_riesz_bound_for_non_symmetric_perturbation` is a numerical sanity
check of the count and the bound on small non-symmetric matrices, not part of the proof.

Certified gaps:
0.3915 (lowest five vs. the rest) and 0.2640 (index 5 vs. the rest). All 35 p_vac and p_exc values are enclosed with
width <= 1.1e-11 and contain the float64 values. The relative sign psi_i psi_ref (ref = largest amplitude; the global sign is
arbitrary, E2) is certified for 33 of 35 states and agrees with the float64 sign for all of them; the other two, (2,0,2) and
(2,2,0), have amplitude zero to rounding, so their sign is undecidable and the existing test (T-044) already excludes
zero-amplitude rows. The published values are those of `tests/fixtures/legacy_published.json` (six rows). For all six rows, both endpoints of both
enclosures (`p_vac`, `p_exc`) round to the printed 4 d.p. value, and the five certified relative signs match the printed ones up to
one global sign; the sixth row, (2,2,0), has printed p_exc = 0.0000 and no certifiable sign
(`test_table_iii_published_rows_certified`, on the committed and on recomputed enclosures). What the manuscript's E2 asserts about
Table III (the printed probabilities are reproduced by the code) is thereby certified for the exact I - P of the float matrix.

## 2. Platform dependence of certificate (A)

The matrix bytes are produced by IEEE-754 binary64 operations (+, -, *, /, sqrt, integer-to-float conversions, Python's
left-to-right `sum`), by `np.sin` at arguments `i * q_angle` and `(2j+1) * q_angle` with `q_angle = np.pi/(k+2)`, and by
one power: `legacy_operator` forms D = sqrt(sum(_q_dim(j,k) ** 2)) with `_q_dim` an `np.float64`, so `** 2` is NumPy's
scalar power, which may call libm `pow`. IEEE-754 does not require either `sin` or `pow` to be correctly rounded.

For `pow`, the same script compares `x ** 2` with `x * x` (the correctly rounded square, by IEEE-754 multiplication) for
all 85 values x = `_q_dim(j,k)`, k = 3..12, 2j = 0..k: **they agree in all 85** (`pow2_differs_from_x_times_x` is empty),
and the builtin `sum` of the squares equals a plain left-to-right loop for every k
(`sum_of_squares_equals_left_to_right`).

For `sin`, `scripts/check_legacy_libm.py` records every
argument passed to `np.sin` while `legacy_operator` runs for k = 3..12 (both `symmetrise` values): 76 distinct arguments (the
sqrt arguments, 868 distinct, need no check as sqrt is correctly rounded by IEEE-754). For each it compares `np.sin(scalar)`,
`math.sin` and the NumPy array code path against mpmath's sin of the exact binary argument at 200 bits rounded to nearest:
**all 76 are correctly rounded in all three paths** (glibc 2.39, NumPy 2.4.4, Python 3.11.18; AVX-512 CPU), the largest
error being 0.4904 ulp, and the true values are at least 0.0096 ulp away from any rounding midpoint. Finally, rebuilding all
twenty matrices with `np.sin` replaced by the mpmath correctly rounded value gives byte-identical matrices to those whose
SHA-256 is recorded in `results/legacy_certificate.json` (`matrices_identical_with_correctly_rounded_sin`).

**Precise condition.** (The builtin `sum` must also add the `np.float64` summands plainly, left to right: true on CPython 3.11; CPython
3.12+ compensates only exact `float`s, not subclasses such as `np.float64`, according to the round-2 reviewer's test on 3.13.) The
recorded bytes are reproduced on any platform that (a) evaluates +, -, *, /, sqrt in IEEE-754
binary64 with round-to-nearest-even and no extended precision or fused multiply-add contraction in the Python/NumPy scalar
paths used, and (b) returns the correctly rounded double for sin at those 76 arguments, and (c) evaluates `x ** 2` as the correctly
rounded square x * x at the 85 quantum dimensions x = `_q_dim(j,k)`. A libm with maximal error < 1 ulp is
not enough in general; a libm correctly rounded (or with error small enough never to cross the rounding boundary at these
arguments) is. The condition is verified on the recording platform only; the original author's platform is not examined.
The eigenvector from `eigh` is not part of the certificate (only a witness/preconditioner), so LAPACK variation is
irrelevant to rigour. Certificate (B) has no such dependence.

**Proposed accepted residual (author to confirm; see DEVIATIONS.md):** "Certificate (A) is exact for the float64 matrices
whose SHA-256 values are recorded; these bytes are reproduced on any IEEE-754 binary64 platform (as in (a)) whose sin is
correctly rounded at the 76 arguments listed in `results/legacy_libm_check.json` and whose `x ** 2` equals x * x at the 85
quantum dimensions (verified for glibc 2.39 / NumPy 2.4.4). That the
author's original platform produced the same bytes is not verified."

## 3. Lattice tables

See the PR description and DEVIATIONS.md (L-41): generated checks extended from sizes <= 4 to <= 8 (Lean `decide`,
64 sizes); the Python mirror test now covers sizes <= 8. The correspondence between Python source text and the Lean
transcription remains syntactic.

## Changes after review r1 (2026-12-24)

Review: `Math/reviews/M-006-r1.md` (PR #50), verdict accept-with-fixes. Evidence class unchanged.

| Finding | Change |
|---|---|
| (a), (d) garbled "1.0489e-31.0489e-3" | Corrected to 1.0489e-3. |
| (b1) `pow` omitted from the libm condition | Section 2 names `** 2`; condition (c) added, which narrows the set of platforms for which byte identity is claimed; check added to `scripts/check_legacy_libm.py` (85 values agree), results regenerated, test extended. |
| (b2) ordering of "five lowest" / "index 5" | Proof added (section 1, "Counting and ordering"); the code now certifies the ordering of the D_i and the separation of lambda_4, lambda_5, lambda_6; results regenerated (Table III enclosures unchanged). |
| (b3) Kato bound only sketched | Derivation written out, including the eigenvalue count and the norms used; sources stated. |
| (b4) scope of (A) raw versus mirrored | Scope paragraph added under "What exactly is certified". |
| (b5) sign certification | No change required. |
| (c) locators | Given for Weyl, Ostrowski, Riesz projectors and Bauer-Fike with their provenance; norm bound proved inline. Book locators remain unverified (below). |
| (d) `valLegacyMinAbsE`; "all \|E\| > 1e-8" | No error; the older sentence under sub-claim 3 now points to the sharper enclosures. |
| own nit | `python-flint` is now in the lock files; the sentence saying otherwise is corrected. |

**Open points.** (1) No locator in Horn-Johnson, Kato, Stewart-Sun or Golub-Van Loan has been checked against the book.
(2) `DEVIATIONS.md` (M-006-D2 / L-41, item 2) now includes the `pow` clause (c) (updated 2026-12-24). (3) The original author's platform has not been examined.

## Changes after review r2 (2026-12-24)

Review: `Math/reviews/M-006-r2.md`, accept-with-fixes. Evidence class unchanged. (The round-1 change-log heading was misdated
2026-12-19 and is corrected.) No certificate code or result file changed.

| Finding | Change |
|---|---|
| (b1) "E2 is thereby certified" not shown | All six published rows are now checked against both enclosure endpoints and the signs (`test_table_iii_published_rows_certified`); section 1 states what is checked and the exception (2,2,0). |
| (c1) Thm A.14 / Lemma A.15 are for Hermitian matrices | Counting rewritten with the argument principle on det(z - T_s), the contour projector justified by diagonalisability of T; the arXiv statements are no longer relied on. Numerical sanity test added. |
| (d1) widths | Maximum 7.8e-11 (k = 9) stated in section 1; `DEVIATIONS.md` L-41 corrected from 7.4e-11. |
| (d2) "factor 2 to 3", "2e-12" | 1.6 (k=3) to 3.4 (k=11); 1.0e-12. |
| (d3) "mirrored (B)"; asymmetry key | Scope paragraph and sub-claim 1. |
| (d4) S used for three things | The Gram matrix is now G, the matrix in Ostrowski's theorem B; S is only the index set. |
| (d5) `sum` condition | Added to "Precise condition". |
| (d6) date | Corrected. |

## Changes after review r3 (2026-12-25)

Review: `Math/reviews/M-006-r3.md` (PR #61), accept with two optional nits. Evidence class unchanged. No certificate code logic
or result file changed.

| Finding | Change |
|---|---|
| Nit 1 (relative width bound) | 6.12e-9 (committed maximum 6.117e-9) here and in `DEVIATIONS.md` L-41. |
| Nit 2 (`legacy_eig.py` docstring, S = X^T X) | Renamed G = X^T X in the docstring, as in section 1. |

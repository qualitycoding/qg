"""The technical note's Edge-Flip operator (Zenodo 10.5281/zenodo.20524252) and the v1 paper's continuum fit.

Interfaces: plan/DECISIONS.md D-120. Notation: math/NOTATION.md (F_a, F_b, F_c, H_TN, Q_x, z(k), gap_TN(k)).
All matrices act on admissible_basis(minimal_torus(), k) in its lexicographic order (labels are twice-spins).
Stubs raise NotImplementedError until plan step S-104 implements them.
"""
from __future__ import annotations

from tvtorus.errors import TVTorusError


class NumericalSeparationError(TVTorusError):
    """Raised when a kernel count is not numerically well defined: the smallest singular value above the
    threshold is not at least `min_separation` times the largest singular value below it (D-110)."""


def flip_operators(k: int, precision: str = "float64"):
    """Return (F_a, F_b, F_c) as dense real numpy arrays of shape (N, N), N = C(k+3, 3), with
    (F_a)[(a,b,c),(a',b,c)] = sqrt(d_a d_a') * SU2k(k).sixj(b, c, a, b, c, a') and F_b, F_c with the kept
    pair (a, c) and (a, b) in that order (legacy calc-for-k-16.py convention, C-112).
    precision: "float64" or "mp50" (6j evaluated at 50 digits, then rounded to float64).
    Raises TypeError if k is not an int (bool rejected), ValueError if k < 1 or k > 40."""
    raise NotImplementedError("S-104")


def hamiltonian_tn(k: int, precision: str = "float64"):
    """Return H_TN = 3I - F_a - F_b - F_c (dense, real symmetric)."""
    raise NotImplementedError("S-104")


def count_kernel(singular_values, tol: float = 1e-8, min_separation: float = 1e6) -> dict:
    """Pure helper behind kernel_dimension (D-110): given non-negative singular values (any order), return
    {'dim', 'largest_zero_sv', 'smallest_nonzero_sv', 'separation'}; with no value below tol: dim 0,
    largest_zero_sv None, separation inf; with no value >= tol: smallest_nonzero_sv None, separation inf.
    Raises ValueError on an empty input, a negative value or a non-finite value, and NumericalSeparationError when dim > 0, some value is >= tol, and
    smallest_nonzero_sv / largest_zero_sv < min_separation (largest_zero_sv == 0 counts as infinite separation)."""
    raise NotImplementedError("S-104")


def kernel_dimension(k: int, tol: float = 1e-8, min_separation: float = 1e6, precision: str = "float64") -> dict:
    """Return {'k', 'N', 'dim', 'largest_zero_sv', 'smallest_nonzero_sv', 'separation'} where 'dim' is the number
    of singular values of the stacked matrix [I-F_a; I-F_b; I-F_c] below `tol` (D-110). 'largest_zero_sv' is None
    when dim == 0 and 'separation' is then float('inf'). Raises NumericalSeparationError when dim > 0 and
    separation < min_separation."""
    raise NotImplementedError("S-104")


def gap_tn(k: int, tau_deg: float = 1e-8, tau_mult: float = 1e-9, precision: str = "float64") -> dict:
    """Return {'k', 'gap', 'multiplicity', 'lambda_min', 'lambda_max'}: gap is the smallest eigenvalue of H_TN
    greater than tau_deg; multiplicity counts eigenvalues within tau_mult of it."""
    raise NotImplementedError("S-104")


def tv_overlap(k: int, tol: float = 1e-8, precision: str = "float64", gauge: str = "legacy") -> dict:
    """Return {'k', 'ker_dim', 'tv_rank', 'max_kernel_residual', 'dim_kernel_in_tv', 'max_commutator_F_P',
    'max_commutator_F_F'} comparing ker H_TN with im P_min (cylinder_projector(minimal_torus(), k)):
    max_kernel_residual = largest singular value of (I - P_min) K for an orthonormal kernel basis K (basis-independent,
    R-143); P_min is computed once per (k) and cached for the process (R-142); dim_kernel_in_tv = dim(ker H_TN
    intersect im P_min), computed as the number of singular values of (I - P_min) K below tol;
    max_commutator_F_P = max over x in {a,b,c} of max_ij |(F_x P_min - P_min F_x)_ij|;
    max_commutator_F_F = max over pairs (a,b), (a,c), (b,c) of max_ij |(F_x F_y - F_y F_x)_ij|;
    'commutator_F_P' = {'a','b','c'} -> max_ij |[F_x, P_min]_ij| per x; 'commutator_F_F' = {'ab','ac','bc'} -> per pair;
    'gauge' echoed. gauge = 'legacy' uses F_x as built; gauge = 'dc' uses D_c F_x D_c with
    D_c = diag((-1)**(c // 2)) over basis triples (a, b, c) (twice-spin labels; NOTATION D_c); ValueError otherwise.
    `precision` (all three functions above) is passed to flip_operators."""
    raise NotImplementedError("S-104")


def run_legacy_edgeflip(k: int, legacy_dir: str) -> dict:
    """Execute legacy calc-for-k-16.py from `legacy_dir` (commit 3d5890d) in a subprocess with only the line
    'k_val = 16' replaced by 'k_val = <k>' (exactly one replacement, else ValueError), and return
    {'k', 'N', 'evals' (ascending list), 'stdout', 'script_sha256', 'H_max_abs_diff_vs_tvtorus'}.
    Raises FileNotFoundError if the script is missing and RuntimeError if the subprocess fails."""
    raise NotImplementedError("S-104")


def ols_loglog(ks, gaps) -> dict:
    """OLS of ln(gap) on ln(k) with intercept: return {'beta' (= -slope), 'beta_se', 'r2', 'n'}.
    Raises ValueError for fewer than 3 points, non-positive or non-finite values, or all-equal k."""
    raise NotImplementedError("S-104")


def three_point_continuum(V, D) -> dict:
    """Solve D(V) = D_inf + c V^(-alpha) exactly through three points (V_1 < V_2 < V_3, D decreasing).
    Return {'ratio' = (D_1-D_2)/(D_1-D_3), 'ratio_bounds' = (ln(V_2/V_1)/ln(V_3/V_1), 1) (the range of the
    model's ratio over alpha > 0, M-017 generalised; a solution with alpha > 0 exists iff ratio is inside it),
    'solutions': [{'alpha','c','D_inf'}] for alpha in (-50, 0) U (0, 50), 'residual_dof': 0}.
    Raises ValueError unless exactly three points with distinct positive finite V and finite D are given."""
    raise NotImplementedError("S-104")

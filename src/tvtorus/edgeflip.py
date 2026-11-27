"""The technical note's Edge-Flip operator (Zenodo 10.5281/zenodo.20524252) and the v1 paper's continuum fit.

Interfaces: plan/DECISIONS.md D-120. Notation: math/NOTATION.md (F_a, F_b, F_c, H_TN, Q_x, z(k), gap_TN(k)).
All matrices act on admissible_basis(minimal_torus(), k) in its lexicographic order (labels are twice-spins).
"""
from __future__ import annotations

import hashlib
import math
import os
import pickle
import signal
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

from tvtorus.errors import TVTorusError


class NumericalSeparationError(TVTorusError):
    """Raised when a kernel count is not numerically well defined: the smallest singular value above the
    threshold is not at least `min_separation` times the largest singular value below it (D-110)."""


_PMIN_CACHE: dict = {}
_LEGACY_TIMEOUT_S = 600
_K_MAX = 40


def _check_k(k):
    if isinstance(k, bool) or not isinstance(k, int):
        raise TypeError(f"k must be an int, got {type(k).__name__}")
    if k < 1 or k > _K_MAX:
        raise ValueError(f"k must be in 1..{_K_MAX}, got {k}")


def flip_operators(k: int, precision: str = "float64"):
    """Return (F_a, F_b, F_c) as dense real numpy arrays of shape (N, N), N = C(k+3, 3), with
    (F_a)[(a,b,c),(a',b,c)] = sqrt(d_a d_a') * SU2k(k).sixj(b, c, a, b, c, a') and F_b, F_c with the kept
    pair (a, c) and (a, b) in that order (legacy calc-for-k-16.py convention, C-112).
    precision: "float64" or "mp50" (6j evaluated at 50 digits, then rounded to float64).
    Raises TypeError if k is not an int (bool rejected), ValueError if k < 1 or k > 40."""
    from tvtorus.lattice import admissible_basis, minimal_torus
    from tvtorus.qgroup import SU2k

    _check_k(k)
    G = SU2k(k, precision)
    basis = admissible_basis(minimal_torus(), k)
    idx = {t: i for i, t in enumerate(basis)}
    N = len(basis)
    F = [np.zeros((N, N)) for _ in range(3)]
    dims = [G.dim(n) for n in range(k + 1)]
    for i, t in enumerate(basis):
        for e in range(3):
            kept = [t[x] for x in range(3) if x != e]
            for new in range(k + 1):
                s = list(t)
                s[e] = new
                j = idx.get(tuple(s))
                if j is None:
                    continue
                with G._ctx():
                    val = G._sqrt(dims[t[e]] * dims[new]) * G.sixj(kept[0], kept[1], t[e], kept[0], kept[1], new)
                F[e][i, j] = float(val)
    return tuple(F)


def hamiltonian_tn(k: int, precision: str = "float64"):
    """Return H_TN = 3I - F_a - F_b - F_c (dense, real symmetric)."""
    Fa, Fb, Fc = flip_operators(k, precision)
    return 3.0 * np.eye(Fa.shape[0]) - Fa - Fb - Fc


def count_kernel(singular_values, tol: float = 1e-8, min_separation: float = 1e6) -> dict:
    """Pure helper behind kernel_dimension (D-110): given non-negative singular values (any order), return
    {'dim', 'largest_zero_sv', 'smallest_nonzero_sv', 'separation'}; with no value below tol: dim 0,
    largest_zero_sv None, separation inf; with no value >= tol: smallest_nonzero_sv None, separation inf.
    Raises ValueError on an empty input, a negative value or a non-finite value, and NumericalSeparationError when dim > 0, some value is >= tol, and
    smallest_nonzero_sv / largest_zero_sv < min_separation (largest_zero_sv == 0 counts as infinite separation)."""
    if not (math.isfinite(tol) and tol > 0):
        raise ValueError("tol must be finite and positive")
    if math.isnan(min_separation) or min_separation <= 0:
        raise ValueError("min_separation must be positive")
    arr = np.asarray(singular_values, dtype=float).ravel()
    if arr.size == 0:
        raise ValueError("singular_values is empty")
    if not np.all(np.isfinite(arr)):
        raise ValueError("singular_values must be finite")
    if np.any(arr < 0):
        raise ValueError("singular_values must be non-negative")
    zero = arr[arr < tol]
    nonzero = arr[arr >= tol]
    dim = int(zero.size)
    lz = float(zero.max()) if dim else None
    sn = float(nonzero.min()) if nonzero.size else None
    if dim == 0 or sn is None or lz == 0.0:
        sep = float("inf")
    else:
        sep = sn / lz
        if sep < min_separation:
            raise NumericalSeparationError(
                f"kernel count not well separated: smallest nonzero {sn:.3e} / largest zero {lz:.3e} = {sep:.3e} < {min_separation:.3e}"
            )
    return {"dim": dim, "largest_zero_sv": lz, "smallest_nonzero_sv": sn, "separation": sep}


def _stack_sv(F):
    N = F[0].shape[0]
    I = np.eye(N)
    return np.linalg.svd(np.vstack([I - f for f in F]), compute_uv=False)


def kernel_dimension(k: int, tol: float = 1e-8, min_separation: float = 1e6, precision: str = "float64") -> dict:
    """Return {'k', 'N', 'dim', 'largest_zero_sv', 'smallest_nonzero_sv', 'separation'} where 'dim' is the number
    of singular values of the stacked matrix [I-F_a; I-F_b; I-F_c] below `tol` (D-110). 'largest_zero_sv' is None
    when dim == 0 and 'separation' is then float('inf'). Raises NumericalSeparationError when dim > 0 and
    separation < min_separation."""
    F = flip_operators(k, precision)
    r = count_kernel(_stack_sv(F), tol, min_separation)
    return {"k": k, "N": int(F[0].shape[0]), **r}


def gap_tn(k: int, tau_deg: float = 1e-8, tau_mult: float = 1e-9, precision: str = "float64") -> dict:
    """Return {'k', 'gap', 'multiplicity', 'lambda_min', 'lambda_max'}: gap is the smallest eigenvalue of H_TN
    greater than tau_deg; multiplicity counts eigenvalues within tau_mult of it."""
    ev = np.linalg.eigvalsh(hamiltonian_tn(k, precision))
    pos = ev[ev > tau_deg]
    if pos.size == 0:
        raise ValueError(f"no eigenvalue of H_TN above {tau_deg} at k={k}")
    gap = float(pos[0])
    return {
        "k": k,
        "gap": gap,
        "multiplicity": int((np.abs(ev - gap) < tau_mult).sum()),
        "lambda_min": float(ev[0]),
        "lambda_max": float(ev[-1]),
    }


def _pmin(k: int):
    if k not in _PMIN_CACHE:
        from tvtorus.lattice import minimal_torus
        from tvtorus.projectors import cylinder_projector

        _PMIN_CACHE[k] = np.asarray(cylinder_projector(minimal_torus(), k))
    return _PMIN_CACHE[k]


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
    from tvtorus.lattice import admissible_basis, minimal_torus

    if gauge not in ("legacy", "dc"):
        raise ValueError(f"unknown gauge: {gauge!r}")
    F = list(flip_operators(k, precision))
    basis = admissible_basis(minimal_torus(), k)
    if gauge == "dc":
        d = np.array([(-1.0) ** (t[2] // 2) for t in basis])
        F = [d[:, None] * f * d[None, :] for f in F]
    N = F[0].shape[0]
    I = np.eye(N)
    P = _pmin(k)
    _, S, Vt = np.linalg.svd(np.vstack([I - f for f in F]), full_matrices=True)
    cnt = count_kernel(S, tol)
    ker = cnt["dim"]
    if ker:
        K = Vt[N - ker:].T
        sv = np.linalg.svd((I - P) @ K, compute_uv=False)
        residual = float(sv.max())
        in_tv = int((sv < tol).sum())
    else:
        residual, in_tv = 0.0, 0
    cfp = {x: float(np.abs(f @ P - P @ f).max()) for x, f in zip("abc", F)}
    pairs = {"ab": (0, 1), "ac": (0, 2), "bc": (1, 2)}
    cff = {n: float(np.abs(F[i] @ F[j] - F[j] @ F[i]).max()) for n, (i, j) in pairs.items()}
    return {
        "k": k,
        "ker_dim": ker,
        "tv_rank": int(round(float(np.trace(P)))),
        "max_kernel_residual": residual,
        "dim_kernel_in_tv": in_tv,
        "max_commutator_F_P": max(cfp.values()),
        "max_commutator_F_F": max(cff.values()),
        "commutator_F_P": cfp,
        "commutator_F_F": cff,
        "gauge": gauge,
    }


_WRAPPER = """
import pickle, sys
src = open(sys.argv[1], encoding="utf-8").read()
g = {"__name__": "__main__"}
exec(compile(src, sys.argv[1], "exec"), g)
with open(sys.argv[2], "wb") as f:
    pickle.dump({"evals": [float(x) for x in g["evals"]], "H": g["H"]}, f)
"""


def run_legacy_edgeflip(k: int, legacy_dir: str) -> dict:
    """Execute legacy calc-for-k-16.py from `legacy_dir` (commit 3d5890d) in a subprocess with only the line
    'k_val = 16' replaced by 'k_val = <k>' (exactly one replacement, else ValueError), and return
    {'k', 'N', 'evals' (ascending list), 'stdout', 'script_sha256', 'H_max_abs_diff_vs_tvtorus'}.
    Raises FileNotFoundError if the script is missing and RuntimeError if the subprocess fails."""
    _check_k(k)
    script = Path(legacy_dir) / "calc-for-k-16.py"
    if not script.is_file():
        raise FileNotFoundError(str(script))
    raw = script.read_bytes()
    src = raw.decode("utf-8")
    if src.count("k_val = 16") != 1:
        raise ValueError("expected exactly one occurrence of 'k_val = 16' in the legacy script")
    patched = src.replace("k_val = 16", f"k_val = {k}")
    env = dict(os.environ, OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1")
    with tempfile.TemporaryDirectory(prefix="tvtorus-legacy-") as tmp:
        tmpd = Path(tmp)
        (tmpd / "patched.py").write_text(patched, encoding="utf-8")
        (tmpd / "wrapper.py").write_text(_WRAPPER, encoding="utf-8")
        out = tmpd / "out.pkl"
        child = subprocess.Popen(
            [sys.executable, str(tmpd / "wrapper.py"), str(tmpd / "patched.py"), str(out)],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8", errors="replace",
            env=env, cwd=tmp, start_new_session=True,
        )
        try:
            stdout, stderr = child.communicate(timeout=_LEGACY_TIMEOUT_S)
        except subprocess.TimeoutExpired as exc:
            try:
                os.killpg(child.pid, signal.SIGKILL)  # the script and any process it started
            except ProcessLookupError:
                pass
            child.communicate()
            raise RuntimeError(f"legacy script timed out after {_LEGACY_TIMEOUT_S} s at k={k}") from exc
        if child.returncode != 0 or not out.is_file():
            raise RuntimeError(f"legacy script failed at k={k} (exit {child.returncode}): {stderr[-2000:]}")
        with open(out, "rb") as f:  # written by our own wrapper in a private temporary directory
            data = pickle.load(f)
    H = np.asarray(data["H"], dtype=float)
    ev = np.asarray(data["evals"], dtype=float)
    if ev.shape != (H.shape[0],) or not np.all(np.isfinite(ev)):
        raise RuntimeError(f"legacy eigenvalues at k={k} have the wrong length or are not finite")
    if np.any(np.diff(np.asarray(data["evals"], dtype=float)) < 0):
        raise RuntimeError(f"legacy eigenvalues are not ascending at k={k}")
    ref = hamiltonian_tn(k)
    if H.shape != ref.shape:
        raise RuntimeError(f"legacy H has shape {H.shape}, expected {ref.shape}")
    return {
        "k": k,
        "N": int(H.shape[0]),
        "evals": [float(x) for x in data["evals"]],
        "stdout": stdout,
        "script_sha256": hashlib.sha256(raw).hexdigest(),
        "H_max_abs_diff_vs_tvtorus": float(np.abs(H - ref).max()),
    }


def ols_loglog(ks, gaps) -> dict:
    """OLS of ln(gap) on ln(k) with intercept: return {'beta' (= -slope), 'beta_se', 'r2', 'n'}.
    Raises ValueError for fewer than 3 points, non-positive or non-finite values, or all-equal k."""
    ka, ga = np.asarray(ks), np.asarray(gaps)
    if ka.ndim != 1 or ga.ndim != 1 or ka.dtype.kind not in "iuf" or ga.dtype.kind not in "iuf":
        raise ValueError("ks and gaps must be one-dimensional real numeric sequences")
    k = ka.astype(float)
    g = ga.astype(float)
    if k.size != g.size:
        raise ValueError("ks and gaps differ in length")
    if k.size < 3:
        raise ValueError("need at least 3 points")
    if not (np.all(np.isfinite(k)) and np.all(np.isfinite(g))) or np.any(k <= 0) or np.any(g <= 0):
        raise ValueError("ks and gaps must be finite and positive")
    if np.all(k == k[0]) or np.ptp(np.log(k)) < 1e-9:
        raise ValueError("all k equal")
    x, y = np.log(k), np.log(g)
    n = x.size
    sxx = float(((x - x.mean()) ** 2).sum())
    slope = float(((x - x.mean()) * (y - y.mean())).sum() / sxx)
    icpt = float(y.mean() - slope * x.mean())
    res = y - (icpt + slope * x)
    ssr = float((res ** 2).sum())
    sst = float(((y - y.mean()) ** 2).sum())
    se = math.sqrt(ssr / (n - 2) / sxx)
    r2 = 1.0 - ssr / sst if sst > 0 else 1.0
    return {"beta": -slope, "beta_se": se, "r2": r2, "n": int(n)}


def three_point_continuum(V, D) -> dict:
    """Solve D(V) = D_inf + c V^(-alpha) exactly through three points (V_1 < V_2 < V_3, D decreasing).
    Return {'ratio' = (D_1-D_2)/(D_1-D_3), 'ratio_bounds' = (ln(V_2/V_1)/ln(V_3/V_1), 1) (the range of the
    model's ratio over alpha > 0, M-017 generalised; a solution with alpha > 0 exists iff ratio is inside it),
    'solutions': [{'alpha','c','D_inf'}] for alpha in (-50, 0) U (0, 50), 'residual_dof': 0}.
    Raises ValueError unless exactly three points with distinct positive finite V and finite D are given."""
    from scipy.optimize import brentq

    v = np.asarray(V, dtype=float).ravel()
    d = np.asarray(D, dtype=float).ravel()
    if v.size != 3 or d.size != 3:
        raise ValueError("exactly three points required")
    if not (np.all(np.isfinite(v)) and np.all(np.isfinite(d))) or np.any(v <= 0) or len(set(v.tolist())) != 3:
        raise ValueError("V must be distinct, positive and finite; D finite")
    order = np.argsort(v)
    v, d = v[order], d[order]
    V1, V2, V3 = (np.float64(x) for x in v)
    D1, D2, D3 = (float(x) for x in d)
    l12, l13 = math.log(float(V2)) - math.log(float(V1)), math.log(float(V3)) - math.log(float(V1))
    if not (l12 > 1e-9 and l13 > l12):
        raise ValueError("V values must be distinct and not nearly equal")
    if not all(math.isfinite(x) for x in (D1 - D2, D1 - D3)):
        raise ValueError("D differences overflow")
    bounds = (l12 / l13, 1.0)
    out = {"ratio": float("nan"), "ratio_bounds": bounds, "solutions": [], "residual_dof": 0}
    if D1 == D3:
        return out
    ratio = (D1 - D2) / (D1 - D3)
    out["ratio"] = ratio

    def g(a):
        # (V1^-a - V2^-a) = ratio * (V1^-a - V3^-a), multiplied out (no 0/0 at a -> 0)
        with np.errstate(all="ignore"):
            return (D1 - D2) * (V1 ** -a - V3 ** -a) - (D1 - D3) * (V1 ** -a - V2 ** -a)

    grid = np.logspace(-6, math.log10(50.0), 4000)
    roots = []
    for sign in (-1.0, 1.0):
        pts = sign * grid
        vals = np.array([g(float(a)) for a in pts])
        for i in range(len(pts) - 1):
            a0, a1, f0, f1 = float(pts[i]), float(pts[i + 1]), vals[i], vals[i + 1]
            if not (np.isfinite(f0) and np.isfinite(f1)):
                continue
            if f0 == 0.0:
                roots.append(a0)
            elif (f0 < 0.0 < f1) or (f1 < 0.0 < f0):
                roots.append(brentq(g, a0, a1, xtol=1e-14))
        if vals[-1] == 0.0 and np.isfinite(vals[-1]):
            roots.append(float(pts[-1]))
    sols = []
    for a in sorted(set(roots)):
        with np.errstate(all="ignore"):
            c = (D1 - D2) / (V1 ** -a - V2 ** -a)
            dinf = D1 - c * V1 ** -a
        if np.isfinite(c) and np.isfinite(dinf):
            sols.append({"alpha": float(a), "c": float(c), "D_inf": float(dinf)})
    out["solutions"] = sols
    return out

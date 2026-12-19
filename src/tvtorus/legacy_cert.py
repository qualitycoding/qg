"""Interval-arithmetic (python-flint arb) certificate for M-006: the legacy operator is not a projector.

Two objects are certified, for P_leg symmetrised (the published code's mirrored matrix) and, for
idempotence, also the un-mirrored raw formula:

(A) 'float64': the matrix ``tvtorus.legacy.legacy_operator`` actually returns (IEEE doubles, numpy/libm of
    the recording platform).  Its entries are exact binary rationals, so ball arithmetic on them is exact
    up to the (rigorously propagated) radii of the certificate computation itself.  The matrix is
    fingerprinted (SHA-256 of its bytes) so that a platform whose libm rounds sin() differently is detected.
(B) 'real': the REAL-ARITHMETIC operator defined by the same expressions (same basis order, admissibility
    tests, q-factorial / Delta / 6j / dimension formulas, upper-triangle mirroring), every operation in ball
    arithmetic, q = pi/(k+2) exact.  One genuine difference from floats: [n]! with n >= k+2 contains
    [k+2] = sin(pi) = 0 and is exactly 0 in reals but ~1e-16..1e-9 in float64 (it occurs only in the
    numerator qfact(z+1) of the 6j sum, never in a denominator, which this port verifies); the port sets those
    terms to 0 and refuses (raises) if a denominator is not certified non-zero or a square-root radicand is
    not certified positive.
Float-vs-real agreement is reported but not used for rigour: each object carries its own certificate.
"""
from __future__ import annotations

from flint import arb, arb_mat, ctx

from tvtorus.legacy import legacy_basis


class UncertifiedError(ArithmeticError):
    pass


class _Ctx:
    def __init__(self, k: int):
        self.k = k
        self.theta = arb.pi() / (k + 2)
        self.s1 = self.theta.sin()
        self.max_index = 0
        self.n_zero_terms = 0
        self._f = {0: arb(1)}
        self._sq = {}

    def qint(self, i: int) -> arb:
        return (i * self.theta).sin() / self.s1

    def qfact(self, n) -> arb:
        n = int(n)
        if n <= 0:
            return arb(1)  # legacy: empty product
        if n >= self.k + 2:
            return arb(0)  # contains [k+2] = sin(pi)/sin(theta) = 0 exactly in real arithmetic
        if n in self._f:
            return self._f[n]
        r = self.qfact(n - 1) * self.qint(n)
        self.max_index = max(self.max_index, n)
        self._f[n] = r
        return r

    def qdim(self, j: float) -> arb:
        return ((2 * j + 1) * self.theta).sin() / self.s1

    def delta(self, a, b, c):
        A, B, C = int(2 * a), int(2 * b), int(2 * c)
        if not (abs(a - b) <= c <= a + b and a + b + c <= self.k):
            return None
        num = self.qfact((A + B - C) // 2) * self.qfact((A - B + C) // 2) * self.qfact((-A + B + C) // 2)
        den = self.qfact((A + B + C) // 2 + 1)
        r = num / den
        if not (r > 0):
            raise UncertifiedError(f"Delta radicand not certified positive: {r}")
        return r.sqrt()

    def sixj(self, j1, j2, j3, j4, j5, j6):
        ds = (self.delta(j1, j2, j3), self.delta(j1, j5, j6), self.delta(j4, j2, j6), self.delta(j4, j5, j3))
        if any(d is None for d in ds):
            return arb(0)
        a1, a2, a3, a4 = j1 + j2 + j3, j1 + j5 + j6, j4 + j2 + j6, j4 + j5 + j3
        b1, b2, b3 = j1 + j2 + j4 + j5, j2 + j3 + j5 + j6, j1 + j3 + j4 + j6
        zmin, zmax = int(max(a1, a2, a3, a4)), int(min(b1, b2, b3))
        s = arb(0)
        for z in range(zmin, zmax + 1):
            if z + 1 >= self.k + 2:
                self.n_zero_terms += 1
                continue  # numerator [z+1]! = 0 in real arithmetic
            den = (self.qfact(z - a1) * self.qfact(z - a2) * self.qfact(z - a3) * self.qfact(z - a4)
                   * self.qfact(b1 - z) * self.qfact(b2 - z) * self.qfact(b3 - z))
            if not (abs(den).lower() > 0):
                raise UncertifiedError("6j denominator not certified non-zero")
            t = self.qfact(z + 1) / den
            s += -t if z % 2 else t
        return ds[0] * ds[1] * ds[2] * ds[3] * s


def certified_operator(k: int, symmetrise: bool = True):
    """Return (P, info): P an arb_mat enclosing the real-arithmetic legacy operator; info dict."""
    basis = legacy_basis(k)
    N = len(basis)
    c = _Ctx(k)
    spins = [i / 2.0 for i in range(k + 1)]
    D = sum((c.qdim(j) ** 2 for j in spins), arb(0)).sqrt()
    dims = [(c.qdim(a) * c.qdim(b) * c.qdim(cc)).sqrt() for (a, b, cc) in basis]
    P = arb_mat(N, N)
    for i in range(N):
        a, b, cc = basis[i]
        for j in range(i if symmetrise else 0, N):
            ap, bp, cp = basis[j]
            v = dims[i] * dims[j] / D * c.sixj(a, b, cc, ap, bp, cp)
            P[i, j] = v
            if symmetrise:
                P[j, i] = v
    return P, {"N": N, "max_qfact_index": c.max_index, "n_6j_terms_zeroed_by_[k+2]=0": c.n_zero_terms}


def max_radius(M: arb_mat) -> float:
    return max(float(M[i, j].rad()) for i in range(M.nrows()) for j in range(M.ncols()))


def best_entry(M: arb_mat):
    """(i, j, lower bound of |M_ij|) maximising the rigorous lower bound of |M_ij|."""
    best = (0, 0, -1.0)
    for i in range(M.nrows()):
        for j in range(M.ncols()):
            x = M[i, j]
            lo = float(abs(x).lower())
            if lo > best[2]:
                best = (i, j, lo)
    return best


def _from_float(M) -> arb_mat:
    N = M.shape[0]
    return arb_mat(N, N, [arb(float(x)) for x in M.reshape(-1)])  # float -> arb is exact


def _idem(P: arb_mat) -> dict:
    R = P * P - P
    i, j, lo = best_entry(R)
    return {"entry": [i, j], "abs_lower_bound": lo, "entry_ball": R[i, j].str(15, radius=True),
            "certified_ge_1": bool(lo >= 1.0)}


def _spectral(P: arb_mat, Pf_float) -> dict:
    """H = I - P (P exactly symmetric): Rayleigh witness for a negative eigenvalue, and sigma_min(H) lower bound."""
    import numpy as np
    from scipy.linalg import eigh

    N = P.nrows()
    H = arb_mat(N, N)
    for a in range(N):
        for b in range(N):
            H[a, b] = (1 if a == b else 0) - P[a, b]
    ev, V = eigh(np.eye(N) - Pf_float)
    out = {"float_min_eig": float(ev[0]), "float_min_abs_eig": float(np.abs(ev).min())}
    v = arb_mat(N, 1, [arb(float(x)) for x in V[:, 0]])  # float -> arb is exact
    q = (v.transpose() * (H * v))[0, 0] / (v.transpose() * v)[0, 0]  # Rayleigh quotient >= lambda_min(H)
    out["rayleigh_witness"] = {"quotient_ball": q.str(15, radius=True), "lambda_min_upper_bound": float(q.upper()),
                               "certified_negative": bool(q.upper() < 0),
                               "certified_below_minus_0p1": bool(q.upper() < -0.1)}
    try:
        Hinv = H.inv()  # raises ZeroDivisionError unless non-singularity is certified
        n1 = max(sum((abs(Hinv[i, j]) for i in range(N)), arb(0)).upper() for j in range(N))
        ninf = max(sum((abs(Hinv[i, j]) for j in range(N)), arb(0)).upper() for i in range(N))
        bound = (n1 * ninf).sqrt().upper()  # ||H^-1||_2 <= sqrt(||H^-1||_1 ||H^-1||_inf)
        smin = float((1 / bound).lower())  # H symmetric => every |eigenvalue| >= sigma_min(H)
        out["no_zero_modes"] = {"nonsingular_certified": True, "min_abs_eigenvalue_lower_bound": smin,
                                "certified_gt_1e-8": bool(smin > 1e-8)}
    except ZeroDivisionError:
        out["no_zero_modes"] = {"nonsingular_certified": False}
    return out


def certify(k: int, prec: int = 192) -> dict:
    """Certificates for one k.  Every bound below is rigorous at `prec` bits of ball arithmetic
    (for object (A) relative to the recorded float64 matrix bytes)."""
    import hashlib
    import numpy as np
    from tvtorus.legacy import legacy_operator

    ctx.prec = prec
    out = {"k": k, "prec_bits": prec}
    Pf = np.ascontiguousarray(legacy_operator(k, True))
    Pfr = np.ascontiguousarray(legacy_operator(k, False))
    N = Pf.shape[0]
    out["N"] = N
    out["float_sym_sha256"] = hashlib.sha256(Pf.tobytes()).hexdigest()
    out["float_raw_sha256"] = hashlib.sha256(Pfr.tobytes()).hexdigest()
    out["float_raw_asymmetry_max"] = float(np.abs(Pfr - Pfr.T).max())

    # (A) the float64 matrices as returned by the reproduction
    A_sym, A_raw = _from_float(Pf), _from_float(Pfr)
    out["float64"] = {"symmetric_exactly": bool(np.array_equal(Pf, Pf.T)),
                      "idem_sym": _idem(A_sym), "idem_raw": _idem(A_raw), **_spectral(A_sym, Pf)}

    # (B) real-arithmetic operator defined by the same formulas
    Ps, info = certified_operator(k, True)
    Pr, _ = certified_operator(k, False)
    out["real"] = {**info, "max_entry_radius_sym": max_radius(Ps),
                   "max_abs_diff_float_vs_real_midpoint": max(
                       abs(float(Ps[i, j].mid()) - Pf[i, j]) for i in range(N) for j in range(N)),
                   "symmetric_by_construction": True,  # P[i,j] and P[j,i] are assigned the same ball
                   "idem_sym": _idem(Ps), "idem_raw": _idem(Pr),
                   "raw_asymmetry_lower_bound": max(float(abs(Pr[i, j] - Pr[j, i]).lower())
                                                    for i in range(N) for j in range(i + 1, N)),
                   **_spectral(Ps, Pf)}
    return out

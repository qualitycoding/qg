"""Faithful re-implementation of the legacy (published) operators, for the erratum only (D-005).

D-005: this module reproduces legacy/figure_4_breathing_mode.py's numerical expressions verbatim
(the buggy admissibility test in delta_q, the naive per-entry 6j formula, float64 with np.sin at
q_angle = pi/(k+2)) -- it does NOT use tvtorus.qgroup and does NOT "fix" anything. The separate
halfpower bug (legacy_qint_halfpower) reproduces legacy/generate_6j_symbols.py's q_int, which uses
a different (halved) angle and is a distinct legacy artifact (the 6j_table_k4.json reference table).
"""
from __future__ import annotations

import numpy as np
from scipy.linalg import eigh
from scipy.optimize import curve_fit
from scipy.stats import linregress


def legacy_qint_halfpower(n: int, k: int) -> float:
    """[n] as computed by legacy generate_6j_symbols.py: sin(n*pi/(2k+4))/sin(pi/(2k+4))."""
    theta = np.pi / (2 * k + 4)
    return float(np.sin(n * theta) / np.sin(theta))


def _q_angle(k):
    return np.pi / (k + 2)


def _q_dim(j, k):
    q_angle = _q_angle(k)
    return np.sin((2 * j + 1) * q_angle) / np.sin(q_angle)


def _q_fact(n, k):
    q_angle = _q_angle(k)
    res = 1.0
    for i in range(1, int(n) + 1):
        res *= np.sin(i * q_angle) / np.sin(q_angle)
    return res


def _delta_q(a, b, c, k):
    A, B, C = int(2 * a), int(2 * b), int(2 * c)
    if not (abs(a - b) <= c <= a + b and a + b + c <= k):
        return 0.0
    num = _q_fact((A + B - C) // 2, k) * _q_fact((A - B + C) // 2, k) * _q_fact((-A + B + C) // 2, k)
    den = _q_fact((A + B + C) // 2 + 1, k)
    return np.sqrt(num / den)


def _q_6j(j1, j2, j3, j4, j5, j6, k):
    d1, d2, d3, d4 = (
        _delta_q(j1, j2, j3, k),
        _delta_q(j1, j5, j6, k),
        _delta_q(j4, j2, j6, k),
        _delta_q(j4, j5, j3, k),
    )
    if d1 * d2 * d3 * d4 == 0:
        return 0.0

    a1, a2, a3, a4 = j1 + j2 + j3, j1 + j5 + j6, j4 + j2 + j6, j4 + j5 + j3
    b1, b2, b3 = j1 + j2 + j4 + j5, j2 + j3 + j5 + j6, j1 + j3 + j4 + j6
    z_min, z_max = int(max(a1, a2, a3, a4)), int(min(b1, b2, b3))

    sum_val = 0.0
    for z in range(z_min, z_max + 1):
        term = ((-1) ** int(z) * _q_fact(z + 1, k) / (
            _q_fact(z - a1, k) * _q_fact(z - a2, k) * _q_fact(z - a3, k) * _q_fact(z - a4, k) *
            _q_fact(b1 - z, k) * _q_fact(b2 - z, k) * _q_fact(b3 - z, k)))
        sum_val += term
    return d1 * d2 * d3 * d4 * sum_val


def legacy_basis(k: int) -> list[tuple[float, float, float]]:
    """Legacy basis (a,b,c) as floats in legacy loop order."""
    spins = [i / 2.0 for i in range(k + 1)]
    basis = []
    for a in spins:
        for b in spins:
            for c in spins:
                if abs(a - b) <= c <= a + b and a + b + c <= k and (a + b + c) % 1 == 0:
                    basis.append((a, b, c))
    return basis


def legacy_operator(k: int, symmetrise: bool = True):
    """P_leg in the legacy basis order of figure_4_breathing_mode.py (loops a,b,c over spins 0..k/2).
    symmetrise=True reproduces the legacy upper-triangle mirroring; False evaluates every entry from the formula."""
    basis = legacy_basis(k)
    N = len(basis)
    spins = [i / 2.0 for i in range(k + 1)]
    D = np.sqrt(sum(_q_dim(j, k) ** 2 for j in spins))
    dims = [np.sqrt(_q_dim(a, k) * _q_dim(b, k) * _q_dim(c, k)) for (a, b, c) in basis]

    P = np.zeros((N, N))
    if symmetrise:
        for i in range(N):
            a, b, c = basis[i]
            for j in range(i, N):
                ap, bp, cp = basis[j]
                val = _q_6j(a, b, c, ap, bp, cp, k)
                element = (dims[i] * dims[j] / D) * val
                P[i, j] = P[j, i] = element
    else:
        for i in range(N):
            a, b, c = basis[i]
            for j in range(N):
                ap, bp, cp = basis[j]
                val = _q_6j(a, b, c, ap, bp, cp, k)
                P[i, j] = (dims[i] * dims[j] / D) * val
    return P


def legacy_hamiltonian(k: int, symmetrise: bool = True):
    """I - legacy_operator(k, symmetrise)."""
    P = legacy_operator(k, symmetrise)
    return np.eye(P.shape[0]) - P


def legacy_table_iii(k: int = 4) -> dict:
    """{(a,b,c): (p_vac, p_exc, sign_exc)} computed exactly as legacy figure_4_breathing_mode.py (5-fold 'vacuum' average, index 5 'excited')."""
    H = legacy_hamiltonian(k)
    evals, evecs = eigh(H)
    basis = legacy_basis(k)
    psi_exc = evecs[:, 5]
    prob_vac = np.sum(evecs[:, 0:5] ** 2, axis=1) / 5.0
    prob_exc = np.abs(psi_exc) ** 2
    out = {}
    for idx, state in enumerate(basis):
        sign = "+" if psi_exc[idx] > 0 else "-"
        out[state] = (float(prob_vac[idx]), float(prob_exc[idx]), sign)
    return out


def legacy_scaling_fits(ks, deltas) -> dict:
    """Re-analysis of legacy Table I: returns
    {'beta', 'beta_se'}  from OLS of ln(delta) on ln(k) (beta = -slope),
    {'gamma','gamma_se'} from OLS of ln(delta/k) on ln(k^-2) (legacy definition),
    {'gamma_kplus2'}     OLS of ln(delta/(k+2)) on ln((k+2)^-2) over the same points, unweighted,
    {'three_param': {'A','B','b','A_se','B_se','b_se'}} from scipy.optimize.curve_fit of A + B k^-b (p0=[0,1,0.8], maxfev=20000)."""
    ks = np.asarray(ks, dtype=float)
    deltas = np.asarray(deltas, dtype=float)

    beta_fit = linregress(np.log(ks), np.log(deltas))
    beta = -beta_fit.slope
    beta_se = beta_fit.stderr

    gamma_fit = linregress(np.log(ks ** -2.0), np.log(deltas / ks))
    gamma = gamma_fit.slope
    gamma_se = gamma_fit.stderr

    kp2 = ks + 2.0
    gamma_kplus2_fit = linregress(np.log(kp2 ** -2.0), np.log(deltas / kp2))
    gamma_kplus2 = gamma_kplus2_fit.slope

    def model(k, A, B, b):
        return A + B * k ** (-b)

    popt, pcov = curve_fit(model, ks, deltas, p0=[0.0, 1.0, 0.8], maxfev=20000)
    A, B, b = popt
    A_se, B_se, b_se = np.sqrt(np.diag(pcov))

    return {
        "beta": float(beta),
        "beta_se": float(beta_se),
        "gamma": float(gamma),
        "gamma_se": float(gamma_se),
        "gamma_kplus2": float(gamma_kplus2),
        "three_param": {
            "A": float(A),
            "B": float(B),
            "b": float(b),
            "A_se": float(A_se),
            "B_se": float(B_se),
            "b_se": float(b_se),
        },
    }

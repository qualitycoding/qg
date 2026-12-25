"""Rigorous eigenvalue / spectral-projector enclosures for the float64 legacy matrices (issue #41, M-006).

Object certified: H = I - P_leg with P_leg the mirrored float64 matrix returned by
``tvtorus.legacy.legacy_operator`` (exact binary rationals; H = I - P is formed *exactly* in ball arithmetic,
not rounded to float as ``legacy_hamiltonian`` does, a difference of <= 1.2e-16 per entry that is invisible at the
digits the erratum prints).  Everything is python-flint ``arb`` ball arithmetic.

Eigenvalues (Ostrowski + Weyl).  X = floating-point eigenvector matrix (converted exactly).  With G = X^T X,
M = X^T H X (both symmetric, enclosed as ball matrices):
  * Ostrowski: lambda_j(M) = theta_j lambda_j(H) with theta_j in [lambda_min(G), lambda_max(G)] contained in
    [1 - eta, 1 + eta], eta >= ||G - I||_2 (bounded by the Frobenius norm);
  * Weyl: |lambda_j(M) - d_(j)| <= eps, d = diag(M) sorted, eps >= ||M - diag(M)||_2 (Frobenius bound).
Hence lambda_j(H) in (d_(j) +- eps) / [1-eta, 1+eta] for every j (sorted ascending), valid for any X with eta < 1.

Spectral projectors (Riesz, Kato).  T = X^{-1} H X (ball inverse) = D + E, D = diag(T), E off-diagonal.  For an
index set S whose D-values are separated from the others by gap delta > 2 ||E||_2, the Riesz projector of T for
the eigenvalues near D_S satisfies ||P_T - P_D|| <= 2|S| ||E|| / (delta - 2||E||)  (contour = boundary of the union of
discs of radius delta/2 about D_S, resolvent Neumann series).  To identify *which* eigenvalues these are (ordering),
the D-values of S must also be certified to lie above all D-values of smaller index and below all of larger index
(S contiguous): each eigenvalue is within ||E|| of some D_i and the disc counts are preserved along D + sE.  P_H = X P_T X^{-1}, so entries of the spectral
projector of H onto the S-eigenspace are enclosed by (X J_S X^{-1})_ij +- ||X||_F ||X^{-1}||_F * bound.
"""
from __future__ import annotations

from flint import arb, arb_mat, ctx


def _fro_ub(M: arb_mat, skip_diag: bool = False, minus_identity: bool = False) -> arb:
    s = arb(0)
    for i in range(M.nrows()):
        for j in range(M.ncols()):
            if skip_diag and i == j:
                continue
            x = M[i, j] - (1 if (minus_identity and i == j) else 0)
            s += x * x
    return s.sqrt()


def _H_ball(Pf) -> arb_mat:
    N = Pf.shape[0]
    return arb_mat(N, N, [(1 if i == j else 0) - arb(float(Pf[i, j])) for i in range(N) for j in range(N)])


def _X_ball(V) -> arb_mat:
    N = V.shape[0]
    return arb_mat(N, N, [arb(float(x)) for x in V.reshape(-1)])


def certified_eigenvalues(Pf, V=None, prec: int = 192) -> dict:
    """Interval enclosures of all N eigenvalues (ascending) of H = I - Pf.  Returns dict with arb list 'lam',
    plus eps, eta."""
    import numpy as np
    from scipy.linalg import eigh

    ctx.prec = prec
    N = Pf.shape[0]
    if V is None:
        _, V = eigh(np.eye(N) - Pf)
    H, X = _H_ball(Pf), _X_ball(V)
    Xt = X.transpose()
    S, M = Xt * X, Xt * (H * X)
    eta = _fro_ub(S, minus_identity=True)
    if not (eta < 1):
        raise ArithmeticError("eigenvector matrix not certified nonsingular (eta >= 1)")
    eps = _fro_ub(M, skip_diag=True)
    diag = [M[i, i] for i in range(N)]
    # j-th smallest of the diagonal values lies between the j-th smallest lower ends and the j-th smallest upper
    # ends.  Sorting uses float keys; a mis-sort can only swap values within one float ulp of each other, which
    # is covered by the explicit slack below (>= 4 ulp of the largest |diagonal|).
    lows = sorted(diag, key=lambda d: float(d.lower()))
    ups = sorted(diag, key=lambda d: float(d.upper()))
    scale = max(float(abs(d).upper()) for d in diag)
    slack = arb(0, 4 * 2.0 ** -52 * (scale + 1))
    theta = arb(1, eta.upper())  # ball [1-eta, 1+eta]
    pm = arb(0, eps.upper())
    lam = []
    for j in range(N):
        lo, up = lows[j].lower(), ups[j].upper()
        d = arb((lo + up) / 2, ((up - lo) / 2).upper())  # ball containing [lo, up]
        lam.append((d + pm + slack) / theta)
    return {"lam": lam, "eps": float(eps.upper()), "eta": float(eta.upper())}


def _iv(x: arb) -> list:
    return [float(x.lower()), float(x.upper())]


def certified_spectrum_record(k: int, prec: int = 192) -> dict:
    import numpy as np
    from scipy.linalg import eigh
    from tvtorus.legacy import legacy_operator

    Pf = np.ascontiguousarray(legacy_operator(k, True))
    ev, V = eigh(np.eye(Pf.shape[0]) - Pf)
    r = certified_eigenvalues(Pf, V, prec)
    lam = r["lam"]
    N = len(lam)
    absl = [abs(x).lower() for x in lam]
    absu = [abs(x).upper() for x in lam]
    out = {"k": k, "N": N, "eps_offdiag_fro": r["eps"], "eta_orth_fro": r["eta"],
           "max_interval_width": max(float((x.upper() - x.lower())) for x in lam),
           "contains_float_eigenvalues": all(x.lower() <= float(e) <= x.upper() for x, e in zip(lam, ev)),
           "min_eig": _iv(lam[0]),
           "E5": _iv(lam[5]) if N > 5 else None, "E_kplus1": _iv(lam[k + 1]) if N > k + 1 else None,
           "E5_float": float(ev[5]) if N > 5 else None, "E_kplus1_float": float(ev[k + 1]) if N > k + 1 else None,
           "min_abs_E_lower": float(min(absl, key=lambda a: float(a))),
           "min_abs_E_upper": float(min(float(a) for a in absu)),
           "min_abs_E_float": float(np.abs(ev).min()),
           "no_eigenvalue_in_pm_1e-8": bool(all(float(a) > 1e-8 for a in absl)),
           "num_negative_certified": sum(1 for x in lam if x.upper() < 0)}
    return out


def certified_table_iii(k: int = 4, prec: int = 192) -> dict:
    """Enclosures of the Table III quantities for H_leg at k (default 4): p_vac(i) = diag of the spectral projector onto the
    5 lowest eigenvectors / 5, p_exc(i) = diag of the spectral projector of the 6th eigenvalue (index 5), and the
    relative sign of psi_5 entries w.r.t. the largest-amplitude entry (the global sign is arbitrary)."""
    import numpy as np
    from scipy.linalg import eigh
    from tvtorus.legacy import legacy_basis, legacy_operator

    ctx.prec = prec
    Pf = np.ascontiguousarray(legacy_operator(k, True))
    N = Pf.shape[0]
    ev, V = eigh(np.eye(N) - Pf)
    H, X = _H_ball(Pf), _X_ball(V)
    Y = X.inv()
    T = Y * (H * X)
    D = [T[i, i] for i in range(N)]
    eps = _fro_ub(T, skip_diag=True).upper()
    nX, nY = _fro_ub(X).upper(), _fro_ub(Y).upper()

    def projector(Sidx):
        Sset = set(Sidx)
        gap = min(abs(D[i] - D[j]).lower() for i in Sset for j in range(N) if j not in Sset)
        if not (gap > 2 * eps):
            raise ArithmeticError(f"spectral gap {gap} not certified > 2*eps={eps}")
        # ordering: S is a contiguous block of indices; its D-values lie above those below it and below those above it
        lo_i, hi_i = min(Sset), max(Sset)
        if Sset != set(range(lo_i, hi_i + 1)):
            raise ValueError("index set must be contiguous")
        if not (all(D[i] < D[j] for i in range(lo_i) for j in Sset)
                and all(D[i] < D[j] for i in Sset for j in range(hi_i + 1, N))):
            raise ArithmeticError(f"ordering of the diagonal values not certified for index set {sorted(Sset)}")
        err = 2 * len(Sset) * eps / (gap - 2 * eps)
        JY = arb_mat(N, N, [Y[i, j] if i in Sset else arb(0) for i in range(N) for j in range(N)])
        P = X * JY
        slack = (nX * nY * err).upper()
        return P, slack, float(gap), float(err.upper())

    P5, s5, gap5, err5 = projector(range(5))      # lowest five eigenvalues (as the legacy code averages them)
    P6, s6, gap6, err6 = projector([5])            # the 'excited' eigenvector, index 5
    # independent cross-check of the ordering: the Ostrowski + Weyl enclosures separate lambda_4 < lambda_5 < lambda_6
    lam = certified_eigenvalues(Pf, V, prec)["lam"]
    if not (lam[4] < lam[5] and lam[5] < lam[6]):
        raise ArithmeticError("eigenvalue enclosures do not separate lambda_4, lambda_5, lambda_6")
    basis = legacy_basis(k)
    psi5 = V[:, 5]
    ref = int(np.argmax(np.abs(psi5)))
    rows = []
    ok_sign = True
    for i, st in enumerate(basis):
        pv = (P5[i, i] + arb(0, s5)) / 5
        pe = P6[i, i] + arb(0, s6)
        rel = P6[i, ref] + arb(0, s6)  # = psi_i psi_ref
        sgn = 1 if rel.lower() > 0 else (-1 if rel.upper() < 0 else None)
        rows.append({"state": list(st), "p_vac": _iv(pv), "p_exc": _iv(pe), "rel_sign_vs_ref": sgn,
                     "p_vac_float": float(np.sum(V[i, 0:5] ** 2) / 5), "p_exc_float": float(psi5[i] ** 2),
                     "rel_sign_float": int(np.sign(psi5[i] * psi5[ref]))})
    return {"k": k, "N": N, "ref_index": ref, "diag_ordering_certified": True,
            "lambda_4_5_6": [_iv(lam[4]), _iv(lam[5]), _iv(lam[6])], "gap_lowest5_vs_rest": gap5, "gap_index5_vs_rest": gap6,
            "projector_error_bound_vac": err5, "projector_error_bound_exc": err6, "eps_T_offdiag_fro": float(eps),
            "rows": rows,
            "all_float_inside_enclosure": all(r["p_vac"][0] <= r["p_vac_float"] <= r["p_vac"][1]
                                             and r["p_exc"][0] <= r["p_exc_float"] <= r["p_exc"][1] for r in rows),
            "max_enclosure_width": max(max(r["p_vac"][1] - r["p_vac"][0], r["p_exc"][1] - r["p_exc"][0]) for r in rows),
            "signs_certified": sum(1 for r in rows if r["rel_sign_vs_ref"] is not None),
            "signs_agree_with_float": all(r["rel_sign_vs_ref"] in (None, r["rel_sign_float"]) for r in rows)}

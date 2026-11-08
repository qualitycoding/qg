"""Spectral utilities."""
from __future__ import annotations

import numpy as np

try:
    import scipy.sparse as _sp
except ImportError:  # pragma: no cover
    _sp = None


def _densify(H):
    if _sp is not None and _sp.issparse(H):
        return np.asarray(H.todense())
    return np.asarray(H)


def levels(H, tol: float = 1e-8) -> list[tuple[float, int]]:
    """Eigenvalues of symmetric H (dense or sparse -> densified) clustered with tolerance tol:
    list of (mean value, multiplicity) sorted ascending."""
    Hd = _densify(H)
    ev = np.sort(np.linalg.eigvalsh(Hd))
    out: list[tuple[float, int]] = []
    cluster = [ev[0]]
    for x in ev[1:]:
        if x - cluster[-1] <= tol:
            cluster.append(x)
        else:
            out.append((float(np.mean(cluster)), len(cluster)))
            cluster = [x]
    out.append((float(np.mean(cluster)), len(cluster)))
    return out


def gap(H, tau_deg: float = 1e-8):
    """NOTATION gap: smallest eigenvalue > lambda_min + tau_deg; None if only one level."""
    Hd = _densify(H)
    ev = np.sort(np.linalg.eigvalsh(Hd))
    lam_min = ev[0]
    for x in ev[1:]:
        if x > lam_min + tau_deg:
            return float(x)
    return None


def check_projector(P) -> dict:
    """{'sym_err': max|P-P^T|, 'idem_err': max|P@P-P|, 'trace': float, 'rank': int (eigenvalues > 0.5)}."""
    Pd = _densify(P)
    sym_err = float(np.abs(Pd - Pd.T).max())
    idem_err = float(np.abs(Pd @ Pd - Pd).max())
    trace = float(np.trace(Pd))
    ev = np.linalg.eigvalsh((Pd + Pd.T) / 2.0)
    rank = int(np.sum(ev > 0.5))
    return {"sym_err": sym_err, "idem_err": idem_err, "trace": trace, "rank": rank}


def _issparse(X) -> bool:
    return _sp is not None and _sp.issparse(X)


def commutator_err(Ps) -> float:
    """max over pairs of max|P_v P_w - P_w P_v|. If every P is scipy-sparse, the whole computation
    (product, difference, max-abs) stays sparse (no densification), so this is tractable for the very
    large N in D-006's optional cases; falls back to dense otherwise (unchanged behaviour)."""
    n = len(Ps)
    all_sparse = all(_issparse(P) for P in Ps)
    best = 0.0
    for i in range(n):
        for j in range(i + 1, n):
            if all_sparse:
                diff = Ps[i] @ Ps[j] - Ps[j] @ Ps[i]
                c = float(abs(diff).max()) if diff.nnz else 0.0
            else:
                A, B = _densify(Ps[i]), _densify(Ps[j])
                c = float(np.abs(A @ B - B @ A).max())
            if c > best:
                best = c
    return best

"""Block-local construction and checks of the TV-normalised tent projectors (D-004), issue #17 / M-005.

Locality (the point of this module): P_v[x -> y] vanishes unless x and y agree on every edge not incident
to v, and its value depends on the labels of the *link* edges of v only through x (they are spectators).
Hence P_v is block diagonal over the spectator labelling s = x|_{E \\ inc(v)}, each block being a small
dense matrix over the admissible labellings of inc(v) compatible with s.  Idempotence, symmetry and
trace of P_v are therefore exactly block-wise statements, and the sparse matrices have
sum_s b_s^2 entries (e.g. 2.0e6 for T_{2x2}, k=4; 5.3e6 for T_{3x2}, k=3) -- not the ~4e8 candidate
pairs enumerated by the reference loop in projectors.vertex_projectors.

The block formula is the same formula as projectors.vertex_projectors (D-004), evaluated with array
gathers from a tabulated q-6j symbol; agreement with the reference builder is tested entry by entry on
small cases (tests/test_tent_blocks.py).
"""
from __future__ import annotations

import numpy as np
import scipy.sparse as sps

from tvtorus.lattice import admissible_basis
from tvtorus.projectors import _vertex_star
from tvtorus.qgroup import SU2k


def sixj_table(G: SU2k) -> np.ndarray:
    """SJ[a,b,c,d,e,f] = G.sixj(a,b,c,d,e,f) as a float64 array of shape (k+1,)*6."""
    n = G.k + 1
    SJ = np.zeros((n,) * 6)
    for idx in np.ndindex(*(n,) * 6):
        SJ[idx] = G.sixj(*idx)
    return SJ


def vertex_projector_blocked(T, k: int, v: int, basis=None, SJ=None, G=None):
    """(P_v, checks): P_v is a scipy.sparse.csr_matrix (same operator as vertex_projectors(T,k)[v]);
    checks holds the block-wise idempotence/symmetry errors, the trace (sum of block traces) and block
    statistics, accumulated while the dense blocks are alive (they are not stored)."""
    if basis is None:
        basis = admissible_basis(T, k)
    G = G or SU2k(k)
    SJ = sixj_table(G) if SJ is None else SJ
    X = np.array(basis, dtype=np.int64)
    N, E = X.shape
    loc, inc = _vertex_star(T, v)
    spec = [e for e in range(E) if e not in inc]
    inc_pos = {e: i for i, e in enumerate(inc)}
    dim_vals = np.array([float(G.dim(n)) for n in range(k + 1)])
    D2 = float(G.total_dim_sq())
    w = np.array([complex(G.edge_weight(n)) for n in range(k + 1)])
    ipow = np.array([1, -1j, -1, 1j])  # i^{-s} for s mod 4
    t_vals = np.arange(k + 1)
    t_weight = np.array([((-1) ** t) * dim_vals[t] for t in t_vals])

    # group rows by spectator labelling
    if spec:
        key = np.zeros(N, dtype=np.int64)
        for e in spec:
            key = key * (k + 1) + X[:, e]
        order = np.argsort(key, kind="stable")
        key_sorted = key[order]
        cuts = np.flatnonzero(np.diff(key_sorted)) + 1
        groups = np.split(order, cuts)
    else:  # pragma: no cover (does not occur for the lattices used)
        groups = [np.arange(N)]

    rows_l, cols_l, vals_l = [], [], []
    chk = {"idem_err": 0.0, "sym_err": 0.0, "trace": 0.0, "n_blocks": 0, "max_block": 0}
    for R in groups:
        n = len(R)
        A = X[R][:, inc]                      # n x |inc|
        x0 = X[R[0]]
        tot = np.zeros((n, n), dtype=complex)
        # phase exponent contribution that does not depend on t: per triangle  y1 + x1 + l + x2 + y2
        for ti, t in enumerate(t_vals):
            term = np.full((n, n), t_weight[ti], dtype=complex)
            s_exp = np.full((n, n), 6 * t, dtype=np.int64)
            ok = True
            for (e1, e2, el) in loc:
                a1, a2 = A[:, inc_pos[e1]], A[:, inc_pos[e2]]
                lv = int(x0[el])
                # SJ[t, y_e1, x_e1, x_l, x_e2, y_e2]; x indexes rows (i), y columns (j)
                sj = SJ[t][a1[None, :], a1[:, None], lv, a2[:, None], a2[None, :]]
                term = term * sj
                s_exp = s_exp + a1[None, :] + a1[:, None] + lv + a2[:, None] + a2[None, :]
            tot += term * ipow[s_exp % 4]
        wi = np.prod(w[A], axis=1)            # prod_e w_{x_e}
        val = tot * wi[:, None] * wi[None, :] / D2
        if np.abs(val.imag).max() > 1e-12:
            raise AssertionError(f"vertex_projector_blocked: imaginary part {np.abs(val.imag).max()} at v={v}")
        B = val.real
        _acc(chk, B)
        nz = B != 0.0
        ii, jj = np.nonzero(nz)
        rows_l.append(R[ii].astype(np.int32))
        cols_l.append(R[jj].astype(np.int32))
        vals_l.append(B[ii, jj])
    P = sps.csr_matrix(
        (np.concatenate(vals_l), (np.concatenate(rows_l), np.concatenate(cols_l))), shape=(N, N)
    )
    return P, chk


def _acc(chk, B):
    chk["idem_err"] = max(chk["idem_err"], float(np.abs(B @ B - B).max()))
    chk["sym_err"] = max(chk["sym_err"], float(np.abs(B - B.T).max()))
    chk["trace"] += float(np.trace(B))
    chk["n_blocks"] += 1
    chk["max_block"] = max(chk["max_block"], B.shape[0])


def vertex_projectors_blocked(T, k: int, basis=None):
    if basis is None:
        basis = admissible_basis(T, k)
    G = SU2k(k)
    SJ = sixj_table(G)
    out = [vertex_projector_blocked(T, k, v, basis=basis, SJ=SJ, G=G) for v in range(T.n_vertices)]
    return [p for p, _ in out], [b for _, b in out]


def _maxabs(X) -> float:
    return float(abs(X).max()) if X.nnz else 0.0


def pair_commutator_err(Pv, Pw, chunk: int = 20000) -> float:
    """max |P_v P_w - P_w P_v|, computed in row chunks (bounded memory)."""
    N = Pv.shape[0]
    best = 0.0
    for a in range(0, N, chunk):
        b = min(N, a + chunk)
        C = Pv[a:b] @ Pw - Pw[a:b] @ Pv
        best = max(best, _maxabs(C))
    return best


def product_trace(Ps, chunk: int = 4000) -> float:
    """tr(P_0 P_1 ... P_{n-1}) without forming the full product: split the product as L = P_0..P_{m-1},
    R = P_m..P_{n-1} and use tr(LR) = sum_ij L_ij R_ji, evaluated in row chunks of L (R^T computed as
    P_{n-1}^T ... P_m^T).  Float64; accurate to ~1e-12 relative for these sizes."""
    n = len(Ps)
    m = n // 2
    N = Ps[0].shape[0]
    total = 0.0
    RT_factors = [P.T.tocsr() for P in reversed(Ps[m:])]  # R^T = P_{n-1}^T ... P_m^T
    for a in range(0, N, chunk):
        b = min(N, a + chunk)
        L = Ps[0][a:b]
        for P in Ps[1:m]:
            L = L @ P
        RT = RT_factors[0][a:b]
        for P in RT_factors[1:]:
            RT = RT @ P
        total += float(L.multiply(RT).sum())
    return total

"""Vectorised staircase projector P_T (D-003) for general torus triangulations, issue #17 / M-005.

Same amplitude as projectors._cylinder_general (the prism factorisation
  prism = sixj(x01,x12,x02,t2,d02,d12) * sixj(x01,t1,d01,y12,d02,d12) * sixj(t0,y01,d01,y12,d02,y02)),
but organised as: for every interior assignment (t, d) the amplitude is U(x) * M(x,y) * V(y) with
U, V products of single-triangle factors of x resp. y alone and M(x,y) a product of one (k+1)x(k+1)
matrix entry per triangle.  Assignments (t,d) that make some triangle factor identically zero are pruned
by backtracking (the pruning only removes terms that are exactly zero, so the sum is unchanged).
Cost ~ (number of surviving (t,d)) x (N^2) rather than N^2 x (k+1)^{V+E}.
"""
from __future__ import annotations

import numpy as np

from tvtorus.lattice import admissible_basis
from tvtorus.qgroup import SU2k
from tvtorus.projectors import _vertex_star  # noqa: F401  (kept for symmetry of imports)


def _tables(G: SU2k):
    n = G.k + 1
    SJ = np.zeros((n,) * 6)
    for idx in np.ndindex(*(n,) * 6):
        SJ[idx] = G.sixj(*idx)
    # A[t2,d02,d12][x01,x12,x02] = SJ[x01,x12,x02,t2,d02,d12]
    A = np.transpose(SJ, (3, 4, 5, 0, 1, 2))
    # B[t1,d01,d02,d12][x01,y12] = SJ[x01,t1,d01,y12,d02,d12]
    B = np.transpose(SJ, (1, 2, 4, 5, 0, 3))
    # C[t0,d01,d02][y01,y12,y02] = SJ[t0,y01,d01,y12,d02,y02]
    C = np.transpose(SJ, (0, 2, 4, 1, 3, 5))
    return A, B, C


def staircase_projector_fast(T, k: int, basis=None, max_iterations: int = 5_000_000, progress=None, count_only: bool = False):
    """Dense P_T (numpy) in the basis admissible_basis(T,k). Raises RuntimeError past max_iterations
    surviving (t,d) assignments (budget guard)."""
    if basis is None:
        basis = admissible_basis(T, k)
    G = SU2k(k)
    n = k + 1
    A, B, C = _tables(G)
    nA = np.abs(A).reshape(n, n, n, -1).max(axis=3)           # [t2,d02,d12]
    nB = np.abs(B).reshape(n, n, n, n, -1).max(axis=4)        # [t1,d01,d02,d12]
    nC = np.abs(C).reshape(n, n, n, -1).max(axis=3)           # [t0,d01,d02]
    X = np.array(basis, dtype=np.int64)
    N = len(X)
    V, E = T.n_vertices, T.n_edges
    dim_vals = np.array([float(G.dim(m)) for m in range(n)])
    D2 = float(G.total_dim_sq())
    bw = np.sqrt(np.prod(dim_vals[X], axis=1))
    tris = T.triangles

    order = [("t", i) for i in range(V)] + [("d", i) for i in range(E)]
    pos = {v: i for i, v in enumerate(order)}
    chk = {}
    for tr in tris:
        p, q, r, e1, e2, e3 = tr
        m = max(pos[("t", p)], pos[("t", q)], pos[("t", r)], pos[("d", e1)], pos[("d", e2)], pos[("d", e3)])
        chk.setdefault(m, []).append(tr)

    P = np.zeros((N, N)) if not count_only else None
    asg = [0] * len(order)
    stats = {"iterations": 0}

    def leaf():
        t = asg[:V]
        d = asg[V:]
        U = np.ones(N)
        Vv = np.ones(N)
        for (p, q, r, e1, e2, e3) in tris:
            xa, xb, xc = X[:, e1], X[:, e2], X[:, e3]
            U = U * A[t[r], d[e3], d[e2]][xa, xb, xc]
            Vv = Vv * C[t[p], d[e1], d[e3]][xa, xb, xc]
        ix = np.flatnonzero(U)
        iy = np.flatnonzero(Vv)
        if ix.size == 0 or iy.size == 0:
            return
        M = np.ones((ix.size, iy.size))
        for (p, q, r, e1, e2, e3) in tris:
            M = M * B[t[q], d[e1], d[e3], d[e2]][X[ix, e1][:, None], X[iy, e2][None, :]]
        w = float(np.prod(dim_vals[t]) * np.prod(dim_vals[d]))
        P[np.ix_(ix, iy)] += w * (U[ix, None] * M * Vv[None, iy])

    def rec(i):
        if i == len(order):
            stats["iterations"] += 1
            if count_only:
                return
            if stats["iterations"] > max_iterations:
                raise RuntimeError("staircase_projector_fast: iteration budget exceeded")
            if progress and stats["iterations"] % progress == 0:
                print("  staircase iterations", stats["iterations"], flush=True)
            leaf()
            return
        for val in range(n):
            asg[i] = val
            ok = True
            for (p, q, r, e1, e2, e3) in chk.get(i, ()):
                if not (nA[asg[pos[("t", r)]], asg[V + e3], asg[V + e2]] > 1e-12
                        and nB[asg[pos[("t", q)]], asg[V + e1], asg[V + e3], asg[V + e2]] > 1e-12
                        and nC[asg[pos[("t", p)]], asg[V + e1], asg[V + e3]] > 1e-12):
                    ok = False
                    break
            if ok:
                rec(i + 1)

    rec(0)
    if count_only:
        return None, stats["iterations"]
    P *= np.outer(bw, bw) / D2 ** V
    return P, stats["iterations"]


def staircase_rows(T, k: int, rows, basis=None, max_iterations: int = 50_000_000, progress=None):
    """Selected rows P_T[rows, :] of the staircase projector (D-003), same amplitude as staircase_projector_fast.

    Only assignments (t,d) with U(x) != 0 for at least one selected row x contribute, and each costs O(len(rows) * N)
    instead of O(N^2); this makes rows of cases whose full matrix is out of budget (e.g. T_{2x2}, k=3) computable.
    Returns (array of shape (len(rows), N), number of surviving (t,d) assignments, number that contributed)."""
    if basis is None:
        basis = admissible_basis(T, k)
    G = SU2k(k)
    n = k + 1
    A, B, C = _tables(G)
    nA = np.abs(A).reshape(n, n, n, -1).max(axis=3)
    nB = np.abs(B).reshape(n, n, n, n, -1).max(axis=4)
    nC = np.abs(C).reshape(n, n, n, -1).max(axis=3)
    X = np.array(basis, dtype=np.int64)
    N = len(X)
    rows = np.asarray(list(rows), dtype=np.int64)
    Xr = X[rows]
    V, E = T.n_vertices, T.n_edges
    dim_vals = np.array([float(G.dim(m)) for m in range(n)])
    D2 = float(G.total_dim_sq())
    bw = np.sqrt(np.prod(dim_vals[X], axis=1))
    tris = T.triangles
    order = [("t", i) for i in range(V)] + [("d", i) for i in range(E)]
    pos = {v: i for i, v in enumerate(order)}
    chk = {}
    for tr in tris:
        p, q, r, e1, e2, e3 = tr
        m = max(pos[("t", p)], pos[("t", q)], pos[("t", r)], pos[("d", e1)], pos[("d", e2)], pos[("d", e3)])
        chk.setdefault(m, []).append(tr)

    P = np.zeros((len(rows), N))
    asg = [0] * len(order)
    stats = {"iterations": 0, "contributing": 0}

    def leaf():
        t = asg[:V]
        d = asg[V:]
        U = np.ones(len(rows))
        for (p, q, r, e1, e2, e3) in tris:
            U = U * A[t[r], d[e3], d[e2]][Xr[:, e1], Xr[:, e2], Xr[:, e3]]
            if not U.any():
                return
        ix = np.flatnonzero(U)
        Vv = np.ones(N)
        for (p, q, r, e1, e2, e3) in tris:
            Vv = Vv * C[t[p], d[e1], d[e3]][X[:, e1], X[:, e2], X[:, e3]]
        iy = np.flatnonzero(Vv)
        if iy.size == 0:
            return
        M = np.ones((ix.size, iy.size))
        for (p, q, r, e1, e2, e3) in tris:
            M = M * B[t[q], d[e1], d[e3], d[e2]][Xr[ix, e1][:, None], X[iy, e2][None, :]]
        w = float(np.prod(dim_vals[t]) * np.prod(dim_vals[d]))
        P[np.ix_(ix, iy)] += w * (U[ix, None] * M * Vv[None, iy])
        stats["contributing"] += 1

    def rec(i):
        if i == len(order):
            stats["iterations"] += 1
            if stats["iterations"] > max_iterations:
                raise RuntimeError("staircase_rows: iteration budget exceeded")
            if progress and stats["iterations"] % progress == 0:
                print("  staircase_rows iterations", stats["iterations"], "contributing", stats["contributing"], flush=True)
            leaf()
            return
        for val in range(n):
            asg[i] = val
            ok = True
            for (p, q, r, e1, e2, e3) in chk.get(i, ()):
                if not (nA[asg[pos[("t", r)]], asg[V + e3], asg[V + e2]] > 1e-12
                        and nB[asg[pos[("t", q)]], asg[V + e1], asg[V + e3], asg[V + e2]] > 1e-12
                        and nC[asg[pos[("t", p)]], asg[V + e1], asg[V + e3]] > 1e-12):
                    ok = False
                    break
            if ok:
                rec(i + 1)

    rec(0)
    P *= np.outer(bw[rows], bw) / D2 ** V
    return P, stats["iterations"], stats["contributing"]

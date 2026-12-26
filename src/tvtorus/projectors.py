"""TV projectors (D-003 staircase cylinder; D-004 TV-normalised tents) and Hamiltonians."""
from __future__ import annotations

import itertools
from functools import lru_cache

import numpy as np
import scipy.sparse as sps

from tvtorus.errors import ResourceLimitError
from tvtorus.lattice import admissible_basis, minimal_torus
from tvtorus.qgroup import SU2k

_MINIMAL_TRIANGLES = ((0, 0, 0, 0, 1, 2), (0, 0, 0, 1, 0, 2))


def _is_minimal(T) -> bool:
    return T.n_vertices == 1 and T.triangles == _MINIMAL_TRIANGLES


def _cylinder_minimal(k: int, basis, G: SU2k) -> np.ndarray:
    """Vectorised staircase projector for T_min (D-003), following research/spikes/spike_minimal_vectorised.py:
    per interior assignment (t, d_a, d_b, d_c) the amplitude factorises into an x-only vector, a y-only vector
    and an (x_e01, y_e12)-indexed matrix per triangle; accumulate outer products with numpy."""
    N = len(basis)
    labels = list(range(k + 1))
    dim_vals = np.array([G.dim(n) for n in labels])
    D2 = G.total_dim_sq()

    X = np.array(basis, dtype=int)  # columns are edges a=0, b=1, c=2
    bw = np.sqrt(dim_vals[X[:, 0]] * dim_vals[X[:, 1]] * dim_vals[X[:, 2]])

    tris_idx = [(0, 1, 2), (1, 0, 2)]  # (e01, e12, e02) for triangles U, L

    P = np.zeros((N, N))
    for t in labels:
        for dd in itertools.product(labels, repeat=3):
            weight = dim_vals[t] * dim_vals[dd[0]] * dim_vals[dd[1]] * dim_vals[dd[2]]
            if weight == 0:
                continue
            U = np.ones(N)
            Vv = np.ones(N)
            M = np.ones((N, N))
            nonzero = True
            for (e01, e12, e02) in tris_idx:
                D01, D12, D02 = dd[e01], dd[e12], dd[e02]
                u_vec = np.array([G.sixj(int(x01), int(x12), int(x02), t, D02, D12) for x01, x12, x02 in X[:, [e01, e12, e02]]])
                U = U * u_vec
                v_vec = np.array([G.sixj(t, int(y01), D01, int(y12), D02, int(y02)) for y01, y12, y02 in X[:, [e01, e12, e02]]])
                Vv = Vv * v_vec
                if not (U.any() and Vv.any()):
                    nonzero = False
                    break
                V2 = np.array([[G.sixj(x01, t, D01, y12, D02, D12) for y12 in labels] for x01 in labels])
                M = M * V2[X[:, e01][:, None], X[:, e12][None, :]]
            if nonzero and U.any() and Vv.any():
                P += weight * (U[:, None] * M * Vv[None, :])
    P *= np.outer(bw, bw) / D2
    return P


def _cylinder_general(T, k: int, basis, G: SU2k, assume_symmetric: bool = True) -> np.ndarray:
    """General staircase projector (D-003), following research/spikes/spike_staircase_cylinder_lattice.py:
    a direct double loop over basis pairs (i<=j), summing over interior vertex labels t and edge labels delta,
    with the three tetrahedra per triangle memoised. Used for small triangulations (T_min falls to the
    vectorised path above; production-scale lattices use the sparse tent construction, D-006).
    assume_symmetric=True evaluates only j >= i and mirrors, so check_projector's sym_err is 0 by
    construction; pass False to evaluate every entry and make sym_err an independent check (2x cost)."""
    N = len(basis)
    V = T.n_vertices
    E = T.n_edges
    labels = range(k + 1)
    dim_vals = [G.dim(n) for n in range(k + 1)]
    D2 = G.total_dim_sq()
    D2V = D2 ** V

    X = [tuple(int(v) for v in row) for row in basis]
    bw = [float(np.sqrt(np.prod([dim_vals[e] for e in x]))) for x in X]

    tris = T.triangles

    @lru_cache(maxsize=None)
    def prism(x01, x12, x02, y01, y12, y02, t0, t1, t2, d01, d12, d02):
        a = G.sixj(x01, x12, x02, t2, d02, d12)
        if a == 0:
            return 0.0
        b = G.sixj(x01, t1, d01, y12, d02, d12)
        if b == 0:
            return 0.0
        c = G.sixj(t0, y01, d01, y12, d02, y02)
        return a * b * c

    interior_t = list(itertools.product(labels, repeat=V))
    interior_d = list(itertools.product(labels, repeat=E))

    P = np.zeros((N, N))
    for i in range(N):
        x = X[i]
        for j in range(i if assume_symmetric else 0, N):
            y = X[j]
            tot = 0.0
            for t_assign in interior_t:
                for d_assign in interior_d:
                    amp = 1.0
                    for (p, q, r, e_pq, e_qr, e_pr) in tris:
                        val = prism(
                            x[e_pq], x[e_qr], x[e_pr],
                            y[e_pq], y[e_qr], y[e_pr],
                            t_assign[p], t_assign[q], t_assign[r],
                            d_assign[e_pq], d_assign[e_qr], d_assign[e_pr],
                        )
                        if val == 0.0:
                            amp = 0.0
                            break
                        amp *= val
                    if amp != 0.0:
                        weight = 1.0
                        for tv in t_assign:
                            weight *= dim_vals[tv]
                        for de in d_assign:
                            weight *= dim_vals[de]
                        tot += amp * weight
            val = tot * bw[i] * bw[j] / D2V
            P[i, j] = val
            if assume_symmetric:
                P[j, i] = val
    return P


def cylinder_projector(T, k: int, basis=None, max_dense_dim: int = 20000, assume_symmetric: bool = True):
    """Dense real symmetric numpy array P_T = TV amplitude of the staircase triangulation of T x [0,1]
    in the basis admissible_basis(T,k) (or `basis`). Raises ResourceLimitError if len(basis) > max_dense_dim.
    assume_symmetric only affects non-minimal T (see _cylinder_general); the T_min path always evaluates
    every entry.

    Precondition (not checked): T is a closed, connected, orientable surface and each edge is the long edge
    (slots 0-2) of both of its triangles or of neither (every vertex degree is then even), and both of its
    triangles give it the same direction (gluings preserve the corner order).  T_min and
    torus_lattice satisfy it.  Otherwise the positive D-003 amplitude need not be the TV amplitude, nor a
    projector (Math/Proofs/projector-identification.md, section 4)."""
    if basis is None:
        basis = admissible_basis(T, k)
    N = len(basis)
    if N > max_dense_dim:
        raise ResourceLimitError(f"basis size {N} exceeds max_dense_dim={max_dense_dim}")
    G = SU2k(k)
    if _is_minimal(T):
        return _cylinder_minimal(k, basis, G)
    return _cylinder_general(T, k, basis, G, assume_symmetric=assume_symmetric)


def _vertex_star(T, v: int):
    """Triangles touching vertex v, and for each their (e1, e2, el): the two edges at v and the
    opposite (link) edge, using the triangle's own edge ids (handles multi-edges, D-004)."""
    loc = []
    inc = set()
    for (p, q, r, e_pq, e_qr, e_pr) in T.triangles:
        if v not in (p, q, r):
            continue
        pairs = [((p, q), e_pq), ((q, r), e_qr), ((p, r), e_pr)]
        ev = [eid for (u1, u2), eid in pairs if v in (u1, u2)]
        el = [eid for (u1, u2), eid in pairs if v not in (u1, u2)]
        if not el:
            # v occupies two or more corners of this triangle (e.g. torus_lattice with Lx == 1 or Ly == 1,
            # or T_min). The tent formula below assumes v occurs once per triangle; silently skipping the
            # triangle used to return operators that are not projectors (idem_err ~ 1 on T_{2x1}, k=1).
            raise ValueError(
                f"vertex_projectors: vertex {v} occurs more than once in triangle {(p, q, r)}; "
                "the tent construction needs every triangle to have three distinct vertices (use Lx, Ly >= 2)"
            )
        loc.append((ev[0], ev[1], el[0]))
        inc.update(ev)
    return loc, sorted(inc)


def vertex_projectors(T, k: int, basis=None, tv_normalisation: bool = True) -> list:
    """List (indexed by vertex id) of scipy.sparse.csr_matrix P_v (tent amplitudes, D-004).
    tv_normalisation=False omits the i^{-2 sum j} tetra phase and uses positive weights (negative control; NOT a projector)."""
    if basis is None:
        basis = admissible_basis(T, k)
    idx = {b: i for i, b in enumerate(basis)}
    N = len(basis)
    G = SU2k(k)
    labels = range(k + 1)
    dim_vals = [G.dim(n) for n in range(k + 1)]
    D2 = G.total_dim_sq()

    Ps = []
    for v in range(T.n_vertices):
        loc, inc = _vertex_star(T, v)

        rows, cols, vals = [], [], []
        for i, x in enumerate(basis):
            for new_vals in itertools.product(labels, repeat=len(inc)):
                y = list(x)
                for e, s in zip(inc, new_vals):
                    y[e] = s
                y = tuple(y)
                j = idx.get(y)
                if j is None:
                    continue

                tot = 0j
                for t in labels:
                    term = complex(((-1) ** t) * dim_vals[t] if tv_normalisation else dim_vals[t])
                    ok = True
                    for (e1, e2, el) in loc:
                        sixj_val = G.sixj(t, y[e1], x[e1], x[el], x[e2], y[e2])
                        if sixj_val == 0:
                            ok = False
                            break
                        if tv_normalisation:
                            term *= G.tet_phase(t, y[e1], x[e1], x[el], x[e2], y[e2]) * sixj_val
                        else:
                            term *= sixj_val
                    if ok:
                        tot += term

                w = 1.0 + 0j
                for e in inc:
                    if tv_normalisation:
                        w *= G.edge_weight(x[e]) * G.edge_weight(y[e])
                    else:
                        w *= (dim_vals[x[e]] * dim_vals[y[e]]) ** 0.5

                val = tot * w / D2
                if abs(val.imag) > 1e-12:
                    raise AssertionError(
                        f"vertex_projectors: imaginary part {val.imag} too large at v={v}, i={i}, j={j}"
                    )
                valr = val.real
                if valr != 0.0:
                    rows.append(i)
                    cols.append(j)
                    vals.append(valr)

        Ps.append(sps.csr_matrix((vals, (rows, cols)), shape=(N, N)))
    return Ps


def hamiltonian_min(k: int):
    """Dense H_min = I - cylinder_projector(minimal_torus(), k)."""
    P = np.asarray(cylinder_projector(minimal_torus(), k))
    return np.eye(P.shape[0]) - P


def hamiltonian_local(T, k: int, basis=None):
    """scipy.sparse.csr_matrix H_loc = sum_v (I - P_v)."""
    if basis is None:
        basis = admissible_basis(T, k)
    Ps = vertex_projectors(T, k, basis=basis)
    N = len(basis)
    I = sps.identity(N, format="csr")
    H = sps.csr_matrix((N, N))
    for P in Ps:
        H = H + (I - P)
    return H.tocsr()

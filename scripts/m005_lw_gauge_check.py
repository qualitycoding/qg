#!/usr/bin/env python3
"""Issue #17 / M-005, gap G1: does the D-004 tent equal the Levin-Wen plaquette operator built from the Dittrich-Geiller
F-symbols (arXiv:1604.05195 (A8): F^{ijm}_{kln} = (-1)^{i+j+k+l} sqrt(d_m d_n) {i j m; k l n}) up to a diagonal +-1 gauge?

Levin-Wen cond-mat/0404617 Eq. (13) (read from the PDF, p. 7): B_p^s = product of six F^{.. ..}_{s* .. ..} over the six
corners of the plaquette, B_p = sum_s (d_s / sum d^2) B_p^s (Eq. 10 and item 3 of Sec. IV.B).  For SU(2) all labels are self-dual, each
F is (-1)^{leg + old + s + new} sqrt(d_{old'} d_{new}) times the same tetrahedron that D-004 uses, so the product is
   B_v^LW(x,y) = D^{-2} sum_s d_s (-1)^{n s + sum_e (x_e + y_e) + sum_l x_l} prod_j {6j}_j prod_e sqrt(d_{x_e} d_{y_e}).
The script records, for T_{2x2} (k=2) and T_{3x2} (k=1), that (i) |B^LW| = |P_v| entrywise, (ii) B^LW equals the negative-control
operator of tests/test_projectors.py T-038 (no phase, positive weights), (iii) B^LW is not idempotent while P_v is, and (iv) the
entrywise sign ratio P_v/B^LW takes both values and is therefore not of the form g(x)g(y) (a +-1 diagonal gauge would
preserve idempotence)."""
import itertools
import sys

import numpy as np
import scipy.sparse as sps

from tvtorus.lattice import admissible_basis, torus_lattice
from tvtorus.projectors import _vertex_star, vertex_projectors
from tvtorus.provenance import write_result
from tvtorus.qgroup import SU2k


def lw_operator(T, k, v, basis):
    G = SU2k(k)
    idx = {b: i for i, b in enumerate(basis)}
    loc, inc = _vertex_star(T, v)
    n = len(loc)
    D2 = G.total_dim_sq()
    rows, cols, vals = [], [], []
    for i, x in enumerate(basis):
        for nv in itertools.product(range(k + 1), repeat=len(inc)):
            y = list(x)
            for e, s in zip(inc, nv):
                y[e] = s
            j = idx.get(tuple(y))
            if j is None:
                continue
            tot = 0.0
            for s in range(k + 1):
                term = G.dim(s)
                for (e1, e2, el) in loc:
                    sj = G.sixj(s, y[e1], x[e1], x[el], x[e2], y[e2])
                    if sj == 0:
                        term = 0.0
                        break
                    term *= sj
                if term == 0.0:
                    continue
                sign = (-1) ** (n * s + sum(x[e] + y[e] for e in inc) + sum(x[el] for (_, _, el) in loc))
                tot += sign * term
            w = np.prod([np.sqrt(G.dim(x[e]) * G.dim(y[e])) for e in inc])
            val = tot * w / D2
            if abs(val) > 1e-14:
                rows.append(i)
                cols.append(j)
                vals.append(val)
    return sps.csr_matrix((vals, (rows, cols)), shape=(len(basis),) * 2)


def run(k, Lx, Ly):
    T = torus_lattice(Lx, Ly)
    basis = admissible_basis(T, k)
    P = vertex_projectors(T, k, basis=basis)[0].tocsr()
    Q = vertex_projectors(T, k, basis=basis, tv_normalisation=False)[0].tocsr()
    B = lw_operator(T, k, 0, basis)
    mx = lambda M: float(abs(M).max()) if M.nnz else 0.0
    Bc = B.tocoo()
    ratios = [np.sign(P[i, j] * v) for i, j, v in zip(Bc.row, Bc.col, Bc.data)]
    return {
        "case": [k, Lx, Ly],
        "N": len(basis),
        "idem_err_P_D004": mx(P @ P - P),
        "idem_err_B_LW_DG": mx(B @ B - B),
        "max_abs_diff_modulus": mx(abs(B) - abs(P)),
        "max_diff_B_LW_vs_negative_control": mx(B - Q),
        "sign_ratio_counts": {"+1": int(sum(1 for r in ratios if r > 0)), "-1": int(sum(1 for r in ratios if r < 0))},
    }


if __name__ == "__main__":
    recs = [run(2, 2, 2), run(1, 3, 2), run(3, 2, 2)]
    for r in recs:
        print(r)
    write_result(sys.argv[1], {"records": recs}, {"cases": [[2, 2, 2], [1, 3, 2], [3, 2, 2]]})

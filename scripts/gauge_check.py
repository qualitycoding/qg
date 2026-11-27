"""S-109 / D-112: staircase vs tents gauge check on T_{2x2} beyond k = 1.

Uses only existing code: cylinder_projector(torus_lattice(2, 2), k, assume_symmetric=False) (the general staircase
path) and the product of vertex_projectors (tents). The diagonal +-1 gauge is found with the component-seeded
propagation of frozen test T-036 (a +1 seed in every connected component of the support graph).
Run time at k = 2 is extrapolated from a measured k = 1 run: 2 * (N2/N1)^3 * ((k2+1)/(k1+1))^(V+E) (D-112; the factor 2
covers the model's measured under-estimate, R-227). Above the budget the result records "not computed (budget)".

Usage: python scripts/gauge_check.py [--out results/gauge_t2x2_k2.json]
"""
from __future__ import annotations

import argparse
import time

import numpy as np

from tvtorus.lattice import admissible_basis, torus_lattice
from tvtorus.projectors import cylinder_projector, vertex_projectors
from tvtorus.provenance import write_result

BUDGET_CPU_S = 2 * 3600.0
TAU_NUM = 1e-10


def tents_product(T, k):
    Ps = [P.toarray() for P in vertex_projectors(T, k)]
    Q = np.eye(Ps[0].shape[0])
    for P in Ps:
        Q = Q @ P
    return Q


def gauge_residual(Pst, Q, support_tol=1e-9):
    """Return (max_residual, components) for the best diagonal +-1 gauge S: max |S Pst S - Q| (T-036 propagation)."""
    n = Q.shape[0]
    S = np.zeros(n)
    comps = 0
    for start in range(n):
        if S[start] != 0:
            continue
        comps += 1
        S[start] = 1
        stack = [start]
        while stack:
            i = stack.pop()
            for j in np.nonzero((np.abs(Pst[i]) > support_tol) & (np.abs(Q[i]) > support_tol))[0]:
                if S[j] == 0:
                    sg = np.sign(Q[i, j] / Pst[i, j])
                    S[j] = S[i] * sg
                    stack.append(j)
    if not np.all(S != 0):
        raise RuntimeError("gauge propagation left a state unvisited")
    return float(np.abs(S[:, None] * Pst * S[None, :] - Q).max()), comps


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="results/gauge_t2x2_k2.json")
    args = ap.parse_args()
    T = torus_lattice(2, 2)
    k1, k2 = 1, 2
    n1, n2 = len(admissible_basis(T, k1)), len(admissible_basis(T, k2))
    t0 = time.process_time()
    P1 = np.asarray(cylinder_projector(T, k1, assume_symmetric=False))
    t1 = time.process_time() - t0
    res1, comps1 = gauge_residual(P1, tents_product(T, k1))
    est = 2.0 * (n2 / n1) ** 3 * ((k2 + 1) / (k1 + 1)) ** (T.n_vertices + T.n_edges) * t1
    params = {"T": "torus_lattice(2,2)", "k1": k1, "k2": k2, "N1": n1, "N2": n2, "budget_cpu_s": BUDGET_CPU_S}
    if est > BUDGET_CPU_S:
        payload = {"computed": False, "reason": "budget", "estimate": {"cpu_s": est, "k1_cpu_s": t1}, "k1_check": {"max_residual": res1, "components": comps1}}
    else:
        P2 = np.asarray(cylinder_projector(T, k2, assume_symmetric=False))
        res2, comps2 = gauge_residual(P2, tents_product(T, k2))
        payload = {"computed": True, "max_residual": res2, "components": comps2, "agree": bool(res2 <= TAU_NUM),
                   "estimate": {"cpu_s": est, "k1_cpu_s": t1}, "k1_check": {"max_residual": res1, "components": comps1}}
    write_result(args.out, payload, params=params)
    print(payload)


if __name__ == "__main__":
    main()

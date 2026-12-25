"""Issue #39 (review AMBIENT-r2): the D-003 formula P_T is NOT a symmetric idempotent on every torus Delta-complex.

Counterexample: T_min with one of its two triangles split 1 -> 3 from a new interior vertex (V=2, E=6, F=4; the new vertex has
degree 3). Control: torus_lattice(2, 1). Writes results/ambient_general_T.json.

Usage: PYTHONPATH=src python scripts/check_general_T_projector.py [--out PATH]
"""
import argparse
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
from tvtorus.lattice import Triangulation, admissible_basis, count_formula, torus_lattice  # noqa: E402
from tvtorus.projectors import cylinder_projector  # noqa: E402
from tvtorus.provenance import write_result  # noqa: E402


def split_minimal_torus() -> Triangulation:
    """T_min = {(a,b,c), (b,a,c)}; the first triangle is replaced by three triangles around a new vertex 1 (new edges d, e, f
    from the old vertex 0 to vertex 1)."""
    a, b, c, d, e, f = range(6)
    edges = ((a, 0, 0), (b, 0, 0), (c, 0, 0), (d, 0, 1), (e, 0, 1), (f, 0, 1))
    triangles = ((0, 0, 1, a, e, d), (0, 0, 1, b, f, e), (0, 0, 1, c, f, d), (0, 0, 0, b, a, c))
    return Triangulation(name="T_min_split", n_vertices=2, edges=edges, triangles=triangles)


def check(T: Triangulation, k: int) -> dict:
    basis = admissible_basis(T, k)
    P = np.asarray(cylinder_projector(T, k, basis=basis, assume_symmetric=False))
    degrees = [sum((tail == v) + (head == v) for _, tail, head in T.edges) for v in range(T.n_vertices)]
    return {"triangulation": T.name, "k": k, "degrees": degrees,
            "euler_characteristic": T.n_vertices - T.n_edges + T.n_triangles,
            "N": len(basis), "N_formula": count_formula(T.n_triangles, k),
            "symmetry_error": float(np.abs(P - P.T).max()), "idempotence_error": float(np.abs(P @ P - P).max()),
            "trace": float(np.trace(P)), "rank": int((np.linalg.svd(P, compute_uv=False) > 1e-8).sum()),
            "torus_value_(k+1)^2": (k + 1) ** 2}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(pathlib.Path(__file__).resolve().parents[1] / "results" / "ambient_general_T.json"))
    a = ap.parse_args()
    recs = [check(T, k) for T, k in ((split_minimal_torus(), 1), (split_minimal_torus(), 2), (torus_lattice(2, 1), 1))]
    for r in recs:
        print(r)
    write_result(a.out, {"records": recs}, params={"task": "ambient_general_T", "rank_threshold": 1e-8})


if __name__ == "__main__":
    main()

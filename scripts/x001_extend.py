"""X-001 extension (issue #21): memory-lean version of the `explore` task of src/tvtorus/cli.py.

Same physics code path (tvtorus.lattice.admissible_basis, tvtorus.projectors.vertex_projectors,
tvtorus.spectrum.levels/gap) and the same record schema as `_record_explore`, but the validity checks stay
sparse (per-vertex idempotence, symmetry, pairwise commutators; commuting idempotents have an idempotent
product) and only H_loc is densified, once.  This keeps peak memory near 2 N^2 doubles instead of (V+3) N^2.

Usage: PYTHONPATH=src python scripts/x001_extend.py --config configs/explore_x001_ext.json \
           --out results/explore_x001_ext.json [--only k,Lx,Ly]
Resumable: finished cases are kept in <out>.partial.json.
"""
from __future__ import annotations

import argparse
import json
import resource
import time
from pathlib import Path

import numpy as np
import scipy.sparse as sps

from tvtorus.cli import _triangulation_for
from tvtorus.lattice import admissible_basis
from tvtorus.projectors import vertex_projectors
from tvtorus.provenance import read_result, write_result
from tvtorus.spectrum import commutator_err, gap, levels


def sparse_low_record(k, Lx, Ly, n_low, tau_deg):
    """Beyond the dense limit: validity checks as in lean_record, then the n_low algebraically smallest
    eigenvalues of the sparse H_loc by Lanczos (scipy eigsh).  Only the levels that are complete below the
    last computed eigenvalue are meaningful; the record is flagged partial and lists those complete levels."""
    from scipy.sparse.linalg import eigsh
    t0 = time.time()
    T = _triangulation_for(k, Lx, Ly)
    basis = admissible_basis(T, k)
    N = len(basis)
    Ps = vertex_projectors(T, k, basis=basis)
    t_build = time.time() - t0
    idem = max(float(abs(P @ P - P).max()) for P in Ps)
    sym = max(float(abs(P - P.T).max()) for P in Ps)
    comm = commutator_err(Ps)
    valid = idem < 1e-9 and sym < 1e-9 and comm < 1e-9
    I = sps.identity(N, format="csr")
    H = sps.csr_matrix((N, N))
    for P in Ps:
        H = H + (I - P)
    del Ps
    H = ((H + H.T) * 0.5).tocsr()
    ev = np.sort(eigsh(H, k=n_low, which="SA", return_eigenvectors=False, tol=1e-10, ncv=2 * n_low + 1))
    lv = levels(np.diag(ev), tol=1e-6)          # cluster the computed eigenvalues
    complete = [[float(v), int(m)] for v, m in lv[:-1]]   # the last cluster may be cut off by n_low
    return {
        "case": [k, Lx, Ly], "N": N, "valid": bool(valid), "partial": True, "n_low": n_low,
        "idem_err": idem, "sym_err": sym, "comm_err": comm,
        "ker_dim": int(sum(m for v, m in complete if v < 0.5)),
        "levels": complete, "gap": next((v for v, m in complete if v > 0.5), None),
        "levels_cut_off_last": [float(lv[-1][0]), int(lv[-1][1])],
        "wall_s": round(time.time() - t0, 1), "build_s": round(t_build, 1),
        "maxrss_mb": round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024),
    }


def lean_record(k, Lx, Ly, max_dense_dim, tau_deg):
    t0 = time.time()
    T = _triangulation_for(k, Lx, Ly)
    basis = admissible_basis(T, k)
    N = len(basis)
    if N > max_dense_dim:
        raise MemoryError(f"basis size {N} exceeds max_dense_dim={max_dense_dim}")
    Ps = vertex_projectors(T, k, basis=basis)
    t_build = time.time() - t0
    idem = max(float(abs(P @ P - P).max()) for P in Ps)
    sym = max(float(abs(P - P.T).max()) for P in Ps)
    comm = commutator_err(Ps)
    valid = idem < 1e-9 and sym < 1e-9 and comm < 1e-9
    I = sps.identity(N, format="csr")
    H = sps.csr_matrix((N, N))
    for P in Ps:
        H = H + (I - P)
    del Ps
    H = np.asarray(H.todense())
    lv = levels(H, tol=tau_deg)
    g = gap(H, tau_deg=tau_deg) if len(lv) > 1 else None
    ker = int(sum(m for v, m in lv if v < 0.5))
    return {
        "case": [k, Lx, Ly], "N": N, "valid": bool(valid),
        "idem_err": idem, "sym_err": sym, "comm_err": comm, "ker_dim": ker,
        "levels": [[float(v), int(m)] for v, m in lv], "gap": g,
        "wall_s": round(time.time() - t0, 1), "build_s": round(t_build, 1),
        "maxrss_mb": round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--only", default=None, help="k,Lx,Ly: compute just this case (still resumable)")
    a = ap.parse_args()
    cfg = json.loads(Path(a.config).read_text())
    partial = Path(a.out + ".partial.json")
    recs = read_result(str(partial))["payload"]["records"] if partial.exists() else []
    done = {tuple(r["case"]) for r in recs}
    only = tuple(int(x) for x in a.only.split(",")) if a.only else None
    for case in cfg["cases"]:
        case = tuple(case)
        if case in done or (only and case != only):
            continue
        n_low = {tuple(c[:3]): c[3] for c in cfg.get("sparse_low", [])}.get(case)
        if n_low:
            r = sparse_low_record(*case, n_low, cfg.get("tau_deg", 1e-8))
        else:
            r = lean_record(*case, cfg.get("max_dense_dim"), cfg.get("tau_deg", 1e-8))
        print(case, r["N"], r["valid"], r["gap"], r["wall_s"], "s", r["maxrss_mb"], "MB", flush=True)
        recs.append(r)
        write_result(str(partial), {"records": recs}, params=cfg)
    if {tuple(c) for c in cfg["cases"]} <= {tuple(r["case"]) for r in recs}:
        order = {tuple(c): i for i, c in enumerate(cfg["cases"])}
        recs.sort(key=lambda r: order[tuple(r["case"])])
        write_result(a.out, {"records": recs}, params=cfg)
        partial.unlink()


if __name__ == "__main__":
    main()

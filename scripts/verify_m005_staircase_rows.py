"""Issue #17 / M-005: selected rows of the staircase projector P_T versus the tent product Pi = P_0 ... P_{V-1}, for cases whose
full staircase matrix is out of budget (tvtorus.staircase_fast.staircase_rows).

For each case [k, Lx, Ly] and `n_rows` evenly spaced basis indices x, records
  * max over the rows of | |P_T[x,y]| - |Pi[x,y]| |   (the diagonal +-1 gauge cannot change moduli),
  * whether the sign ratios s_x(y) = sign(P_T[x,y] Pi[x,y]) = S_x S_y are consistent: for every pair of selected rows,
    s_x1(y) s_x2(y) is constant in y on the common support (a diagonal +-1 gauge S has exactly this structure),
  * the number of nonzero entries compared and the (t,d) iteration counts.
Usage: python scripts/verify_m005_staircase_rows.py CONFIG.json OUT.json"""
import json
import sys
import time

import numpy as np
import scipy.sparse as sps

from tvtorus.lattice import admissible_basis, torus_lattice
from tvtorus.provenance import write_result
from tvtorus.staircase_fast import staircase_rows
from tvtorus.tent_blocks import vertex_projectors_blocked


def run_case(k, Lx, Ly, n_rows, max_it):
    T = torus_lattice(Lx, Ly)
    basis = admissible_basis(T, k)
    N = len(basis)
    rows = [int(i) for i in np.linspace(0, N - 1, n_rows).astype(int)]
    rec = {"case": [k, Lx, Ly], "N": N, "rows": rows}
    t0 = time.time()
    try:
        R, its, contrib = staircase_rows(T, k, rows, basis=basis, max_iterations=max_it, progress=500000)
    except RuntimeError as exc:
        rec.update(computed=False, note=f"not computed (budget): {exc}")
        return rec
    rec["t_staircase_s"] = round(time.time() - t0, 1)
    rec["td_assignments"] = its
    rec["td_contributing"] = contrib
    Ps, _ = vertex_projectors_blocked(T, k, basis=basis)
    Q = sps.csr_matrix((len(rows), N))
    E = sps.csr_matrix((np.ones(len(rows)), (range(len(rows)), rows)), shape=(len(rows), N))
    Q = E
    for P in Ps:
        Q = Q @ P
    Q = Q.toarray()
    thr = 1e-9
    rec["max_abs_modulus_diff"] = float(np.abs(np.abs(R) - np.abs(Q)).max())
    both = (np.abs(R) > thr) & (np.abs(Q) > thr)
    rec["n_entries_compared"] = int(both.sum())
    rec["support_mismatch"] = int(((np.abs(R) > thr) != (np.abs(Q) > thr)).sum())
    s = np.where(both, np.sign(R * Q), 0.0)
    ok = True
    for a in range(len(rows)):
        for b in range(a + 1, len(rows)):
            m = both[a] & both[b]
            if m.any() and len(set((s[a][m] * s[b][m]).tolist())) > 1:
                ok = False
    rec["sign_structure_is_diagonal_gauge_on_rows"] = ok
    rec.update(computed=True, note="")
    return rec


def main(cfg_path, out):
    cfg = json.load(open(cfg_path))
    recs = []
    for k, Lx, Ly in cfg["cases"]:
        r = run_case(k, Lx, Ly, cfg.get("n_rows", 12), cfg.get("max_iterations", 50_000_000))
        print(json.dumps(r), flush=True)
        recs.append(r)
        write_result(out + ".partial.json", {"records": recs}, cfg)
    write_result(out, {"records": recs}, cfg)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

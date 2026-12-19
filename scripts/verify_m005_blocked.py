"""Issue #17 / M-005: block-local, sparse verification of the TV-normalised tent projectors on larger tori.

Usage: python scripts/verify_m005_blocked.py CONFIG.json OUT.json
For each case [k, Lx, Ly] (config key "cases", optional "max_N"): builds every P_v block-wise
(tvtorus.tent_blocks), then records
  * per-vertex block-wise idempotence / symmetry error and exact-in-blocks trace of P_v,
  * sparse-matrix idempotence / symmetry error (cross-check of the block assembly),
  * max pairwise commutator over all vertex pairs (row-chunked sparse products),
  * rank of prod_v P_v as the trace tr(P_0...P_{V-1}) (float64) and its distance to (k+1)^2.
No stochastic estimates are used.  Cases above max_N are recorded as not computed."""
import json, sys, time
import numpy as np
from tvtorus.lattice import admissible_basis, torus_lattice
from tvtorus.provenance import write_result
from tvtorus.tent_blocks import (pair_commutator_err, product_trace,
                                 vertex_projectors_blocked, _maxabs)

def run_case(k, Lx, Ly, max_N, comm_chunk=20000, trace_chunk=4000):
    T = torus_lattice(Lx, Ly)
    basis = admissible_basis(T, k)
    N = len(basis)
    rec = {"case": [k, Lx, Ly], "N": N, "expected_rank": (k + 1) ** 2}
    if N > max_N:
        rec.update(computed=False, note="not computed (budget)")
        return rec
    t0 = time.time()
    Ps, bc = vertex_projectors_blocked(T, k, basis=basis)
    rec["t_build_s"] = round(time.time() - t0, 1)
    del basis
    rec["block_idem_err"] = max(b["idem_err"] for b in bc)
    rec["block_sym_err"] = max(b["sym_err"] for b in bc)
    rec["vertex_traces"] = [b["trace"] for b in bc]
    rec["n_blocks"] = [b["n_blocks"] for b in bc]
    rec["max_block"] = max(b["max_block"] for b in bc)
    rec["nnz"] = [int(P.nnz) for P in Ps]
    rec["sparse_idem_err"] = max(_maxabs(P @ P - P) for P in Ps)
    rec["sparse_sym_err"] = max(_maxabs(P - P.T) for P in Ps)
    t0 = time.time()
    comm = {}
    V = len(Ps)
    for i in range(V):
        for j in range(i + 1, V):
            comm[f"{i},{j}"] = pair_commutator_err(Ps[i], Ps[j], chunk=comm_chunk)
    rec["comm_err_max"] = max(comm.values())
    rec["comm_err_pairs"] = comm
    rec["t_comm_s"] = round(time.time() - t0, 1)
    t0 = time.time()
    tr = product_trace(Ps, chunk=trace_chunk)
    rec["rank_trace"] = tr
    rec["rank_trace_minus_expected"] = tr - (k + 1) ** 2
    rec["t_trace_s"] = round(time.time() - t0, 1)
    rec.update(computed=True, note="")
    return rec

def main(cfg_path, out):
    cfg = json.load(open(cfg_path))
    recs = []
    for k, Lx, Ly in cfg["cases"]:
        try:
            r = run_case(k, Lx, Ly, cfg.get("max_N", 10**9), cfg.get("comm_chunk", 20000), cfg.get("trace_chunk", 4000))
        except MemoryError as exc:  # recorded, never retried (D-006 protocol)
            r = {"case": [k, Lx, Ly], "computed": False, "note": f"not computed (MemoryError under ulimit -v: {exc})"}
        print(json.dumps({x: r[x] for x in r if x not in ("comm_err_pairs",)}), flush=True)
        recs.append(r)
        write_result(out + ".partial.json", {"records": recs}, cfg)
    write_result(out, {"records": recs}, cfg)

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

#!/usr/bin/env python3
"""Exact (K_k = Q(2cos(pi/(k+2)))) verification of idempotence, commutation and rank of the D-004 tent projectors.

For each case [k, Lx, Ly] of the config: the operators Ptilde_v = G^{-1} P_v G of tvtorus.exact_tents (G a global diagonal
matrix; entries in K_k) are tested exactly:
  * blockwise idempotence of every Ptilde_v and the exact rational value of tr P_v (rank of P_v);
  * Ptilde_v Ptilde_w = Ptilde_w Ptilde_v for the listed pairs (default: all pairs), class by class;
  * (option "loops") Theorem A, Lambda_t Lambda_u = sum_r N_tu^r Lambda_r, on every block and Theorem B, [Lambda^v_t, Lambda^w_u] = 0
    for every (t,u), for the listed pairs (these are the statements of the proof in Math/Proofs/M-005-commuting-tents.md);
  * for N <= dense_max: tr(Ptilde_0 ... Ptilde_{V-1}) exactly (dense product).
Usage: verify_m005_tents_exact.py CONFIG.json OUT.json
Config: {"cases": [{"k":2,"Lx":2,"Ly":2,"pairs":"all"|[[0,1],...]|"none","trace":true}, ...]}
"""
import itertools
import json
import sys
import time

import flint

from tvtorus.exact_tents import ExactTents
from tvtorus.lattice import torus_lattice
from tvtorus.provenance import write_result


def run_case(c):
    k, Lx, Ly = c["k"], c["Lx"], c["Ly"]
    T = torus_lattice(Lx, Ly)
    t0 = time.time()
    ET = ExactTents(T, k)
    rec = {"k": k, "Lx": Lx, "Ly": Ly, "N": ET.N, "vertices": T.n_vertices}
    idem = []
    verts = c.get("idempotence_vertices", list(range(T.n_vertices)))
    for v in verts:
        idem.append(ET.check_idempotent_exact(v))
        print("  idem", idem[-1], round(time.time() - t0, 1), flush=True)
    rec["idempotence"] = idem
    pairs = c.get("pairs", "all")
    if pairs == "all":
        pairs = list(itertools.combinations(range(T.n_vertices), 2))
    elif pairs == "none":
        pairs = []
    comm = []
    for v, w in pairs:
        comm.append(ET.check_commute_exact(v, w))
        print("  comm", comm[-1], round(time.time() - t0, 1), flush=True)
    rec["commutation"] = comm
    if c.get("loops"):
        # Theorem A (fusion) on every block and Theorem B (per-(t,u) commutation) on the listed pairs, exactly
        lp = c.get("loop_pairs", pairs)
        fus = [ET.check_fusion_exact(v) for v in verts]
        lcm = [ET.check_loop_commute_exact(v, w) for v, w in lp]
        rec["fusion"] = fus
        rec["loop_commutation"] = lcm
        print("  fusion/loop", [f["failures"] for f in fus], [f["failures"] for f in lcm], flush=True)
    if c.get("trace") and ET.N <= c.get("dense_max", 1100):
        P = ET.exact_rank_of_product()
        tr = P.trace()
        rec["trace_product"] = str(tr)
        rec["trace_product_is_k_plus_1_squared"] = bool(tr == (k + 1) ** 2)
        # P^2 == P exactly as well
        rec["product_idempotent"] = bool((P * P).equals(P))
        print("  trace", tr, rec["product_idempotent"], flush=True)
    rec["all_ok"] = (
        all(r["failures"] == 0 for r in idem)
        and all(r["failures"] == 0 for r in comm)
        and all(r["failures"] == 0 for r in rec.get("fusion", []))
        and all(r["failures"] == 0 for r in rec.get("loop_commutation", []))
        and rec.get("trace_product_is_k_plus_1_squared", True)
        and rec.get("product_idempotent", True)
    )
    rec["seconds"] = round(time.time() - t0, 1)
    return rec


if __name__ == "__main__":
    cfg = json.load(open(sys.argv[1]))
    out = []
    for c in cfg["cases"]:
        print("case", c, flush=True)
        out.append(run_case(c))
        if len(sys.argv) > 2:
            write_result(sys.argv[2] + ".partial.json", {"cases": out, "partial": True}, cfg)
    doc = {"cases": out, "python_flint": flint.__version__, "all_ok": all(r["all_ok"] for r in out)}
    print("all_ok", doc["all_ok"])
    if len(sys.argv) > 2:
        write_result(sys.argv[2], doc, cfg)

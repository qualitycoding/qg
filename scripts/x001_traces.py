"""X-001 (issue #21): the FULL H_loc spectrum from joint traces of the tent projectors, with no eigensolver.

H_loc = sum_v (I - P_v) with the P_v commuting symmetric idempotents (M-002).  The number of states whose set
of *satisfied* vertices is exactly A is

    f(A) = tr prod_{v in A} P_v prod_{v not in A} (I - P_v) = sum_{U <= A^c} (-1)^{|U|} g(A u U),
    g(S) = tr prod_{v in S} P_v   (g(empty) = N),

and mult(m) = sum_{|A^c| = m} f(A) is the multiplicity of the H_loc eigenvalue m.  So the spectrum with all
multiplicities follows exactly from the 2^V traces g(S); no Lanczos, hence no missed copies of a degenerate
level.  g(S) is computed with the block-local sparse tent projectors of tvtorus.tent_blocks (copied from
branch issue-17-larger-triangulations, commit c981c47, where it was written for M-005).

To save time g is evaluated on one subset per orbit of the translation group Z_Lx x Z_Ly acting on vertices
(the tents are translation covariant).  `--check-sym` computes all 2^V traces instead and compares them with
the orbit values (done for the small cases; recorded in the result).

Usage: PYTHONPATH=src python scripts/x001_traces.py --config CFG.json --out OUT.json [--only k,Lx,Ly]
Config keys: cases [[k,Lx,Ly],...]; optional full_sizes_only {"k,Lx,Ly": [sizes]} restricting |S| (partial run).
"""
from __future__ import annotations

import argparse
import itertools
import json
import resource
import time
from pathlib import Path

import numpy as np

from tvtorus.lattice import admissible_basis, torus_lattice
from tvtorus.provenance import write_result
from tvtorus.tent_blocks import product_trace, vertex_projectors_blocked
from x001_predict import predicted_g, predicted_levels  # same directory (sys.path[0] is scripts/)


def translations(Lx, Ly):
    perms = []
    for a in range(Lx):
        for b in range(Ly):
            perms.append([((x + a) % Lx) * Ly + (y + b) % Ly for x in range(Lx) for y in range(Ly)])
    return perms


def canon(mask, perms, V):
    best = None
    for p in perms:
        m2 = 0
        for v in range(V):
            if mask >> v & 1:
                m2 |= 1 << p[v]
        best = m2 if best is None or m2 < best else best
    return best


def g_of(Ps, S, N):
    if not S:
        return float(N)
    if len(S) == 1:
        return float(Ps[S[0]].diagonal().sum())
    return product_trace([Ps[v] for v in S])


def spectrum_from_g(g, V):
    """g: array of length 2^V indexed by subset mask.  Returns mult[m], m = 0..V (floats)."""
    f = np.array(g, dtype=float)
    # f(A) = sum_{U <= A^c} (-1)^{|U|} g(A u U): superset alternating (Moebius) transform
    for v in range(V):
        bit = 1 << v
        for A in range(1 << V):
            if not A & bit:
                f[A] -= f[A | bit]
    mult = np.zeros(V + 1)
    for A in range(1 << V):
        mult[V - bin(A).count("1")] += f[A]
    return mult, f


def run_case(k, Lx, Ly, sizes, check_sym):
    t0 = time.time()
    V = Lx * Ly
    T = torus_lattice(Lx, Ly)
    basis = admissible_basis(T, k)
    N = len(basis)
    Ps, bc = vertex_projectors_blocked(T, k, basis=basis)
    del basis
    t_build = time.time() - t0
    perms = translations(Lx, Ly)
    reps = {}
    for mask in range(1 << V):
        n = bin(mask).count("1")
        if sizes is not None and n not in sizes:
            continue
        reps.setdefault(canon(mask, perms, V), []).append(mask)
    gval = {}
    t1 = time.time()
    for r in sorted(reps, key=lambda m: (bin(m).count("1"), m)):
        S = [v for v in range(V) if r >> v & 1]
        gval[r] = g_of(Ps, S, N)
    t_traces = time.time() - t1
    rec = {"case": [k, Lx, Ly], "N": N, "V": V, "n_orbits": len(reps), "block_idem_err": max(b["idem_err"] for b in bc),
           "t_build_s": round(t_build, 1), "t_traces_s": round(t_traces, 1)}
    # compare g with the closed form
    pred = predicted_g(k, V)
    dev = 0.0
    g_by_size = {}
    for r, val in gval.items():
        n = bin(r).count("1")
        dev = max(dev, abs(val - pred[n]))
        g_by_size.setdefault(n, []).append(val)
    rec["g_max_abs_dev_from_prediction"] = dev
    rec["g_by_size"] = {str(n): [min(v), max(v)] for n, v in sorted(g_by_size.items())}
    rec["g_pred_by_size"] = {str(n): int(pred[n]) for n in sorted(g_by_size)}
    if check_sym:
        dev2 = 0.0
        for mask in range(1 << V):
            S = [v for v in range(V) if mask >> v & 1]
            val = g_of(Ps, S, N)
            dev2 = max(dev2, abs(val - gval[canon(mask, perms, V)]))
        rec["sym_check_max_abs_dev_all_subsets"] = dev2
    if sizes is None:
        garr = np.zeros(1 << V)
        for r, masks in reps.items():
            for m in masks:
                garr[m] = gval[r]
        mult, _ = spectrum_from_g(garr, V)
        rec["mult_computed_raw"] = [float(x) for x in mult]
        rec["mult_rounded"] = [int(round(x)) for x in mult]
        rec["mult_round_err"] = float(np.abs(mult - np.round(mult)).max())
        rec["mult_predicted"] = predicted_levels(k, V)
        rec["mult_agrees_with_prediction"] = rec["mult_rounded"] == rec["mult_predicted"]
        rec["ground_space"] = rec["mult_rounded"][0]
        rec["gap"] = next((m for m in range(1, V + 1) if rec["mult_rounded"][m] > 0), None)
        rec["sum_mult_equals_N"] = int(sum(rec["mult_rounded"])) == N
    if sizes is not None and {V, V - 1, V - 2} <= set(sizes):
        full = (1 << V) - 1
        garr = {}
        for r, masks in reps.items():
            for m in masks:
                garr[m] = gval[r]
        m0 = garr[full]
        m1 = sum(garr[full ^ (1 << u)] - m0 for u in range(V))
        m2 = sum(garr[full ^ (1 << u) ^ (1 << v)] - garr[full ^ (1 << u)] - garr[full ^ (1 << v)] + m0
                 for u in range(V) for v in range(u + 1, V))
        low = [m0, m1, m2]
        rec["low_mult_computed_raw"] = [float(x) for x in low]
        rec["low_mult_rounded"] = [int(round(x)) for x in low]
        rec["low_mult_round_err"] = float(max(abs(x - round(x)) for x in low))
        rec["low_mult_predicted"] = predicted_levels(k, V)[:3]
        rec["low_mult_agrees_with_prediction"] = rec["low_mult_rounded"] == rec["low_mult_predicted"]
        rec["ground_space"] = rec["low_mult_rounded"][0]
        rec["gap"] = 1 if rec["low_mult_rounded"][1] > 0 else (2 if rec["low_mult_rounded"][2] > 0 else None)
    rec["maxrss_mb"] = round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024)
    rec["wall_s"] = round(time.time() - t0, 1)
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--only", default=None)
    a = ap.parse_args()
    cfg = json.loads(Path(a.config).read_text())
    partial = Path(a.out + ".partial.json")
    from tvtorus.provenance import read_result
    recs = read_result(str(partial))["payload"]["records"] if partial.exists() else []
    done = {tuple(r["case"]) for r in recs}
    only = tuple(int(x) for x in a.only.split(",")) if a.only else None
    for case in cfg["cases"]:
        case = tuple(case)
        if case in done or (only and case != only):
            continue
        key = ",".join(map(str, case))
        sizes = cfg.get("sizes", {}).get(key)
        try:
            r = run_case(*case, sizes, case in {tuple(c) for c in cfg.get("check_sym", [])})
        except MemoryError as exc:
            r = {"case": list(case), "computed": False, "note": f"not computed (MemoryError under ulimit -v: {exc})"}
        print(json.dumps({x: r[x] for x in r if x not in ("mult_computed_raw",)}), flush=True)
        recs.append(r)
        write_result(str(partial), {"records": recs}, params=cfg)
    if {tuple(c) for c in cfg["cases"]} <= {tuple(r["case"]) for r in recs}:
        order = {tuple(c): i for i, c in enumerate(cfg["cases"])}
        recs.sort(key=lambda r: order[tuple(r["case"])])
        write_result(a.out, {"records": recs}, params=cfg)
        partial.unlink()


if __name__ == "__main__":
    main()

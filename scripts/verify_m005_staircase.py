"""Issue #17 / M-005: staircase projector P_T on larger cases via the vectorised builder
(tvtorus.staircase_fast), with idempotence / symmetry / rank and, for Lx,Ly >= 2, the +-1 gauge
agreement with the (blocked) tent product.  Usage: python scripts/verify_m005_staircase.py CONFIG OUT"""
import json, sys, time
import numpy as np
import scipy.sparse as sps
from tvtorus.lattice import admissible_basis, torus_lattice
from tvtorus.provenance import write_result
from tvtorus.staircase_fast import staircase_projector_fast
from tvtorus.tent_blocks import vertex_projectors_blocked

def gauge_agreement(P, Q, thr=1e-9):
    """Find diagonal +-1 S (one seed +1 per connected component of the graph of entries where both |P_ij|,
    |Q_ij| > thr) and return (max|S P S - Q|, n_components, max| |P|-|Q| |, n_sign_conflicts)."""
    n = P.shape[0]
    mask = (np.abs(P) > thr) & (np.abs(Q) > thr)
    sg = np.sign(Q * (1.0 / np.where(mask, P, 1.0))) * mask
    nbr = [np.flatnonzero(mask[i]) for i in range(n)]
    S = np.zeros(n)
    ncomp = 0
    for s0 in range(n):
        if S[s0] != 0:
            continue
        ncomp += 1
        S[s0] = 1
        stack = [s0]
        while stack:
            i = stack.pop()
            for j in nbr[i]:
                if S[j] == 0:
                    S[j] = S[i] * sg[i, j]
                    stack.append(j)
    err = float(np.abs(S[:, None] * P * S[None, :] - Q).max())
    return err, ncomp, float(np.abs(np.abs(P) - np.abs(Q)).max())

def run_case(k, Lx, Ly, max_iter, gauge):
    T = torus_lattice(Lx, Ly)
    basis = admissible_basis(T, k)
    N = len(basis)
    rec = {"case": [k, Lx, Ly], "N": N, "expected_rank": (k + 1) ** 2}
    t0 = time.time()
    try:
        P, its = staircase_projector_fast(T, k, basis=basis, max_iterations=max_iter)
    except RuntimeError as exc:
        rec.update(computed=False, note=f"not computed (budget): {exc}")
        return rec
    rec["t_build_s"] = round(time.time() - t0, 1)
    rec["td_assignments"] = its
    rec["idem_err"] = float(np.abs(P @ P - P).max())
    rec["sym_err"] = float(np.abs(P - P.T).max())
    rec["trace"] = float(np.trace(P))
    ev = np.linalg.eigvalsh((P + P.T) / 2)
    rec["rank"] = int(np.sum(ev > 0.5))
    rec["max_dist_eigs_to_0_1"] = float(np.minimum(np.abs(ev), np.abs(ev - 1)).max())
    if gauge:
        Ps, _ = vertex_projectors_blocked(T, k, basis=basis)
        Q = np.eye(N)
        for p in Ps:
            Q = p @ Q if False else (Q @ p.toarray())
        err, ncomp, absdiff = gauge_agreement(P, Q)
        rec.update(gauge_err=err, gauge_components=ncomp, abs_entry_diff=absdiff)
    rec.update(computed=True, note="")
    return rec

def main(cfg_path, out):
    cfg = json.load(open(cfg_path))
    recs = []
    for k, Lx, Ly in cfg["cases"]:
        r = run_case(k, Lx, Ly, cfg.get("max_iterations", 5_000_000), Lx >= 2 and Ly >= 2)
        print(json.dumps(r), flush=True)
        recs.append(r)
        write_result(out + ".partial.json", {"records": recs}, cfg)
    write_result(out, {"records": recs}, cfg)

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

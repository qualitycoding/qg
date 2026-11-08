"""Spike SP-02: rebuild the technical note's Edge-Flip operators F_a, F_b, F_c independently with
tvtorus.qgroup.SU2k (verified q-6j), compare with the legacy H (SP-01), and test their structure:
symmetry, involution (F^2 = I) or projector (F^2 = F), commutation, S3 covariance, kernel dimension of
H_TN = 3I - F_a - F_b - F_c for k = 1..20, and its relation to the verified TV projector P_min on T_min.
Output: research/spikes/sp02_flip_structure/out.json"""
import json, itertools, numpy as np
from tvtorus.qgroup import SU2k
from tvtorus.lattice import minimal_torus, admissible_basis
from tvtorus.projectors import cylinder_projector

def flips(k):
    G = SU2k(k); B = admissible_basis(minimal_torus(), k); idx = {t: i for i, t in enumerate(B)}; N = len(B)
    F = [np.zeros((N, N)) for _ in range(3)]
    for i, t in enumerate(B):
        for e in range(3):
            o = [t[x] for x in range(3) if x != e]  # the two edges kept
            for new in range(k + 1):
                s = list(t); s[e] = new; s = tuple(s)
                if s not in idx: continue
                # legacy: get_6j(b, c, a, b, c, a_new) * sqrt(d_a d_a_new), with (b,c) the kept edges in order
                F[e][i, idx[s]] = np.sqrt(G.dim(t[e]) * G.dim(new)) * G.sixj(o[0], o[1], t[e], o[0], o[1], new)
    return B, F

out = {"per_k": {}}
leg = json.load(open("research/spikes/sp01_tn_reproduce/out.json"))["runs"]
for k in range(1, 21):
    B, F = flips(k); N = len(B); I = np.eye(N)
    H = 3 * I - sum(F)
    ev = np.linalg.eigvalsh(H)
    r = {"N": N,
         "F_symmetric": max(float(abs(f - f.T).max()) for f in F),
         "F_involution_err": max(float(abs(f @ f - I).max()) for f in F),
         "F_projector_err": max(float(abs(f @ f - f).max()) for f in F),
         "F_eigs_pm1_counts": [[int((np.linalg.eigvalsh(f) > 0).sum()), int((np.linalg.eigvalsh(f) < 0).sum())] for f in F],
         "F_commutator_max": max(float(abs(F[i] @ F[j] - F[j] @ F[i]).max()) for i, j in [(0, 1), (0, 2), (1, 2)]),
         "kernel_dim_1e-8": int((ev < 1e-8).sum()), "gap": float(ev[ev > 1e-8][0]) if (ev > 1e-8).any() else None,
         "gap_mult": int((abs(ev - ev[ev > 1e-8][0]) < 1e-9).sum()) if (ev > 1e-8).any() else None,
         "Hmin_eig": [float(ev.min()), float(ev.max())]}
    perm_err = 0.0
    idx = {t: i for i, t in enumerate(B)}
    for p in itertools.permutations(range(3)):
        Pm = np.zeros((N, N))
        for i, t in enumerate(B): Pm[idx[tuple(t[p[x]] for x in range(3))], i] = 1
        perm_err = max(perm_err, float(abs(Pm @ H - H @ Pm).max()))
    r["S3_commutator_max"] = perm_err
    P = np.asarray(cylinder_projector(minimal_torus(), k))
    w, V = np.linalg.eigh(H); K = V[:, w < 1e-8]
    r["TV_rank"] = int(round(np.trace(P)))
    r["kernel_in_TV_image_residual"] = float(abs(P @ K - K).max()) if K.size else None
    r["dim_kernel_cap_TVimage"] = int(np.linalg.matrix_rank(np.hstack([K, V[:, :0]]) if False else (P @ K), tol=1e-8)) if K.size else 0
    r["F_commute_with_P_max"] = max(float(abs(f @ P - P @ f).max()) for f in F)
    if str(k) in leg:
        evl = np.array(leg[str(k)]["evals"]); r["max_abs_diff_vs_legacy_spectrum"] = float(abs(np.sort(evl) - ev).max())
    out["per_k"][str(k)] = r
    print(k, N, "inv", f"{r['F_involution_err']:.1e}", "proj", f"{r['F_projector_err']:.1e}", "comm", f"{r['F_commutator_max']:.2f}",
          "ker", r["kernel_dim_1e-8"], "2k+2", 2*k+2, "gap", None if r["gap"] is None else round(r["gap"], 6), "mult", r["gap_mult"],
          "S3", f"{perm_err:.1e}", "TVrank", r["TV_rank"], "ker⊂TV", r["kernel_in_TV_image_residual"] and f"{r['kernel_in_TV_image_residual']:.1e}",
          "[F,P]", f"{r['F_commute_with_P_max']:.1e}", "vsLegacy", r.get("max_abs_diff_vs_legacy_spectrum"), flush=True)
json.dump(out, open("research/spikes/sp02_flip_structure/out.json", "w"), indent=1)

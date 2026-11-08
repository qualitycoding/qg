"""Spike SP-03: robustness of dim ker H_TN, H_TN = 3I - F_a - F_b - F_c (technical note's Edge-Flip operator).
ker H_TN = common +1 eigenspace of the involutions F_x = null space of the stacked matrix [I-F_a; I-F_b; I-F_c].
For k = 1..20 report the number of singular values below 1e-8 and the ratio between the largest 'zero'
singular value and the smallest nonzero one (a clean separation is >= 1e6). Also the first nonzero eigenvalue
of H_TN and its multiplicity, in float64 and (k <= 8) in mpmath at 50 digits for the kernel count."""
import json, numpy as np, mpmath, sys
from tvtorus.qgroup import SU2k
from tvtorus.lattice import minimal_torus, admissible_basis

def flips(k, prec="float64"):
    G = SU2k(k, prec); B = admissible_basis(minimal_torus(), k); idx = {t: i for i, t in enumerate(B)}; N = len(B)
    F = [[[0] * N for _ in range(N)] for _ in range(3)]
    for i, t in enumerate(B):
        for e in range(3):
            o = [t[x] for x in range(3) if x != e]
            for new in range(k + 1):
                s = list(t); s[e] = new; s = tuple(s)
                if s in idx:
                    F[e][i][idx[s]] = G._sqrt(G.dim(t[e]) * G.dim(new)) * G.sixj(o[0], o[1], t[e], o[0], o[1], new)
    return B, F

out = {}
for k in range(1, 21):
    B, F = flips(k); N = len(B); Fn = [np.array(f, float) for f in F]; I = np.eye(N)
    S = np.linalg.svd(np.vstack([I - f for f in Fn]), compute_uv=False)
    z = int((S < 1e-8).sum()); sep = (S[S >= 1e-8].min() / max(S[S < 1e-8].max(), 1e-300)) if z else None
    ev = np.linalg.eigvalsh(3 * I - sum(Fn)); pos = ev[ev > 1e-8]
    r = {"N": N, "ker_dim": z, "two_k_plus_2": 2 * k + 2, "largest_zero_sv": float(S[S < 1e-8].max()) if z else None,
         "smallest_nonzero_sv": float(S[S >= 1e-8].min()), "separation": sep,
         "eig_ker_dim": int((ev < 1e-8).sum()), "gap": float(pos[0]), "gap_mult": int((abs(ev - pos[0]) < 1e-9).sum())}
    if k <= 8:
        mpmath.mp.dps = 50
        _, Fm = flips(k, "mp50")
        M = mpmath.matrix(3 * N, N)
        for e in range(3):
            for i in range(N):
                for j in range(N):
                    M[e * N + i, j] = (1 if i == j else 0) - Fm[e][i][j]
        sv = sorted(mpmath.svd_r(M, compute_uv=False))
        r["mp50_ker_dim_1e-30"] = sum(1 for x in sv if x < mpmath.mpf("1e-30"))
        r["mp50_smallest_nonzero_sv"] = float(min(x for x in sv if x >= mpmath.mpf("1e-30")))
    out[str(k)] = r
    print(k, N, r["ker_dim"], r["eig_ker_dim"], r.get("mp50_ker_dim_1e-30"), f"sep={sep:.1e}" if sep else "", f"gap={r['gap']:.6f}x{r['gap_mult']}", flush=True)
json.dump(out, open("research/spikes/sp03_kernel_robust/out.json", "w"), indent=1)

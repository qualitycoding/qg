"""R5: (a) C-113/C-114/C-118 with the tvtorus float64 build that SP-02/SP-03 used, for k = 14..20 (SP-02 stopped
at k = 13); (b) C-115/C-117 re-check of [F,P] and ker H_TN vs im P_min at k = 2, 3, 4, 6 with an orthonormal-basis
residual (||(I-P)K||) and the dimension of ker H_TN intersected with im P_min.
Usage: python research/spikes/sp05_r5_checks/tvtorus_checks.py"""
import itertools, numpy as np, sys
from tvtorus.qgroup import SU2k
from tvtorus.lattice import minimal_torus, admissible_basis
from tvtorus.projectors import cylinder_projector

def flips(k):
    G = SU2k(k); B = admissible_basis(minimal_torus(), k); idx = {t: i for i, t in enumerate(B)}; N = len(B)
    F = [np.zeros((N, N)) for _ in range(3)]
    for i, t in enumerate(B):
        for e in range(3):
            o = [t[x] for x in range(3) if x != e]
            for new in range(k + 1):
                s = list(t); s[e] = new; s = tuple(s)
                if s in idx:
                    F[e][i, idx[s]] = np.sqrt(G.dim(t[e]) * G.dim(new)) * G.sixj(o[0], o[1], t[e], o[0], o[1], new)
    return B, F

mode = sys.argv[1] if len(sys.argv) > 1 else "a"
if mode == "a":
    print("k N inv_err(tvtorus float) min_pair_comm S3_err")
    for k in range(14, 21):
        B, F = flips(k); N = len(B); I = np.eye(N); H = 3 * I - sum(F)
        inv = max(float(abs(f @ f - I).max()) for f in F)
        cm = min(float(abs(F[i] @ F[j] - F[j] @ F[i]).max()) for i, j in [(0, 1), (0, 2), (1, 2)])
        idx = {t: i for i, t in enumerate(B)}; s3 = 0.0
        for p in itertools.permutations(range(3)):
            Pm = np.zeros((N, N))
            for i, t in enumerate(B): Pm[idx[tuple(t[p[x]] for x in range(3))], i] = 1
            s3 = max(s3, float(abs(Pm @ H - H @ Pm).max()))
        print(k, N, f"{inv:.2e}", f"{cm:.3f}", f"{s3:.1e}", flush=True)
else:
    print("k N rank(P) [F,P]max ||(I-P)K||_2 dim(ker H cap im P) ker")
    for k in (1, 2, 3, 4, 6):
        B, F = flips(k); N = len(B); I = np.eye(N); H = 3 * I - sum(F)
        P = np.asarray(cylinder_projector(minimal_torus(), k))
        w, V = np.linalg.eigh(H); K = V[:, w < 1e-8]
        res = float(np.linalg.norm((I - P) @ K, 2))
        # intersection: vectors x in ker H with P x = x  <=> null space of (I-P)K
        s = np.linalg.svd((I - P) @ K, compute_uv=False)
        inter = int((s < 1e-8).sum()) + max(0, K.shape[1] - len(s))
        fp = max(float(abs(f @ P - P @ f).max()) for f in F)
        print(k, N, int(round(np.trace(P))), f"{fp:.2e}", f"{res:.3f}", inter, K.shape[1], flush=True)

"""Spike SP-07 (pre-mortem R-120): is the non-commutation of the flips with P_min a sign-convention artefact?
For k = 1..11: per-x max|[F_x, P_min]| as built (legacy convention, C-112) and after conjugating each F_x by
D_c = diag((-1)^floor(j_c)) (j_c = twice-spin c / 2) -- also D_a, D_b variants; ker H_TN dims and
dim(ker H_TN cap im P_min) in both conventions. Usage: python research/spikes/sp07_gauge/run.py > research/spikes/sp07_gauge/run.out"""
import numpy as np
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
def kerinfo(F, P):
    N = P.shape[0]; H = 3 * np.eye(N) - sum(F); w, V = np.linalg.eigh(H); K = V[:, w < 1e-8]
    if K.shape[1] == 0: return 0, 0
    s = np.linalg.svd((np.eye(N) - P) @ K, compute_uv=False)
    return K.shape[1], int((s < 1e-8).sum())
for k in range(1, 12):
    B, F = flips(k); P = np.asarray(cylinder_projector(minimal_torus(), k))
    raw = [float(abs(f @ P - P @ f).max()) for f in F]
    out = [f"k={k:2d} N={len(B):3d} raw[Fa,Fb,Fc]=" + ",".join(f"{x:.1e}" for x in raw)]
    for name, e in (("Da", 0), ("Db", 1), ("Dc", 2)):
        D = np.diag([(-1) ** (t[e] // 2) for t in B])
        Fg = [D @ f @ D for f in F]
        c = [float(abs(f @ P - P @ f).max()) for f in Fg]
        z, zi = kerinfo(Fg, P)
        out.append(f"{name}:" + ",".join(f"{x:.1e}" for x in c) + f" ker={z} ker∩TV={zi}")
    z, zi = kerinfo(F, P); out.append(f"raw ker={z} ker∩TV={zi}")
    print(" | ".join(out), flush=True)

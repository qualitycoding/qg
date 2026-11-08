"""R5: C-117 — singular values of (I-P)K, K = orthonormal basis of ker H_TN, P = TV projector on T_min.
Number of zero singular values = dim(ker H_TN ∩ im P).  Usage (from repo root):
python research/spikes/sp05_r5_checks/intersection.py > research/spikes/sp05_r5_checks/intersection.out"""
import sys, numpy as np
src = open(__file__.replace('intersection.py', 'tvtorus_checks.py')).read().split('mode = sys.argv')[0]
exec(src)  # defines flips(k) (tvtorus float64 build, as SP-02)
from tvtorus.projectors import cylinder_projector
from tvtorus.lattice import minimal_torus
for k in (2, 3, 4, 5, 6, 8):
    B, F = flips(k); N = len(B); I = np.eye(N); H = 3 * I - sum(F); P = np.asarray(cylinder_projector(minimal_torus(), k))
    w, V = np.linalg.eigh(H); K = V[:, w < 1e-8]; s = np.linalg.svd((I - P) @ K, compute_uv=False)
    print(k, "symP", f"{abs(P-P.T).max():.1e}", "idem", f"{abs(P@P-P).max():.1e}", "ker", K.shape[1],
          "sv(I-P)K:", np.array2string(np.sort(s), precision=3), "dim cap:", int((s < 1e-8).sum()))

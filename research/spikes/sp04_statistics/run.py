"""Spike SP-04: (a) OLS log-log fit on the technical note's own Table 1 (k, gap) and on the reproduced gaps (SP-01);
(b) the note's gamma = (1+beta)/2 versus the identity M-009; (c) v1 Table II continuum model
Delta(V) = D_inf + c / V^alpha through three points (V = 1, 4, 6): number of residual degrees of freedom and
whether the 'extracted' D_inf = 0.388 is an exact interpolation."""
import json, numpy as np
from scipy.optimize import brentq
def ols(k, g):
    x, y = np.log(k), np.log(g); A = np.vstack([np.ones_like(x), x]).T
    c, *_ = np.linalg.lstsq(A, y, rcond=None); p = A @ c; n = len(x)
    r2 = 1 - ((y - p) ** 2).sum() / ((y - y.mean()) ** 2).sum()
    se = np.sqrt(((y - p) ** 2).sum() / (n - 2) * np.linalg.inv(A.T @ A)[1, 1])
    return {"beta": float(-c[1]), "se": float(se), "R2": float(r2)}
def gamma_fit(k, g):
    x = np.log(np.asarray(k, float) ** -2.0); y = np.log(np.asarray(g) / np.asarray(k, float))
    A = np.vstack([np.ones_like(x), x]).T; c, *_ = np.linalg.lstsq(A, y, rcond=None); return float(c[1])
out = {}
k = np.array([3, 4, 6, 12, 16], float); tn = np.array([0.252313, 0.165412, 0.086431, 0.024561, 0.010145])
out["tn_table"] = ols(k, tn); out["tn_table"]["gamma_fit"] = gamma_fit(k, tn); out["tn_table"]["gamma_identity"] = (1 + out["tn_table"]["beta"]) / 2
rep = json.load(open("research/spikes/sp01_tn_reproduce/out.json"))["runs"]
gr = np.array([min(x for x in rep[str(int(kk))]["evals"] if x > 1e-5) for kk in k])
out["reproduced"] = ols(k, gr); out["reproduced"]["gamma_fit"] = gamma_fit(k, gr); out["reproduced"]["gaps"] = gr.tolist()
# (c) v1 Table II, k=3: V = 1, 4, 6 with gaps 0.4073, 0.3960, 0.3923 (v1 p.5)
V = np.array([1.0, 4.0, 6.0]); D = np.array([0.4073, 0.3960, 0.3923])
f = lambda a: (D[0] - D[1]) / (1 - 4 ** -a) - (D[0] - D[2]) / (1 - 6 ** -a)
a = float("nan"); c = float("nan"); dinf = float("nan")  # no root for alpha>0: see continuum.py output
out["v1_continuum"] = {"n_points": 3, "n_parameters": 3, "residual_dof": 0, "alpha": a, "c": c, "D_inf": dinf,
                       "max_residual": float(abs(dinf + c * V ** -a - D).max())}
json.dump(out, open("research/spikes/sp04_statistics/out.json", "w"), indent=1); print(json.dumps(out, indent=1))

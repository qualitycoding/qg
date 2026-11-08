"""R5: C-132 (E3) recomputation from v1 Table I: beta, gamma = (1+beta)/2, three-parameter fit A + B k^-b, and
gamma under k -> k+2.  Usage: python research/spikes/sp05_r5_checks/e3_checks.py"""
import numpy as np
from scipy.optimize import curve_fit
k = np.arange(3, 13, dtype=float)
D = np.array([0.40729490, 0.34115610, 0.29170078, 0.25326069, 0.22310540, 0.19910277, 0.17960522, 0.16344206, 0.15000510, 0.13842055])
def ols(x, y):
    xb = x.mean(); sxx = ((x - xb) ** 2).sum(); b = ((x - xb) * (y - y.mean())).sum() / sxx; r = y - y.mean() - b * (x - xb)
    return b, np.sqrt((r ** 2).sum() / (len(x) - 2) / sxx)
b, se = ols(np.log(k), np.log(D)); print(f"beta={-b:.4f}+-{se:.4f}, gamma=(1+beta)/2={(1-b)/2:.4f}+-{se/2:.4f}")
g, sg = ols(np.log(k ** -2.0), np.log(D / k)); print(f"direct gamma fit {g:.6f} +- {sg:.6f}")
g2, sg2 = ols(np.log((k + 2) ** -2.0), np.log(D / (k + 2))); print(f"k->k+2 (Delta_phys = D/(k+2), Lambda=(k+2)^-2): gamma={g2:.4f}+-{sg2:.4f}; shift = {(g2-g)/sg:.1f} error bars")
g3, sg3 = ols(np.log((k + 2) ** -2.0), np.log(D / k)); print(f"k->k+2 only in Lambda (Delta_phys = D/k): gamma={g3:.4f}+-{sg3:.4f}; shift = {(g3-g)/sg:.1f} error bars")
p, c = curve_fit(lambda kk, A, B, bb: A + B * kk ** -bb, k, D, p0=(0, 1, 0.8), maxfev=20000)
print(f"A + B k^-b: A={p[0]:.4f}+-{np.sqrt(c[0,0]):.4f}, B={p[1]:.4f}, b={p[2]:.4f}")

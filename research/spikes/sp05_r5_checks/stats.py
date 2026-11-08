"""R5: recompute C-125/C-126/C-127 OLS fits independently (closed-form OLS, scipy.stats.linregress cross-check),
try alternative readings that could give the note's beta = 1.88 +- 0.06, R^2 = 0.999; and C-135 continuum
interpolation under several readings of V.  Usage: python research/spikes/sp05_r5_checks/stats.py"""
import itertools, numpy as np
from scipy import stats
from scipy.optimize import brentq

def ols(x, y):
    n = len(x); xb, yb = x.mean(), y.mean(); sxx = ((x - xb) ** 2).sum()
    b = ((x - xb) * (y - yb)).sum() / sxx; a = yb - b * xb; r = y - a - b * x
    se = np.sqrt((r ** 2).sum() / (n - 2) / sxx); r2 = 1 - (r ** 2).sum() / ((y - yb) ** 2).sum()
    return b, se, r2, a

k = np.array([3, 4, 6, 12, 16.]); tn = np.array([0.252313, 0.165412, 0.086431, 0.024561, 0.010145])
rep = np.array([0.38196601125010476, 0.09068708882358952, 0.051183605233251495, 0.016761550139291613, 0.010145319242277623])
for name, g in (("TN Table 1", tn), ("reproduced", rep)):
    b, se, r2, a = ols(np.log(k), np.log(g)); lr = stats.linregress(np.log(k), np.log(g))
    print(f"{name}: beta={-b:.4f} se={se:.4f} R2={r2:.4f} (linregress beta={-lr.slope:.4f} se={lr.stderr:.4f} R2={lr.rvalue**2:.4f}); "
          f"gamma=(1+beta)/2={(1-b)/2:.4f} +- {se/2:.4f}")
    # direct gamma fit: log(gap/k) vs log(k^-2)
    bg, seg, _, _ = ols(np.log(k ** -2.0), np.log(g / k)); print(f"   direct gamma fit {bg:.15f} vs (1+beta)/2 {(1-b)/2:.15f} diff {abs(bg-(1-b)/2):.1e}")
print("\nAlternative readings for the note's 'beta = 1.88 +- 0.06, R^2 = 0.999':")
x, y = np.log(k), np.log(tn)
for drop in itertools.combinations(range(5), 1):
    m = np.ones(5, bool); m[list(drop)] = False; b, se, r2, _ = ols(x[m], y[m])
    print(f"  drop k={int(k[drop[0]])}: beta={-b:.3f} +- {se:.3f} R2={r2:.4f}")
b, se, r2, _ = ols(np.log10(k), np.log10(tn)); print(f"  log10: beta={-b:.3f} +- {se:.3f} R2={r2:.4f}")
b, se, r2, _ = ols(np.log(k + 2), np.log(tn)); print(f"  log(k+2): beta={-b:.3f} +- {se:.3f} R2={r2:.4f}")
b, se, r2, _ = ols(np.log(k), np.log(tn / k)); print(f"  gap/k vs k: slope={-b:.3f} +- {se:.3f} R2={r2:.4f}")
# se of intercept, 95% CI half-width
lr = stats.linregress(x, y); print(f"  intercept se={lr.intercept_stderr:.3f}; 95% CI half-width on slope = {stats.t.ppf(0.975,3)*lr.stderr:.3f}")
# weighted: weights 1/gap^2 on linear-scale residuals? nonlinear least squares on linear scale
from scipy.optimize import curve_fit
p, cov = curve_fit(lambda kk, c, bb: c * kk ** (-bb), k, tn, p0=(1, 1.9)); yhat = p[0] * k ** -p[1]
print(f"  NLS on linear scale: beta={p[1]:.3f} +- {np.sqrt(cov[1,1]):.3f}, R2(linear)={1-((tn-yhat)**2).sum()/((tn-tn.mean())**2).sum():.4f}")

print("\nC-135: Delta(V) = D + c V^-alpha through V-points with D = 0.4073, 0.3960, 0.3923 (v1 Table II, k=3)")
D = np.array([0.4073, 0.3960, 0.3923])
def solve(V):
    V = np.asarray(V, float)
    f = lambda a: (D[0] - D[1]) * (V[0] ** -a - V[2] ** -a) - (D[0] - D[2]) * (V[0] ** -a - V[1] ** -a)
    roots = []
    grid = np.concatenate([-np.logspace(1, -4, 400), np.logspace(-4, 1, 400)])
    for a0, a1 in zip(grid[:-1], grid[1:]):
        if f(a0) * f(a1) < 0:
            a = brentq(f, a0, a1); c = (D[0] - D[1]) / (V[0] ** -a - V[1] ** -a); roots.append((round(a, 6), round(D[0] - c * V[0] ** -a, 6)))
    return roots
for name, V in {"vertices (1,4,6)": (1, 4, 6), "edges (3,12,18)": (3, 12, 18), "triangles (2,8,12)": (2, 8, 12),
                "basis dim printed (20,1152,39304)": (20, 1152, 39304), "basis dim correct (20,5600,288000)": (20, 5600, 288000),
                "linear size max(Lx,Ly) (1,2,3)": (1, 2, 3), "Lx+Ly (2,4,5)": (2, 4, 5), "sqrt(vertices)": (1, 2, 6 ** .5),
                "log basis dim correct": (np.log(20), np.log(5600), np.log(288000))}.items():
    print(f"  V = {name}: (alpha, D_inf) = {solve(V)}")
print("  (only alpha>0 roots are physical for a decaying correction; three points, three parameters -> zero residual dof)")

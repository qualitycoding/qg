"""Compare SP-01 spectra with the technical note's Table 1 and its OLS fit."""
import json, numpy as np, sys
d = json.load(open("research/spikes/sp01_tn_reproduce/out.json"))
TN = {3: (20, 8, 0.252313), 4: (35, 10, 0.165412), 6: (84, 14, 0.086431), 12: (455, 26, 0.024561), 16: (969, 34, 0.010145)}
rows = []
for k, (N, z, g) in TN.items():
    ev = np.array(d["runs"][str(k)]["evals"])
    z7 = int((ev < 1e-7).sum()); z5 = int((ev <= 1e-5).sum())
    first = ev[ev > 1e-5][0]; gap_script1 = ev[k + 1] - ev[0]
    mult = int((abs(ev - first) < 1e-9).sum())
    rows.append((k, len(ev), N, z7, z5, z, first - ev[0], g, gap_script1, mult, ev.min(), ev.max()))
    print(f"k={k:2d} N={len(ev)} (TN {N}) zero<1e-7={z7} zero<=1e-5={z5} (TN {z}) gap={first-ev[0]:.6f} (TN {g}) "
          f"gap[k+1]-[0]={gap_script1:.3e} first-level multiplicity={mult} min={ev.min():.2e} max={ev.max():.4f}")
k = np.array([r[0] for r in rows], float); gap = np.array([r[6] for r in rows])
A = np.vstack([np.ones_like(k), np.log(k)]).T
coef, res, *_ = np.linalg.lstsq(A, np.log(gap), rcond=None)
pred = A @ coef; r2 = 1 - ((np.log(gap) - pred) ** 2).sum() / ((np.log(gap) - np.log(gap).mean()) ** 2).sum()
s2 = ((np.log(gap) - pred) ** 2).sum() / (len(k) - 2); se = np.sqrt(s2 * np.linalg.inv(A.T @ A)[1, 1])
print(f"OLS log gap = a + b log k: b={coef[1]:.4f} +- {se:.4f}, R2={r2:.5f}; beta=-b={-coef[1]:.3f}; gamma=(1+beta)/2={(1-coef[1])/2:.3f}")

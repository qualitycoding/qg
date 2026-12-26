"""Review MANUSCRIPT-r1: two independent checks (own quantum dimensions, no repository code).
Usage: python -I check.py RESULTS_DIR
(1) eigenvalue of D^-2 Pi (Casimir map of the tube algebra, without the dimension weight W) on the block identity 1_ij,
    from lambda_ij = d_i d_j / D^2 (skein-normalisation.md 8.4): dim V_ij / (d_i d_j), signed d_n = (-1)^n [n+1].
(2) Vidal, arXiv:2108.13425v2, Eq. (10) at chi = 0 against the committed multiplicities of H_loc."""
import json, sys
from math import comb, sin, pi

def q(n, k): return sin(n * pi / (k + 2)) / sin(pi / (k + 2))

for k in (1, 2, 3):
    d = lambda n: (-1) ** n * q(n + 1, k)
    fus = lambda i, j: [c for c in range(abs(i - j), min(i + j, 2 * k - i - j) + 1, 2)]
    print("k", k, "D^-2 Pi on 1_ij:", {(i, j): round(len(fus(i, j)) / (d(i) * d(j)), 4) for i, j in ((0, 0), (1, 0), (1, 1))})

def vidal(k, V, m):
    c = [sum(q(y + 1, k) ** 2 for y in range(k + 1)) / q(x + 1, k) ** 2 for x in range(k + 1)]
    return comb(V, m) * (-1) ** m * ((k + 1) ** 2 + sum((1 - cx) ** m - 1 for cx in c))

for name in ("x001_traces_small", "x001_traces_large"):
    for r in json.load(open(f"{sys.argv[1]}/{name}.json"))["payload"]["records"]:
        got = r.get("mult_rounded") or r.get("low_mult_rounded")
        if not got:
            print(r["case"], "not computed"); continue
        k, Lx, Ly = r["case"]
        pred = [round(vidal(k, Lx * Ly, m)) for m in range(len(got))]
        print(r["case"], "levels", len(got), "of", Lx * Ly + 1, "agree" if pred == got else "DISAGREE")

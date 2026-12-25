"""Table III and widths, independently of legacy_eig: mpmath 50-digit eigendecomposition of I - P_leg (reused: tvtorus.legacy)."""
import json, sys
import mpmath as mp, numpy as np
from tvtorus.legacy import legacy_basis, legacy_operator
root = sys.argv[1]
J = json.load(open(root+"/results/legacy_eig_certificate.json"))["payload"]
pub = json.load(open(root+"/tests/fixtures/legacy_published.json"))["table_III_k4"]
mp.mp.dps = 50
P = legacy_operator(4, True); N = len(P)
H = mp.matrix([[(1 if i==j else 0) - mp.mpf(float(P[i,j])) for j in range(N)] for i in range(N)])
E, Q = mp.eigsy(H)
order = sorted(range(N), key=lambda i: E[i]); E = [E[i] for i in order]
print("lambda_4,5,6", [mp.nstr(E[i],6) for i in (4,5,6)])
B = [tuple(s) for s in legacy_basis(4)]
C = {tuple(r["state"]): r for r in J["table_iii_k4"]["rows"]}
bad = 0
for i, st in enumerate(B):
    pv = sum(Q[i,order[j]]**2 for j in range(5))/5; pe = Q[i,order[5]]**2
    r = C[st]
    bad += not (r["p_vac"][0] <= pv <= r["p_vac"][1] and r["p_exc"][0] <= pe <= r["p_exc"][1])
print("states outside committed enclosures:", bad, "of", N)
ref = J["table_iii_k4"]["ref_index"]
for p in pub:
    i = B.index(tuple(p["state"]))
    pv = sum(Q[i,order[j]]**2 for j in range(5))/5; pe = Q[i,order[5]]**2
    print(p["state"], mp.nstr(pv,6), p["p_vac"], mp.nstr(pe,6), p["p_exc"], "rel", mp.nstr(Q[i,order[5]]*Q[ref,order[5]],3), p["sign"],
          "OK" if (abs(pv-p["p_vac"])<=5e-5 and abs(pe-p["p_exc"])<=5e-5) else "MISMATCH")
rec = J["records"]
cert = {r["k"]: r for r in json.load(open(root+"/results/legacy_certificate.json"))["payload"]["records"]}
w = [r["max_interval_width"] for r in rec]
print("widths min %.2g max %.2g at k=%d" % (min(w), max(w), rec[int(np.argmax(w))]["k"]))
for r in rec:
    rel = (r["min_abs_E_upper"]-r["min_abs_E_lower"])/r["min_abs_E_lower"]
    old = cert[r["k"]]
    lb = (old.get("float") or old)
    def find(o):
        if isinstance(o, dict):
            if "min_abs_eigenvalue_lower_bound" in o: return o["min_abs_eigenvalue_lower_bound"]
            for v in o.values():
                x = find(v)
                if x is not None: return x
    print(r["k"], "relwidth %.1e" % rel, "ratio %.2f" % (r["min_abs_E_float"]/find(old)), "min|E| %.5g" % r["min_abs_E_float"], "neg", r["num_negative_certified"])

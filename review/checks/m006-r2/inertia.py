"""Independent exact check (M-006 r2): Sylvester inertia in integer (Bareiss) arithmetic.
Uses only tvtorus.legacy.legacy_operator (the certified float64 matrix) and numpy for candidate shifts."""
import sys, json, hashlib, time
from fractions import Fraction
import numpy as np
from tvtorus.legacy import legacy_operator

def int_matrix(P):
    N = P.shape[0]
    F = [[Fraction(float(P[i,j])) for j in range(N)] for i in range(N)]
    s = max(x.denominator for r in F for x in r)            # power of two
    H = [[(s if i==j else 0) - int(F[i][j]*s) for j in range(N)] for i in range(N)]
    return H, s

def count_below(H, s, t):
    """number of eigenvalues of H/s strictly below the float t, exact (t dyadic)."""
    t = Fraction(t)
    den = max(s, t.denominator)
    m, ts, N = den//s, int(t*den), len(H)
    A = [[H[i][j]*m - (ts if i==j else 0) for j in range(N)] for i in range(N)]
    prev, neg = 1, 0
    for p in range(N):               # fraction-free Gaussian elimination; A[p][p] = leading minor p+1
        d = A[p][p]
        if d == 0: raise ArithmeticError("zero leading minor")
        neg += (d > 0) != (prev > 0)
        for i in range(p+1, N):
            aip = A[i][p]
            for j in range(i, N):
                q, r = divmod(A[i][j]*d - aip*A[p][j], prev)
                assert r == 0
                A[i][j] = q
            
        for i in range(p+1, N):      # symmetric: fill the lower triangle
            for j in range(p+1, i):
                A[i][j] = A[j][i]
        prev = d
    return neg

import os; SRC = os.environ.get("M006_SRC", ".")
doc = json.load(open(SRC+"/results/legacy_eig_certificate.json"))["payload"]
def find(o, key):
    if isinstance(o, dict):
        if key in o and "k" in o: yield o
        for v in o.values(): yield from find(v, key)
    elif isinstance(o, list):
        for v in o: yield from find(v, key)
recs = {r["k"]: r for r in find(doc, "E5")}
tab = next(find(doc, "lambda_4_5_6"))
cert = {r["k"]: r for r in find(json.load(open(SRC+"/results/legacy_certificate.json")), "float_sym_sha256")}
for k in map(int, sys.argv[1:]):
    t0 = time.time()
    P = legacy_operator(k, True)
    assert np.array_equal(P, P.T)
    sha = hashlib.sha256(np.ascontiguousarray(P).tobytes()).hexdigest()
    H, s = int_matrix(P); N = len(H)
    ev = np.linalg.eigvalsh(np.eye(N)-P)
    print(f"k={k} N={N} sha_matches={sha==cert[k]['float_sym_sha256']}")
    c45 = count_below(H, s, float((ev[4]+ev[5])/2)); c56 = count_below(H, s, float((ev[5]+ev[6])/2))
    print(f"  count below mid(l4,l5)={c45}  below mid(l5,l6)={c56}  (l4,l5,l6 ~ {ev[4]:.10f} {ev[5]:.10f} {ev[6]:.10f})")
    r = recs[k]
    for name, j, iv in (("E5",5,r["E5"]), ("E_k+1",k+1,r["E_kplus1"]), ("min_eig",0,r["min_eig"])):
        lo, hi = float(np.nextafter(iv[0], -np.inf)), float(np.nextafter(iv[1], np.inf))
        a, b = count_below(H,s,lo), count_below(H,s,hi)
        print(f"  {name}: committed [{iv[0]!r},{iv[1]!r}] count(lo)={a} count(hi)={b} index={j} ok={a<=j<b}")
    L, U = r["min_abs_E_lower"], r["min_abs_E_upper"]
    L1, U1 = float(np.nextafter(L,0)), float(np.nextafter(U,np.inf))
    a,b,c,d = (count_below(H,s,x) for x in (-L1, L1, -U1, U1))
    print(f"  min|E|: none in [-L,L): {a==b}; some in [-U,U): {d>c};  negative count={count_below(H,s,0.0)} certified={r['num_negative_certified']}")
    iv = r["E5"]; w = 1e-9
    print(f"  negative control: E5 interval shifted by {w}: contains l5 = {count_below(H,s,iv[0]+w) <= 5 < count_below(H,s,iv[1]+w)}")
    if k == 4:
        print("  committed lambda_4_5_6:", [ (count_below(H,s,float(np.nextafter(v[0],-9e9))), count_below(H,s,float(np.nextafter(v[1],9e9)))) for v in tab["lambda_4_5_6"]])
    print(f"  {time.time()-t0:.1f}s", flush=True)

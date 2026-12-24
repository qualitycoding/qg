"""Independent check of X-001 section 7: sum_{a=1}^k (sum_b N_ab^b)^2 = C(k+1,3), k = 0..30.

Own fusion-rule implementations (no repo code at all):
  (V) Verlinde:  N_ab^c = sum_x S_ax S_bx S_cx / S_0x, S_ab = sqrt(2/(k+2)) sin((a+1)(b+1) pi/(k+2)), labels a=2j.
  (C) truncated Clebsch-Gordan: a x b = sum_{c=|a-b|, step 2}^{min(a+b, 2k-a-b)} c.
  (A) the repo's rule as stated in Math/Proofs/SU2k.lean: parity, 3 triangle inequalities, a+b+c <= 2k.
All three must agree on every triple; then the flux count is computed from each, and against C(k+1,3)
and against the closed form V_a = k+1-a (a even), 0 (a odd).
Negative controls: (i) drop the level bound from (A); (ii) drop parity from (A); (iii) off-by-one level bound.
"""
import math
from math import comb
import numpy as np

def S(k):
    n = k + 1
    return np.array([[math.sqrt(2/(k+2))*math.sin((a+1)*(b+1)*math.pi/(k+2)) for b in range(n)] for a in range(n)])

def N_verlinde(k):
    s = S(k); n = k+1
    N = np.einsum('ax,bx,cx,x->abc', s, s, s, 1/s[0])
    R = np.rint(N)
    assert np.abs(N-R).max() < 1e-9, (k, np.abs(N-R).max())
    return R.astype(int)

def N_cg(k):
    n = k+1
    N = np.zeros((n,n,n), int)
    for a in range(n):
        for b in range(n):
            for c in range(abs(a-b), min(a+b, 2*k-a-b)+1, 2):
                N[a,b,c] = 1
    return N

def N_adm(k, parity=True, level=True, shift=0):
    n = k+1
    N = np.zeros((n,n,n), int)
    for a in range(n):
        for b in range(n):
            for c in range(n):
                ok = a<=b+c and b<=a+c and c<=a+b
                if parity: ok = ok and (a+b+c)%2==0
                if level: ok = ok and a+b+c <= 2*k+shift
                N[a,b,c] = int(ok)
    return N

def flux(N):
    k = N.shape[0]-1
    V = [int(sum(N[a,b,b] for b in range(k+1))) for a in range(k+1)]
    return V, sum(V[a]**2 for a in range(1,k+1))

bad = 0
for k in range(0, 31):
    Nv, Nc, Na = N_verlinde(k), N_cg(k), N_adm(k)
    assert (Nv == Nc).all(), ("Verlinde != CG", k)
    assert (Nv == Na).all(), ("Verlinde != Admissible", k)
    V, tot = flux(Nv)
    closed = [(k+1-a) if a%2==0 else 0 for a in range(k+1)]
    assert V[1:] == closed[1:], (k, V, closed)   # a=0 gives V_0 = k+1 (N_00^b... sum_b N_0b^b = k+1)
    assert V[0] == k+1
    assert tot == comb(k+1, 3), (k, tot, comb(k+1,3))
    print(f"k={k:2d}  sum_(a>=1) V_a^2 = {tot:6d}  C(k+1,3) = {comb(k+1,3):6d}  ok")

print("\nNEGATIVE CONTROLS (the check must be able to fail):")
for name, kw in [("no level bound", dict(level=False)), ("no parity", dict(parity=False)), ("level 2k+2", dict(shift=2))]:
    fails = []
    for k in range(1, 31):
        Nn = N_adm(k, **kw)
        same_as_verlinde = (Nn == N_verlinde(k)).all()
        _, tot = flux(Nn)
        if (not same_as_verlinde) or tot != comb(k+1,3):
            fails.append(k)
    print(f"  mutated rule '{name}': differs from Verlinde or breaks the count at {len(fails)}/30 values of k (e.g. {fails[:6]})")
    assert len(fails) > 0
print("\nALL PASS")

# Context check (section 3 Step 4, not part of section 7): sum_{a>=0} V_a^2 = sum_x S_0x^-2 = sum_x c_x, hence
# sum_{a>=1} V_a^2 = sum_x c_x - (k+1)^2 (so mult(1)/V in (Z) equals the flux count).
for k in range(0, 31):
    s = S(k); c = (1/s[0]**2).sum()
    V, tot = flux(N_verlinde(k))
    assert abs(sum(v*v for v in V) - c) < 1e-6*max(1,c), k
    assert abs(tot - (c-(k+1)**2)) < 1e-6*max(1,c), k
print("context identity sum_x c_x - (k+1)^2 = C(k+1,3) verified for k=0..30")

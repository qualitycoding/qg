"""Review SINGULAR r3: does another combinatorial identification of an end always change the operator?
Own staircase on the 2 x 1 lattice torus; the translation by one cell is a simplicial automorphism isotopic to the identity.
From the repository only SU2k.sixj, dim, admissible."""
import itertools
import numpy as np
from tvtorus.qgroup import SU2k

E = ["x0", "x1", "y0", "y1", "d0", "d1"]
tris = []                                   # ((v0,v1,v2), (e01,e12,e02))
for i in (0, 1):
    j = 1 - i
    tris.append(((i, j, j), (f"x{i}", f"y{j}", f"d{i}")))
    tris.append(((i, i, j), (f"y{i}", f"x{i}", f"d{i}")))
names = [e+"b" for e in E] + [e+"t" for e in E] + ["T0", "T1"] + ["q"+e for e in E]
L = {nm: "abcdefghijklmnopqrstuvwxyz"[i] for i, nm in enumerate(names)}
tets = []
for (v0, v1, v2), (e01, e12, e02) in tris:
    for t in ([e01+"b", e02+"b", e12+"b", f"T{v2}", "q"+e12, "q"+e02],
              [e01+"b", "q"+e01, f"T{v1}", e12+"t", "q"+e12, "q"+e02],
              [f"T{v0}", "q"+e01, e01+"t", e12+"t", e02+"t", "q"+e02]):
        tets.append("".join(L[s] for s in t))       # order 01,02,12,23,13,03

for k in (1, 2):
    q = SU2k(k); n = k + 1; R = range(n)
    d = np.array([q.dim(a) for a in R]); D2 = (d**2).sum()
    w2 = np.array([(-1)**a * d[a] for a in R]); v = np.array([1j**a*np.sqrt(d[a]) for a in R])
    T = np.zeros((n,)*6, complex)
    for a, b, c, dd, e, f in itertools.product(R, repeat=6):
        if all(q.admissible(*t) for t in ((a,b,c), (a,e,f), (dd,b,f), (dd,e,c))):
            T[a,b,c,dd,e,f] = q.sixj(a,b,c,dd,e,f) * (1j)**(-(a+b+c+dd+e+f))
    inner = ["T0", "T1"] + ["q"+e for e in E]
    bnd = [e+"b" for e in E] + [e+"t" for e in E]
    subs = tets + [L[s] for s in inner] + [L[s] for s in bnd]
    ops = [T]*len(tets) + [w2]*len(inner) + [v]*len(bnd)
    A = np.einsum(",".join(subs) + "->" + "".join(L[s] for s in bnd), *ops, optimize="greedy") / D2**2
    M = A.reshape(n**6, n**6).T                      # rows: top labels, columns: bottom labels
    perm = [1, 0, 3, 2, 5, 4]
    Ap = A.transpose(list(range(6)) + [6+p for p in perm]).reshape(n**6, n**6).T
    P = np.eye(n**6).reshape((n,)*6 + (n**6,)).transpose(perm + [6]).reshape(n**6, n**6)
    print(f"k={k}: max|A|={abs(M).max():.4f}  |A^2-A|={abs(M@M-M).max():.2e}  trace={np.trace(M).real:.6f}  "
          f"|A(translated top) - A|={abs(Ap-M).max():.2e}  |P-1|={abs(P-np.eye(n**6)).max():.0f}  |PA-A|={abs(P@M-M).max():.2e}")

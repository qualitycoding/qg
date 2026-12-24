import numpy as np, sys, itertools
from own import *
from tvtorus.lattice import Triangulation
from tvtorus.projectors import cylinder_projector
tris,V,E=rp2()
deg={}
for p,q,r,*_ in tris:
    for v in (p,q,r): deg[v]=deg.get(v,0)+1
roles={}
for *_,a,b,c in tris:
    for e,ro in ((a,'s'),(b,'s'),(c,'l')): roles.setdefault(e,[]).append(ro)
print("degrees",deg,"roles",roles)
T=Triangulation("RP2",V,tuple((e,*vv) for e,vv in enumerate([(0,1),(0,1),(1,2),(1,2),(0,2),(0,2)])),tuple(tris))
for k in (1,2):
    Qk=Q(k); A,P,B=both(tris,V,E,Qk)
    Prepo=np.asarray(cylinder_projector(T,k,basis=B))
    print(f"k={k} N={len(B)} own-vs-repo P_T {np.abs(P-Prepo).max():.1e}")
    print(f"   max||A|-|P_T|| {np.abs(np.abs(A)-np.abs(P)).max():.3f}  support mismatch {int(((abs(A)>1e-9)!=(abs(P)>1e-9)).sum())}"
          f"  idem P_T {np.abs(P@P-P).max():.3f}  idem A {np.abs(A@A-A).max():.3f}  tr P_T {np.trace(P).real:.4f}  tr A {np.trace(A).real:.4f}")

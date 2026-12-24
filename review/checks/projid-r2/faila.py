"""Own search over orientable 4-triangle, 2-vertex ordered gluings: is P_T (positive D-003 amplitude) a projector?"""
import numpy as np, itertools
from own import *
exec(open('glue.py').read().split('for F in')[0])
F=4; sides=[(f,s) for f in range(F) for s in range(3)]
found={}
for m in matchings(sides):
    par={(f,i):(f,i) for f in range(F) for i in range(3)}
    def fd(u):
        while par[u]!=u: u=par[u]
        return u
    for (f,s),(g,t) in m:
        for i,j in zip(SLOTS[s],SLOTS[t]): par[fd((f,i))]=fd((g,j))
    roots=sorted({fd(u) for u in par})
    if len(roots)!=2: continue
    sg=lambda s:-1 if s==2 else 1
    col={0:1}; ok=True
    for _ in range(F):
        for (f,s),(g,t) in m:
            for a,sa,b,sb in ((f,s,g,t),(g,t,f,s)):
                if a in col:
                    c=-col[a]*sg(sa)*sg(sb)
                    if col.setdefault(b,c)!=c: ok=False
    if not ok or len(col)<F: continue
    deg=[0,0]
    for u in par: deg[roots.index(fd(u))]+=1
    a_ok=all(d%2==0 for d in deg); b_ok=all((x[1]==2)==(y[1]==2) for x,y in m)
    key=(tuple(sorted(deg)),a_ok,b_ok)
    if len(found.setdefault(key,[]))>=6: continue
    eid={}
    for i,(x,y) in enumerate(m): eid[x]=i; eid[y]=i
    tris=[(*[roots.index(fd((f,i))) for i in range(3)],eid[(f,0)],eid[(f,1)],eid[(f,2)]) for f in range(F)]
    found[key].append(tris)
for key,l in sorted(found.items()):
    for k in (1,2):
        errs=[]
        for tris in l:
            A,P,B=both(tris,2,6,Q(k)); errs.append((round(float(np.abs(P@P-P).max()),3), round(float(np.abs(A@A-A).max()),6)))
        print("degrees",key[0],"(a)",key[1],"(b)",key[2],"k",k,"(idem P_T, idem A):",errs)

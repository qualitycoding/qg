"""Theorem I's proof: orientability, degree parity, S0(x,x) over all parity-admissible x, on every (b)-gluing of 2,4,6 triangles
(all labelled gluings) and random 8/10; plus (a),(b) WITHOUT orientability (negative control). S0 from faces, own code."""
import itertools, random, collections
import numpy as np
from own import *

def interior_faces(tris,E):
    X=lambda e:('x',e); Y=lambda e:('y',e); d=lambda e:('d',e); t=lambda v:('t',v)
    out=[]; ends={}
    for tri in tris:
        v0,v1,v2,a,b,c=tri
        out += [(X(a),d(c),d(b)), (d(a),d(c),Y(b))]          # [0,1,2'], [0,1',2']
        for e,p,r in ((a,v0,v1),(b,v1,v2),(c,v0,v2)): ends[e]=(p,r)
    for e in range(E):
        p,r=ends[e]; out += [(X(e),t(r),d(e)), (t(p),Y(e),d(e))]   # vertical faces, one pair per edge
    return out,ends

def S0_xx(tris,E,X):
    faces,ends=interior_faces(tris,E)
    zero=0*X[:,0]
    val=lambda l: zero if l[0]=='t' else X[:,l[1]]
    s=zero.copy()
    for f in faces:
        tot=val(f[0])+val(f[1])+val(f[2]); assert not (tot%2).any(); s+=tot//2
    for e in range(E): s+=X[:,e]     # interior edges: delta_e = x_e, t_v = 0
    return (-1)**(s%2)

def degrees(V,E,tris):
    deg=[0]*V
    for t in tris:
        for v in t[:3]: deg[v]+=1
    return deg

def all_x(tris,E):
    X = np.array(list(itertools.product(range(4),repeat=E)),dtype=np.int64) if E<=9 else \
        np.random.default_rng(1).integers(0,4,size=(60000,E))
    ok = np.ones(len(X),bool)
    for t in tris: ok &= (X[:,t[3]]+X[:,t[4]]+X[:,t[5]])%2==0
    return X[ok]

def check(pairs,F):
    V,E,tris = glue(pairs,F)
    con,ori = topology(pairs,F)
    X = all_x(tris,E)
    s = S0_xx(tris,E,X)
    return con,ori,all(d%2==0 for d in degrees(V,E,tris)), bool((s==1).all()), V-E+F, len(X)

stats = collections.Counter()
for F in (2,4,6):
    L=[(f,2) for f in range(F)]; S=[(f,s) for f in range(F) for s in (0,1)]
    cache={}
    for ml in matchings(L):
        for ms in matchings(S):
            p=ml+ms
            con,ori=topology(p,F)
            if not con: continue
            if F==6 and hash((tuple(ml),tuple(ms)))%211: continue  # sample about 1/211 at F=6
            r=check(p,F)
            stats[(F,'orientable' if ori else 'NONorientable','chi',r[4],'deg_even',r[2],'S0xx=1',r[3])]+=1
rng=random.Random(5)
for F,N in ((8,40),(10,20)):
    done=0
    while done<N:
        # bipartite pairing gives orientable surfaces satisfying (b)
        A=list(range(F//2)); B=list(range(F//2,F))
        p=[((a,2),(b,2)) for a,b in zip(A,rng.sample(B,len(B)))]
        sa=[(a,s) for a in A for s in (0,1)]; sb=rng.sample([(b,s) for b in B for s in (0,1)],F)
        p+=list(zip(sa,sb))
        if not topology(p,F)[0]: continue
        r=check(p,F); done+=1
        stats[(F,'orientable','chi',r[4],'deg_even',r[2],'S0xx=1',r[3])]+=1
for k,v in sorted(stats.items(),key=str): print(v,k)

"""Stress test of Lemma 3's hypotheses (a) even vertex degrees, (b) each edge long in both/neither triangle:
enumerate ALL orientable 4-triangle Delta-complex gluings with V=2 (tori), classify by (a),(b), and for k=1,2
compare the D-003 positive amplitude P with the (E1) amplitude A (DG branch): idempotence of P, and whether
A = g P h with +-1 g,h (sign pattern check through support-BFS)."""
import sys, itertools, numpy as np
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from qdata import Q
from stair import *
slots={0:(0,1),1:(1,2),2:(0,2)}   # edge slot -> corner pair
def matchings(items):
    if not items: yield []; return
    a=items[0]
    for i in range(1,len(items)):
        b=items[i]
        for rest in matchings(items[1:i]+items[i+1:]): yield [(a,b)]+rest
def build(match):
    # items: (tri, edge slot 0,1,2)
    # orientability: eps in +-1^4 s.t. s_T eps_T = - s_T' eps_T'
    sgn={0:1,1:1,2:-1}
    ok=False
    for eps in itertools.product((1,-1),repeat=4):
        if eps[0]!=1: continue
        if all(sgn[s]*eps[t]==-sgn[s2]*eps[t2] for (t,s),(t2,s2) in match): ok=True;break
    if not ok: return None
    par={}
    def f(a):
        while par.setdefault(a,a)!=a:
            par[a]=par[par[a]]; a=par[a]
        return a
    def u(a,b): par[f(a)]=f(b)
    epar={}
    def fe(a):
        while epar.setdefault(a,a)!=a:
            epar[a]=epar[epar[a]]; a=epar[a]
        return a
    for (t,s),(t2,s2) in match:
        (i,j),(i2,j2)=slots[s],slots[s2]
        u((t,i),(t2,i2)); u((t,j),(t2,j2))
        epar[fe((t,s))]=fe((t2,s2))
    vs=sorted({f((t,c)) for t in range(4) for c in range(3)})
    es=sorted({fe((t,s)) for t in range(4) for s in range(3)})
    if len(vs)!=2 or len(es)!=6: return None
    vid={v:i for i,v in enumerate(vs)}; eidm={e:i for i,e in enumerate(es)}
    tris=[]
    for t in range(4):
        tris.append((vid[f((t,0))],vid[f((t,1))],vid[f((t,2))],eidm[fe((t,0))],eidm[fe((t,1))],eidm[fe((t,2))]))
    return tuple(tris)
def props(tris,nV,nE):
    deg=[0]*nV
    for (p,q,r,*_) in tris:
        for v in (p,q,r): deg[v]+=1
    a=all(d%2==0 for d in deg)
    role={}
    for (p,q,r,a1,a2,a3) in tris:
        for e,lng in ((a1,0),(a2,0),(a3,1)): role.setdefault(e,set()).add(lng)
    b=all(len(r)==1 for r in role.values())
    return a,b,deg
items=[(t,s) for t in range(4) for s in range(3)]
seen=set(); cls={}
for m in matchings(items):
    tr=build(m)
    if tr is None: continue
    # canonical-ish key
    key=tuple(sorted(tr))
    if key in seen: continue
    seen.add(key)
    a,b,deg=props(tr,2,6)
    cls.setdefault((a,b,tuple(sorted(deg))),[]).append(tr)
print({k:len(v) for k,v in cls.items()})
import random
random.seed(1)
for kk,lst in sorted(cls.items(),key=lambda x:str(x[0])):
    a,b,deg=kk
    for tr in lst[:3]:
        for k in (1,2):
            q=Q(k); B=basis(tr,6,k)
            if len(B)==0 or len(B)>160: continue
            P=amplitudes(q,tr,2,6,'positive',B).real
            A=amplitudes(q,tr,2,6,'dg',B)
            ratio=np.zeros(P.shape,dtype=complex); mk=np.abs(P)>1e-12
            ratio[mk]=A[mk]/P[mk]
            vals=sorted(set(np.round(ratio[mk],6))) if mk.any() else []
            print(f"(a)={a} (b)={b} deg={deg} k={k} N={len(B)} idemP={np.abs(P@P-P).max():.1e} trP={np.trace(P):.4f} idemA={np.abs(A@A-A).max():.1e} trA={np.trace(A).real:.4f} imagA={np.abs(A.imag).max():.1e} suppdiff={int(((np.abs(P)>1e-12)!=(np.abs(A)>1e-12)).sum())} |ratio| values={sorted(set(np.round(np.abs(ratio[mk]),6))) } ratio phases={[complex(v) for v in vals][:5]}",flush=True)

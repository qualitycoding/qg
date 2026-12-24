"""Spot check of Prop III (stack of DG tents = staircase) on T_2x2, k=2 for sampled (x,y): own chunked (E1) evaluator."""
import sys, itertools, numpy as np, random
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from qdata import Q
from stair import build_stair
from check_tents import Zball
from tvtorus.lattice import torus_lattice, admissible_basis
k=2;K=3
T=torus_lattice(2,2); tris=[tuple(t) for t in T.triangles]; nV=4; nE=12
q=Q(k); B=[tuple(b) for b in admissible_basis(T,k)]
Zs=[Zball(q,tris,v,B,q.v_dg) for v in range(nV)]
prod=np.eye(len(B),dtype=complex)
for Z in Zs: prod=prod@Z
tets,bnd,inter=build_stair(tris,nV,nE)
v=q.v_dg
Gt=np.zeros((K,)*6,dtype=complex)
for idx in itertools.product(range(K),repeat=6):
    if q.six[idx]!=0: Gt[idx]=q.G(*idx,v)
tl=[l for l in inter if l<2*nE+nV]; dl=[l for l in inter if l>=2*nE+nV]
dgrid=np.indices((K,)*len(dl)).reshape(len(dl),-1)
dmap={l:dgrid[i] for i,l in enumerate(dl)}
wd=np.ones(dgrid.shape[1],dtype=complex)
for l in dl: wd=wd*(v**2)[dmap[l]]
def Apair(x,y):
    bl=list(x)+list(y); tot=0j
    for tt in itertools.product(range(K),repeat=len(tl)):
        tmap=dict(zip(tl,tt)); amp=wd.copy(); w=1
        for l in tl: w*=(v**2)[tmap[l]]
        for tet in tets:
            idx=tuple(bl[l] if l<2*nE else (tmap[l] if l in tmap else dmap[l]) for l in tet)
            amp=amp*Gt[idx]
            if not amp.any(): break
        tot+=w*amp.sum()
    wb=np.prod([v[l] for l in bl])
    return q.D2**(-nV)*wb*tot
random.seed(3)
rows=random.sample(range(len(B)),2)
mx=0; n=0; nz=0
for i in rows:
    cols=list(np.argsort(-np.abs(prod[i]))[:4])+random.sample(range(len(B)),3)
    for j in cols:
        a=Apair(B[i],B[j]); d=abs(a-prod[i,j]); mx=max(mx,d); n+=1; nz+=abs(prod[i,j])>1e-9
        print(i,j,np.round(a,8),np.round(prod[i,j],8),flush=True)
print(f"T_2x2 k=2: {n} sampled entries ({nz} nonzero): max|A_stair - (prod Z_v)| = {mx:.1e}")

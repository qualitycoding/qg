"""Closed-manifold sanity: S^3 = boundary of the 4-simplex; Z_TV(S^3) should be D^{-2}  (=1/sum d^2)."""
import sys, itertools, math, numpy as np
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from qdata import Q
pairs=list(itertools.combinations(range(5),2)); eid={p:i for i,p in enumerate(pairs)}
tets=[]
for t in itertools.combinations(range(5),4):
    a,b,c,d=t
    tets.append(tuple(eid[p] for p in [(a,b),(b,c),(a,c),(c,d),(a,d),(b,d)]))
for k in (1,2,3):
    q=Q(k); K=k+1
    grids=np.indices((K,)*10).reshape(10,-1)
    out={}
    def run(name,Gt,w):
        amp=np.ones(grids.shape[1],dtype=complex)
        for l in range(10): amp=amp*w[grids[l]]
        for tet in tets:
            amp=amp*Gt[tuple(grids[l] for l in tet)]
        return amp.sum()*q.D2**(-5)
    Gpos=q.six.astype(complex)
    Gtau=np.zeros((K,)*6,dtype=complex); Gpr=np.zeros((K,)*6,dtype=complex)
    for idx in itertools.product(range(K),repeat=6):
        if q.six[idx]!=0:
            Gtau[idx]=q.G(*idx,q.v_dg); Gpr[idx]=q.G(*idx,q.v_pr)
    sg=((-1.0)**np.arange(K)*q.d).astype(complex)
    print(f"k={k}: target 1/D^2={1/q.D2:.9f}")
    print("   positive 6j, +d      :", np.round(run('pos',Gpos,q.d.astype(complex)),9))
    print("   plain 6j, (-1)^n d   :", np.round(run('a',Gpos,sg),9))
    print("   DG tau, v^2=(-1)^n d :", np.round(run('dg',Gtau,sg),9))
    print("   DG tau, +d           :", np.round(run('b',Gtau,q.d.astype(complex)),9))
    print("   G(principal), (-1)^n d:", np.round(run('pr',Gpr,sg),9))

"""Spike S-03: global TV cylinder projector P = Z(T^2 x I) on refined Lx x Ly torus lattices
via the staircase (ordered Delta-complex) triangulation of each prism. Checks P=P^T, P^2=P, Tr P=(k+1)^2.
Vertex ordering in each triangle [p<q<r] as listed in lattice() tri tuples (p,q,r)."""
import numpy as np, itertools, sys, time, os
from functools import lru_cache
from spike_tv_cylinder_projector import setup
from spike_tent_vertex_projectors import lattice, basis_states
def run(k,Lx,Ly):
    spins,adm,qn,w6=setup(k); d=lambda j: qn(2*j+1); D2=sum(d(j)**2 for j in spins)
    ne,edges,tris=lattice(Lx,Ly)
    verts=sorted({e[1] for e in edges}|{e[2] for e in edges}); vi={v:i for i,v in enumerate(verts)}
    B=basis_states(k,ne,tris,spins,adm); N=len(B)
    @lru_cache(maxsize=None)
    def prism(x01,x12,x02,y01,y12,y02,t0,t1,t2,d01,d12,d02):
        # tets [0,1,2,2'], [0,1,1',2'], [0,0',1',2'];  6j{01 12 02; 23 03 13}
        a=w6(x01,x12,x02,t2,d02,d12)
        if a==0: return 0.0
        b=w6(x01,t1,d01,y12,d02,d12)
        if b==0: return 0.0
        return a*b*w6(t0,y01,d01,y12,d02,y02)
    TR=[(vi[p],vi[q],vi[r],epq,eqr,epr) for (p,q,r,epq,eqr,epr) in tris]
    V=len(verts); P=np.zeros((N,N))
    mids=list(itertools.product(spins,repeat=V+ne))
    for i,x in enumerate(B):
        for j in range(i,N):
            y=B[j]; tot=0.0
            for m in mids:
                t=m[:V]; dd=m[V:]; amp=1.0
                for (p,q,r,epq,eqr,epr) in TR:
                    amp*=prism(x[epq],x[eqr],x[epr],y[epq],y[eqr],y[epr],t[p],t[q],t[r],dd[epq],dd[eqr],dd[epr])
                    if amp==0.0: break
                if amp!=0.0: tot+=amp*np.prod([d(s) for s in m])
            P[i,j]=P[j,i]=tot*np.sqrt(np.prod([d(s) for s in x+y]))/D2**V
    return N,P
for (k,Lx,Ly) in eval(os.environ.get("CASES","[(1,2,1),(2,2,1),(1,2,2)]")):
    t0=time.time(); N,P=run(k,Lx,Ly)
    print(f"k={k} {Lx}x{Ly}: N={N} |P^2-P|={np.abs(P@P-P).max():.1e} TrP={np.trace(P):.6f} target={(k+1)**2} ({time.time()-t0:.0f}s)",flush=True)

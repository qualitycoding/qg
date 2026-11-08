"""Spike S-07 (optimised): vectorised one-vertex torus cylinder projector (staircase) for k up to 12.
For each interior assignment (t, d_a, d_b, d_c) the amplitude factorises into x-only, y-only and
(x01,y12)-per-triangle factors; accumulate outer products with numpy. Reports timing and invariants."""
import numpy as np, itertools, time, sys, os
from spike_tv_cylinder_projector import setup
def build(k):
    spins,adm,qn,w6=setup(k); d=lambda j: qn(2*j+1); D2=sum(d(j)**2 for j in spins)
    B=[(a,b,c) for a in spins for b in spins for c in spins if adm(a,b,c)]; N=len(B)
    X=np.array(B)  # columns a,b,c
    IX=np.rint(2*X).astype(int)
    sq=np.sqrt(np.array([d(a)*d(b)*d(c) for a,b,c in B]))
    P=np.zeros((N,N))
    tris=[(0,1,2),(1,0,2)]   # (e01,e12,e02) index into (a,b,c): U:(a,b,c), L:(b,a,c)
    for t in spins:
        for dd in itertools.product(spins,repeat=3):
            w=d(t)*d(dd[0])*d(dd[1])*d(dd[2])
            u=np.ones(N); v=np.ones(N); M=np.ones((N,N))
            for (e01,e12,e02) in tris:
                D01,D12,D02=dd[e01],dd[e12],dd[e02]
                u*=np.array([w6(x[e01],x[e12],x[e02],t,D02,D12) for x in B])          # T1 [0,1,2,2']
                v*=np.array([w6(t,y[e01],D01,y[e12],D02,y[e02]) for y in B])          # T3 [0,0',1',2']
                # T2 [0,1,1',2']: depends on x01 and y12 only -> small table + fancy indexing
                if not (u.any() and v.any()): break
                V2=np.array([[w6(x01,t,D01,y12,D02,D12) for y12 in spins] for x01 in spins])
                M=M*V2[IX[:,e01][:,None],IX[:,e12][None,:]]
            if u.any() and v.any():
                P+=w*(u[:,None]*M*v[None,:])
    P*=np.outer(sq,sq)/D2
    return B,P
for k in eval(os.environ.get("KS","[2,3,4,6,8]")):
    t0=time.time(); B,P=build(k); N=len(B)
    print(f"k={k} N={N} |P-P^T|={np.abs(P-P.T).max():.1e} |P^2-P|={np.abs(P@P-P).max():.1e} TrP={np.trace(P):.10f} target={(k+1)**2} time={time.time()-t0:.1f}s",flush=True)

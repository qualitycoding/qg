"""Spike S-06 (from R5 adversarial reviewer, re-run by planner): local TV vertex projectors with Turaev-Viro normalisation:
edge weight w_j^2=(-1)^{2j}[2j+1], boundary weight w_j (complex sqrt), tetra phase i^{-2 sum j} times Racah-Wigner q-6j.
Checks commuting idempotents and Tr(prod P_v)=(k+1)^2; also prints H=sum(1-P_v) level multiplicities."""
# real-sign tent: naive RW tent times (-1)^{2t*deg + sum_link l}  (== TV's i^{-2 sum j} per tet)
import numpy as np, itertools, sys, time, scipy.sparse as sps
from spike_r5_tv_lib import SU2k, basis, lattice
def ops(k,Lx,Ly):
    G=SU2k(k); S=G.spins; ne,tris=lattice(Lx,Ly); B=basis(G,ne,tris); idx={b:i for i,b in enumerate(B)}; N=len(B); sg=lambda j:(-1)**int(round(2*j))
    verts=sorted({t[i] for t in tris for i in range(3)}); Ps=[]
    for v in verts:
        loc=[];inc=set()
        for (p,q,r,epq,eqr,epr) in [t for t in tris if v in t[:3]]:
            pr=[((p,q),epq),((q,r),eqr),((p,r),epr)]
            ev=[e for a,e in pr if v in a]; el=[e for a,e in pr if v not in a][0]; loc.append((ev[0],ev[1],el)); inc|=set(ev)
        inc=sorted(inc); rows=[];cols=[];vals=[]
        for i,x in enumerate(B):
            for new in itertools.product(S,repeat=len(inc)):
                y=list(x)
                for e,s in zip(inc,new): y[e]=s
                j=idx.get(tuple(y))
                if j is None: continue
                tot=0j
                for t in S:
                    a=sg(t)*G.d(t)
                    for (e1,e2,el) in loc:
                        js=(t,y[e1],x[e1],x[el],x[e2],y[e2]); a*=1j**(-int(round(2*sum(js))))*G.rw(*js)
                        if a==0: break
                    tot+=a
                if abs(tot)>1e-14:
                    rows.append(i);cols.append(j);vals.append((tot*np.prod([np.sqrt(complex(sg(x[e])*G.d(x[e])))*np.sqrt(complex(sg(y[e])*G.d(y[e]))) for e in inc])/G.D2).real)
        Ps.append(sps.csr_matrix((vals,(rows,cols)),shape=(N,N)))
    return N,Ps
for (k,Lx,Ly) in eval(sys.argv[1]):
    t0=time.time(); N,Ps=ops(k,Lx,Ly)
    idem=max(abs(P@P-P).max() for P in Ps); sym=max(abs(P-P.T).max() for P in Ps)
    comm=max(abs(A@B-B@A).max() for A in Ps for B in Ps)
    Q=sps.identity(N,format='csr')
    for P in Ps: Q=Q@P
    print(f"k={k} {Lx}x{Ly}: N={N} |P^2-P|={idem:.1e} |P-P^T|={sym:.1e} |[Pv,Pw]|={comm:.1e} Tr(prod P_v)={Q.diagonal().sum():.8f} target={(k+1)**2} ranks P_v0={np.trace(Ps[0].toarray()) if N<6000 else 'n/a':.3f} ({time.time()-t0:.0f}s)",flush=True)
    if N<=1100:
        H=sum(np.eye(N)-P.toarray() for P in Ps); ev=np.round(np.linalg.eigvalsh(H),8); u,c=np.unique(ev,return_counts=True)
        print("   H levels:",dict(zip(u.tolist(),c.tolist())),flush=True)

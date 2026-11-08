"""Spike S-02: local TV vertex projectors ('tent' amplitudes) on the triangulated Lx x Ly torus.
Checks: each P_v symmetric idempotent; [P_v,P_w]=0; Tr(prod P_v) = (k+1)^2; spectrum of H=sum(1-P_v) is integer.
Lattice: vertices (x,y); edges h:(x,y)-(x+1,y), v:(x,y)-(x,y+1), d:(x,y)-(x+1,y+1); triangles
  [(x,y),(x+1,y),(x+1,y+1)] and [(x,y),(x,y+1),(x+1,y+1)]."""
import numpy as np, itertools, sys, time
sys.path.insert(0,'.')
from spike_tv_cylinder_projector import setup
def lattice(Lx,Ly):
    E={};
    for x in range(Lx):
        for y in range(Ly):
            for t in 'hvd': E[(x,y,t)]=len(E)
    V=lambda x,y:(x%Lx,y%Ly)
    edges=[]  # (id, v1, v2)
    for (x,y,t),i in E.items():
        a=(x,y); b={'h':V(x+1,y),'v':V(x,y+1),'d':V(x+1,y+1)}[t]; edges.append((i,a,b))
    tris=[]
    for x in range(Lx):
        for y in range(Ly):
            tris.append(( (x,y),V(x+1,y),V(x+1,y+1), E[(x,y,'h')], E[(V(x+1,y)[0],V(x+1,y)[1],'v')], E[(x,y,'d')] ))
            tris.append(( (x,y),V(x,y+1),V(x+1,y+1), E[(x,y,'v')], E[(V(x,y+1)[0],V(x,y+1)[1],'h')], E[(x,y,'d')] ))
    # tri tuple: (p,q,r, e_pq, e_qr, e_pr)
    return len(E),edges,tris
def basis_states(k,ne,tris,spins,adm):
    out=[]; lab=[None]*ne
    last={}
    for t in tris: last.setdefault(max(t[3:]),[]).append(t)
    def rec(i):
        if i==ne: out.append(tuple(lab)); return
        for s in spins:
            lab[i]=s
            if all(adm(lab[t[3]],lab[t[4]],lab[t[5]]) for t in last.get(i,[])): rec(i+1)
    rec(0); return out
SG=(0,0,0)
def run(k,Lx,Ly):
    spins,adm,qn,w6=setup(k)
    d=lambda j: qn(2*j+1); D2=sum(d(j)**2 for j in spins)
    ne,edges,tris=lattice(Lx,Ly)
    B=basis_states(k,ne,tris,spins,adm); idx={s:i for i,s in enumerate(B)}; N=len(B)
    verts=sorted({e[1] for e in edges}|{e[2] for e in edges})
    Ps=[]
    for v in verts:
        star=[t for t in tris if v in t[:3]]
        inc=sorted({e[0] for e in edges if v in (e[1],e[2])})
        # for each star triangle: the two edges at v and the link edge
        loc=[]
        for (p,q,r,epq,eqr,epr) in star:
            ed={frozenset((p,q)):epq,frozenset((q,r)):eqr,frozenset((p,r)):epr}
            others=[u for u in (p,q,r) if u!=v]
            # edges at v: need the specific edge ids (multi-edges possible) -> use triangle's own edge ids
            ev=[eid for pair,eid in [((p,q),epq),((q,r),eqr),((p,r),epr)] if v in pair]
            el=[eid for pair,eid in [((p,q),epq),((q,r),eqr),((p,r),epr)] if v not in pair][0]
            loc.append((ev[0],ev[1],el))
        P=np.zeros((N,N))
        for i,x in enumerate(B):
            for news in itertools.product(spins,repeat=len(inc)):
                y=list(x)
                for e,s in zip(inc,news): y[e]=s
                y=tuple(y)
                if y not in idx: continue
                tot=0.0
                for t in spins:
                    amp=d(t)*(-1)**int(round(SG[0]*2*t))
                    for (e1,e2,el) in loc:
                        amp*=w6(t,y[e1],x[e1],x[el],x[e2],y[e2])*(-1)**int(round(SG[2]*(t+y[e1]+x[e1]+x[el]+x[e2]+y[e2])))   # [v,v',u1,u2]: 01=t,12=s'1,02=s1,23=l,03=s2,13=s'2
                        if amp==0: break
                    tot+=amp
                w=np.prod([np.sqrt(d(x[e])*d(y[e])) for e in inc])
                P[i,idx[y]]=tot*w/D2*(-1)**int(round(SG[1]*sum(x[e]+y[e] for e in inc)))
        Ps.append(P)
    return N,Ps
import os
if __name__!="__main__": CASES=[]
else: CASES=eval(os.environ.get("CASES","[(1,3,3),(2,2,2)]"))
SG=eval(os.environ.get("SG","(0,0,0)"))
for (k,Lx,Ly) in CASES:
    t0=time.time(); N,Ps=run(k,Lx,Ly)
    idem=max(np.abs(P@P-P).max() for P in Ps); sym=max(np.abs(P-P.T).max() for P in Ps)
    comm=max(np.abs(A@B-B@A).max() for A in Ps for B in Ps)
    Q=np.eye(N)
    for P in Ps: Q=Q@P
    H=sum(np.eye(N)-P for P in Ps); ev=np.linalg.eigvalsh(H)
    vals,cnt=np.unique(np.round(ev,8),return_counts=True)
    spec=dict(zip(vals.tolist(),cnt.tolist())) if len(vals)<15 else f"{len(vals)} distinct values"
    pe=np.round(np.linalg.eigvalsh(Ps[0]),6); print("P_v0 eigenvalues distinct:",np.unique(pe)[:8])
    print(f"k={k} {Lx}x{Ly}: N={N} |P^2-P|={idem:.1e} |P-P^T|={sym:.1e} |[Pv,Pw]|={comm:.1e} Tr(prod P)={np.trace(Q):.6f} target={(k+1)**2} spectrum(H)={spec} ({time.time()-t0:.0f}s)")

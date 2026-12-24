"""Independent combinatorial check of Lemma 2/3 hypotheses and the cohomological step, own staircase faces."""
import sys, itertools, numpy as np
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from stair import lattice, tmin
def faces_of(tris,nV,nE):
    X=lambda e:e; Y=lambda e:nE+e; T=lambda v:2*nE+v; D=lambda e:2*nE+nV+e
    F={}   # key -> (edge triple, multiplicity)
    def add(key,edges,boundary=False):
        F.setdefault(key,[tuple(sorted(edges)),0]); 
        assert F[key][0]==tuple(sorted(edges)),(key,F[key],edges)
        F[key][1]+=1
    for ti,(p,q,r,e01,e12,e02) in enumerate(tris):
        # tet1 [0,1,2,2']
        add(('bot',ti),(X(e01),X(e12),X(e02))); add(('mid1',ti),(X(e01),D(e12),D(e02)))
        add(('vA',e02),(X(e02),T(r),D(e02))); add(('vA',e12),(X(e12),T(r),D(e12)))
        # tet2 [0,1,1',2']
        add(('vA',e01),(X(e01),T(q),D(e01))); add(('mid1',ti),(X(e01),D(e12),D(e02)))
        add(('mid2',ti),(D(e01),Y(e12),D(e02))); add(('vB',e12),(T(q),Y(e12),D(e12)))
        # tet3 [0,0',1',2']
        add(('vB',e01),(T(p),Y(e01),D(e01))); add(('vB',e02),(T(p),Y(e02),D(e02)))
        add(('mid2',ti),(D(e01),Y(e12),D(e02))); add(('top',ti),(Y(e01),Y(e12),Y(e02)))
    return F
def gf2_nullspace(M):
    M=M.copy()%2; r=0; piv=[]
    rows,cols=M.shape
    for c in range(cols):
        p=None
        for i in range(r,rows):
            if M[i,c]: p=i;break
        if p is None: continue
        M[[r,p]]=M[[p,r]]
        for i in range(rows):
            if i!=r and M[i,c]: M[i]^=M[r]
        piv.append(c); r+=1
        if r==rows: break
    free=[c for c in range(cols) if c not in piv]
    ns=[]
    for f in free:
        v=np.zeros(cols,dtype=int); v[f]=1
        for i,c in enumerate(piv):
            if M[i,f]: v[c]=1
        ns.append(v)
    return ns
def analyse(name,tris,nV,nE):
    F=faces_of(tris,nV,nE)
    # each tet contributes each of its faces once: boundary faces multiplicity counted 3x because 'add' called per tet... recount
    # Recount multiplicities properly: each key called once per containing tet (bot/top once; others twice) -> fine as coded
    nedges=2*nE+nV+nE
    inter=set(range(2*nE,nedges))
    mult={k:v[1] for k,v in F.items()}
    ok_mult=all(mult[k]==(1 if k[0] in('bot','top') else 2) for k in mult)
    interior_faces=[v[0] for k,v in F.items() if k[0] not in ('bot','top')]
    phi=np.zeros(nedges,dtype=int)
    for f in interior_faces:
        for e in f: phi[e]+=1
    psi=phi+2*np.array([e in inter for e in range(nedges)])
    deg=[0]*nV
    for (p,q,r,*_) in tris:
        for v in (p,q,r): deg[v]+=1
    roles={}
    for (p,q,r,a1,a2,a3) in tris:
        for e,l in ((a1,0),(a2,0),(a3,1)): roles.setdefault(e,set()).add(l)
    a=all(d%2==0 for d in deg); b=all(len(s)==1 for s in roles.values())
    psi_even=all(psi[e]%2==0 for e in inter); s_int=int(sum(psi[e] for e in inter))
    # cocycles vanishing on boundary: unknown z on all edges, z=0 on boundary
    allf=[v[0] for v in F.values()]
    M=np.array([[1 if e in f else 0 for e in range(nedges)] for f in allf],dtype=int)
    # restrict columns to interior
    ns=gf2_nullspace(M[:,sorted(inter)])
    chis=[]
    for z in ns:
        zfull=np.zeros(nedges,dtype=int); zfull[sorted(inter)]=z
        chis.append(int(sum(psi[e]*zfull[e] for e in range(nedges)))%4)
    F_=len(tris)
    print(f"{name}: faces mult ok={ok_mult} (a)={a} (b)={b} psi even on interior={psi_even} sum_int psi={s_int} (=14F={14*F_}) mod4={s_int%4}; dim Z^1(M,dM;Z2)={len(ns)} chi(lift z) mod4={chis}")
    return a,b,psi_even,s_int%4,len(ns),chis
tm=tmin(); analyse('T_min',*tm)
for Lx in range(1,6):
    for Ly in range(1,6):
        analyse(f'T_{Lx}x{Ly}',*lattice(Lx,Ly))

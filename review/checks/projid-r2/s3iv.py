"""(1) S^3 = boundary of the 4-simplex: which conventions does it discriminate?  (2) Proposition IV with own tent balls vs the
repository's vertex_projectors (object under test).  (3) simpliciality of the staircase for more L."""
import numpy as np, itertools, math
from own import *
from tvtorus.lattice import torus_lattice, admissible_basis
from tvtorus.projectors import vertex_projectors, _vertex_star

for k in (1,2,3):
    Qk=Q(k); n=np.arange(k+1)
    tets=[[frozenset(e) for e in ((a,b),(b,c),(a,c),(c,d),(a,d),(b,d))] for a,b,c,d in itertools.combinations(range(5),4)]
    E=[frozenset(p) for p in itertools.combinations(range(5),2)]
    vpr=np.where(n%2==1,1j,1)*np.sqrt(Qk.d); vdg=(1j)**n*np.sqrt(Qk.d)
    six=Qk.six; idx=np.indices(six.shape)
    Gpr=six*np.sqrt(Qk.d[idx[2]]*Qk.d[idx[5]])*(-1.0)**((idx[0]+idx[1]+idx[3]+idx[4])//2)/(vpr[idx[2]]*vpr[idx[5]])
    out=[]
    for name,TAB in (("tau",Qk.tau),("principalG",Gpr),("plain6j",six)):
        for wn,w in (("signed",(-1.0)**n*Qk.d),("positive",Qk.d)):
            val=contract(tets,TAB,{e:w for e in E},[])/Qk.D2**5
            out.append(f"{name}/{wn}={complex(val).real:.6f}{'' if abs(complex(val).imag)<1e-10 else '+%.3fi'%complex(val).imag}")
    print("S3 k",k,"target",f"{1/Qk.D2:.6f}",out)

def ball(T,v,k,Qk,x):
    """(5.1)*D^n/prod v_l as dict y->value, from (E1) directly (own code)."""
    loc=[]
    for p,q,r,pq,qr,pr in T.triangles:
        if v==p: loc.append((pq,pr,qr))
        elif v==q: loc.append((pq,qr,pr))
        elif v==r: loc.append((pr,qr,pq))
    inc=sorted({e for a,b,_ in loc for e in (a,b)})
    n=np.arange(k+1); vv=(1j)**n*np.sqrt(Qk.d); res={}
    for yv in itertools.product(range(k+1),repeat=len(inc)):
        y=dict(zip(inc,yv)); tot=0
        for t in range(k+1):
            a=(-1)**t*Qk.d[t]
            for e1,e2,el in loc:
                # [v,v',u1,u2]: {t y1 x1; xl x2 y2}
                a*=Qk.tau[t,y[e1],x[e1],x[el],x[e2],y[e2]]
                if a==0: break
            tot+=a
        w=np.prod([vv[x[e]]*vv[y[e]] for e in inc])
        full=list(x)
        for e in inc: full[e]=y[e]
        res[tuple(full)]=tot*w/Qk.D2
    return res,inc

rng=np.random.default_rng(7)
for (Lx,Ly,k,ns) in ((2,2,1,528),(2,2,2,40),(2,3,1,30),(3,3,1,40),(3,4,1,10),(2,2,3,8)):
    T=torus_lattice(Lx,Ly); Qk=Q(k); B=admissible_basis(T,k); ix={b:i for i,b in enumerate(B)}
    Ps=vertex_projectors(T,k,basis=B)
    E=np.array([(-1)**sum(e//2 for e in x) for x in B])
    rows=range(len(B)) if ns>=len(B) else rng.choice(len(B),ns,replace=False)
    worst=ctrl=0; nonadm=0
    for v in range(T.n_vertices):
        P=Ps[v].tocsr()
        for i in rows:
            res,inc=ball(T,v,k,Qk,B[i]); row=P.getrow(i).toarray().ravel()
            Z=np.zeros(len(B),complex)
            for y,val in res.items():
                if y in ix: Z[ix[y]]=val
                else: nonadm=max(nonadm,abs(val))
            worst=max(worst,np.abs(row-E[i]*E*Z).max()); ctrl=max(ctrl,np.abs(row-Z).max())
    print(f"PropIV T_{Lx}x{Ly} k={k} N={len(B)} rows={len(rows)}: max|P_v-E Z_v E|={worst:.1e}  control without E={ctrl:.3f}  nonadmissible y amp={nonadm:.1e}")

def simp(Lx,Ly):
    T=torus_lattice(Lx,Ly); tets=[]
    for p,q,r,*_ in T.triangles:
        tets+=[((p,0),(q,0),(r,0),(r,1)),((p,0),(q,0),(q,1),(r,1)),((p,0),(p,1),(q,1),(r,1))]
    S=[frozenset(t) for t in tets]; pairs={frozenset(c) for t in S for c in itertools.combinations(t,2)}
    return all(len(t)==4 for t in S) and len(set(S))==len(S) and len(pairs)==3*T.n_edges+T.n_vertices
bad=[(a,b) for a in range(1,9) for b in range(1,9) if simp(a,b)!=(min(a,b)>=3)]
print("staircase simplicial iff min>=3 for 1..8: exceptions",bad)

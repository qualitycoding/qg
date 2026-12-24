"""Independent check of D-004 / Prop II / Prop III.  Own (E1) ball amplitude Z(B_v) with DG branch;
repo's vertex_projectors used ONLY as the object under test (P_v)."""
import sys, itertools, numpy as np
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from qdata import Q
from stair import *
from tvtorus.lattice import torus_lattice, admissible_basis
from tvtorus.projectors import vertex_projectors
def star(tris,v):
    loc=[]; inc=set()
    for (p,q,r,e01,e12,e02) in tris:
        if p==v: loc.append((e01,e02,e12)); inc|={e01,e02}
        elif q==v: loc.append((e01,e12,e02)); inc|={e01,e12}
        elif r==v: loc.append((e12,e02,e01)); inc|={e12,e02}
    return loc,sorted(inc)
def Zball(q,tris,v,B,v_br):
    K=q.k+1; loc,inc=star(tris,v); n=len(loc)
    Gt=np.zeros((K,)*6,dtype=complex)
    for idx in itertools.product(range(K),repeat=6):
        if q.six[idx]!=0: Gt[idx]=q.G(*idx,v_br)
    idx_of={b:i for i,b in enumerate(B)}
    rows=[];cols=[];vals=[]
    for i,x in enumerate(B):
        for yy in itertools.product(range(K),repeat=len(inc)):
            y=list(x)
            for e,s in zip(inc,yy): y[e]=s
            j=idx_of.get(tuple(y))
            if j is None: continue
            tot=0j
            for t in range(K):
                term=v_br[t]**2
                for (e1,e2,el) in loc:
                    # ball tet [v,v',u1,u2]: e01=t, e12=y_e1, e02=x_e1, e23=x_l, e03=x_e2, e13=y_e2
                    term*=Gt[t,y[e1],x[e1],x[el],x[e2],y[e2]]
                    if term==0: break
                tot+=term
            wb=1
            for e in inc: wb*=v_br[x[e]]*v_br[y[e]]
            link=1
            for (e1,e2,el) in loc: link*=v_br[x[el]]
            Z=q.D2**(-(n+2)/2)*wb*link*tot          # D^{-(n+2)} with D=sqrt(D2)
            Z*= q.D**n/link                         # DG (4.25) prefactor D^n / prod v_l
            rows.append(i);cols.append(j);vals.append(Z)
    N=len(B)
    M=np.zeros((N,N),dtype=complex)
    for r,c,z in zip(rows,cols,vals): M[r,c]=z
    return M
def run(Lx,Ly,k):
    T=torus_lattice(Lx,Ly); tris=[tuple(t) for t in T.triangles]; nV=T.n_vertices; nE=T.n_edges
    q=Q(k); B=[tuple(b) for b in admissible_basis(T,k)]
    Zs=[Zball(q,tris,v,B,q.v_dg) for v in range(nV)]
    Ps=[p.toarray() for p in vertex_projectors(T,k,basis=B)]
    # Prop II: P_v = eps eps * Z_v
    worst=0
    for v in range(nV):
        loc,inc=star(tris,v)
        eps=np.array([(-1)**sum(x[e]//2 for e in inc) for x in B])
        worst=max(worst,np.abs(Ps[v]-eps[:,None]*Zs[v]*eps[None,:]).max())
    # control: no eps gauge
    ctrl=max(np.abs(Ps[v]-Zs[v]).max() for v in range(nV))
    A=amplitudes(q,tris,nV,nE,'dg',B) if k==1 else np.zeros((len(B),len(B)))
    prod=np.eye(len(B),dtype=complex)
    for Z in Zs: prod=prod@Z
    prodrev=np.eye(len(B),dtype=complex)
    for Z in Zs[::-1]: prodrev=prodrev@Z
    idem=max(np.abs(Z@Z-Z).max() for Z in Zs)
    comm=max(np.abs(Zs[a]@Zs[b]-Zs[b]@Zs[a]).max() for a in range(nV) for b in range(a))
    Pi=np.eye(len(B))
    for P in Ps: Pi=Pi@P
    print(f"[A computed only for k=1] T_{Lx}x{Ly} k={k} N={len(B)}: max|P_v-eps Z_v eps|={worst:.1e} (control without eps: {ctrl:.1e}); Z_v idem={idem:.1e} commute={comm:.1e}; max|prod Z_v - A_stair|={np.abs(prod-A).max():.1e} (reverse order {np.abs(prodrev-A).max():.1e}); trace A={np.trace(A).real:.6f}; trace prod Z={np.trace(prod).real:.6f}; trace prod P_v (repo, principal)={np.trace(Pi):.6f}; max||Pi|-|A||={np.abs(np.abs(Pi)-np.abs(A)).max():.1e}",flush=True)
    return A,Pi
if __name__=='__main__':
    run(2,2,1); run(2,2,2)

"""Round-3 check of the AMBIENT counterexample. Own q-6j (Racah), own D-003 sum written from plan/DECISIONS.md D-003,
own TV state sum (E1 weights: v_j=(-1)^j sqrt(d_j), G=i^{-sum n}6j). No repository code is imported."""
import itertools, math
import numpy as np

def make(k):
    q = lambda n: math.sin(n*math.pi/(k+2))/math.sin(math.pi/(k+2))
    fac = [1.0]
    for n in range(1, 4*k+4): fac.append(fac[-1]*q(n))
    def adm(a,b,c): return (a+b+c)%2==0 and abs(a-b)<=c<=a+b and a+b+c<=2*k
    def delta(a,b,c):
        return math.sqrt(fac[(a+b-c)//2]*fac[(a-b+c)//2]*fac[(-a+b+c)//2]/fac[(a+b+c)//2+1])
    def six(a,b,e,d,c,f):   # {a b e; d c f}
        tr=[(a,b,e),(a,c,f),(d,b,f),(d,c,e)]
        if not all(adm(*t) for t in tr): return 0.0
        al=[sum(t)//2 for t in tr]
        be=[(a+b+d+c)//2,(a+e+d+f)//2,(b+e+c+f)//2]
        s=0.0
        for z in range(max(al),min(be)+1):
            if z+1 >= k+2: continue        # [k+2]! = 0
            den=1.0
            for x in al: den*=fac[z-x]
            for x in be: den*=fac[x-z]
            s+=(-1)**z*fac[z+1]/den
        p=1.0
        for t in tr: p*=delta(*t)
        return p*s
    return q, adm, six

def run(tris, V, E, k, tv=False):
    q, adm, six = make(k)
    L = range(k+1)
    d = np.array([q(n+1) for n in L]); D2 = float((d**2).sum())
    basis=[x for x in itertools.product(L,repeat=E) if all(adm(x[a],x[b],x[c]) for *_,a,b,c in tris)]
    N=len(basis); P=np.zeros((N,N),dtype=complex)
    T6 = np.zeros((k+1,)*6, dtype=complex)
    for n in itertools.product(L,repeat=6):
        T6[n] = six(*n)*((1j)**(-sum(n)) if tv else 1)
    w = np.array([(-1)**n*d[n] for n in L]) if tv else d
    letters="abcdefghijklmnopqrstuvwxyz"
    t_ix=letters[:V]; dl=letters[V:V+E]
    for i,x in enumerate(basis):
        for j,y in enumerate(basis):
            ops=[];subs=[]
            def tet(*args):   # each arg: int (fixed boundary label) or index letter
                idx=tuple(slice(None) if isinstance(a,str) else a for a in args)
                ops.append(T6[idx]); subs.append("".join(a for a in args if isinstance(a,str)))
            for p,qq,r,e01,e12,e02 in tris:
                tet(x[e01],x[e12],x[e02], t_ix[r], dl[e02], dl[e12])
                tet(x[e01], t_ix[qq], dl[e01], y[e12], dl[e02], dl[e12])
                tet(t_ix[p], y[e01], dl[e01], y[e12], dl[e02], y[e02])
            for c in t_ix+dl: ops.append(w); subs.append(c)
            val=np.einsum(",".join(subs)+"->",*ops,optimize="greedy")
            if tv:
                v=lambda n:(1j)**n*math.sqrt(d[n])
                bw=np.prod([v(n) for n in x])*np.prod([v(n) for n in y])
            else:
                bw=math.sqrt(np.prod([d[n] for n in x])*np.prod([d[n] for n in y]))
            P[i,j]=val*bw/D2**V
    assert np.abs(P.imag).max()<1e-10
    return basis, P.real

def stats(P):
    return dict(N=len(P), sym=float(np.abs(P-P.T).max()), idem=float(np.abs(P@P-P).max()), tr=float(P.trace()),
                rank=int((np.linalg.svd(P,compute_uv=False)>1e-8).sum()))

a,b,c,dd,e,f=range(6)
split=[(0,0,1,a,e,dd),(0,0,1,b,f,e),(0,0,1,c,f,dd),(0,0,0,b,a,c)]
tmin=[(0,0,0,0,1,2),(0,0,0,1,0,2)]
# T_2x1 per NOTATION
def lattice(Lx,Ly):
    vid=lambda x,y:(x%Lx)*Ly+y%Ly
    eid=lambda x,y,t:3*vid(x,y)+t
    out=[]
    for x in range(Lx):
        for y in range(Ly):
            out.append((vid(x,y),vid(x+1,y),vid(x+1,y+1),eid(x,y,0),eid(x+1,y,1),eid(x,y,2)))
            out.append((vid(x,y),vid(x,y+1),vid(x+1,y+1),eid(x,y,1),eid(x,y+1,0),eid(x,y,2)))
    return out
for name,tris,V,E in (("split",split,2,6),("T_2x1",lattice(2,1),2,6),("T_min",tmin,1,3)):
    for k in (1,2):
        basis,P=run(tris,V,E,k)
        _,A=run(tris,V,E,k,tv=True)
        print(name,k,"D003",stats(P))
        print(name,k,"TV-E1",stats(A), "max||A|-|P||=%.3f"%np.abs(np.abs(A)-np.abs(P)).max())
        if name=="split":
            import sys; sys.path.insert(0,sys.argv[1])
            from tvtorus.lattice import Triangulation
            from tvtorus.projectors import cylinder_projector
            T=Triangulation("s",2,tuple((i,0,1 if i>2 else 0) for i in range(6)),tuple(tris))
            R=cylinder_projector(T,k,assume_symmetric=False)
            print("   max|own - repo cylinder_projector| = %.1e"%np.abs(R-P).max())

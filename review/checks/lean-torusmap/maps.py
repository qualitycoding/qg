# Independent check: the Lean maps (re-transcribed from TorusTriangulation/LatticeTriangulation.lean)
# against src/tvtorus/lattice.py. Only torus_lattice / minimal_torus are taken from the repo.
import sys, itertools
sys.path.insert(0, sys.argv[1])
from tvtorus.lattice import torus_lattice, minimal_torus

def bdry(Lx,Ly,t,i):               # Lean bdry: (base, step)
    x,y = t//2//Ly, t//2%Ly
    if t%2==0: off,s = [((0,0),(1,0)),((1,0),(0,1)),((1,1),(-1,-1))][i]
    else:      off,s = [((0,0),(1,1)),((1,1),(-1,0)),((0,1),(0,-1))][i]
    return (((x+off[0])%Lx,(y+off[1])%Ly), s)
def rev(Lx,Ly,seg):
    (b,s)=seg; return (((b[0]+s[0])%Lx,(b[1]+s[1])%Ly),(-s[0],-s[1]))
def lean_lattice(Lx,Ly):
    D=[(t,i) for t in range(2*Lx*Ly) for i in range(3)]
    sig={}
    for d in D:
        m=[e for e in D if bdry(Lx,Ly,*e)==rev(Lx,Ly,bdry(Lx,Ly,*d))]
        assert len(m)==1; sig[d]=m[0]
    return 2*Lx*Ly, sig
lean_Tmin=(2,{(t,i):((t+1)%2,i) for t in range(2) for i in range(3)})

def py_map(T):
    """Orientation and gluing from the Python tables alone (Delta data: boundary = e_pq + e_qr - e_pr)."""
    F=T.n_triangles
    occ={}
    for t,(p,q,r,a,b,c) in enumerate(T.triangles):
        for e,s,(u,v) in ((a,1,(p,q)),(b,1,(q,r)),(c,-1,(p,r))):
            assert T.edges[e][1:]==(u,v), "slot direction"
            occ.setdefault(e,[]).append((t,s))
    assert all(len(occ.get(e,[]))==2 for e in range(T.n_edges))
    sols=[]
    for eps in itertools.product((1,-1),repeat=F-1) if F<=20 else []:
        eps=(1,)+eps
        if all(sum(eps[t]*s for t,s in occ[e])==0 for e in occ): sols.append(eps)
    if F>20:   # propagate
        eps={0:1}; todo=[0]
        while todo:
            t0=todo.pop()
            for e,l in occ.items():
                (t1,s1),(t2,s2)=l
                for a,sa,b,sb in ((t1,s1,t2,s2),(t2,s2,t1,s1)):
                    if a==t0:
                        w=-eps[a]*sa*sb
                        if b not in eps: eps[b]=w; todo.append(b)
                        else: assert eps[b]==w
        sols=[tuple(eps[t] for t in range(F))]
    assert len(sols)==1, "orientable+connected"
    eps=sols[0]
    sides={t:((a,b,c) if eps[t]==1 else (c,b,a)) for t,(p,q,r,a,b,c) in enumerate(T.triangles)}
    where={}
    for t,s in sides.items():
        for i,e in enumerate(s): where.setdefault(e,[]).append((t,i))
    sig={}
    for l in where.values():
        sig[l[0]]=l[1]; sig[l[1]]=l[0]
    return F,sig

def orbits(D,gens):
    seen=set(); n=0
    for d in D:
        if d in seen: continue
        n+=1; st=[d]; seen.add(d)
        while st:
            x=st.pop()
            for g in gens:
                y=g(x)
                if y not in seen: seen.add(y); st.append(y)
    return n
def rho(d): return (d[0],(d[1]+1)%3)
def vef(m):
    F,s=m; D=list(s)
    assert all(s[s[d]]==d and s[d]!=d for d in D)
    V=orbits(D,[lambda d:rho(s[d])]); E=orbits(D,[s.__getitem__])
    assert orbits(D,[rho,s.__getitem__])==1
    return V,E,F,V-E+F
def iso(m1,m2):
    F1,s1=m1; F2,s2=m2
    if F1!=F2: return False
    for img in s2:
        f={(0,0):img}; st=[(0,0)]; ok=True
        while st and ok:
            d=st.pop()
            for g1,g2 in ((rho,rho),(s1.__getitem__,s2.__getitem__)):
                a,b=g1(d),g2(f[d])
                if a not in f: f[a]=b; st.append(a)
                elif f[a]!=b: ok=False;break
        if ok and len(set(f.values()))==len(s2): return True
    return False

for Lx in range(1,7):
    for Ly in range(1,7):
        T=torus_lattice(Lx,Ly); L=lean_lattice(Lx,Ly); P=py_map(T)
        v=vef(P)
        assert v==(Lx*Ly,3*Lx*Ly,2*Lx*Ly,0)==vef(L)
        assert L[1]==P[1], (Lx,Ly,"gluing differs")   # identical darts, not only isomorphic
print("1<=Lx,Ly<=6: Python-table map == Lean latSigma map dart for dart; V,E,F,chi=(LxLy,3LxLy,2LxLy,0); connected, orientable")
Tm=py_map(minimal_torus())
print("T_min python vef",vef(Tm),"Lean Tmin vef",vef(lean_Tmin))
print("iso(py T_min, Lean Tmin)",iso(Tm,lean_Tmin),"| iso(Lean Tmin, latSigma 1 1)",iso(lean_Tmin,lean_lattice(1,1)))
# negative control: glue triangle 0 side i to triangle 1 side -i  (must not be a torus)
bad=(2,{(t,i):((t+1)%2,(-i)%3) for t in range(2) for i in range(3)})
print("control (reflected gluing) vef",vef(bad),"iso",iso(bad,lean_Tmin))

# Does Lean's DeltaCompatible see a wrong corner order on T_{1x1}?
def delta(tris,edges):
    E=set(edges)
    return all((a,p,q) in E and (b,q,r) in E and (c,p,r) in E for p,q,r,a,b,c in tris)
for Lx,Ly in ((1,1),(2,2),(3,2)):
    T=torus_lattice(Lx,Ly); n=0; tot=0
    for perm in itertools.permutations(range(3)):
        p,q,r,a,b,c=T.triangles[0]
        vs=(p,q,r); es={frozenset((0,1)):a,frozenset((1,2)):b,frozenset((0,2)):c}
        ne=tuple(es[frozenset((perm[i],perm[j]))] for i,j in ((0,1),(1,2),(0,2)))
        tri=tuple(vs[i] for i in perm)+ne
        if perm!=(0,1,2):
            tot+=1; n+=delta((tri,)+T.triangles[1:],T.edges)
    print(f"DeltaCompatible accepts {n}/{tot} wrong corner orders of triangle 0 on T_{Lx}x{Ly}")
# cyclic order: all edges of T_{1x1} reassigned
T=torus_lattice(1,1)
print("T_1x1 table with triangle 0 = directed 3-cycle (not a Delta simplex) accepted:",
      delta(((0,0,0,0,1,2),(0,0,0,0,1,2)),T.edges))

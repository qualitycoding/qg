"""Own evaluator (round-2 review of PROJID). Own q-6j (Racah formula), own E1 state sum by einsum.
From the repository only tvtorus.lattice (combinatorial data) is used here."""
import numpy as np, math, itertools

class Q:
    def __init__(s,k):
        s.k=k; s.n=k+1; th=math.pi/(k+2)
        s.qi=lambda m: math.sin(m*th)/math.sin(th)
        s.d=np.array([s.qi(m+1) for m in range(s.n)]); s.D2=float((s.d**2).sum())
        T=np.zeros((s.n,)*6)
        for a in np.ndindex(*T.shape): T[a]=s.sixj(*a)
        s.six=T
        g=np.indices(T.shape).sum(axis=0)
        s.tau=T*np.array([1,-1j,-1,1j])[g%4]
    def fac(s,m):
        r=1.0
        for i in range(1,m+1): r*=s.qi(i)
        return r
    def adm(s,a,b,c): return (a+b+c)%2==0 and abs(a-b)<=c<=a+b and a+b+c<=2*s.k
    def tri(s,a,b,c):
        return math.sqrt(s.fac((a+b-c)//2)*s.fac((a-b+c)//2)*s.fac((-a+b+c)//2)/s.fac((a+b+c)//2+1))
    def sixj(s,a,b,e,c,d,f):
        # {a b e; c d f}: triads abe, cde, adf, bcf
        tr=[(a,b,e),(c,d,e),(a,d,f),(b,c,f)]
        if not all(s.adm(*t) for t in tr): return 0.0
        lo=[sum(t)//2 for t in tr]; hi=[(a+b+c+d)//2,(a+e+c+f)//2,(b+e+d+f)//2]
        tot=0.0
        for z in range(max(lo),min(hi)+1):
            den=1.0
            for l in lo: den*=s.fac(z-l)
            for h in hi: den*=s.fac(h-z)
            tot+=(-1)**z*s.fac(z+1)/den
        p=1.0
        for t in tr: p*=s.tri(*t)
        return p*tot

def stair_tets(tris):
    tets=[]
    for p,q,r,pq,qr,pr in tris:
        x=lambda e:('x',e); y=lambda e:('y',e); t=lambda v:('t',v); d=lambda e:('d',e)
        # slot order e01 e12 e02 e23 e03 e13
        tets.append([x(pq),x(qr),x(pr),t(r),d(pr),d(qr)])
        tets.append([x(pq),t(q),d(pq),y(qr),d(pr),d(qr)])
        tets.append([t(p),y(pq),d(pq),y(qr),d(pr),y(pr)])
    return tets

def contract(tets, TAB, weights, out):
    """sum over all labels not in `out` of prod TAB[tet] * prod weights[edge]."""
    keys=[]
    for t in tets:
        for e in t:
            if e not in keys: keys.append(e)
    num={e:i for i,e in enumerate(keys)}
    args=[]
    for t in tets: args += [TAB,[num[e] for e in t]]
    for e,w in weights.items(): args += [w,[num[e]]]
    args.append([num[e] for e in out])
    return np.einsum(*args,optimize=('greedy',2**26))

def basis(tris,E,Qk):
    return [x for x in itertools.product(range(Qk.n),repeat=E) if all(Qk.adm(x[a],x[b],x[c]) for *_,a,b,c in tris)]

def cylinder(tris,V,E,Qk,TAB,intw,bw):
    """A[x,y] = D^-2V prod bw[x] bw[y] * sum prod intw prod TAB, on the admissible basis."""
    tets=stair_tets(tris)
    w={('t',v):intw for v in range(V)}; w.update({('d',e):intw for e in range(E)})
    out=[('x',e) for e in range(E)]+[('y',e) for e in range(E)]
    Z=contract(tets,TAB,w,out)
    B=basis(tris,E,Qk)
    Z=Z.reshape(Qk.n**E,Qk.n**E)
    idx=[int(np.ravel_multi_index(x,(Qk.n,)*E)) for x in B]
    W=np.array([np.prod([bw[m] for m in x]) for x in B])
    return Z[np.ix_(idx,idx)]*np.outer(W,W)/Qk.D2**V, B

def both(tris,V,E,Qk):
    n=np.arange(Qk.n)
    v=(1j)**n*np.sqrt(Qk.d)
    A,B=cylinder(tris,V,E,Qk,Qk.tau,v**2,v)
    P,_=cylinder(tris,V,E,Qk,Qk.six,Qk.d,np.sqrt(Qk.d))
    return A,P,B

def rp2():
    # octahedron / antipodes; vertex classes 0<1<2, faces = sign triples mod overall sign
    AB={1:0,-1:1}; BC={1:2,-1:3}; AC={1:4,-1:5}
    return [(0,1,2,AB[a*b],BC[b*c],AC[a*c]) for a,b,c in [(1,1,1),(1,1,-1),(1,-1,1),(-1,1,1)]],3,6

"""Independent Temperley-Lieb network evaluator (reviewer's own code; uses no repo code).
Field: F_p (exact) or complex floats.  A state is {matching: coeff}; a matching is a frozenset of 2-element
frozensets of port names."""
import random
from functools import lru_cache

class Fp:
    def __init__(s,p): s.p=p
    def n(s,x): return x % s.p
    def add(s,a,b): return (a+b)%s.p
    def mul(s,a,b): return a*b%s.p
    def neg(s,a): return -a%s.p
    def inv(s,a):
        assert a%s.p; return pow(a,-1,s.p)
    def pw(s,a,e): return pow(a,e,s.p)
    def zero(s,a): return a%s.p==0
    def eq(s,a,b): return (a-b)%s.p==0
class Cx:
    def n(s,x): return complex(x)
    def add(s,a,b): return a+b
    def mul(s,a,b): return a*b
    def neg(s,a): return -a
    def inv(s,a): return 1/a
    def pw(s,a,e): return a**e
    def zero(s,a): return abs(a)<1e-13
    def eq(s,a,b): return abs(a-b)<1e-8*max(1,abs(a),abs(b))

def isprime(n):
    if n<2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%q==0: return n==q
    d,s=n-1,0
    while d%2==0: d//=2; s+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
def prime_root(order, start=10**15):
    p=start - start%order + 1
    while not isprime(p): p+=order
    fac=[q for q in range(2,order+1) if order%q==0 and all(q%r for r in range(2,q))]
    g=2
    while True:
        z=pow(g,(p-1)//order,p)
        if all(pow(z,order//q,p)!=1 for q in fac): return p,z
        g+=1

class TL:
    def __init__(s,F,A):
        s.F=F; s.A=F.n(A); s.q=F.mul(s.A,s.A)
        a2=s.q; ia2=F.inv(a2)
        s.delta=F.neg(F.add(a2,ia2))
        s._den=F.add(a2,F.neg(ia2))
        s.pj={}
    def qi(s,n):
        F=s.F; return F.mul(F.add(F.pw(s.q,n),F.neg(F.pw(F.inv(s.q),n))),F.inv(s._den))
    def fact(s,n):
        r=s.F.n(1)
        for m in range(1,n+1): r=s.F.mul(r,s.qi(m))
        return r
    def Delta(s,n): return s.F.mul(s.F.n((-1)**n), s.qi(n+1))
    # glue a matching (dict) along pairs; return (new matching, loops)
    @staticmethod
    def glue(m, pairs):
        g={}
        for a,b in pairs: g[a]=b; g[b]=a
        out={}; seen=set()
        for x in m:
            if x in g or x in seen: continue
            y=m[x]; seen.add(x); seen.add(y)
            while y in g:
                z=g[y]; seen.add(z); y=m[z]; seen.add(y)
            out[x]=y; out[y]=x
        loops=0
        for x in m:
            if x in seen: continue
            loops+=1
            y=x
            while y not in seen:
                seen.add(y); z=m[y]; seen.add(z); y=g[z]
        return out,loops
    def contract(s,X,Y,pairs):
        F=s.F; res={}; dl={}
        for mx,cx in X.items():
            for my,cy in Y.items():
                m=dict(mx); m.update(my)
                out,l=s.glue(dict(m),pairs)
                c=F.mul(cx,cy)
                if l:
                    if l not in dl: dl[l]=F.pw(s.delta,l)
                    c=F.mul(c,dl[l])
                k=frozenset(out.items())
                res[k]=F.add(res.get(k,F.n(0)),c)
        return res
    # Jones-Wenzl on 2n cyclic points: bottom j = j, top j = 2n-1-j
    def jw(s,n):
        if n in s.pj: return s.pj[n]
        F=s.F
        if n==0: r={(): F.n(1)}
        elif n==1: r={((0,1),(1,0)): F.n(1)}
        else:
            f=s.jw(n-1); m=n-1
            # f_{m} x 1 on n strands
            fx={}
            for mt,c in f.items():
                ren=lambda i: i if i<m else 2*n-1-(2*m-1-i)
                d={ren(a):ren(b) for a,b in mt}
                d[m]=2*n-1-m; d[2*n-1-m]=m
                fx[tuple(sorted(d.items()))]=c
            # U on strands m-1,m
            U={}
            for j in range(n):
                if j not in (m-1,m): U[j]=2*n-1-j; U[2*n-1-j]=j
            U[m-1]=m; U[m]=m-1; U[2*n-1-(m-1)]=2*n-1-m; U[2*n-1-m]=2*n-1-(m-1)
            U={tuple(sorted(U.items())):F.n(1)}
            def comp(X,Y):  # Y on top of X
                Xr={frozenset((('x',a),('x',b)) for a,b in mt):c for mt,c in X.items()}
                Yr={frozenset((('y',a),('y',b)) for a,b in mt):c for mt,c in Y.items()}
                Z=s.contract(Xr,Yr,[(('x',2*n-1-j),('y',j)) for j in range(n)])
                out={}
                for mt,c in Z.items():
                    ren=lambda t: t[1]
                    out[tuple(sorted((ren(a),ren(b)) for a,b in mt))]=c
                return out
            W=comp(comp(fx,U),fx)
            coef=F.neg(F.mul(s.Delta(m-1),F.inv(s.Delta(m))))
            r=dict(fx)
            for mt,c in W.items(): r[mt]=F.add(r.get(mt,F.n(0)),F.mul(coef,c))
            r={k:v for k,v in r.items() if not F.zero(v)}
        s.pj[n]=r; return r
    # vertex disc: clusters of a,b,c points in ccw order; port names (v,e,i)
    def vertex(s,v,cl):
        (e1,a),(e2,b),(e3,c)=cl
        assert (a+b+c)%2==0 and a<=b+c and b<=a+c and c<=a+b
        x=(a+b-c)//2; y=(b+c-a)//2; z=(c+a-b)//2
        m={}
        def J(p,q): m[p]=q; m[q]=p
        for t in range(x): J((v,e1,a-1-t),(v,e2,t))
        for t in range(y): J((v,e2,b-1-t),(v,e3,t))
        for t in range(z): J((v,e3,c-1-t),(v,e1,t))
        return {frozenset(m.items()):s.F.n(1)}
    # closed trivalent network: verts {name: [edge,edge,edge] ccw}, lab {edge: n}
    def network(s,verts,lab,proj=True):
        ends={}
        for v,es in verts.items():
            for e in es: ends.setdefault(e,[]).append(v)
        state={frozenset():s.F.n(1)}; placed=set(); done=set()
        for v,es in verts.items():
            V=s.vertex(v,[(e,lab[e]) for e in es])
            state=s.contract(state,V,[]); placed.add(v)
            for e in es:
                u,w=ends[e]
                if e in done or u not in placed or w not in placed: continue
                n=lab[e]; done.add(e)
                P={}
                for mt,c in (s.jw(n).items() if proj else []):
                    P[frozenset((('p',a),('p',b)) for a,b in mt)]=c
                pairs=[((u,e,t),('p',n-1-t)) for t in range(n)]+[((w,e,n-1-t),('p',n+t)) for t in range(n)]
                state=s.contract(state,P,pairs)
        assert len(done)==len(ends)
        return state.get(frozenset(),s.F.n(0))

def adm(a,b,c): return (a+b+c)%2==0 and abs(a-b)<=c<=a+b

def faces_count(verts):
    """Euler-characteristic check of the rotation system (ccw)."""
    ends={}
    for v,es in verts.items():
        for e in es: ends.setdefault(e,[]).append(v)
    darts=[(v,e) for v,es in verts.items() for e in es]; seen=set(); f=0
    for d in darts:
        if d in seen: continue
        f+=1
        while d not in seen:
            seen.add(d); v,e=d
            w=[x for x in ends[e] if x!=v][0]
            es=verts[w]; d=(w,es[(es.index(e)+1)%3])
    return f
THETA={'u':['a','b','c'],'v':['a','c','b']}
# G{a b i; c d j}: vertices (d,j,a),(j,c,b),(i,c,d),(a,b,i) ccw
TET={'Z':['d','j','a'],'W':['j','c','b'],'X':['i','c','d'],'Y':['a','b','i']}
TETM={k:v[::-1] for k,v in TET.items()}
assert faces_count(TET)==4 and faces_count(TETM)==4 and faces_count(THETA)==3

def F2(T,a,b,c):
    F=T.F; s=(a+b+c)//2
    num=F.mul(F.n((-1)**s),T.fact(s+1))
    for x in (a,b,c): num=F.mul(num,T.fact(s-x))
    den=F.n(1)
    for x in (a,b,c): den=F.mul(den,T.fact(x))
    return F.mul(num,F.inv(den))
def F3(T,a,b,c,d,i,j):
    F=T.F
    tr=[(a,b,i),(i,c,d),(b,c,j),(a,d,j)]
    al=[sum(t)//2 for t in tr]
    S=a+b+c+d+i+j
    bs=[(S-x-y)//2 for x,y in ((a,c),(b,d),(i,j))]
    I=F.n(1)
    for B in bs:
        for x in al: I=F.mul(I,T.fact(B-x))
    E=F.n(1)
    for e in (a,b,c,d,i,j): E=F.mul(E,T.fact(e))
    tot=F.n(0)
    for z in range(max(al),min(bs)+1):
        num=F.mul(F.n((-1)**z),T.fact(z+1))
        if F.zero(num): continue
        den=F.n(1)
        for x in al: den=F.mul(den,T.fact(z-x))
        for B in bs: den=F.mul(den,T.fact(B-z))
        tot=F.add(tot,F.mul(num,F.inv(den)))
    return F.mul(F.mul(I,F.inv(E)),tot)

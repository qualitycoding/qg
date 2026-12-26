# own Temperley-Lieb code (no repository imports). Exact in Q(zeta_{4r}), A = zeta^j.
import itertools, json, sys, functools
import numpy as np
from flint import fmpq_poly, fmpq, fmpz_poly

class K:
    def __init__(s,r,j):
        s.r=r; s.mod=fmpq_poly(fmpz_poly.cyclotomic(4*r))
        x=fmpq_poly([0,1]); s.A=(x**(j%(4*r)))%s.mod; s.Ai=(x**((-j)%(4*r)))%s.mod
        s.one=fmpq_poly([1]); s.zero=fmpq_poly([0])
        s.d=(-(s.A*s.A)-(s.Ai*s.Ai))%s.mod
    def mul(s,a,b): return (a*b)%s.mod
    def inv(s,a):
        g,u,v=a.xgcd(s.mod); assert g==1; return u%s.mod
    def pw(s,e):
        base=s.A if e>=0 else s.Ai; out=s.one
        for _ in range(abs(e)): out=s.mul(out,base)
        return out
    def qint(s,n):  # [n] = (A^{2n}-A^{-2n})/(A^2-A^{-2})
        return s.mul(s.pw(2*n)-s.pw(-2*n), s.inv((s.pw(2)-s.pw(-2))%s.mod))

# morphism: (m,n,{partner tuple: coeff}); points 0..m-1 bottom, m..m+n-1 top
def ident(F,n): return (n,n,{tuple([i+n for i in range(n)]+list(range(n))):F.one})
def add(F,x,y,c=None):
    d=dict(x[2])
    for k,v in y[2].items():
        v=v if c is None else F.mul(c,v)
        d[k]=d.get(k,F.zero)+v
    return (x[0],x[1],{k:v for k,v in d.items() if v!=F.zero})
@functools.lru_cache(maxsize=None)
def comp_diag(m,n,k,f,g):
    # f: m->n, g: n->k ; returns matching m->k and loop count
    res=[None]*(m+k); seen=[False]*n
    def walk(side,p):
        while True:
            if side=='f':
                q=f[p]
                if q<m: return q
                i=q-m; seen[i]=True; side='g'; p=i
            else:
                q=g[p]
                if q>=n: return m+(q-n)
                i=q; seen[i]=True; side='f'; p=m+i
    for a in range(m+k):
        if res[a] is None:
            b=walk('f',a) if a<m else walk('g',n+(a-m))
            res[a]=b; res[b]=a
    loops=0
    for i in range(n):
        if not seen[i]:
            loops+=1; j=i
            while not seen[j]:
                seen[j]=True; j2=f[m+j]-m; seen[j2]=True; j=g[j2]
    return tuple(res),loops
def comp(F,g,f):
    assert f[1]==g[0]
    m,n,k=f[0],f[1],g[1]; out={}
    dp=[F.one]
    for _ in range(n): dp.append(F.mul(dp[-1],F.d))
    for df,a in f[2].items():
        for dg,b in g[2].items():
            r,l=comp_diag(m,n,k,df,dg)
            out[r]=out.get(r,F.zero)+a*b*dp[l]
    return (m,k,{key:v%F.mod for key,v in out.items() if v%F.mod!=F.zero})
def tens(F,f,g):
    m,n,p,q=f[0],f[1],g[0],g[1]; out={}
    mf=lambda x: x if x<m else x+p
    mg=lambda x: m+x if x<p else m+n+x
    for df,a in f[2].items():
        for dg,b in g[2].items():
            r=[None]*(m+p+n+q)
            for i,j in enumerate(df): r[mf(i)]=mf(j)
            for i,j in enumerate(dg): r[mg(i)]=mg(j)
            out[tuple(r)]=F.mul(a,b)
    return (m+p,n+q,out)
def trace(F,f):
    n=f[0]; tot=F.zero
    for d,a in f[2].items():
        seen=set(); l=0
        for s in range(2*n):
            if s not in seen:
                l+=1; x=s
                while x not in seen:
                    seen.add(x); y=d[x]; seen.add(y); x=y+n if y<n else y-n
        v=a
        for _ in range(l): v=F.mul(v,F.d)
        tot+=v
    return tot
def U(F,n,i):  # cup-cap on strands i,i+1
    d=list(ident(F,n)[2].keys())[0]; d=list(d)
    d[i]=i+1; d[i+1]=i; d[n+i]=n+i+1; d[n+i+1]=n+i
    return (n,n,{tuple(d):F.one})
def sigma(F,n,i):
    I=ident(F,n); u=U(F,n,i)
    return add(F,(n,n,{k:F.A for k in I[2]}),(n,n,{k:F.Ai for k in u[2]}))
JW={}
def jw(F,n):
    key=(id(F),n)
    if key in JW: return JW[key]
    if n<=1: out=ident(F,n)
    else:
        m=n-1; g=tens(F,jw(F,m),ident(F,1))
        D=lambda t: (F.qint(t+1) if t%2==0 else (-F.qint(t+1)))%F.mod
        coef=F.mul(D(m-1),F.inv(D(m)))
        out=add(F,g,comp(F,g,comp(F,U(F,n,n-2),g)),(-coef)%F.mod)
    JW[key]=out; return out
def braid_word(m,n):  # generators moving the left block of m past the right block of n
    return [i+t for i in range(m-1,-1,-1) for t in range(n)]
def hopf(F,m,n,word_sign=None):
    N=m+n
    x=tens(F,jw(F,m),jw(F,n))
    for i in braid_word(m,n)+braid_word(n,m):
        x=comp(F,sigma(F,N,i),x)
    return trace(F,x)
def vertex(F,a,b,c):  # Y: c -> a x b
    i=(a+b-c)//2; ac=a-i; bc=b-i
    # c bottom points; top a then b
    d=[None]*(c+a+b)
    def pair(x,y): d[x]=y; d[y]=x
    for t in range(ac): pair(t,c+t)
    for t in range(bc): pair(ac+t,c+a+i+t)
    for t in range(i): pair(c+ac+t,c+a+i-1-t)
    D=(c,a+b,{tuple(d):F.one})
    return comp(F,tens(F,jw(F,a),jw(F,b)),comp(F,D,jw(F,c)))

out={}
# 1. Hopf link, exact at the root of unity
res=[]
for k in (1,2,3,4):
    r=k+2
    for j in (1,1+2*r):   # both square roots of q
        F=K(r,j); JW.clear()
        lim=k
        for m in range(lim+1):
            for n in range(lim+1):
                v=hopf(F,m,n)
                want=F.qint((m+1)*(n+1)); want=want if (m+n)%2==0 else (-want)%F.mod
                res.append(v==want)
                if (m+n)%2==1 and want!=F.zero: assert v!=(-want)%F.mod   # control: sign matters
        print('hopf k',k,'j',j,all(res),len(res),flush=True)
out['hopf_exact']=[sum(res),len(res)]
# boundary label k+1 and other primitive roots
res=[]
for k,j in ((2,3),(2,5),(3,3),(3,7)):
    r=k+2; F=K(r,j); JW.clear()
    for m in range(k+2):
        for n in range(min(k+2,8-m+1)):
            v=hopf(F,m,n); w=F.qint((m+1)*(n+1)); w=w if (m+n)%2==0 else (-w)%F.mod
            res.append(v==w)
out['hopf_labels_to_kplus1_other_A']=[sum(res),len(res)]; print(out,flush=True)
# 2. half-twist: c_{m,n} Y = delta Y
res=[];ctrl=[]
for k in (2,3,4):
    r=k+2; F=K(r,1); JW.clear()
    for a in range(k+1):
        for b in range(k+1):
            for c in range(abs(a-b),min(a+b,2*k-a-b)+1,2):
                y=vertex(F,a,b,c); x=y
                for i in braid_word(a,b): x=comp(F,sigma(F,a+b,i),x)
                i=(b+c-a)//2; j=(a+c-b)//2; kk=(a+b-c)//2
                e=i*j-kk*(i+j+kk+2)
                z=vertex(F,b,a,c)
                def sc(cf): return {d:F.mul(cf,v) for d,v in z[2].items()}
                pos=F.pw(e); pos=pos if kk%2==0 else (-pos)%F.mod
                neg=F.pw(-e); neg=neg if kk%2==0 else (-neg)%F.mod
                res.append(x[2]==sc(pos)); ctrl.append(x[2]==sc(neg))
out['halftwist']=[sum(res),len(res),'conjugate_matches',sum(ctrl)]; print(out,flush=True)
json.dump(out,open(__file__.replace('check.py','check.json'),'w'))

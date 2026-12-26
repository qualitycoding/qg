import numpy as np, cmath, json, functools
def matchings(N):
    def rec(pts):
        if not pts: yield []; return
        a=pts[0]
        for i in range(1,len(pts),2):
            for x in rec(pts[1:i]):
                for y in rec(pts[i+1:]): yield [(a,pts[i])]+x+y
    yield from rec(list(range(N)))
@functools.lru_cache(None)
def basis(m,n):  # boundary order: bottom left->right, then top right->left
    if (m+n)%2: return ()
    pos=list(range(m))+[m+n-1-i for i in range(n)]
    out=[]
    for M in matchings(m+n):
        d=[None]*(m+n)
        for a,b in M:
            x,y=pos[a],pos[b]; d[x]=y; d[y]=x
        out.append(tuple(d))
    return tuple(out)
import functools
src=open(__file__.replace('lemN.py','check.py')).read()
s=src[src.index('@functools.lru_cache(maxsize=None)\ndef comp_diag'):src.index('def comp(F,g,f)')]
exec(s)
def loops(n,d):
    seen=set(); l=0
    for s in range(2*n):
        if s not in seen:
            l+=1; x=s
            while x not in seen:
                seen.add(x); y=d[x]; seen.add(y); x=y+n if y<n else y-n
    return l
def gram(m,n,dl):
    Bf=basis(m,n); Bg=basis(n,m); G=np.zeros((len(Bg),len(Bf)),complex)
    for i,g in enumerate(Bg):
        for j,f in enumerate(Bf):
            r,l=comp_diag(m,n,m,f,g); G[i,j]=dl**(l+loops(m,r))
    return G
def null(G):
    u,s,vh=np.linalg.svd(G); rk=int((s>1e-8*max(1,s[0])).sum()); return vh[rk:].conj().T, rk
def tensmat(m,n,side):  # f -> f x 1 or 1 x f
    Bf=basis(m,n); Bt=basis(m+1,n+1); idx={d:i for i,d in enumerate(Bt)}
    T=np.zeros((len(Bt),len(Bf)))
    for j,f in enumerate(Bf):
        r=[None]*(m+n+2)
        off=(lambda x: x if x<m else x+1) if side=='R' else (lambda x: x+1 if x<m else x+2)
        for i,v in enumerate(f): r[off(i)]=off(v)
        a,b=(m,m+1+n) if side=='R' else (0,m+1)
        r[a]=b; r[b]=a
        T[idx[tuple(r)],j]=1
    return T
def fusion(m,k):
    v=[0]*(k+1); v[0]=1
    for _ in range(m):
        w=[0]*(k+1)
        for c in range(k+1):
            for d in (c-1,c+1):
                if 0<=d<=k: w[d]+=v[c]
        v=w
    return v
res={'dim':[], 'tensor':[], 'compose':[]}
for k in (1,2,3):
    dl=-2*np.cos(np.pi/(k+2))
    for m in range(0,9):
        for n in range(0,9):
            if (m+n)%2 or m+n>10: continue
            Z,rk=null(gram(m,n,dl))
            res['dim'].append(rk==sum(a*b for a,b in zip(fusion(m,k),fusion(n,k))))
            if Z.shape[1]==0: continue
            if m+n<=8:
                G2=gram(m+1,n+1,dl)
                for side in 'LR':
                    res['tensor'].append(float(np.abs(G2@tensmat(m,n,side)@Z).max())<1e-7)
            for p in range(n%2,7,2):  # compose with a: n->p
                if m+p>10: continue
                Bm=basis(m,p); idx={d:i for i,d in enumerate(Bm)}; G3=gram(m,p,dl)
                for a in basis(n,p):
                    C=np.zeros((len(Bm),len(basis(m,n))),complex)
                    for j,f in enumerate(basis(m,n)):
                        r,l=comp_diag(m,n,p,f,a); C[idx[r],j]+=dl**l
                    res['compose'].append(float(np.abs(G3@C@Z).max())<1e-7)
    print(k,{a:(sum(b),len(b)) for a,b in res.items()},flush=True)
# control: generic delta has no negligibles, so fusion dims at k=2 must fail
res['control_generic_matches_k2']=sum(null(gram(m,m,2.7))[1]==sum(a*a for a in fusion(m,2)) for m in (3,4,5))
json.dump({a:(b if isinstance(b,int) else [sum(b),len(b)]) for a,b in res.items()},open(__file__.replace('lemN.py','lemN.json'),'w'))
print(open(__file__.replace('lemN.py','lemN.json')).read())

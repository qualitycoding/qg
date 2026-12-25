import sys,random,itertools,time
from tl import *
t0=time.time()
def labs(a,b,c,d,i,j): return dict(a=a,b=b,c=c,d=d,i=i,j=j)
def tets(N,level=None):
    for a,b,c,d,i,j in itertools.product(range(N+1),repeat=6):
        tr=[(a,b,i),(i,c,d),(b,c,j),(a,d,j)]
        if all(adm(*t) and (level is None or sum(t)<=2*level) for t in tr): yield a,b,c,d,i,j
mode=sys.argv[1]; N=int(sys.argv[2])
if mode=='generic':
    random.seed(1)
    p,_=prime_root(4)
    T=TL(Fp(p),random.randrange(2,p))
    for n in range(N+2):
        f=T.jw(n)
    nth=0
    for a,b,c in itertools.product(range(N+1),repeat=3):
        if not adm(a,b,c): continue
        v=T.network(THETA,dict(a=a,b=b,c=c)); assert v==F2(T,a,b,c),(a,b,c,v,F2(T,a,b,c)); nth+=1
    print('theta generic A, labels <=',N,':',nth,'ok',flush=True)
    M=int(sys.argv[3]); n=0; bad_neg=0
    for t in tets(M):
        v=T.network(TET,labs(*t)); assert v==F3(T,*t),(t,v,F3(T,*t)); n+=1
        if n%7==0: assert T.network(TETM,labs(*t))==v
    print('tet generic A, labels <=',M,':',n,'ok',time.time()-t0,flush=True)
    # random larger labels
    pool=list(tets(N)); random.shuffle(pool)
    n=0; t1=time.time()
    big=[t for t in pool if max(t)==N]
    for t in big:
        v=T.network(TET,labs(*t)); assert v==F3(T,*t),(t,); n+=1
        if time.time()-t1>float(sys.argv[4]): break
    print('tet generic A, random sample with max label',N,':',n,'of',len(big),'ok',flush=True)
else:
    for k in range(1,N+1):
        r=k+2
        p,z=prime_root(4*r)
        roots=[m for m in range(1,4*r) if pow(z,2*m,p)==pow(z,2,p)]  # A^2 = q
        for m in roots:
            T=TL(Fp(p),pow(z,m,p))
            assert T.Delta(k+1)==0 and all(T.Delta(n) for n in range(k+1))
            nth=0; nz=0
            for a,b,c in itertools.product(range(k+1),repeat=3):
                if not adm(a,b,c): continue
                v=T.network(THETA,dict(a=a,b=b,c=c)); assert v==F2(T,a,b,c)
                assert (v!=0)==(a+b+c<=2*k); nth+=1; nz+=(v==0)
            n=0
            if k<=int(sys.argv[3]):
                for t in tets(k,k):
                    assert T.network(TET,labs(*t))==F3(T,*t),(k,t); n+=1
            else:
                pool=list(tets(k,k)); random.seed(k); random.shuffle(pool)
                pool.sort(key=lambda t:-sum(t)//3); t1=time.time()
                for t in pool:
                    assert T.network(TET,labs(*t))==F3(T,*t),(k,t); n+=1
                    if time.time()-t1>float(sys.argv[4]): break
            print(f'k={k} A=z^{m} (order 4r): theta {nth} ok ({nz} zero, exactly s>k); tet {n} ok',round(time.time()-t0),flush=True)

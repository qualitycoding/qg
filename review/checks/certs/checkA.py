"""Independent check of M-007 for k=2,3 (and k=4): own mpmath q-6j (Racah formula written afresh), own staircase loops
(transcribed from the formula quoted in M-007 s.2 / projectors._cylinder_minimal -- the only reused 'definition'),
R_ij = P_ij/(bw_i bw_j) recognised in K=Q(c) by PSLQ, then EXACT checks in K with sympy rationals."""
import itertools, sys
import mpmath as mp
import sympy as sp
mp.mp.dps = 120

def run(k, negcontrol=False):
    m = k+2
    c = 2*mp.cos(mp.pi/m)
    qi = lambda n: mp.sin(n*mp.pi/m)/mp.sin(mp.pi/m)
    qf = lambda n: mp.fprod([qi(i) for i in range(1, n+1)]) if n>0 else mp.mpf(1)
    adm = lambda a,b,cc: abs(a-b)<=cc<=a+b and (a+b+cc)%2==0 and a+b+cc<=2*k
    def d2(A,B,C): return qf((A+B-C)//2)*qf((A-B+C)//2)*qf((-A+B+C)//2)/qf((A+B+C)//2+1)
    cache={}
    def sixj(j1,j2,j3,j4,j5,j6):
        key=(j1,j2,j3,j4,j5,j6)
        if key in cache: return cache[key]
        T=[(j1,j2,j3),(j1,j5,j6),(j4,j2,j6),(j4,j5,j3)]
        if not all(adm(*t) for t in T): cache[key]=mp.mpf(0); return cache[key]
        pre=mp.sqrt(mp.fprod([d2(*t) for t in T]))
        a=[sum(t)//2 for t in T]
        b=[(j1+j2+j4+j5)//2,(j2+j3+j5+j6)//2,(j1+j3+j4+j6)//2]
        s=mp.mpf(0)
        for z in range(max(a),min(b)+1):
            den=mp.fprod([qf(z-ai) for ai in a])*mp.fprod([qf(bi-z) for bi in b])
            s+=(-1)**z*qf(z+1)/den
        cache[key]=pre*s; return cache[key]
    L=range(k+1)
    basis=[(a,b,cc) for a in L for b in L for cc in L if adm(a,b,cc)]
    N=len(basis)
    dim=lambda n: qi(n+1)
    D2=sum(dim(n)**2 for n in L)
    P=mp.zeros(N,N)
    for i,x in enumerate(basis):
        for j,y in enumerate(basis):
            tot=mp.mpf(0)
            for t in L:
                for dd in itertools.product(L,repeat=3):
                    w=dim(t)*dim(dd[0])*dim(dd[1])*dim(dd[2]); prod=mp.mpf(1)
                    for (e01,e12,e02) in ((0,1,2),(1,0,2)):
                        D01,D12,D02=dd[e01],dd[e12],dd[e02]
                        prod*=sixj(x[e01],x[e12],x[e02],t,D02,D12)
                        prod*=sixj(t,y[e01],D01,y[e12],D02,y[e02])
                        prod*=sixj(x[e01],t,D01,y[e12],D02,D12)
                        if prod==0: break
                    tot+=w*prod
            P[i,j]=tot/D2*mp.sqrt(dim(x[0])*dim(x[1])*dim(x[2])*dim(y[0])*dim(y[1])*dim(y[2]))
    PP=P*P-P
    print(f"k={k} N={N} max|P^2-P|={mp.nstr(max(abs(v) for v in PP),3)} max|P-P^T|={mp.nstr(max(abs(v) for v in (P-P.T)),3)} tr={mp.nstr(sum(P[i,i] for i in range(N)),20)}")
    # R and PSLQ in K
    bw=[mp.sqrt(dim(x[0])*dim(x[1])*dim(x[2])) for x in basis]
    x=sp.symbols('x')
    minp={2:x**2-2,3:x**2-x-1,4:x**2-3}[k]
    deg=2
    def torat(r):
        rel=mp.pslq([r,mp.mpf(1),c],maxcoeff=10**9,maxsteps=10**6,tol=mp.mpf(10)**-80)
        assert rel and rel[0]!=0,(r,rel)
        return sp.Rational(-rel[1],rel[0])+sp.Rational(-rel[2],rel[0])*x
    Rm=sp.zeros(N,N)
    for i in range(N):
        for j in range(N):
            r=P[i,j]/(bw[i]*bw[j])
            Rm[i,j]=0 if abs(r)<mp.mpf(10)**-80 else torat(r)
    def red(e): return sp.rem(sp.Poly(sp.expand(e),x,domain='QQ'),sp.Poly(minp,x,domain='QQ')).as_expr()
    W=[red(sp.Rational(1)*0+ (sp.sin(1) if False else 1)) for _ in range(0)]
    # dim in K: [n+1] via recurrence
    qq=[0,1]
    for n in range(1,k+3): qq.append(red(x*qq[n]-qq[n-1]))
    W=[red(qq[a+1]*qq[b+1]*qq[cc+1]) for (a,b,cc) in basis]
    if negcontrol: Rm[0,0]=Rm[0,0]+1
    sym=all(red(Rm[i,j]-Rm[j,i])==0 for i in range(N) for j in range(N))
    RW=sp.Matrix(N,N,lambda i,j: red(Rm[i,j]*W[j]))
    RWR=sp.Matrix(N,N,lambda i,j: red(sum(RW[i,l]*Rm[l,j] for l in range(N))))
    idem=all(red(RWR[i,j]-Rm[i,j])==0 for i in range(N) for j in range(N))
    tr=red(sum(RW[i,i] for i in range(N)))
    print(f"  exact in K: R=R^T {sym}; RWR=R {idem}; tr(RW)={tr} (expect {(k+1)**2}); negcontrol={negcontrol}")
for k in (2,3,4):
    run(k); 
run(2,True); run(3,True)

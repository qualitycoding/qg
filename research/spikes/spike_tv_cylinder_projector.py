"""Spike S-01: TV projector on the one-vertex torus via state sum on T^2 x I (staircase Delta-complex).
Tests whether P = Z_TV(T^2 x I) is a symmetric idempotent with Tr P = (k+1)^2, for several sign conventions.
Also contrasts with the paper's single-6j operator."""
import numpy as np, itertools, sys
def setup(k):
    th=np.pi/(k+2)
    qn=lambda n: np.sin(n*th)/np.sin(th)
    fact=[1.0]
    for n in range(1,3*k+10): fact.append(fact[-1]*qn(n))
    spins=[i/2 for i in range(k+1)]
    def adm(a,b,c): return abs(a-b)<=c<=a+b and a+b+c<=k and abs((a+b+c)-round(a+b+c))<1e-9
    def F(n): n=int(round(n)); return fact[n] if n>=0 else None
    def dl(a,b,c): return np.sqrt(F(a+b-c)*F(a-b+c)*F(-a+b+c)/F(a+b+c+1))
    cache={}
    def w6(j1,j2,j3,j4,j5,j6):
        key=(j1,j2,j3,j4,j5,j6)
        if key in cache: return cache[key]
        tr=[(j1,j2,j3),(j1,j5,j6),(j4,j2,j6),(j4,j5,j3)]
        if not all(adm(*t) for t in tr): cache[key]=0.0; return 0.0
        a=[sum(t) for t in tr]; b=[j1+j2+j4+j5,j2+j3+j5+j6,j1+j3+j4+j6]
        s=0.0
        for z in range(int(round(max(a))),int(round(min(b)))+1):
            den=np.prod([F(z-x) for x in a])*np.prod([F(y-z) for y in b])
            s+=(-1)**z*F(z+1)/den
        v=np.prod([dl(*t) for t in tr])*s; cache[key]=v; return v
    return spins,adm,qn,w6
def tet(w6,e):  # e: dict of edge labels for tetrahedron [0,1,2,3] keys '01','12','02','23','03','13'
    return w6(e['01'],e['12'],e['02'],e['23'],e['03'],e['13'])
def projector(k, dim_sign=False, tet_sign=False):
    spins,adm,qn,w6=setup(k)
    d=lambda j: ((-1)**int(round(2*j)) if dim_sign else 1)*qn(2*j+1)
    D2=sum(qn(2*j+1)**2 for j in spins)
    basis=[(a,b,c) for a in spins for b in spins for c in spins if adm(a,b,c)]
    idx={s:i for i,s in enumerate(basis)}
    N=len(basis); P=np.zeros((N,N))
    # torus Delta-complex: triangle U: 01=a,12=b,02=c ; triangle L: 01=b,12=a,02=c
    tris=[('a','b','c'),('b','a','c')]
    def T(e):
        v=tet(w6,e)
        if tet_sign: v*=(-1)**int(round(sum(e.values())))
        return v
    for (xa,xb,xc) in basis:
        X={'a':xa,'b':xb,'c':xc}
        for (ya,yb,yc) in basis:
            Y={'a':ya,'b':yb,'c':yc}
            tot=0.0
            for t in spins:
                for da,db,dc in itertools.product(spins,repeat=3):
                    Dg={'a':da,'b':db,'c':dc}
                    amp=d(t)*d(da)*d(db)*d(dc)
                    for (e01,e12,e02) in tris:
                        T1={'01':X[e01],'12':X[e12],'02':X[e02],'23':t,'03':Dg[e02],'13':Dg[e12]}          # [0,1,2,2']
                        T2={'01':X[e01],'12':t,'02':Dg[e01],'23':Y[e12],'03':Dg[e02],'13':Dg[e12]}         # [0,1,1',2']
                        T3={'01':t,'12':Y[e01],'02':Dg[e01],'23':Y[e12],'03':Dg[e02],'13':Y[e02]}          # [0,0',1',2']
                        amp*=T(T1)*T(T2)*T(T3)
                        if amp==0: break
                    tot+=amp
            bw=np.sqrt(np.prod([abs(d(v)) for v in (xa,xb,xc,ya,yb,yc)]))
            P[idx[(xa,xb,xc)],idx[(ya,yb,yc)]]=tot*bw/D2
    return basis,P
if __name__=="__main__":
    for k in [1,2,3,4]:
        for ds,ts in [(False,False),(True,False),(False,True),(True,True)]:
            basis,P=projector(k,ds,ts)
            ev=np.linalg.eigvals(P)
            print(f"k={k} dim_sign={ds} tet_sign={ts} N={len(basis)} TrP={np.trace(P):.6f} (k+1)^2={(k+1)**2} |P-P^T|={np.abs(P-P.T).max():.2e} |P^2-P|={np.abs(P@P-P).max():.2e} eig~{np.round(np.sort(ev.real),6)[[0,-1]]}")

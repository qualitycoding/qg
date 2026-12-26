"""tau0 = sum_ij (Delta_i Delta_j / D^2) Tr rho_ij on every basis element, and spectrum of the repository-gauge A."""
import itertools
import numpy as np
from mpmath import sin, pi
import tube_check as tc
for k in range(1,7):
    cap={}
    orig=tc.np.linalg.svd
    def svd(a,**kw):
        cap["R"]=a.copy(); return orig(a,**kw)
    tc.np.linalg.svd=svd; tc.level(k,repo=False); tc.np.linalg.svd=orig
    R=range(k+1)
    adm=lambda a,b,c:(a+b+c)%2==0 and a<=b+c and b<=a+c and c<=a+b and a+b+c<=2*k
    D=[float((-1)**n*sin((n+1)*pi/(k+2))/sin(pi/(k+2))) for n in R]; D2=sum(x*x for x in D)
    basis=[(x,u,a,b) for x,u,a,b in itertools.product(R,repeat=4) if adm(x,a,u) and adm(b,x,u)]
    units=[((i,j),a,a1) for i in R for j in R for a in R if adm(i,j,a) for a1 in R if adm(i,j,a1)]
    lam=np.array([D[i]*D[j]/D2 if a==a1 else 0 for (i,j),a,a1 in units])
    tau0=np.array([1.0 if (x==0 and a==b and u==a) else 0 for x,u,a,b in basis])
    print(k, float(np.abs(lam@cap["R"]-tau0).max()))

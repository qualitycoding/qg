"""TV92 (journal pp. 867-868) conditions (*), (**), (***) typed from the rendered pages, with symbol tau, k<=4."""
import itertools
from tvtorus.qgroup import SU2k
for k in range(1,5):
    G=SU2k(k); R=range(k+1)
    D=[G.dim(n)*(-1)**n for n in R]; D2=sum(d*d for d in D)
    adm=lambda a,b,c:(a+b+c)%2==0 and a<=b+c and b<=a+c and c<=a+b and a+b+c<=2*k
    def S(i,j,c,l,m,n):
        return G.tet_phase(i,j,c,l,m,n)*G.sixj(i,j,c,l,m,n) if all(adm(*t) for t in ((i,j,c),(c,l,m),(m,n,i),(j,l,n))) else None
    e1=0
    for j1,j2,j3,j4,j5,j6 in itertools.product(R,repeat=6):
        if not(adm(j1,j3,j4) and adm(j2,j4,j5) and adm(j1,j3,j6) and adm(j2,j5,j6)): continue
        t=0
        for j in R:
            a=S(j2,j1,j,j3,j5,j4); b=S(j3,j1,j6,j2,j5,j)
            if a is not None and b is not None: t+=D[j]*D[j4]*a*b
        e1=max(e1,abs(t-(j4==j6)))
    e2=0
    for a,b,c,e,f,j1,j2,j3,j23 in itertools.product(R,repeat=9):
        l1=S(j23,a,e,j1,f,b); l2=S(j3,j2,j23,b,f,c)
        if l1 is None or l2 is None: continue
        t=0
        for j in R:
            x=S(j2,a,j,j1,c,b); y=S(j3,j,e,j1,f,c); z=S(j3,j2,j23,a,e,j)
            if None not in (x,y,z): t+=D[j]*x*y*z
        e2=max(e2,abs(t-l1*l2))
    e3=max(abs(sum(D[x]*D[y] for x in R for y in R if adm(j,x,y))/D[j]-D2) for j in R)
    print(k,float(e1),float(e2),float(e3))

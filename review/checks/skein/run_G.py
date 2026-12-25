import sys,itertools,math,cmath,random
import os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../src'))
from tl import *
from tvtorus.qgroup import SU2k
K=int(sys.argv[1])
for k in range(1,K+1):
    r=k+2; G=SU2k(k)
    for A in (cmath.exp(1j*math.pi/(2*r)), -cmath.exp(1j*math.pi/(2*r))):
        T=TL(Cx(),A)
        th={(a,b,c):F2(T,a,b,c) for a,b,c in itertools.product(range(k+1),repeat=3) if adm(a,b,c) and a+b+c<=2*k}
        sq=lambda t,mode: {'ok':1j**(sum(t)//2),'im':(-1j)**(sum(t)//2),'abs':1}[mode]*math.sqrt(abs(th[t]))
        err={'ok':0,'im':0,'abs':0}; pair={'ok':0,'im':0,'abs':0}; signfail=0; mx=0
        for t in th:
            signfail+= abs(th[t].imag)>1e-8 or th[t].real*(-1)**(sum(t)//2)<=0
            for m in pair: pair[m]=max(pair[m],abs(th[t]/sq(t,m)**2-1))
        for a,b,c,d,i,j in itertools.product(range(k+1),repeat=6):
            tr=[(a,b,i),(i,c,d),(b,c,j),(a,d,j)]
            if not all(t in th for t in tr): continue
            tet=F3(T,a,b,c,d,i,j)
            tau=(1j)**(-(a+b+c+d+i+j))*G.sixj(a,b,i,c,d,j)
            for m in err:
                den=1
                for t in tr: den*=sq(t,m)
                err[m]=max(err[m],abs(tet/den-tau))
        print(k,'A=+' if A.real>0 else 'A=-','theta sign bad',signfail,' |G-tau|',{m:float(f'{v:.2g}') for m,v in err.items()},' |pair-1|',{m:float(f'{v:.2g}') for m,v in pair.items()},flush=True)

import sys, itertools
sys.path.insert(0,'.')
from q6j import *
mp.mp.dps=30
for k in (2,3,4,6):
    Qk=Q(k); L=range(k+1); worst=0; cnt=0
    # TV-O
    for a,b,c,dd in itertools.product(L,repeat=4):
        fs=[f for f in L if Qk.adm(a,dd,f) and Qk.adm(c,b,f)]
        for f in fs:
            for g in fs:
                s=sum(Qk.w2(x)*Qk.tau(a,b,x,c,dd,f)*Qk.tau(a,b,x,c,dd,g) for x in L)
                tgt=1/Qk.w2(f) if f==g else 0
                worst=max(worst,abs(s-tgt)); cnt+=1
    print('TV-O k',k,'instances',cnt,'max err',mp.nstr(worst,3))
    # FUS
    D2=Qk.D2(); fe=0
    for r in L:
        s=sum(Qk.w2(t)*Qk.w2(u) for t in L for u in L if Qk.adm(t,u,r))
        fe=max(fe,abs(s-D2*Qk.w2(r)))
    print('FUS k',k,mp.nstr(fe,3))
# BE-R literature form incl. all-admissible tuples, k=3
k=3; Qk=Q(k); L=range(k+1); worst=0;cnt=0;neg=0
for a,b,c,d_,e,f,p,q,r in itertools.product(L,repeat=9):
    pass
    rhs=Qk.sixj(q,p,r,a,e,d_)*Qk.sixj(q,p,r,b,f,c)
    S9=a+b+c+d_+e+f+p+q+r
    lhs=0
    for x in L:
        t=Qk.sixj(a,b,x,c,d_,p)*Qk.sixj(c,d_,x,e,f,q)*Qk.sixj(e,f,x,b,a,r)
        if t!=0: 
            if (S9+x)%2: print('odd exponent!',a,b,c,d_,e,f,p,q,r,x); sys.exit()
            lhs+=(-1)**((S9+x)//2)*Qk.d(x)*t
    if lhs!=0 or rhs!=0:
        cnt+=1; worst=max(worst,abs(lhs-rhs))
print('BE-R k=3: nonzero instances',cnt,'max err',mp.nstr(worst,3))

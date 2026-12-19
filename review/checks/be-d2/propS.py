import itertools
# Proposition S exhaustive: for all 9-tuples with the nine faces admissible: (-1)^r i^{S_L-S_R} = (-1)^{(S9+r)/2}
def run(k):
    adm=lambda a,b,c: abs(a-b)<=c<=a+b and (a+b+c)%2==0 and a+b+c<=2*k
    L=range(k+1); n=0; bad=0
    for ab,ac,bc,ad,bd,cd,ae,be,ce in itertools.product(L,repeat=9):
        if not (adm(ab,ad,bd) and adm(ac,ad,cd) and adm(bc,bd,cd) and adm(ab,ae,be) and adm(ac,ae,ce) and adm(bc,be,ce)): continue
        T=ab+ac+bc;U=ad+bd+cd;V=ae+be+ce;S9=T+U+V
        for r in L:
            if not (adm(r,ad,ae) and adm(r,bd,be) and adm(r,cd,ce)): continue
            SL=2*T+U+V; SR=T+2*U+2*V+3*r
            lhs=(-1)**r*(1j)**((SL-SR)%4)
            assert (S9+r)%2==0
            rhs=(-1)**((S9+r)//2)
            n+=1
            if abs(lhs-rhs)>1e-9: bad+=1
    return n,bad
for k in (1,2,3): print(k, run(k))

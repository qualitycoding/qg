import sys,itertools,math,cmath
import os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../src'))
from tvtorus.qgroup import SU2k
for k in range(1,int(sys.argv[1])+1):
    G0=SU2k(k); R=range(k+1)
    def adm(a,b,c): return (a+b+c)%2==0 and abs(a-b)<=c<=a+b and a+b+c<=2*k
    cache={}
    def G(*t):
        v=cache.get(t)
        if v is None: v=cache[t]=(1j)**(-sum(t))*G0.sixj(*t)
        return v
    s=lambda *t:G0.sixj(*t)
    D=lambda n:(-1)**n*math.sin((n+1)*math.pi/(k+2))/math.sin(math.pi/(k+2))
    m1=m2=m3=0; n=nz=0
    # orthogonality, every (a,b,c,d,j,j')
    orth_adm=0; orth_bad=0
    for a,b,c,d in itertools.product(R,repeat=4):
        for j,jj in itertools.product(R,repeat=2):
            v=sum(D(i)*D(j)*G(a,b,i,c,d,j)*G(a,b,i,c,d,jj) for i in R)
            ex=adm(b,c,j) and adm(a,j,d)
            if ex and adm(b,c,jj) and adm(a,jj,d): orth_adm=max(orth_adm,abs(v-(j==jj)))
            elif j==jj and abs(v-1)>0.5: orth_bad+=1
    # (*) and (BE-R) on every tuple
    for a,b,c,d,e,x,y,p,q in itertools.product(R,repeat=9):
        L=G(a,b,p,y,e,x)*G(p,c,q,d,e,y) if True else 0
        Rr=sum(D(z)*G(b,c,z,d,x,y)*G(a,z,q,d,e,x)*G(a,b,p,c,q,z) for z in R)
        m1=max(m1,abs(L-Rr)); nz+=abs(L)>1e-12; n+=1
    for a,b,p,c,d,e,f,q,r in itertools.product(R,repeat=9):
        S9=a+b+p+c+d+e+f+q+r
        lhs=sum((-1)**((S9+x)//2)*D(x)*(-1)**x*s(a,b,x,c,d,p)*s(c,d,x,e,f,q)*s(e,f,x,b,a,r) for x in R if (S9+x)%2==0)
        rhs=s(q,p,r,a,e,d)*s(q,p,r,b,f,c)
        m2=max(m2,abs(lhs-rhs))
    print(k,'tuples',n,'nonzero lhs',nz,'(*) err',f'{m1:.1e}','(BE-R) err',f'{m2:.1e}','orth(admissible j) err',f'{orth_adm:.1e}','orth failures at inadmissible j=j\'',orth_bad,flush=True)
# (TV-BE) label map: face sets of the five G of (*) equal the five tetrahedra
def fs(t):
    j1,j2,j3,j4,j5,j6=t
    return frozenset(frozenset(f) for f in ((j1,j2,j3),(j1,j5,j6),(j4,j2,j6),(j4,j5,j3)))
def tet(v): return frozenset(frozenset(''.join(sorted(p)) for p in itertools.combinations(f,2)) for f in itertools.combinations(v,3))
a,b,c,d,e,x,y,p,q,z='03 13 14 24 02 23 12 01 04 34'.split()
got=[fs((a,b,p,y,e,x)),fs((p,c,q,d,e,y)),fs((b,c,z,d,x,y)),fs((a,z,q,d,e,x)),fs((a,b,p,c,q,z))]
assert got==[tet('0123'),tet('0124'),tet('1234'),tet('0234'),tet('0134')]; print('TV-BE map ok')
a,b,p,c,d,e,f,q,r,x='03 04 01 14 13 23 24 12 02 34'.split()
got=[fs((a,b,x,c,d,p)),fs((c,d,x,e,f,q)),fs((e,f,x,b,a,r)),fs((q,p,r,a,e,d)),fs((q,p,r,b,f,c))]
assert got==[tet('0134'),tet('1234'),tet('0234'),tet('0123'),tet('0124')]; print('BE-R map ok')

"""Round-2 check of the dated pointer in M-008: DG (3.9b) third relation and (3.9e) with F from (A8), for the
principal root v_j and for DG's v_j = (-1)^j sqrt(d_j), k = 1..6. Own q-6j (mpmath, (A6)); no repository code."""
import itertools
from mpmath import mp, mpf, mpc, sqrt, sin, pi
mp.dps = 40
for k in range(1,7):
    L = range(k+1); th = pi/(k+2)
    q = lambda n: sin(n*th)/sin(th)
    F = [mpf(1)]
    for n in range(1,3*k+4): F.append(F[-1]*q(n))
    def adm(a,b,c): return abs(a-b)<=c<=a+b and (a+b+c)%2==0 and a+b+c<=2*k
    def D(a,b,c): return sqrt(F[(a+b-c)//2]*F[(a-b+c)//2]*F[(-a+b+c)//2]/F[(a+b+c)//2+1])
    cache = {}
    def Fs(i,j,m,kk,l,n):   # F^{ijm}_{kln}, twice-spin labels
        key=(i,j,m,kk,l,n)
        if key not in cache:
            tr=[(i,j,m),(i,l,n),(kk,j,n),(kk,l,m)]
            if not all(adm(*t) for t in tr): cache[key]=mpf(0)
            else:
                a=[sum(t)//2 for t in tr]; b=[(i+j+kk+l)//2,(i+kk+m+n)//2,(j+l+m+n)//2]
                s=0
                for z in range(max(a),min(b)+1):
                    den=1
                    for v in a: den*=F[z-v]
                    for v in b: den*=F[v-z]
                    s+=(-1)**z*F[z+1]/den
                for t in tr: s*=D(*t)
                cache[key]=(-1)**((i+j+kk+l)//2)*sqrt(q(m+1)*q(n+1))*s
        return cache[key]
    good=[t for t in itertools.product(L,repeat=6) if Fs(*t)!=0]
    for name,v in (("principal",[sqrt(mpc((-1)**n*q(n+1))) for n in L]),
                   ("DG",[mpc(0,1)**n*sqrt(q(n+1)) for n in L])):
        bad3=sum(1 for i,j,m,kk,l,n in good
                 if abs(Fs(i,j,m,kk,l,n)-Fs(i,m,j,kk,n,l)*v[m]*v[n]/(v[j]*v[l]))>1e-20)
        # (3.9e): F^{ii0}_{jjk} = v_k/(v_i v_j) delta_ijk
        cases=[(i,j,c) for i,j,c in itertools.product(L,repeat=3) if adm(i,j,c)]
        bade=sum(1 for i,j,c in cases if abs(Fs(i,i,0,j,j,c)-v[c]/(v[i]*v[j]))>1e-20)
        print(f"k={k} {name}: (3.9b)3rd fail {bad3}/{len(good)}; (3.9e) fail {bade}/{len(cases)}")
def comp(p,r): return tuple(p[i] for i in r)
gens=[(1,0,2,4,3,5),(0,2,1,3,5,4),(3,4,2,0,1,5),(3,1,5,0,4,2)]
G={tuple(range(6))}
while True:
    new={comp(g,h) for g in G for h in gens}|G
    if new==G: break
    G=new
print("closure of four column/upper-lower slot permutations:",len(G))

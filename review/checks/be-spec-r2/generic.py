"""Round-2 check at generic v (random point of F_p, p = 2^61-1). Own code, no repository import.
(a) Lemma T on every admissible {abe;cdg}, n>=1, labels <= LMAX, incl. b = 0 and q1 = q3+1.
(b) (C) on random nine-tuples incl. inadmissible middle face and r = 0.
(c) Sears as used in section 4.
(d) which face gives each Q_i - T_j (N3 dispute)."""
import itertools, random
p = 2**61-1
rng = random.Random(7)
v = rng.randrange(2,p); iv = pow(v,p-2,p); dv = pow((v-iv)%p,p-2,p)
inv = lambda x: pow(x,p-2,p)
def q(n): return (pow(v,n,p)-pow(iv,n,p))*dv % p if n>=0 else -q(-n)%p
fc=[1]
for n in range(1,200): fc.append(fc[-1]*q(n)%p)
assert all(fc)
ifc=[inv(x) for x in fc]
def faces(j):
    a,b,c,d,e,f=j; return [(a,b,c),(a,e,f),(d,b,f),(d,e,c)]
def tri(a,b,c): return min(a,b,c)>=0 and abs(a-b)<=c<=a+b and (a+b+c)%2==0
def R(j):
    if not all(tri(*t) for t in faces(j)): return 0
    a,b,c,d,e,f=j
    T=[sum(t)//2 for t in faces(j)]; Q=[(a+b+d+e)//2,(a+c+d+f)//2,(b+c+e+f)//2]
    s=0
    for z in range(max(T),min(Q)+1):
        t=fc[z+1]
        for x in T: t=t*ifc[z-x]%p
        for x in Q: t=t*ifc[x-z]%p
        s += -t if z&1 else t
    return s%p

LMAX=10; n=b0=coin=bad=ctl=0
for a,b,e,c,d,g in itertools.product(range(LMAX+1),repeat=6):
    j=(a,b,e,c,d,g)
    if not all(tri(*t) for t in faces(j)) or (a+d-g)//2<1: continue
    N=(a+d-g)//2; x=(b+e-a)//2; y=(b+g-c)//2; w=(c+g-b)//2; s=(a+b+e)//2
    L=q(N)*q(b+1)*R(j)%p
    R1=R((a-1,b+1,e,c,d,g+1)); R2=R((a-1,b-1,e,c,d,g+1))
    Rr=(q(x+1)*q(y+1)*R1+q(s+1)*q(w+1)*R2)%p
    n+=1; b0+= b==0; coin+= a+c==e+g+2
    bad+= L!=Rr
    ctl+= L!=(q(x+1)*q(y+1)*R1-q(s+1)*q(w+1)*R2)%p
print("Lemma T: n=%d b=0: %d coincident: %d failures=%d control detected=%d"%(n,b0,coin,bad,ctl))

def Dl(a,b,c): return fc[(a+b-c)//2]*fc[(a-b+c)//2]*fc[(b+c-a)//2]*ifc[(a+b+c)//2+1]%p
n=bad=mid=r0=0
M=9
while n<4000:
    a,b,c,d,e,f,P,Q_,r=[rng.randint(0,M) for _ in range(9)]
    if n%3==0: r=0; e=a if n%6==0 else e; f=b if n%6==0 else f
    common=[(a,d,P),(c,b,P),(c,f,Q_),(e,d,Q_),(e,a,r),(b,f,r)]
    if not all(tri(*t) for t in common): continue
    n+=1; r0+= r==0; mid+= not tri(Q_,P,r)
    S9=a+b+P+c+d+e+f+Q_+r
    lhs=0
    for x in range(2*M+1):
        if not(tri(a,b,x) and tri(c,d,x) and tri(e,f,x)): continue
        lhs+=(-1)**((S9+x)//2)*q(x+1)*Dl(a,b,x)*Dl(c,d,x)*Dl(e,f,x)*R((a,b,x,c,d,P))*R((c,d,x,e,f,Q_))*R((e,f,x,b,a,r))
    rhs=Dl(Q_,P,r)*R((Q_,P,r,a,e,d))*R((Q_,P,r,b,f,c)) if tri(Q_,P,r) else 0
    bad+= lhs%p!=rhs%p
print("(C): n=%d r=0: %d middle inadmissible: %d failures=%d"%(n,r0,mid,bad))

def poch(al,n):
    t=1
    for i in range(n): t=t*q(al+i)%p
    return t
def Fs(up,lo,N):
    s=0
    for n in range(N+1):
        t=ifc[n]
        for al in up: t=t*poch(al,n)%p
        for be in lo:
            d=poch(be,n); assert d, (lo,n)
            t=t*inv(d)%p
        s+=t
    return s%p
n=bad=0
for A,B2,B3,M_,m2,m3 in itertools.product(range(5),repeat=6):
    t1=A+m2+m3+B2+B3+M_
    lhsF=Fs([-B2,-B3,-M_,t1+2],[A+1,m2+1,m3+1],min(B2,B3,M_))
    kap=poch(m2+1+B3,B2)*poch(m3+1+B3,B2)*inv(poch(m2+1,B2)*poch(m3+1,B2)%p)%p
    Ft=Fs([-B2,-B3,A+1+M_,A-t1-1],[A+1,-B2-B3-m2,-B2-B3-m3],min(B2,B3))
    n+=1; bad+= lhsF!=kap*Ft%p
print("Sears as used: n=%d failures=%d"%(n,bad))

# N3: express Q_i - T_j and find which face has it as a triangle difference
from fractions import Fraction
J=[0,1,2,3,4,5]
fidx=[(0,1,2),(0,4,5),(3,1,5),(3,4,2)]
def vec(pos,neg):
    r=[0]*6
    for i in pos:r[i]+=1
    for i in neg:r[i]-=1
    return tuple(r)
def twice(Qs,T):  # 2(Q-T)
    r=[0]*6
    for i in Qs:r[i]+=1
    for i in T:r[i]-=1
    return tuple(r)
diffs={vec([t[i] for i in range(3) if i!=k],[t[k]]):fi for fi,t in enumerate(fidx) for k in range(3) for t in [t]}
for j,T in enumerate(fidx):
    print("face",j+1,"Q_i - T_j is a difference of faces",[diffs[twice(Qs,T)]+1 for Qs in [(0,1,3,4),(0,2,3,5),(1,2,4,5)]])

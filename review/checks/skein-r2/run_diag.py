import itertools, cmath
from net import *
def vertex(T, cols):
    st={frozenset():1.0}
    for x,n in enumerate(cols): st=T.prod(st,T.box(('v',x),n))
    k=internal(*cols); pairs=[]
    for (x,y,kk) in ((0,1,k[0]),(1,2,k[1]),(2,0,k[2])):
        for t in range(kk): pairs.append(((('v',x),'b',cols[x]-1-t),(('v',y),'b',t)))
    return T.glue(st,pairs)
def legs(T,st,outer):          # outer[x] = list of vertex outer indices wired into a lower box
    for x,idx in enumerate(outer):
        m=len(idx); st=T.prod(st,T.box(('o',x),m))
        st=T.glue(st,[((('v',x),'t',p),(('o',x),'b',i)) for i,p in enumerate(idx)])
    return st
def diff(a,b,lam):
    return max(abs(a.get(m,0)-lam*b.get(m,0)) for m in set(a)|set(b))
T=TL(5); T.A=cmath.exp(0.3137j); T.d=-(T.A**2+T.A**-2); T.cache={}
worst4=0; n=0; ctrl=0
for x,y,z in itertools.product(range(4),repeat=3):
    a,b,c=x+y,y+z,z+x
    if y<1 or max(a,b,c)>4: continue
    L=vertex(T,(a,b,c)); L=T.glue(L,[((('v',0),'t',a-1),(('v',1),'t',0))])
    L=legs(T,L,[list(range(a-1)),list(range(1,b)),list(range(c))])
    R=vertex(T,(a-1,b-1,c)); R=legs(T,R,[list(range(a-1)),list(range(b-1)),list(range(c))])
    lam=-T.qi(x+y+z+1)*T.qi(y)/(T.qi(x+y)*T.qi(y+z))
    worst4=max(worst4,diff(L,R,lam)); ctrl=max(ctrl,diff(L,R,-lam)); n+=1
print('Lemma4 cases',n,'max err',worst4,'control(sign flipped)',ctrl)
# single-clasp expansion f_n = (f_{n-1} x 1) sum_m [m]/[n] E_m  (used to re-derive Lemma 2)
for n in range(2,6):
    def gen(i):   # U_i in TL_n, strands i,i+1 (1-based)
        return {T.M([(('b',j),('t',j)) for j in range(n) if j not in (i-1,i)]+[(('b',i-1),('b',i)),(('t',i-1),('t',i))]):1.0}
    one={T.M([(('b',j),('t',j)) for j in range(n)]):1.0}
    def stack(lo,hi):
        L=T.rename(lo,lambda p:('L',p) if p[0]=='t' else p); H=T.rename(hi,lambda p:('H',p) if p[0]=='b' else p)
        return T.glue(T.prod(L,H),[(('L',('t',i)),('H',('b',i))) for i in range(n)])
    g=T.prod(T.jw(n-1),{T.M([(('b',n-1),('t',n-1))]):1.0})
    res={}
    for conv in ('lowfirst','highfirst'):
        S={}
        for m in range(1,n+1):
            E=one
            seq=list(range(n-1,m-1,-1))
            if conv=='highfirst': seq=seq[::-1]
            for i in seq: E=stack(E,gen(i))
            for k_,v in E.items(): S[k_]=S.get(k_,0)+T.qi(m)/T.qi(n)*v
        P=stack(g,S); Q=stack(S,g)
        res[conv]=min(diff(P,T.jw(n),1),diff(Q,T.jw(n),1))
    print('clasp n',n,res)

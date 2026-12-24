import random, itertools
def run(sym):
    rng=random.Random(1); cache={}
    def g(a,b,c):
        key=tuple(sorted((a,b,c))) if sym else (a,b,c)
        if key not in cache: cache[key]=rng.uniform(.5,2)
        return cache[key]
    def fac(up,lo):
        i,j,m=up;k,l,n=lo
        return g(i,j,m)*g(k,l,m)/(g(i,l,n)*g(k,j,n))
    # symbolic labels as distinct ints
    i,j,m,k,l,p,q,r,s=range(1,10)
    Ls=[]
    for n in (10,11,12):
        Ls.append(fac((i,j,m),(k,l,n))*fac((p,q,l),(n,i,r))*fac((r,q,n),(k,j,s)))
    R=fac((i,j,m),(s,p,r))*fac((p,q,l),(k,m,s))
    return [x/R for x in Ls]
print('symmetric gamma: ratio LHS-term/RHS for 3 values of n', run(True))
print('non-symmetric gamma:', run(False))

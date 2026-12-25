"""(1) sanity: the index search finds the identity map on the raw pentagon itself; (2) (3.9f) with F = M (p. 8 formula from S):
holds as it stands, fails under a random ordered gauge, while the raw pentagon (r3_check.py) survives it."""
import itertools, math, random, cmath, r3_check as R
for k in (2,3,4):
    f, adm, six = R.make(k, float, math.sin, math.pi, math.sqrt)
    q = lambda n: math.sin((n+1)*math.pi/(k+2))/math.sin(math.pi/(k+2))
    th = lambda a,b,c: f[(a+b-c)//2]*f[(a-b+c)//2]*f[(-a+b+c)//2]*f[(a+b+c)//2+1]/(f[a]*f[b]*f[c])
    rng = random.Random(5); lam = {}
    l = lambda *v: lam.setdefault(v, cmath.rect(rng.uniform(.5,2), rng.uniform(0,6.3)))
    def M(a,b,x,c,t,y,g):
        s = six(a,b,x,c,t,y)
        if s == 0: return 0.0
        v = (-1)**((a+b+c+t)//2)*q(x)*math.sqrt(th(b,c,y)*th(a,y,t)/(th(a,b,x)*th(x,c,t)))*s
        return v*l(b,c,y)*l(a,y,t)/(l(a,b,x)*l(x,c,t)) if g else v
    worst = [0,0]
    for i,j,m,kk,L_,p,qq,r,s in itertools.product(range(k+1), repeat=9):
        if not (adm(i,j,m) and adm(kk,L_,m) and adm(p,qq,L_) and adm(p,i,r) and adm(r,j,s) and adm(kk,qq,s)): continue
        for g in (0,1):
            lhs = sum(M(i,j,m,kk,L_,n,g)*M(p,qq,L_,n,i,r,g)*M(r,qq,n,kk,j,s,g) for n in range(k+1))
            rhs = M(i,j,m,s,p,r,g)*M(p,qq,L_,kk,m,s,g)
            worst[g] = max(worst[g], abs(lhs-rhs))
    print(f"(3.9f) with F=M, k={k}: resid plain={worst[0]:.1e}  random ordered gauge={worst[1]:.3f}")

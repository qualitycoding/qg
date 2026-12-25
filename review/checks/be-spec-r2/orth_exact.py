"""Round-2 check of section 5a. Own code; no repository import.
Exact arithmetic in F_p, p ~ 2^61 with p = 1 mod 2(k+2), v a primitive 2(k+2)-th root of unity;
every q-integer met in a denominator is [n] with n <= k+1, hence a unit.  Square roots are cleared by hand."""
import itertools, random, sys

def is_prime(n):
    if n < 2: return False
    small = [2,3,5,7,11,13,17,19,23,29,31,37]
    for s in small:
        if n % s == 0: return n == s
    d, r = n-1, 0
    while d % 2 == 0: d//=2; r+=1
    for a in small:
        x = pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(r-1):
            x = x*x % n
            if x == n-1: break
        else: return False
    return True

class F:
    def __init__(s,k):
        m = 2*(k+2)
        p = (2**61//m)*m + 1
        while not is_prime(p): p += m
        s.p, s.k = p, k
        g = 2
        primes = [q for q in range(2,m+1) if m % q == 0 and is_prime(q)]
        while True:
            v = pow(g,(p-1)//m,p)
            if all(pow(v,m//q,p) != 1 for q in primes): break
            g += 1
        iv = pow(v,p-2,p); d = pow((v-iv)%p,p-2,p)
        s.q = [(pow(v,n,p)-pow(iv,n,p))*d % p for n in range(4*k+8)]
        s.f = [1]
        for n in range(1,k+2): s.f.append(s.f[-1]*s.q[n] % p)
        assert all(s.f) 
        s.inv = [pow(x,p-2,p) for x in s.f]
        s.rc = {}
    def adm(s,a,b,c):
        return abs(a-b)<=c<=a+b and (a+b+c)%2==0 and a+b+c<=2*s.k
    def D(s,a,b,c):
        return s.f[(a+b-c)//2]*s.f[(a-b+c)//2]*s.f[(b+c-a)//2]*s.inv[(a+b+c)//2+1] % s.p
    def faces(s,j):
        a,b,c,d,e,f = j
        return [(a,b,c),(a,e,f),(d,b,f),(d,e,c)]
    def R(s,j):
        r = s.rc.get(j)
        if r is None:
            a,b,c,d,e,f = j
            T = [sum(t)//2 for t in s.faces(j)]
            Q = [(a+b+d+e)//2,(a+c+d+f)//2,(b+c+e+f)//2]
            r = 0
            for z in range(max(T),min(Q)+1):
                if z+1 > s.k+1: continue      # [z+1]! vanishes; denominators are units
                t = s.f[z+1]
                for x in T: t = t*s.inv[z-x] % s.p
                for x in Q: t = t*s.inv[x-z] % s.p
                r += -t if z&1 else t
            r %= s.p; s.rc[j] = r
        return r

def check_O(F_, a,b,c,d,p,q, control=None):
    """sum_x [x+1][p+1]{abx;cdp}{abx;cdq} == delta, radicals cleared."""
    k, P = F_.k, F_.p
    S = 0
    for x in range(k+1):
        if F_.adm(a,b,x) and F_.adm(c,d,x):
            w = 1 if control=="unit" else F_.q[x+1]
            S += w*F_.D(a,b,x)*F_.D(c,d,x)*F_.R((a,b,x,c,d,p))*F_.R((a,b,x,c,d,q))
    S %= P
    if p != q: return S == 0
    return F_.q[p+1]*F_.D(a,d,p)*F_.D(c,b,p)*S % P == 1

def admissible6(F_, a,b,c,d,p,q):
    return all(F_.adm(*t) for t in ((a,d,p),(c,b,p),(a,d,q),(c,b,q)))

def main():
    rng = random.Random(20261225)
    fails = []
    for k in range(1,13):
        G = F(k); n = ne = bad = 0
        L = range(k+1)
        for a,b,c,d in itertools.product(L,repeat=4):
            ps = [p for p in L if G.adm(a,d,p) and G.adm(c,b,p)]
            for p in ps:
                for q in ps:
                    n += 1; ne += p != q
                    if not check_O(G,a,b,c,d,p,q): fails.append((k,a,b,c,d,p,q))
                    bad += not check_O(G,a,b,c,d,p,q,"unit")
        print("O exhaustive k=%d tuples=%d p!=q=%d control(unit weight) fails=%d" % (k,n,ne,bad), flush=True)
    for k in (13,17,18,19,20,25,30,41,64):
        G = F(k); n = 0; high = 0
        while n < 800:
            pick = lambda: rng.choice([0,1,2,k-2,k-1,k,k//2,k//2+1, rng.randint(0,k), rng.randint(0,k)])
            a,b,c,d = pick(),pick(),pick(),pick()
            ps = [p for p in range(k+1) if G.adm(a,d,p) and G.adm(c,b,p)]
            if not ps: continue
            p = rng.choice(ps); q = p if rng.random()<0.4 else rng.choice(ps)
            n += 1; high += (a+b>k and c+d>k)
            if not check_O(G,a,b,c,d,p,q): fails.append((k,a,b,c,d,p,q))
        print("O sampled k=%d n=%d with a+b>k and c+d>k: %d" % (k,n,high), flush=True)
    # special value and the sign of the reduction, every admissible (a,b,x), k<=30
    cnt = 0
    for k in range(1,31):
        G = F(k)
        for a,b,x in itertools.product(range(k+1),repeat=3):
            if not G.adm(a,b,x): continue
            cnt += 1
            # sqrt(D D D D) = D(abx)/sqrt([a+1][b+1])
            assert G.D(a,a,0) == pow(G.q[a+1],G.p-2,G.p)
            if G.D(a,b,x)*G.R((a,b,x,b,a,0)) % G.p != (-1)**((a+b+x)//2) % G.p: fails.append(("sv",k,a,b,x))
    print("special value triples", cnt)
    print("failures:", len(fails), fails[:5])

if __name__ == "__main__":
    main()

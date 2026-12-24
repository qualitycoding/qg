"""Round-2 checks of the statements added to M-007-exact-certificate.md. Own combinatorics and own
arithmetic; the only repository calls are SU2k.qfact (object under test: float noise) and the result JSON."""
import json, math, itertools
from collections import Counter
from tvtorus.qgroup import SU2k

def triads(j):
    j1,j2,j3,j4,j5,j6 = j
    return [(j1,j2,j3),(j1,j5,j6),(j4,j2,j6),(j4,j5,j3)]

# 1. the 12 triad types, recounted from the D-003 formula
cnt = Counter()
for e01,e12,e02 in ((0,1,2),(1,0,2)):
    x = lambda e: f"x{e}"; y = lambda e: f"y{e}"; d = lambda e: f"d{e}"
    for s in ((x(e01),x(e12),x(e02),"t",d(e02),d(e12)),
              ("t",y(e01),d(e01),y(e12),d(e02),y(e02)),
              (x(e01),"t",d(e01),y(e12),d(e02),d(e12))):
        for tr in triads(s):
            cnt[tuple(sorted(tr))] += 1
listed = ["d0 d2 x1","d0 t x0","d1 d2 x0","d1 t x1","d2 t x2","x0 x1 x2",
          "d0 d2 y1","d0 t y0","d1 d2 y0","d1 t y1","d2 t y2","y0 y1 y2"]
listed = {tuple(sorted(s.split())) for s in listed}
print("occurrences", sum(cnt.values()), "types", len(cnt), "multiplicities", sorted(set(cnt.values())),
      "listed == recounted", listed == set(cnt))

# 2. positivity of Delta^2, denominator arguments, numerator reach, k = 1..15
def adm(a,b,c,k): return abs(a-b)<=c<=a+b and (a+b+c)%2==0 and a+b+c<=2*k
for k in range(1,16):
    m = k+2; L = range(k+1)
    q = lambda n: math.sin(n*math.pi/m)/math.sin(math.pi/m)
    qf = lambda n: math.prod(q(i) for i in range(1,n+1))
    tri = [t for t in itertools.product(L,repeat=3) if adm(*t,k)]
    mind2 = min(qf((a+b-c)//2)*qf((a-b+c)//2)*qf((-a+b+c)//2)/qf((a+b+c)//2+1) for a,b,c in tri)
    maxd2arg = max((a+b+c)//2+1 for a,b,c in tri)
    maxden = 0; maxnum = 0
    if k <= 9:
        ts = set(tri)
        for j1,j2,j3 in tri:
            for j4,j5,j6 in itertools.product(L,repeat=3):
                tr = triads((j1,j2,j3,j4,j5,j6))
                if not all(t in ts for t in tr[1:]): continue
                a = [sum(t)//2 for t in tr]
                b = [(j1+j2+j4+j5)//2,(j2+j3+j5+j6)//2,(j1+j3+j4+j6)//2]
                for z in range(max(a),min(b)+1):
                    maxden = max([maxden]+[z-v for v in a]+[v-z for v in b]); maxnum = max(maxnum,z+1)
    print(f"k={k} m={m} min Delta^2={mind2:.3e} max Delta^2 arg={maxd2arg} max denom arg={maxden} max numerator arg={maxnum}",
          "" if k<=9 else "(6j scan skipped)")

# 3. size of the float64 'noise' in the numerator factorials that vanish exactly
for k in (2,8,15):
    G = SU2k(k)
    print(f"float k={k}: max |qfact(n)|, m<=n<=2k+1: {max(abs(G.qfact(n)) for n in range(k+2,2*k+2)):.2e}")

# 4. float cross-check range actually recorded
r = json.load(open("../../../../results/pmin_exact_certificate.json"))["payload"]["records"]
have = {x["k"]: x.get("max_abs_diff_vs_float64_projector") for x in r}
print("certified", [x["k"] for x in r if x["certified"]])
print("float diff recorded for", [k for k,v in have.items() if v is not None], "max", max(v for v in have.values() if v is not None))
for k in (1,2,15): print("k",k,"C(k+3,3)",math.comb(k+3,3),"(k+1)^2",(k+1)**2)

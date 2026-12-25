"""Section 0: does the set / multiset of four faces determine R?  All labellings with labels <= N."""
import itertools, sys
N = int(sys.argv[1])
def tri(a,b,c): return abs(a-b)<=c<=a+b and (a+b+c)%2==0
def faces(j):
    j1,j2,j3,j4,j5,j6=j
    return [(j1,j2,j3),(j1,j5,j6),(j4,j2,j6),(j4,j5,j3)]
ms, st = {}, {}
for j in itertools.product(range(N+1), repeat=6):
    F = faces(j)
    if not all(tri(*t) for t in F): continue
    j1,j2,j3,j4,j5,j6 = j
    Q = tuple(sorted([(j1+j2+j4+j5)//2,(j1+j3+j4+j6)//2,(j2+j3+j5+j6)//2]))
    key = [tuple(sorted(t)) for t in F]
    ms.setdefault(tuple(sorted(key)), set()).add(Q)
    st.setdefault(frozenset(key), set()).add((Q, tuple(sorted(sum(t)//2 for t in F))))
for name, d in (("multiset", ms), ("set", st)):
    bad = [(k, v) for k, v in d.items() if len(v) > 1]
    print(name, "keys", len(d), "ambiguous", len(bad), bad[:2])

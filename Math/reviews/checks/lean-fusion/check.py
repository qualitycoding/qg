"""Independent check of the SU(2)_k fusion rule (review LEAN-FUSION r1). Imports nothing from the repo."""
import itertools
import numpy as np

def admissible(k, a, b, c):  # transcription of SU2k.Admissible
    return (a+b+c) % 2 == 0 and a <= b+c and b <= a+c and c <= a+b and a+b+c <= 2*k

def tcg(k, a, b, c):  # transcription of SU2k.TruncatedCG
    return abs(a-b) <= c <= min(a+b, 2*k-a-b) and (a+b+c) % 2 == 0

def table(k, rule):
    n = k+1
    return np.array([[[int(rule(k, a, b, c)) for c in range(n)] for b in range(n)] for a in range(n)])

def verlinde(k):
    x = np.arange(1, k+2)
    S = np.sqrt(2/(k+2))*np.sin(np.pi*np.outer(x, x)/(k+2))
    return np.einsum('am,bm,cm,m->abc', S, S, S, 1/S[0])

def affine_weyl(k):  # classical CG, then antisymmetrise over the shifted affine Weyl group
    n, kap = k+1, k+2
    M = np.zeros((n, n, n), dtype=int)
    for a, b in itertools.product(range(n), repeat=2):
        for l in range(abs(a-b), a+b+1, 2):
            r, s = (l+1) % (2*kap), 1
            if r in (0, kap):
                continue
            if r > kap:
                r, s = 2*kap-r, -1
            M[a, b, r-1] += s
    return M

def recursion(k):  # uniqueness: M_0 = I, M_1 = generator, M_{a+1} = M_1 M_a - M_{a-1}
    n = k+1
    G = np.array([[int(y+1 == x or y == x+1) for y in range(n)] for x in range(n)])
    M = [np.eye(n, dtype=int)]
    if k >= 1:
        M.append(G)
    for a in range(1, k):
        M.append(G @ M[a] - M[a-1])
    return np.array(M)

def associative(N):
    return np.array_equal(np.einsum('abe,ecd->abcd', N, N), np.einsum('bce,aed->abcd', N, N))

for k in range(0, 9):
    N = table(k, admissible)
    res = dict(tcg=np.array_equal(N, table(k, tcg)),
               verlinde=bool(np.abs(verlinde(k)-N).max() < 1e-9),
               affine_weyl=np.array_equal(N, affine_weyl(k)),
               recursion=np.array_equal(N, recursion(k)),
               assoc=associative(N),
               unit=np.array_equal(N[0], np.eye(k+1, dtype=int)),
               s3=all(np.array_equal(N, N.transpose(p)) for p in itertools.permutations(range(3))))
    # negative control: without the level condition the table is not associative (k >= 1)
    U = table(k, lambda k_, a, b, c: admissible(10**6, a, b, c))
    res['control_untruncated_fails'] = (not associative(U)) if k >= 2 else None  # at k <= 1 the two tables coincide
    print(k, res)
    assert all(v is None or v for v in res.values())

for k in range(0, 61):
    assert np.array_equal(table(k, admissible), table(k, tcg))
print("admissible == tcg for k <= 60")

# negative control for uniqueness: unit + associativity without the generator condition
for k in (1, 2, 5):
    n = k+1
    C = np.array([[[int(c == (a+b) % n) for c in range(n)] for b in range(n)] for a in range(n)])
    print("control Z/n", k, "unit", np.array_equal(C[0], np.eye(n, dtype=int)), "assoc", associative(C),
          "equals N", np.array_equal(C, table(k, admissible)))

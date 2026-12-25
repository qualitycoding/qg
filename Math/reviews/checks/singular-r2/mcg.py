"""SINGULAR r2: T_min x I with the top identified through flip layers (own code; repo: SU2k.sixj, dim, admissible).

Prediction of Theorem B (and its boundary hypothesis): the value depends only on the isotopy class M in GL2(Z)
of the top identification; it is A for M = +-I and in general differs from A otherwise."""
import itertools
import numpy as np
from tvtorus.qgroup import SU2k

A_, B_, C_ = 0, 1, 2
INIT = ((1, 0), (0, 1), (1, 1))
TRIS = ((A_, B_, C_), (B_, A_, C_))          # (e01, e12, e02)

def norm(v):
    return v if (v[0] > 0 or (v[0] == 0 and v[1] > 0)) else (-v[0], -v[1])

def run(k, maxlen):
    q = SU2k(k)
    n = k + 1
    basis = [x for x in itertools.product(range(n), repeat=3) if q.admissible(*x)]
    pos = {x: i for i, x in enumerate(basis)}
    d = np.array([q.dim(a) for a in range(n)])
    v = np.array([1j ** a for a in range(n)]) * np.sqrt(d)
    w2 = v ** 2
    D2 = q.total_dim_sq()
    tau = np.zeros((n,) * 6, complex)
    for s in itertools.product(range(n), repeat=6):
        a, b, c, dd, e, f = s
        if all(q.admissible(*t) for t in ((a, b, c), (a, e, f), (dd, b, f), (dd, e, c))):
            tau[s] = 1j ** (-sum(s)) * q.sixj(*s)
    # staircase T_min x I, formula (4.1): x bottom, y top, t vertical, delta diagonals
    names = {}
    def L(name):
        return names.setdefault(name, chr(ord("a") + len(names)))
    ops, subs = [], []
    for e01, e12, e02 in TRIS:
        x = lambda e: L("x%d" % e); y = lambda e: L("y%d" % e); dl = lambda e: L("d%d" % e); t = L("t")
        for six in ((x(e01), x(e12), x(e02), t, dl(e02), dl(e12)),
                    (x(e01), t, dl(e01), y(e12), dl(e02), dl(e12)),
                    (t, y(e01), dl(e01), y(e12), dl(e02), y(e02))):
            ops.append(tau); subs.append("".join(six))
    for name in list(names):
        ops.append(w2 if name[0] in "td" else v); subs.append(names[name])
    out = "".join(names["y%d" % e] for e in range(3)) + "".join(names["x%d" % e] for e in range(3))
    full = np.einsum(",".join(subs) + "->" + out, *ops, optimize="greedy") / D2
    A = np.array([[full[y + x] for x in basis] for y in basis])

    def flip(slopes, i, plain=False):
        j, l = [s for s in range(3) if s != i]
        a, b = slopes[j], slopes[l]
        cands = {norm((a[0] + b[0], a[1] + b[1])), norm((a[0] - b[0], a[1] - b[1]))}
        cands.remove(slopes[i])
        new = list(slopes); new[i] = cands.pop()
        P = np.zeros((len(basis),) * 2)
        for c, x in enumerate(basis):
            for f in range(n):
                y = list(x); y[i] = f
                if tuple(y) in pos:
                    val = np.sqrt(d[x[i]] * d[f]) * q.sixj(x[j], x[l], x[i], x[j], x[l], f)
                    P[pos[tuple(y)], c] = val if plain else (-1) ** (x[j] + x[l]) * val
        return tuple(new), P

    idem = np.abs(A @ A - A).max()
    rank = np.trace(A).real
    by_M, iso, spread = {}, 0.0, 0.0
    for length in range(maxlen + 1):
        for word in itertools.product(range(3), repeat=length):
            if any(word[i] == word[i + 1] for i in range(len(word) - 1)) and length != 2:
                continue
            slopes, Phi = INIT, np.eye(len(basis))
            for i in word:
                slopes, P = flip(slopes, i)
                Phi = P @ Phi
            iso = max(iso, np.abs(Phi.T @ Phi - np.eye(len(basis))).max())
            Z = Phi @ A                                  # rows: labels of the final surface
            for perm in itertools.permutations(range(3)):
                for e0, e1 in itertools.product((1, -1), repeat=2):
                    c0 = tuple(e0 * z for z in slopes[perm[0]]); c1 = tuple(e1 * z for z in slopes[perm[1]])
                    if norm((c0[0] + c1[0], c0[1] + c1[1])) != slopes[perm[2]]:
                        continue
                    M = (c0[0], c1[0], c0[1], c1[1])
                    M = max(M, tuple(-z for z in M))
                    # relabel rows by the simplicial isomorphism perm
                    ZM = np.empty_like(Z)
                    for r, y in enumerate(basis):        # top edge i of T_min is final edge perm[i]
                        z = [None] * 3
                        for i in range(3):
                            z[perm[i]] = y[i]
                        ZM[r] = Z[pos[tuple(z)]]
                    if M in by_M:
                        spread = max(spread, np.abs(ZM - by_M[M][0]).max())
                        by_M[M][1] += 1
                    else:
                        by_M[M] = [ZM, 1]
    I = (1, 0, 0, 1)
    nI = by_M[I][1]
    same_as_A = [M for M, (Z, _) in by_M.items() if np.abs(Z - A).max() < 1e-9]
    # composition
    comp, ncomp = 0.0, 0
    keys = list(by_M)
    for M in keys:
        for N in keys:
            P = (M[0]*N[0]+M[1]*N[2], M[0]*N[1]+M[1]*N[3], M[2]*N[0]+M[3]*N[2], M[2]*N[1]+M[3]*N[3])
            P = max(P, tuple(-z for z in P))
            if P in by_M:
                e1 = np.abs(by_M[M][0] @ by_M[N][0] - by_M[P][0]).max()
                e2 = np.abs(by_M[N][0] @ by_M[M][0] - by_M[P][0]).max()
                comp = max(comp, min(e1, e2)); ncomp += 1
    # control: flips without the sign
    slopes, Phi = INIT, np.eye(len(basis))
    for i in (0, 0):
        slopes, P = flip(slopes, i, plain=True); Phi = P @ Phi
    ctrl_back = np.abs(Phi @ A - A).max()
    twist = (1, 1, 0, 1)
    print(f"k={k} dimH={len(basis)} idem={idem:.1e} trace={rank:.6f} |A-A^T|={np.abs(A-A.T).max():.1e}")
    print(f"  Phi^T Phi-1 <= {iso:.1e}; classes M found: {len(by_M)}; structures with M=I: {nI};"
          f" spread of Z within one +-M: {spread:.1e}")
    print(f"  M with Z_M = A: {len(same_as_A)} {same_as_A[:6]}")
    print(f"  composition defect over {ncomp} pairs: {comp:.1e}")
    if twist in by_M:
        print(f"  Dehn twist: max|Z_T - A| = {np.abs(by_M[twist][0]-A).max():.3f}")

for k in (1, 2, 3):
    run(k, 7)

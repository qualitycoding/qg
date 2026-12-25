"""Reviewer's own Delta-complex, move and state-sum code (review SINGULAR-r1).
From the repository it uses only SU2k.sixj / dim (tvtorus.qgroup)."""
import itertools
import random

import numpy as np
from tvtorus.qgroup import SU2k


class UF:
    def __init__(s):
        s.p = {}

    def f(s, x):
        p = s.p
        p.setdefault(x, x)
        while p[x] != x:
            p[x] = p[p[x]]
            x = p[x]
        return x

    def u(s, a, b):
        a, b = s.f(a), s.f(b)
        if a != b:
            s.p[a] = b


class Delta:
    """n-dim Delta complex: glue[(t,i)] = (t2, perm) ; perm[v] = image vertex in t2 of vertex v of t (perm[i] = opposite vertex of t2)."""

    def __init__(s, n, N, glue):
        s.n, s.N, s.glue = n, N, glue
        for (t, i), (t2, p) in glue.items():
            j = p[i]
            t3, q = glue[(t2, j)]
            assert t3 == t and all(q[p[v]] == v for v in range(n + 1)), "gluing not involutive"
            assert (t2, j) != (t, i), "facet glued to itself"
        uf = UF()
        V = range(n + 1)
        s.subsets = [c for d in range(1, n + 2) for c in itertools.combinations(V, d)]
        for t in range(N):
            for S in s.subsets:
                for a in S:
                    uf.f((t, S, a))
        for (t, i), (t2, p) in glue.items():
            for S in s.subsets:
                if i not in S:
                    T = tuple(sorted(p[a] for a in S))
                    for a in S:
                        uf.u((t, S, a), (t2, T, p[a]))
        # face classes and vertex positions
        roots = {}
        s.cls = {}  # (t,S) -> face id
        s.pos = {}  # (t,S,a) -> position in face 0..d
        s.dim = []
        s.rep = []
        for S in s.subsets:
            for t in range(N):
                r = [uf.f((t, S, a)) for a in S]
                assert len(set(r)) == len(S), "face identified with itself non-trivially"
                key = frozenset(r)
                if key not in roots:
                    roots[key] = (len(s.dim), {x: k for k, x in enumerate(r)})
                    s.dim.append(len(S) - 1)
                    s.rep.append((t, S))
                fid, posmap = roots[key]
                s.cls[t, S] = fid
                for a, x in zip(S, r):
                    s.pos[t, S, a] = posmap[x]
        s.nf = len(s.dim)
        # boundary faces
        s.bd = set()
        full = tuple(V)
        for t in range(N):
            for i in V:
                if (t, i) not in glue:
                    F = tuple(a for a in full if a != i)
                    for d in range(1, n + 1):
                        for S in itertools.combinations(F, d):
                            s.bd.add(s.cls[t, S])

    def count(s, d):
        return sum(1 for x in s.dim if x == d)

    def fv(s, fid, k):
        """vertex class at position k of face fid"""
        t, S = s.rep[fid]
        a = next(a for a in S if s.pos[t, S, a] == k)
        return s.cls[t, (a,)]

    def simplicial(s):
        seen = set()
        for f in range(s.nf):
            vs = [s.fv(f, k) for k in range(s.dim[f] + 1)]
            if len(set(vs)) < len(vs) or frozenset(vs) in seen:
                return False
            seen.add(frozenset(vs))
        return True

    def condition_S(s):
        for t in range(s.N):
            for F in itertools.combinations(range(s.n + 1), 3):
                if len({s.cls[t, e] for e in itertools.combinations(F, 2)}) < 3:
                    return False
        return True

    def sd(s):
        """barycentric subdivision; returns (Delta, carrier[(t,S)-class] -> face id of s)"""
        n = s.n
        perms = list(itertools.permutations(range(n + 1)))
        idx = {(t, p): i for i, (t, p) in enumerate((t, p) for t in range(s.N) for p in perms)}
        glue = {}
        ident = list(range(n + 1))
        for (t, p), i in idx.items():
            for k in range(n):
                q = list(p)
                q[k], q[k + 1] = q[k + 1], q[k]
                glue[i, k] = (idx[t, tuple(q)], ident)
            last = p[n]
            if (t, last) in s.glue:
                t2, m = s.glue[t, last]
                glue[i, n] = (idx[t2, tuple(m[v] for v in p)], ident)
        D = Delta(n, len(idx), glue)
        keys = list(idx)
        carrier = {}
        for f in range(D.nf):
            i, S = D.rep[f]
            t, p = keys[i]
            carrier[f] = s.cls[t, tuple(sorted(p[: max(S) + 1]))]
        return D, carrier


# ---------------- construction from located vertices ----------------
def surface_lattice(Lx, Ly):
    """list of triangles: each = ((verts0,1,2), ((edge, endA, endB) for sides 01,12,02))"""
    V = lambda i, j: (i % Lx, j % Ly)
    tris = []
    for i in range(Lx):
        for j in range(Ly):
            h = ("h", V(i, j)); v1 = ("v", V(i + 1, j)); d = ("d", V(i, j))
            tris.append(((V(i, j), V(i + 1, j), V(i + 1, j + 1)), {(0, 1): h, (1, 2): v1, (0, 2): d}))
            v = ("v", V(i, j)); h1 = ("h", V(i, j + 1))
            tris.append(((V(i, j), V(i, j + 1), V(i + 1, j + 1)), {(0, 1): v, (1, 2): h1, (0, 2): d}))
    return tris


def side_key(tri, a, b):
    """edge id and end-parameters for local side {a,b} (a<b): a->0, b->1 (ordered surfaces)"""
    verts, sides = tri
    s = sides[(a, b)]
    if isinstance(s, list):  # explicit [edge, {local vertex: end}]
        return s[0], s[1]
    return s, {a: 0, b: 1}  # ordered edge: tail = smaller local index


def build3(tris, tets):
    """tets: list of 4-lists of locations (f, a, level) ; a in 0,1,2 (triangle local vertex) or 'c' (prism centre)
    or ('m', (a,b)) centre of side square. Faces are matched by canonical keys."""
    faces = {}
    for t, T in enumerate(tets):
        for i in range(4):
            F = [(j, T[j]) for j in range(4) if j != i]
            f = F[0][1][0]
            assert all(x[1][0] == f for x in F)
            As = set()
            special = False
            for _, (_, a, l) in F:
                if a == "c":
                    special = True
                elif isinstance(a, tuple):
                    As |= set(a[1])
                else:
                    As.add(a)
            canon = {}
            if not special and len(As) == 2:
                a, b = sorted(As)
                e, ends = side_key(tris[f], a, b)
                for j, (_, x, l) in F:
                    canon[j] = ("m",) if isinstance(x, tuple) else (ends[x], l)
                key = ("e", e, frozenset(canon.values()))
            else:
                for j, (_, x, l) in F:
                    canon[j] = (str(x), l)
                key = ("f", f, frozenset(canon.values()))
            assert len(set(canon.values())) == 3
            faces.setdefault(key, []).append((t, i, canon))
    glue = {}
    for key, L in faces.items():
        assert len(L) <= 2, ("face in >2 tets", key)
        if len(L) == 2:
            (t, i, c), (u, j, d) = L
            inv = {v: k for k, v in d.items()}
            p = [None] * 4
            p[i] = j
            for a, v in c.items():
                p[a] = inv[v]
            glue[t, i] = (u, p)
            q = [None] * 4
            for a in range(4):
                q[p[a]] = a
            glue[u, j] = (t, q)
    D = Delta(3, len(tets), glue)
    # boundary labelling keys: ('bot'|'top', surface edge) -> edge class
    bnd = {}
    for t, T in enumerate(tets):
        for i, j in itertools.combinations(range(4), 2):
            (f, a, l), (g, b, m) = T[i], T[j]
            cl = D.cls[t, (i, j)]
            if cl in D.bd and isinstance(a, int) and isinstance(b, int) and a != b:
                e, _ = side_key(tris[f], *sorted((a, b)))
                if l == m:
                    bnd[("bot" if l == 0 else "top", e)] = cl
    return D, bnd


def staircase(tris):
    tets = []
    for f in range(len(tris)):
        P = lambda a: (f, a, 0)
        Q = lambda a: (f, a, 1)
        tets += [[P(0), P(1), P(2), Q(2)], [P(0), P(1), Q(1), Q(2)], [P(0), Q(0), Q(1), Q(2)]]
    return build3(tris, tets)


def coned_prisms(tris, diag):
    """cone from prism centre; diag[edge] in {0,1} (diagonal from end diag at bottom) or 'm' (square coned)."""
    tets = []
    for f in range(len(tris)):
        c = (f, "c", 0)
        P = lambda a, l: (f, a, l)
        bt = [[P(0, l), P(1, l), P(2, l)] for l in (0, 1)]
        side = []
        for a, b in ((0, 1), (1, 2), (0, 2)):
            e, ends = side_key(tris[f], a, b)
            inv = {v: k for k, v in ends.items()}
            x, y = inv[0], inv[1]
            d = diag[e]
            if d == "m":
                m = (f, ("m", (a, b)), 0)
                side += [[P(x, 0), P(y, 0), m], [P(x, 1), P(y, 1), m], [P(x, 0), P(x, 1), m], [P(y, 0), P(y, 1), m]]
            elif d == 0:
                side += [[P(x, 0), P(y, 0), P(y, 1)], [P(x, 0), P(x, 1), P(y, 1)]]
            else:
                side += [[P(y, 0), P(x, 0), P(x, 1)], [P(y, 0), P(y, 1), P(x, 1)]]
        tets += [[c] + F for F in bt + side]
    return build3(tris, tets)


def tent_stack(tris):
    lv = {}
    for verts, _ in tris:
        for v in verts:
            lv[v] = 0
    tets = []
    for v in sorted(lv):
        for f, (verts, _) in enumerate(tris):
            if v in verts:
                assert len(set(verts)) == 3
                a = verts.index(v)
                b, c = [x for x in range(3) if x != a]
                tets.append([(f, a, 0), (f, a, 1), (f, b, lv[verts[b]]), (f, c, lv[verts[c]])])
        lv[v] = 1
    return build3(tris, tets)


# ---------------- state sum ----------------
class SS:
    def __init__(s, k, plain=False, dexp=2):
        q = SU2k(k)
        s.k = k
        K = k + 1
        s.d = np.array([q.dim(n) for n in range(K)])
        s.D2 = float((s.d**2).sum())
        s.v = np.array([1j**n * np.sqrt(s.d[n]) for n in range(K)])
        T = np.zeros((K,) * 6, complex)
        S = np.zeros((K,) * 6)
        for x in itertools.product(range(K), repeat=6):
            a, b, c, p, qq, r = x
            if all(q.admissible(*t) for t in ((a, b, c), (a, qq, r), (p, b, r), (p, qq, c))):
                val = q.sixj(*x)
                S[x] = val
                T[x] = val if plain else (-1j) ** sum(x) * val
        s.tau, s.sixj, s.dexp = T, S, dexp

    def Z(s, D, out, fix=None):
        """out: list of boundary edge classes in output order (must be all boundary edges). returns tensor."""
        E = [f for f in range(D.nf) if D.dim[f] == 1]
        bdE = [f for f in E if f in D.bd]
        assert sorted(bdE) == sorted(out), "boundary edges mismatch"
        nvi = sum(1 for f in range(D.nf) if D.dim[f] == 0 and f not in D.bd)
        nvb = sum(1 for f in range(D.nf) if D.dim[f] == 0 and f in D.bd)
        factors = []
        for t in range(D.N):
            e = lambda a, b: D.cls[t, tuple(sorted((a, b)))]
            ids = [e(0, 1), e(1, 2), e(0, 2), e(2, 3), e(0, 3), e(1, 3)]
            u = sorted(set(ids))
            # diagonalise repeated edges
            L = "abcdef"
            sub = "".join(L[u.index(i)] for i in ids) + "->" + L[: len(u)]
            factors.append((u, np.einsum(sub, s.tau)))
        for f in E:
            factors.append(([f], s.v if f in D.bd else s.v**2))
        fix = fix or {}
        if fix:
            new = []
            for ids, a in factors:
                ix = tuple(fix[i] if i in fix else slice(None) for i in ids)
                new.append(([i for i in ids if i not in fix], np.asarray(a[ix])))
            factors = new
        out = [f for f in out if f not in fix]
        res_ids, res = contract(factors, set(out), s.k + 1)
        res = np.transpose(res, [res_ids.index(f) for f in out]) if out else res
        return res * s.D2 ** (-(s.dexp * nvi + nvb) / 2)


def contract(factors, keep, K):
    """greedy pairwise contraction (smallest result first)"""
    store = {n: (list(i), a) for n, (i, a) in enumerate(factors)}
    where = {}
    for n, (ids, _) in store.items():
        for i in ids:
            where.setdefault(i, set()).add(n)
    nxt = len(store)

    def result(n, m):
        ids = dict.fromkeys(store[n][0] + store[m][0])
        return [i for i in ids if i in keep or where[i] - {n, m}]

    cache = {}
    while len(store) > 1:
        best = None
        pairs = set()
        for i, S in where.items():
            if 1 < len(S) <= 40:
                pairs.update(itertools.combinations(sorted(S), 2))
        if not pairs:
            a, b = sorted(store, key=lambda n: len(store[n][0]))[:2]
            pairs = {(a, b)}
        score = lambda p: (K ** len(result(*p)) - K ** len(store[p[0]][0]) - K ** len(store[p[1]][0]), p)
        n, m = min(pairs, key=score)
        o = result(n, m)
        lab = {i: j for j, i in enumerate(dict.fromkeys(store[n][0] + store[m][0]))}
        assert K ** len(lab) <= 3e7, f"width {len(lab)}"
        c = np.einsum(store[n][1], [lab[i] for i in store[n][0]], store[m][1], [lab[i] for i in store[m][0]], [lab[i] for i in o], optimize=True)
        for x in (n, m):
            for i in store[x][0]:
                where[i].discard(x)
            del store[x]
        store[nxt] = (o, c)
        for i in o:
            where[i].add(nxt)
        nxt += 1
    ids, a = store.popitem()[1]
    lab = {i: j for j, i in enumerate(ids)}
    o = [i for i in ids if i in keep]
    return o, np.einsum(a, [lab[i] for i in ids], [lab[i] for i in o])


def boundary_order(bnd, edges):
    return [bnd[(side, e)] for side in ("bot", "top") for e in edges]


def surf_edges(tris):
    out = []
    for t in tris:
        for ab in ((0, 1), (1, 2), (0, 2)):
            e, _ = side_key(t, *ab)
            if e not in out:
                out.append(e)
    return out

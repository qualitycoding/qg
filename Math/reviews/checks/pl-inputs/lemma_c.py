"""Independent combinatorial check of Lemma C (singular-complexes.md 3.3).

A Delta 3-complex is a list of tetrahedra with face gluings; face i is opposite
vertex i.  glue[(t,i)] = (t2, p) with p a permutation of 0..3 sending vertices of
t to vertices of t2.  No repository code is used.
"""
import itertools, random, sys

class UF(dict):
    def f(s, x):
        s.setdefault(x, x)
        while s[x] != x:
            s[x] = s[s[x]]; x = s[x]
        return x
    def u(s, a, b):
        s[s.f(a)] = s.f(b)

class C:
    def __init__(s, n=0):
        s.n = n; s.g = {}
    def copy(s):
        c = C(s.n); c.g = dict(s.g); return c
    def glue(s, t, i, t2, p):
        j = p[i]
        assert (t, i) not in s.g and (t2, j) not in s.g and (t, i) != (t2, j)
        s.g[t, i] = (t2, p)
        q = [0]*4
        for a in range(4): q[p[a]] = a
        s.g[t2, j] = (t, tuple(q))
    def add(s):
        s.n += 1; return s.n - 1
    def bfaces(s):
        return [(t, i) for t in range(s.n) for i in range(4) if (t, i) not in s.g]

    def classes(s):
        V, E = UF(), UF()
        for t in range(s.n):
            for v in range(4): V.f((t, v))
            for a, b in itertools.permutations(range(4), 2): E.f((t, a, b))
        for (t, i), (t2, p) in s.g.items():
            fv = [v for v in range(4) if v != i]
            for v in fv: V.u((t, v), (t2, p[v]))
            for a, b in itertools.permutations(fv, 2): E.u((t, a, b), (t2, p[a], p[b]))
        return V, E

    def side(s, t, i, a, b):
        x = (t, i, frozenset((a, b)))
        if (t, i) in s.g:
            t2, p = s.g[t, i]
            y = (t2, p[i], frozenset((p[a], p[b])))
            return frozenset((x, y))
        return frozenset((x,))

    def edge_links(s, E):
        """edge class -> (type, end sides). Raises if neither arc nor circle."""
        corners = {}
        for t in range(s.n):
            for a, b in itertools.combinations(range(4), 2):
                k = frozenset((E.f((t, a, b)), E.f((t, b, a))))
                corners.setdefault(k, []).append((t, a, b))
        out = {}
        for k, cs in corners.items():
            if len(k) != 2: raise ValueError("edge reversed onto itself")
            nb = {}
            for t, a, b in cs:
                c, d = [v for v in range(4) if v not in (a, b)]
                x, y = s.side(t, c, a, b), s.side(t, d, a, b)
                nb.setdefault(x, []).append(y); nb.setdefault(y, []).append(x)
            ends = [x for x, l in nb.items() if len(l) == 1]
            assert all(len(l) <= 2 for l in nb.values())
            start = next(iter(nb)); seen = {start}; st = [start]
            while st:
                for y in nb[st.pop()]:
                    if y not in seen: seen.add(y); st.append(y)
            if len(seen) != len(nb): raise ValueError("edge link disconnected")
            if len(ends) not in (0, 2): raise ValueError("edge link bad")
            # ends must be exactly the unglued sides
            assert all(len(x) == 1 for x in ends)
            assert all(len(x) == 2 for x in nb if x not in ends)
            out[k] = ("arc" if ends else "circle", ends)
        return out

    def vertex_links(s, V, E):
        cl = {}
        for t in range(s.n):
            for v in range(4): cl.setdefault(V.f((t, v)), []).append((t, v))
        res = []
        for tris in cl.values():
            verts = set(); edges = {}; conn = UF()
            for t, v in tris:
                conn.f((t, v))
                for w in range(4):
                    if w != v: verts.add(E.f((t, v, w)))
                for i in range(4):
                    if i == v: continue
                    x = (t, v, i)
                    if (t, i) in s.g:
                        t2, p = s.g[t, i]
                        y = (t2, p[v], p[i]); conn.u((t, v), (t2, p[v]))
                        key = frozenset((x, y)); bd = False
                    else:
                        key = frozenset((x,)); bd = True
                    ends = [E.f((t, v, w)) for w in range(4) if w not in (v, i)]
                    edges[key] = (bd, ends)
            chi = len(verts) - len(edges) + len(tris)
            one = len({conn.f(x) for x in tris}) == 1
            bd = [e for b, e in edges.values() if b]
            comp = UF()
            for a, b in bd: comp.u(a, b)
            nc = len({comp.f(a) for e in bd for a in e})
            res.append((one, chi, nc))
        return res

    def check(s):
        """Full manifold check; returns (#interior bad vertex, #boundary bad)."""
        V, E = s.classes()
        L = s.edge_links(E)
        for one, chi, nc in s.vertex_links(V, E):
            if not (one and ((chi == 2 and nc == 0) or (chi == 1 and nc == 1))):
                raise ValueError(f"vertex link one={one} chi={chi} bd={nc}")
        return V, E, L

    # ---- moves ----
    def m13(s, t, i):
        fv = [v for v in range(4) if v != i]
        n = s.add()
        s.glue(n, 3, t, (fv[0], fv[1], fv[2], i))
        return n
    def m22(s, sides):
        """sides = two boundary sides (t,i,{a,b}) of one edge, matched ends"""
        (t1, i1, a, b), (t2, i2, c, d) = sides
        x = next(v for v in range(4) if v not in (i1, a, b))
        y = next(v for v in range(4) if v not in (i2, c, d))
        n = s.add()
        s.glue(n, 3, t1, (a, b, x, i1))          # n face 012
        s.glue(n, 2, t2, (c, d, i2, y))          # n face 013
        return n

def boundary_edges(c):
    V, E = c.classes()
    out = []
    for k, (typ, ends) in c.edge_links(E).items():
        if typ != "arc": continue
        (t1, i1, ab), = ends[0]; (t2, i2, cd), = ends[1]
        a, b = sorted(ab); u, v = sorted(cd)
        if E.f((t1, a, b)) != E.f((t2, u, v)): u, v = v, u
        assert E.f((t1, a, b)) == E.f((t2, u, v))
        out.append(((t1, i1, a, b), (t2, i2, u, v)))
    return out

def step_checked(c, move, arg, stats):
    V, E = c.classes()
    old_int_v = {V.f((t, v)) for t in range(c.n) for v in range(4)}
    bverts = lambda c, V: {V.f((t, v)) for t, i in c.bfaces() for v in range(4) if v != i}
    before = bverts(c, V); nbf = len(c.bfaces())
    if move == 13: c.m13(*arg)
    else: c.m22(arg)
    V2, E2, L = c.check()
    after = bverts(c, V2)
    assert {V2.f(x) for x in before} <= after, "vertex left the boundary"
    assert len(c.bfaces()) == nbf + (2 if move == 13 else 0)
    stats[move] += 1

def sd_layers(c, stats, faces=None):
    """1-3 on every boundary triangle, then per old edge 1-3 + 2-2 (3.4)."""
    old = boundary_edges(c)
    for f in c.bfaces():
        step_checked(c, 13, f, stats)
    V, E = c.classes()
    todo = [E.f((s[0][0], s[0][2], s[0][3])) for s in boundary_edges(c)
            if E.f((s[0][0], s[0][2], s[0][3])) in
            {E.f((o[0][0], o[0][2], o[0][3])) for o in old}]
    keys = [(o[0][0], o[0][2], o[0][3]) for o in old]
    for key in keys:
        V, E = c.classes()
        def find():
            V, E = c.classes()
            k = {E.f(key), E.f((key[0], key[2], key[1]))}
            for s in boundary_edges(c):
                if E.f((s[0][0], s[0][2], s[0][3])) in k: return s
            raise AssertionError("edge lost")
        s = find()
        t1, i1, a, b = s[0]
        # 1-3 in one of the two triangles, then 2-2 removing the old edge
        n = c.n
        step_checked(c, 13, (t1, i1), stats)
        step_checked(c, 22, find(), stats)

def staircase():
    T = [("h", "v", "d"), ("v", "h", "d")]     # edges e01,e12,e02
    c = C(); faces = {}
    for tri in T:
        e = {(0, 1): tri[0], (1, 2): tri[1], (0, 2): tri[2]}
        def name(p, q):
            (i, l), (j, m) = p, q
            if i == j: return "t"
            assert i < j and l <= m
            return ("x" if m == 0 else "y" if l == 1 else "dl") + e[i, j]
        for tet in ([(0,0),(1,0),(2,0),(2,1)], [(0,0),(1,0),(1,1),(2,1)], [(0,0),(0,1),(1,1),(2,1)]):
            n = c.add()
            for i in range(4):
                fv = [v for v in range(4) if v != i]
                key = (name(tet[fv[0]], tet[fv[1]]), name(tet[fv[1]], tet[fv[2]]), name(tet[fv[0]], tet[fv[2]]))
                faces.setdefault(key, []).append((n, i, fv))
    for key, l in faces.items():
        assert len(l) <= 2, key
        if len(l) == 2:
            (t, i, fv), (t2, j, gv) = l
            p = [None]*4; p[i] = j
            for a, b in zip(fv, gv): p[a] = b
            c.glue(t, i, t2, tuple(p))
    return c

def one_tet():
    for i, j in itertools.combinations(range(4), 2):
        for p in itertools.permutations(range(4)):
            if p[i] != j: continue
            c = C(1); c.glue(0, i, 0, p); yield c

def two_tet(rng, count):
    faces = [(t, i) for t in range(2) for i in range(4)]
    for _ in range(count):
        c = C(2); f = faces[:]; rng.shuffle(f)
        k = rng.choice([1, 2, 3])
        for m in range(k):
            (t, i), (t2, j) = f[2*m], f[2*m+1]
            p = rng.choice([p for p in itertools.permutations(range(4)) if p[i] == j])
            c.glue(t, i, t2, p)
        yield c

def features(c):
    V, E, L = c.check()
    selfedge = deg1 = tri2 = samepair = 0
    for t, i in c.bfaces():
        fv = [v for v in range(4) if v != i]
        ks = {frozenset((E.f((t,a,b)), E.f((t,b,a)))) for a, b in itertools.combinations(fv, 2)}
        if len(ks) < 3: selfedge += 1
    bf = c.bfaces()
    return selfedge

def run(c, rng, nrand, stats, layers=1):
    for _ in range(nrand):
        if rng.random() < 0.4 and c.bfaces():
            step_checked(c, 13, rng.choice(c.bfaces()), stats)
        else:
            es = [s for s in boundary_edges(c) if s[0][:2] != s[1][:2]]
            if es: step_checked(c, 22, rng.choice(es), stats)
    for _ in range(layers):
        sd_layers(c, stats)

if __name__ == "__main__":
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    stats = {13: 0, 22: 0}
    # T_min x I, two layers of sd at both ends
    c = staircase(); c.check()
    print("staircase: tets", c.n, "bfaces", len(c.bfaces()))
    sd_layers(c, stats); print(" after sd layers: bfaces", len(c.bfaces()))
    sd_layers(c, stats); print(" after sd^2 layers: bfaces", len(c.bfaces()))
    for _ in range(20):
        d = staircase(); run(d, rng, 25, stats, 1)
    print("staircase random runs ok", stats)
    valid = []; folded = 0
    for c in itertools.chain(one_tet(), two_tet(rng, 6000)):
        try: c.check()
        except (ValueError, AssertionError): continue
        if c.bfaces(): valid.append(c)
    nself = sum(features(c) > 0 for c in valid)
    print("valid bounded starting complexes:", len(valid), "with a boundary triangle having two sides on one edge:", nself)
    pick = [c for c in valid if features(c) > 0][:150] + [c for c in valid if features(c) == 0][:80]
    for c in pick:
        run(c.copy(), rng, 8, stats, 1)
    print("folded runs ok:", len(pick), "moves", stats)
    # negative controls: the checker can fail
    bad = 0; tot = 0
    for c in itertools.chain(one_tet(), two_tet(rng, 600)):
        tot += 1
        try: c.check()
        except (ValueError, AssertionError): bad += 1
    print("control: rejected non-manifold gluings", bad, "of", tot)

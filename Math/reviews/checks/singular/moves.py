"""Reviewer's own implementation of BK10 moves M1-M3 on cell decompositions whose open cells are unions of
open simplices of a Delta complex X. Every hypothesis of a move is tested before it is made."""
import itertools
import random

from dc import UF


class Cells:
    def __init__(s, X):
        s.X = X
        n = X.n
        s.cell = list(range(X.nf))  # open simplex -> cell id
        s.members = {i: [i] for i in range(X.nf)}
        s.cdim = {i: X.dim[i] for i in range(X.nf)}
        s.inc = [[] for _ in range(X.nf)]  # face -> list of (coface, positions in coface) facet incidences
        s.vert_of = [[X.fv(f, k) for k in range(X.dim[f] + 1)] for f in range(X.nf)]
        seen = set()
        s.facets = [None] * X.nf  # f -> list of (facet id, map facetpos->fpos)
        for f in range(X.nf):
            t, S = X.rep[f]
            L = []
            if len(S) > 1:
                for a in S:
                    T = tuple(b for b in S if b != a)
                    g = X.cls[t, T]
                    m = {X.pos[t, T, b]: X.pos[t, S, b] for b in T}
                    L.append((g, m))
                    s.inc[g].append((f, len(L) - 1))
            s.facets[f] = L

    def cells_of_dim(s, d):
        return [c for c in s.members if s.cdim[c] == d]

    def adjacent(s, c, d):
        """list of incidences (member of c of top dim d-? ) -> cells of dim d containing it"""
        res = {}
        for f in s.members[c]:
            if s.X.dim[f] == s.cdim[c]:
                res[f] = [s.cell[g] for g, _ in s.inc[f] if s.cdim[s.cell[g]] == s.cdim[c] + 1]
        return res

    def merge(s, parts, d):
        new = parts[0]
        for c in parts[1:]:
            for f in s.members[c]:
                s.cell[f] = new
                s.members[new].append(f)
            del s.members[c]
            del s.cdim[c]
        s.cdim[new] = d
        chi = sum((-1) ** s.X.dim[f] for f in s.members[new])
        assert chi == (-1) ** d, ("merged cell is not a ball by Euler char", d, chi)
        return new

    # ---- removal of a 1-cell (M2) / 2-cell (M3): returns list of parts or None
    def legal_remove(s, c):
        d = s.cdim[c]
        if d not in (1, 2) or d >= s.X.n:
            return None
        adj = s.adjacent(c, d + 1)
        pair = None
        for f, L in adj.items():
            if len(L) != 2 or L[0] == L[1]:
                return None
            p = frozenset(L)
            if pair is None:
                pair = p
            if p != pair:
                return None
        if not s.regular(c):
            return None
        F1, F2 = sorted(pair)
        return [F1, c, F2]

    def regular(s, c):
        """closed cell embedded: abstract closed disk/arc injects into the complex"""
        X = s.X
        d = s.cdim[c]
        tops = [f for f in s.members[c] if X.dim[f] == d]
        uf = UF()
        corners = [(f, S) for f in tops for r in range(1, d + 2) for S in itertools.combinations(range(d + 1), r)]
        # identify the faces of top simplices across interior (d-1)-faces of c
        inner = {}
        for f in tops:
            for i, (g, m) in enumerate(s.facets[f]):
                if s.cell[g] == c:
                    inner.setdefault(g, []).append((f, m))
        for f, S in corners:
            uf.f((f, S))
        for g, L in inner.items():
            assert len(L) == 2
            (f1, m1), (f2, m2) = L
            for r in range(1, X.dim[g] + 2):
                for P in itertools.combinations(range(X.dim[g] + 1), r):
                    uf.u((f1, tuple(sorted(m1[p] for p in P))), (f2, tuple(sorted(m2[p] for p in P))))
        # image of each abstract face
        img = {}
        for f, S in corners:
            t, full = X.rep[f]
            byp = {X.pos[t, full, a]: a for a in full}
            g = X.cls[t, tuple(sorted(byp[p] for p in S))]
            img[uf.f((f, S))] = g
        vals = list(img.values())
        return len(vals) == len(set(vals))

    # ---- M1
    def legal_vertex(s, v):
        X = s.X
        if s.cdim.get(s.cell[v]) != 0:
            return None
        ends = {}  # node (edge,end) -> cell
        for e, i in s.inc[v]:
            if s.cdim[s.cell[e]] <= 2:
                ends[(e, i)] = s.cell[e]
        arcs = []  # (node, node, cell)
        for f in range(X.nf):
            if X.dim[f] == 2 and s.cdim[s.cell[f]] == 2:
                for k in range(3):
                    if s.vert_of[f][k] != v:
                        continue
                    nodes = []
                    for g, m in s.facets[f]:
                        if k in m.values():
                            epos = next(a for a, b in m.items() if b == k)
                            i = next(j for j, (w, mm) in enumerate(s.facets[g]) if list(mm.values()) == [epos])
                            nodes.append((g, i))
                    assert len(nodes) == 2
                    arcs.append((nodes[0], nodes[1], s.cell[f]))
        real = [nd for nd, c in ends.items() if s.cdim[c] == 1]
        if len(real) != 2 or ends[real[0]] == ends[real[1]]:
            return None
        adj = {nd: [] for nd in ends}
        for k, (a, b, c) in enumerate(arcs):
            adj[a].append((b, k))
            adj[b].append((a, k))
        used = set()
        leaves = []
        for b0, k0 in adj[real[0]]:
            cur, k = b0, k0
            used.add(k)
            cells = {arcs[k][2]}
            while cur not in real:
                if len(adj[cur]) != 2:
                    return None
                cur, k = next((x, j) for x, j in adj[cur] if j != k)
                used.add(k)
                cells.add(arcs[k][2])
            if cur != real[1] or len(cells) != 1:
                return None
            leaves.append(cells.pop())
        if len(used) != len(arcs) or not leaves or len(set(leaves)) != len(leaves):
            return None
        return [ends[real[0]], s.cell[v], ends[real[1]]]

    def apply_M1(s, parts):
        s.merge(parts, 1)

    def apply_remove(s, parts):
        s.merge(parts, s.cdim[parts[0]])


def reduce_to(X, carrier, D, rng, max_tries=1):
    """greedy random search: moves merging cells only inside one open simplex of D (carrier), until the cells are
    exactly the open simplices of D. Returns (success, number of moves, remaining excess)."""
    C = Cells(X)
    car = [carrier[f] for f in range(X.nf)]
    cnt = {}
    for f in range(X.nf):
        cnt[car[f]] = cnt.get(car[f], 0) + 1
    moves = 0
    while True:
        cand = [c for c in list(C.members) if len(C.members[c]) < cnt[car[C.members[c][0]]]]
        rng.shuffle(cand)
        # higher-dimensional removals first
        cand.sort(key=lambda c: -C.cdim[c])
        if rng.random() < 0.3:
            rng.shuffle(cand)
        done = False
        for c in cand:
            if c not in C.members:
                continue
            d = C.cdim[c]
            if d == 0:
                parts = C.legal_vertex(C.members[c][0])
            elif d < X.n:
                parts = C.legal_remove(c)
            else:
                continue
            if parts is None:
                continue
            if len({car[C.members[p][0]] for p in parts}) != 1:
                continue
            if d == 0:
                C.apply_M1(parts)
            else:
                C.apply_remove(parts)
            moves += 1
            done = True
            break
        if not done:
            excess = len(C.members) - len(cnt)
            return excess == 0, moves, excess

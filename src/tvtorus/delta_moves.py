"""Delta-complex 3-manifolds given by face gluings, explicit moves on them, and their TV state sum (open point (C2)).

Used to check Math/Proofs/singular-complexes.md.  Independent of ``projectors.py`` and ``tv_state_sum.py``.

A complex has tetrahedra ``t`` with vertex slots 0..3; ``glue[t][f] = (t2, p)`` glues the face opposite slot ``f`` of
``t`` to the face opposite slot ``p[f]`` of ``t2``, slot ``i != f`` going to slot ``p[i]``; ``None`` marks a boundary face.
Every cell (vertex, edge, face) is an orbit of pairs (t, set of slots), so identified and self-glued cells are allowed.
"""
from __future__ import annotations

import itertools
import math
from collections import defaultdict

import numpy as np

SLOTS = (0, 1, 2, 3)


def _fs(*a):
    return frozenset(a)


class Complex:
    def __init__(self):
        self.glue: dict[int, list] = {}
        self._next = 0
        self.markers: dict[object, tuple[int, frozenset]] = {}  # tracked cells: key -> (tet, slot set)
        self._cells = None

    # ------------------------------------------------------------------ construction
    def add(self):
        t = self._next
        self._next += 1
        self.glue[t] = [None] * 4
        self._cells = None
        return t

    def join(self, t, f, t2, p):
        """p: dict slot -> slot (a permutation of 0..3)."""
        f2 = p[f]
        assert self.glue[t][f] is None and self.glue[t2][f2] is None and (t, f) != (t2, f2)
        self.glue[t][f] = (t2, dict(p))
        self.glue[t2][f2] = (t, {b: a for a, b in p.items()})
        self._cells = None

    def copy(self):
        c = Complex()
        c.glue = {t: list(g) for t, g in self.glue.items()}
        c._next = self._next
        c.markers = dict(self.markers)
        return c

    # ------------------------------------------------------------------ cells
    def cells(self):
        """Dict: (t, frozenset of slots) -> cell id, for every face of every tetrahedron (dimensions 0..2)."""
        if self._cells is not None:
            return self._cells
        subsets = [_fs(*s) for r in (1, 2, 3) for s in itertools.combinations(SLOTS, r)]
        parent = {(t, s): (t, s) for t in self.glue for s in subsets}

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for t, g in self.glue.items():
            for f in SLOTS:
                if g[f] is None:
                    continue
                t2, p = g[f]
                for s in subsets:
                    if f not in s:
                        a, b = find((t, s)), find((t2, _fs(*(p[i] for i in s))))
                        if a != b:
                            parent[a] = b
        ids, out = {}, {}
        for x in parent:
            out[x] = ids.setdefault(find(x), len(ids))
        self._cells = out
        return out

    def boundary_faces(self):
        return [(t, f) for t, g in self.glue.items() for f in SLOTS if g[f] is None]

    def boundary_cells(self):
        c = self.cells()
        out = set()
        for t, f in self.boundary_faces():
            rest = [i for i in SLOTS if i != f]
            for r in (1, 2, 3):
                for s in itertools.combinations(rest, r):
                    out.add(c[(t, _fs(*s))])
        return out

    # ------------------------------------------------------------------ verification
    def check_manifold(self):
        """Raise unless every edge/face identification is consistent and every vertex link is a sphere (interior
        vertex) or a disc (boundary vertex).  Together with the edge condition this makes |complex| a 3-manifold."""
        c = self.cells()
        # no edge is identified with itself reversed: orient edges and propagate
        orient = {}
        for t in self.glue:
            for a, b in itertools.combinations(SLOTS, 2):
                key = (t, _fs(a, b))
                if key in orient:
                    continue
                orient[key] = (a, b)
                stack = [key]
                while stack:
                    u, e = stack.pop()
                    x, y = orient[(u, e)]
                    for f in SLOTS:
                        if f in e or self.glue[u][f] is None:
                            continue
                        v, p = self.glue[u][f]
                        k2 = (v, _fs(p[x], p[y]))
                        if k2 not in orient:
                            orient[k2] = (p[x], p[y])
                            stack.append(k2)
                        else:
                            assert orient[k2] == (p[x], p[y]), "edge identified with itself reversed"
        bcells = self.boundary_cells()
        # vertex links: triangle (t, v) with corners (t, {v,w}) and sides (t, {v,w,x})
        star = defaultdict(list)
        for t in self.glue:
            for v in SLOTS:
                star[c[(t, _fs(v))]].append((t, v))
        for vid, tris in star.items():
            n_tri = len(tris)
            corners = defaultdict(list)  # link vertex = edge END at this vertex
            sides = defaultdict(int)
            # link vertices: orbits of (t, v, w) under gluings
            par = {(t, v, w): (t, v, w) for t, v in tris for w in SLOTS if w != v}

            def find(x):
                while par[x] != x:
                    par[x] = par[par[x]]
                    x = par[x]
                return x

            adj = {tr: [] for tr in tris}
            boundary_sides = []
            n_int_sides = 0
            for t, v in tris:
                for f in SLOTS:
                    if f == v:
                        continue
                    if self.glue[t][f] is None:
                        boundary_sides.append((t, v, f))
                        continue
                    t2, p = self.glue[t][f]
                    n_int_sides += 1
                    adj[(t, v)].append((t2, p[v]))
                    for w in SLOTS:
                        if w not in (v, f):
                            par[find((t, v, w))] = find((t2, p[v], p[w]))
            seen, stack = {tris[0]}, [tris[0]]
            while stack:
                x = stack.pop()
                for y in adj[x]:
                    if y not in seen:
                        seen.add(y)
                        stack.append(y)
            assert len(seen) == n_tri, "vertex link disconnected"
            V = len({find(x) for x in par})
            E = n_int_sides // 2 + len(boundary_sides)
            chi = V - E + n_tri
            if vid in bcells:
                ends = defaultdict(list)
                for t, v, f in boundary_sides:
                    for w in SLOTS:
                        if w not in (v, f):
                            ends[find((t, v, w))].append((t, v, f))
                assert all(len(x) == 2 for x in ends.values()), "boundary of vertex link is not a 1-manifold"
                # connected boundary circle
                nb = defaultdict(set)
                for a, b in ends.values():
                    nb[a].add(b)
                    nb[b].add(a)
                s0 = boundary_sides[0]
                seen, stack = {s0}, [s0]
                while stack:
                    x = stack.pop()
                    for y in nb[x]:
                        if y not in seen:
                            seen.add(y)
                            stack.append(y)
                assert len(seen) == len(boundary_sides), "vertex link has several boundary circles"
                assert chi == 1, f"boundary vertex link has chi={chi}"
            else:
                assert not boundary_sides and chi == 2, f"interior vertex link has chi={chi}"
        return True

    def is_simplicial(self):
        """Every tetrahedron has four distinct vertices and every cell is determined by its vertex set."""
        c = self.cells()
        by_vertices = {}
        for t in self.glue:
            verts = [c[(t, _fs(i))] for i in SLOTS]
            if len(set(verts)) != 4:
                return False
            for r in (2, 3):
                for s in itertools.combinations(SLOTS, r):
                    key = _fs(*(verts[i] for i in s))
                    if by_vertices.setdefault(key, c[(t, _fs(*s))]) != c[(t, _fs(*s))]:
                        return False
        tets = {_fs(*(c[(t, _fs(i))] for i in SLOTS)) for t in self.glue}
        return len(tets) == len(self.glue)

    def triangles_have_distinct_edges(self):
        """Hypothesis (S) of Theorem A: no triangle has two sides on the same edge."""
        c = self.cells()
        for t in self.glue:
            for f in itertools.combinations(SLOTS, 3):
                if len({c[(t, _fs(*e))] for e in itertools.combinations(f, 2)}) != 3:
                    return False
        return True

    # ------------------------------------------------------------------ replacing a ball
    def replace(self, olds, labels, news):
        """Replace the tetrahedra ``olds`` (forming an abstract simplicial ball) by ``news``.

        labels[t] = {slot: label} is the abstract vertex labelling of the ball; faces of old tets with equal label triples
        that are glued in the complex are the ball's interior faces.  ``news`` is a list of 4-tuples of labels.  The
        boundary faces of the ball keep their external gluings (possibly to one another)."""
        olds = list(olds)
        internal, bnd = set(), {}
        lab_faces = defaultdict(list)
        for t in olds:
            assert len(set(labels[t].values())) == 4
            for f in SLOTS:
                lab_faces[_fs(*(labels[t][i] for i in SLOTS if i != f))].append((t, f))
        for tri, occ in lab_faces.items():
            if len(occ) == 2:
                (t, f), (t2, f2) = occ
                g = self.glue[t][f]
                assert g is not None and g[0] == t2 and g[1][f] == f2, "ball faces are not glued in the complex"
                assert all(labels[t2][g[1][i]] == labels[t][i] for i in SLOTS if i != f)
                internal.update(occ)
            else:
                assert len(occ) == 1
                bnd[tri] = occ[0]
        # external gluings, in labels
        where = {occ: tri for tri, occ in bnd.items()}
        external = []  # (tri, other, labelmap) with other = ('ball', tri2) or ('out', t2, f2, {label: slot})
        done = set()
        for tri, (t, f) in bnd.items():
            g = self.glue[t][f]
            if g is None or (t, f) in done:
                continue
            t2, p = g
            f2 = p[f]
            if t2 in olds:
                assert (t2, f2) in where, "external gluing to an interior face"
                tri2 = where[(t2, f2)]
                external.append((tri, ("ball", tri2), {labels[t][i]: labels[t2][p[i]] for i in SLOTS if i != f}))
                done.add((t2, f2))
            else:
                external.append((tri, ("out", t2, f2), {labels[t][i]: p[i] for i in SLOTS if i != f}))
        old_markers = {}
        for key, (t, s) in self.markers.items():
            if t in olds:
                old_markers[key] = _fs(*(labels[t][i] for i in s))
        for t in olds:
            for f in SLOTS:
                g = self.glue[t][f]
                if g is not None and g[0] not in olds:
                    self.glue[g[0]][g[1][f]] = None
            del self.glue[t]
        self._cells = None
        new_ids, newlab, new_faces = [], {}, defaultdict(list)
        for tet in news:
            assert len(set(tet)) == 4
            t = self.add()
            new_ids.append(t)
            newlab[t] = dict(enumerate(tet))
            for f in SLOTS:
                new_faces[_fs(*(tet[i] for i in SLOTS if i != f))].append((t, f))
        for tri, occ in new_faces.items():
            if len(occ) == 2:
                assert tri not in bnd, "new ball has a different boundary"
                (t, f), (t2, f2) = occ
                p = {i: next(j for j, l in newlab[t2].items() if l == newlab[t][i]) for i in SLOTS if i != f}
                p[f] = f2
                self.join(t, f, t2, p)
            else:
                assert len(occ) == 1 and tri in bnd, "new ball has a different boundary"
        assert all(tri in new_faces and len(new_faces[tri]) == 1 for tri in bnd)
        slot = {t: {l: i for i, l in newlab[t].items()} for t in new_ids}
        for tri, other, lm in external:
            (t, f) = new_faces[tri][0]
            if other[0] == "ball":
                (t2, f2) = new_faces[other[1]][0]
                p = {i: slot[t2][lm[newlab[t][i]]] for i in SLOTS if i != f}
            else:
                _, t2, f2 = other
                p = {i: lm[newlab[t][i]] for i in SLOTS if i != f}
            p[f] = f2
            self.join(t, f, t2, p)
        for key, labs in old_markers.items():
            hit = [t for t in new_ids if labs <= set(newlab[t].values())]
            if hit:
                self.markers[key] = (hit[0], _fs(*(slot[hit[0]][l] for l in labs)))
            else:
                del self.markers[key]
        return new_ids

    # ------------------------------------------------------------------ interior moves
    def move14(self, t):
        a, b, c, d = 0, 1, 2, 3
        return self.replace([t], {t: {i: i for i in SLOTS}},
                            [("m", b, c, d), (a, "m", c, d), (a, b, "m", d), (a, b, c, "m")])

    def move23(self, t, f):
        t2, p = self.glue[t][f]
        assert t2 != t, "2-3 needs two distinct tetrahedra"
        l1 = {i: i for i in SLOTS}
        l1[f] = "p"
        l2 = {p[i]: i for i in SLOTS if i != f}
        l2[p[f]] = "q"
        x, y, z = [i for i in SLOTS if i != f]
        return self.replace([t, t2], {t: l1, t2: l2}, [("p", "q", x, y), ("p", "q", y, z), ("p", "q", z, x)])

    def edge_cycle(self, t, e):
        """Tetrahedra around the interior edge e of t, with labels u, w (the edge) and p0..p_{n-1} (the link)."""
        u, w = sorted(e)
        a, b = [i for i in SLOTS if i not in e]
        out = []
        cur, cu, cw, ca, cb, idx = t, u, w, a, b, 0
        while True:
            out.append((cur, {cu: "u", cw: "w", ca: ("p", idx), cb: ("p", idx + 1)}))
            g = self.glue[cur][ca]
            assert g is not None, "edge is not interior"
            t2, p = g
            cur, cu, cw, ca, cb = t2, p[cu], p[cw], p[cb], p[ca]
            idx += 1
            if cur == t and {cu, cw} == {u, w}:
                assert (cu, cw, ca, cb) == (u, w, a, b)
                break
            assert idx <= len(self.glue) * 6
        n = idx
        for _, lab in out:
            for s, v in list(lab.items()):
                if isinstance(v, tuple):
                    lab[s] = ("p", v[1] % n)
        assert len({x for x, _ in out}) == n, "a tetrahedron occurs twice around the edge"
        return out

    def move32(self, t, e):
        cyc = self.edge_cycle(t, e)
        assert len(cyc) == 3
        p = [("p", i) for i in range(3)]
        return self.replace([x for x, _ in cyc], dict(cyc), [("u", *p), ("w", *p)])

    # ------------------------------------------------------------------ stellar subdivisions of interior cells
    def subdivide_face(self, key, check=None):
        """Stellar subdivision of the tracked interior face = 1-4 then 2-3 (Barrett-Westbury Lemma 4.8)."""
        t, s = self.markers[key]
        f = next(i for i in SLOTS if i not in s)
        t2, p = self.glue[t][f]
        x, y, z = sorted(s)
        opp = p[f]
        verts2 = (p[x], p[y], p[z])
        del self.markers[key]
        new = self.move14(t)
        if check:
            check(self)
        # the new tetrahedron containing the face is the one whose slot f is the apex m
        m = new[f]
        g = self.glue[m][f]
        assert g is not None and g[0] != m and g[1][f] == opp and (g[1][x], g[1][y], g[1][z]) == verts2
        self.move23(m, f)
        if check:
            check(self)

    def subdivide_edge(self, key, check=None):
        """Stellar subdivision of the tracked interior edge: one 1-4, (n-2) 2-3, one 3-2 (Barrett-Westbury Lemma 4.9)."""
        t, e = self.markers.pop(key)
        cyc = self.edge_cycle(t, e)
        n = len(cyc)
        assert n >= 2
        first, lab = cyc[0]
        inv = {v: s for s, v in lab.items()}
        su, sw = inv["u"], inv["w"]
        new = self.move14(first)
        if check:
            check(self)
        # new[s] = tetrahedron with slot s replaced by the apex m.  The two containing the edge {u,w} are those with
        # s = the slot of p0 or p1; start at the one containing p1 (s = slot of p0) and walk towards p2.
        cur = new[inv[("p", 0)]]          # (u, w, m, p1): m sits in the slot of p0
        cu, cw, cm, cp = su, sw, inv[("p", 0)], inv[("p", 1)]
        for _ in range(n - 2):
            # 2-3 across the face (u, w, p_i) of cur, i.e. the face opposite the apex m
            t2, p = self.glue[cur][cm]
            nu, nw, np_old = p[cu], p[cw], p[cp]
            apex = p[cm]
            new3 = self.move23(cur, cm)
            if check:
                check(self)
            # move23 labels: p = slot cm of cur ("m"), q = apex; new tets (p,q,x,y) with x,y among the face slots
            face = [i for i in SLOTS if i != cm]
            pairs = [(face[0], face[1]), (face[1], face[2]), (face[2], face[0])]
            j = pairs.index(next(pr for pr in pairs if set(pr) == {cu, cw}))
            cur = new3[j]
            a, b = pairs[j]
            slot_of = {"m": 0, "q": 1, a: 2, b: 3}
            cu, cw, cm, cp = slot_of[cu], slot_of[cw], 0, 1
            del nu, nw, np_old, apex, t2
        self.move32(cur, _fs(cu, cw))
        if check:
            check(self)

    def interior_barycentric(self, check=None):
        """Barycentric subdivision relative to the boundary, by 1-4, 2-3 and 3-2 moves only."""
        c = self.cells()
        bcells = self.boundary_cells()
        for t in self.glue:
            for r in (2, 3):
                for s in itertools.combinations(SLOTS, r):
                    cid = c[(t, _fs(*s))]
                    if cid not in bcells:
                        self.markers.setdefault((r, cid), (t, _fs(*s)))
        faces = [k for k in self.markers if k[0] == 3]
        edges = [k for k in self.markers if k[0] == 2]
        for t in list(self.glue):
            self.move14(t)
            if check:
                check(self)
        for k in faces:
            self.subdivide_face(k, check)
        for k in edges:
            self.subdivide_edge(k, check)

    # ------------------------------------------------------------------ boundary layers
    def layer13(self, t, f):
        """Attach a tetrahedron to the boundary face f of t.  Returns (new tet, apex slot 3, slot map)."""
        assert self.glue[t][f] is None
        n = self.add()
        rest = [i for i in SLOTS if i != f]
        self.join(n, 3, t, {0: rest[0], 1: rest[1], 2: rest[2], 3: f})
        return n, rest

    def layer22(self, t, f, e):
        """Attach a tetrahedron along the two boundary faces sharing the boundary edge e of face (t, f)."""
        assert self.glue[t][f] is None and f not in e
        u, w = sorted(e)
        x = next(i for i in SLOTS if i not in (f, u, w))
        # walk around the edge to the other boundary face
        cur, cu, cw, cin, cout = t, u, w, f, x  # cross the face opposite cout
        while self.glue[cur][cout] is not None:
            t2, p = self.glue[cur][cout]
            cur, cu, cw, cin, cout = t2, p[cu], p[cw], p[cout], p[cin]
        other, of, y = cur, cout, cin
        assert (other, of) != (t, f), "both sides of the edge lie in one boundary triangle"
        n = self.add()
        # new tet slots 0=u, 1=w, 2=x (third vertex of face 1), 3=y (third vertex of face 2)
        self.join(n, 3, t, {0: u, 1: w, 2: x, 3: f})
        self.join(n, 2, other, {0: cu, 1: cw, 3: y, 2: of})
        return n

    # ------------------------------------------------------------------ state sum
    def edge_data(self):
        c = self.cells()
        bcells = self.boundary_cells()
        edges, verts = [], set()
        tet_edges = []
        order = ((0, 1), (1, 2), (0, 2), (2, 3), (0, 3), (1, 3))  # 6j slot order {e01 e12 e02; e23 e03 e13}
        for t in self.glue:
            tet_edges.append([c[(t, _fs(*e))] for e in order])
            verts.update(c[(t, _fs(i))] for i in SLOTS)
            edges.extend(tet_edges[-1])
        edges = list(dict.fromkeys(edges))
        return tet_edges, edges, verts, bcells


# ---------------------------------------------------------------------------------------------- builders
def staircase(triangles):
    """Prism triangulation of N x [0,1] for a closed Delta surface N given as ordered triangles
    (v0, v1, v2, e01, e12, e02) (edges directed from the earlier to the later slot).

    Returns (complex, bottom, top): bottom[ti] = (tet, (slot of v0, v1, v2)) is the boundary face over triangle ti."""
    X = Complex()
    pieces = []
    for ti, tri in enumerate(triangles):
        P = lambda s, l: (s, l)
        tets = [(P(0, 0), P(1, 0), P(2, 0), P(2, 1)), (P(0, 0), P(1, 0), P(1, 1), P(2, 1)),
                (P(0, 0), P(0, 1), P(1, 1), P(2, 1))]
        ids = [X.add() for _ in range(3)]
        pieces.append(list(zip(ids, tets)))

    def glue_by_points(t, pts, t2, pts2, pm):
        """glue the face of t whose points map under pm to a face of t2."""
        face = [i for i in range(4) if pts[i] in pm]
        assert len(face) == 3
        p = {i: pts2.index(pm[pts[i]]) for i in face}
        f = next(i for i in range(4) if i not in face)
        p[f] = next(i for i in range(4) if i not in p.values())
        X.join(t, f, t2, p)

    for pc in pieces:
        for (a, b) in ((0, 1), (1, 2)):
            (t, pts), (t2, pts2) = pc[a], pc[b]
            glue_by_points(t, pts, t2, pts2, {x: x for x in pts if x in pts2})
    # vertical faces over the edges
    sides = defaultdict(list)
    for ti, tri in enumerate(triangles):
        for (s1, s2), e in zip(((0, 1), (1, 2), (0, 2)), tri[3:]):
            for kind in ("A", "B"):
                pts_needed = [(s1, 0), (s2, 0), (s2, 1)] if kind == "A" else [(s1, 0), (s1, 1), (s2, 1)]
                t, pts = next((t, pts) for t, pts in pieces[ti] if all(x in pts for x in pts_needed))
                sides[(e, kind)].append((t, pts, pts_needed))
    for occ in sides.values():
        assert len(occ) == 2, "surface is not closed"
        (t, pts, a), (t2, pts2, b) = occ
        glue_by_points(t, pts, t2, pts2, dict(zip(a, b)))
    bottom, top = [], []
    for ti in range(len(triangles)):
        t, pts = pieces[ti][0]
        bottom.append((t, tuple(pts.index((s, 0)) for s in range(3))))
        t, pts = pieces[ti][2]
        top.append((t, tuple(pts.index((s, 1)) for s in range(3))))
    return X, bottom, top


class Surface:
    """Abstract closed Delta surface together with its copies on the boundary of a complex.

    tri[i] = [vertex ids (3), edge ids (e01, e12, e02)]; copies[c][i] = (tet, slots of the three vertices).
    ``history`` records the 1-3 / 2-2 moves, from which the layer operator Phi is built (``phi_matrix``)."""

    def __init__(self, triangles, copies):
        self.tri = [[list(t[:3]), list(t[3:])] for t in triangles]
        self.copies = [list(c) for c in copies]
        self.nv = 1 + max(v for t in self.tri for v in t[0])
        self.ne = 1 + max(e for t in self.tri for e in t[1])
        self.history = []

    def triangles(self):
        return [tuple(v) + tuple(e) for v, e in self.tri]

    def mark(self, X):
        """Track the boundary edges of every copy through interior moves."""
        for c, cp in enumerate(self.copies):
            for i, (v, e) in enumerate(self.tri):
                t, s = cp[i]
                for (a, b), eid in zip(((0, 1), (1, 2), (0, 2)), e):
                    X.markers[("bd", c, eid)] = (t, _fs(s[a], s[b]))

    def marked_edge_cells(self, X, c):
        cl = X.cells()
        return {k[2]: cl[loc] for k, loc in X.markers.items() if k[0] == "bd" and k[1] == c}

    def edge_cells(self, X, c):
        """abstract edge id -> boundary edge cell of copy c."""
        cl = X.cells()
        out = {}
        for i, (v, e) in enumerate(self.tri):
            t, s = self.copies[c][i]
            for (a, b), eid in zip(((0, 1), (1, 2), (0, 2)), e):
                cid = cl[(t, _fs(s[a], s[b]))]
                assert out.setdefault(eid, cid) == cid
        return out

    # -------------------------------------------------------------- moves
    def move13(self, X, i):
        v, (e01, e12, e02) = self.tri[i]
        a, b, c = v
        m, pa, pb, pc = self.nv, self.ne, self.ne + 1, self.ne + 2
        self.nv += 1
        self.ne += 3
        j1, j2 = len(self.tri), len(self.tri) + 1
        # children (a,b,m), (b,c,m), (a,c,m): vertex order keeps the old edge as e01
        self.tri[i] = [[a, b, m], [e01, pb, pa]]
        self.tri.append([[b, c, m], [e12, pc, pb]])
        self.tri.append([[a, c, m], [e02, pc, pa]])
        for cp in self.copies:
            t, (sa, sb, sc) = cp[i]
            f = next(x for x in SLOTS if x not in (sa, sb, sc))
            n, rest = X.layer13(t, f)
            A, B, C = rest.index(sa), rest.index(sb), rest.index(sc)
            cp[i] = (n, (A, B, 3))
            cp.append((n, (B, C, 3)))
            cp.append((n, (A, C, 3)))
        self.history.append(("13", (e01, e12, e02), (pa, pb, pc)))
        return j1, j2

    def move22(self, X, edge):
        occ = [(i, s) for i, (v, e) in enumerate(self.tri) for s in range(3) if e[s] == edge]
        assert len(occ) == 2 and occ[0][0] != occ[1][0], "flip needs two distinct triangles"
        (i, si), (j, sj) = occ
        pairs = ((0, 1), (1, 2), (0, 2))

        def data(k, s):
            v, e = self.tri[k]
            pu, pw = pairs[s]
            px = 3 - pu - pw
            eux = e[pairs.index(tuple(sorted((pu, px))))]
            ewx = e[pairs.index(tuple(sorted((pw, px))))]
            return pu, pw, px, v[pu], v[pw], v[px], eux, ewx

        iu, iw, ix, u, w, x, eux, ewx = data(i, si)
        ju, jw, jx, u2, w2, y, euy, ewy = data(j, sj)
        if (u2, w2) != (u, w):  # opposite orientation in the second triangle
            ju, jw, euy, ewy = jw, ju, ewy, euy
            assert (w2, u2) == (u, w)
        f = self.ne
        self.ne += 1
        for cp in self.copies:
            t, s = cp[i]
            face = next(z for z in SLOTS if z not in s)
            su, sw, sx = s[iu], s[iw], s[ix]
            n = X.layer22(t, face, _fs(su, sw))
            # layer22 slots: 0 = lower of (su, sw), 1 = higher, 2 = third vertex of the first face, 3 = of the second
            U, W = (0, 1) if su < sw else (1, 0)
            cp[i] = (n, (U, 2, 3))
            cp[j] = (n, (W, 2, 3))
        self.tri[i] = [[u, x, y], [eux, f, euy]]
        self.tri[j] = [[w, x, y], [ewx, f, ewy]]
        self.history.append(("22", (eux, ewx, ewy, euy), edge, f))

    def barycentric(self, X):
        """Barycentric subdivision sd N by boundary layers: 1-3 in every triangle; then, for each old edge, 1-3 in one of
        its two adjacent triangles (the new vertex is the midpoint) followed by the flip of the old edge."""
        nf = len(self.tri)
        old = list(dict.fromkeys(e for v, es in self.tri for e in es))
        for i in range(nf):
            self.move13(X, i)
        for e in old:
            # the 1-3 children keep their old edge as e01, and so does the child that keeps the index i
            i = next(i for i, (v, es) in enumerate(self.tri) if es[0] == e)
            self.move13(X, i)
            self.move22(X, e)

    def is_simplicial(self):
        ev = {}
        for v, e in self.tri:
            if len(set(v)) != 3:
                return False
            for (a, b), eid in zip(((0, 1), (1, 2), (0, 2)), e):
                if ev.setdefault(_fs(v[a], v[b]), eid) != eid:
                    return False
        return len({_fs(*v) for v, e in self.tri}) == len(self.tri)

    def ordered(self):
        """Triangles of a surface without loop edges, re-ordered by vertex id (a Delta structure for the staircase)."""
        out = []
        for v, e in self.tri:
            assert len(set(v)) == 3, "a triangle has a repeated vertex"
            ev = {_fs(v[a], v[b]): eid for (a, b), eid in zip(((0, 1), (1, 2), (0, 2)), e)}
            a, b, c = sorted(v)
            out.append((a, b, c, ev[_fs(a, b)], ev[_fs(b, c)], ev[_fs(a, c)]))
        return out

    def ordered_simplicial(self):
        assert self.is_simplicial()
        return self.ordered()


def admissible(triangles, k):
    """All admissible labellings of the edges of a surface, as dicts edge id -> label."""
    edges = list(dict.fromkeys(e for t in triangles for e in t[3:]))
    # order edges so that triangles close early
    order, left = [], [tuple(t[3:]) for t in triangles]
    while left:
        left.sort(key=lambda t: sum(e not in order for e in set(t)))
        order += [e for e in dict.fromkeys(left.pop(0)) if e not in order]
    assert set(order) == set(edges)
    closes = defaultdict(list)
    for t in triangles:
        closes[max(order.index(e) for e in t[3:])].append(t[3:])
    out, lab = [], {}

    def rec(i):
        if i == len(order):
            out.append(dict(lab))
            return
        for x in range(k + 1):
            lab[order[i]] = x
            ok = all((lambda a, b, c: (a + b + c) % 2 == 0 and a + b + c <= 2 * k and abs(a - b) <= c <= a + b)(
                *(lab[e] for e in es)) for es in closes[i])
            if ok:
                rec(i + 1)
        del lab[order[i]]

    rec(0)
    return out


def phi_columns(G, TAU, triangles, history, *, vertex_weight=True):
    """Phi: H(N) -> H(N') of the recorded boundary moves, as a list of (labelling x of N, {key(x'): coefficient}).

    1-3 on (a,b,c): Phi = D^-1 v_p v_q v_r tau(tet with new edges p,q,r); 2-2 (old diagonal e, new f): v_e v_f tau, summed
    over e.  key = tuple of (edge id, label) sorted."""
    n = G.k + 1
    d = [float(G.dim(m)) for m in range(n)]
    D = math.sqrt(sum(x * x for x in d))
    v = [(1j) ** m * math.sqrt(d[m]) for m in range(n)]
    cols = []
    for x in admissible(triangles, G.k):
        state = {tuple(sorted(x.items())): 1.0 + 0j}
        for mv in history:
            new = defaultdict(complex)
            for key, amp in state.items():
                lab = dict(key)
                if mv[0] == "13":
                    _, (e01, e12, e02), (pa, pb, pc) = mv
                    for p, q, r in itertools.product(range(n), repeat=3):
                        # tetrahedron [a,b,c,m]: 6j slots {e01 e12 e02; e23=cm e03=am e13=bm}
                        t = TAU[lab[e01], lab[e12], lab[e02], r, p, q]
                        if t == 0:
                            continue
                        w = v[p] * v[q] * v[r] * t * (1 / D if vertex_weight else 1.0)
                        l2 = dict(lab)
                        l2[pa], l2[pb], l2[pc] = p, q, r
                        new[tuple(sorted(l2.items()))] += amp * w
                else:
                    _, (eux, ewx, ewy, euy), e, f = mv
                    for y in range(n):
                        # tetrahedron [u,w,x,y]: {uw wx ux; xy uy wy}
                        t = TAU[lab[e], lab[ewx], lab[eux], y, lab[euy], lab[ewy]]
                        if t == 0:
                            continue
                        l2 = dict(lab)
                        del l2[e]
                        l2[f] = y
                        new[tuple(sorted(l2.items()))] += amp * v[lab[e]] * v[y] * t
            state = {k_: a for k_, a in new.items() if abs(a) > 1e-14}
        cols.append((x, state))
    return cols


# ---------------------------------------------------------------------------------------------- numerics
def tau_array(G, plain: bool = False):
    """tau = i^{-(sum of twice-spins)} {6j} (= Dittrich-Geiller's G); plain=True drops the phase (negative control)."""
    n = G.k + 1
    T = np.zeros((n,) * 6, dtype=complex)
    for idx in np.ndindex(*(n,) * 6):
        x = G.sixj(*idx)
        if x != 0:
            T[idx] = x if plain else x * (-1j) ** sum(idx)
    return T


def elimination_order(scopes, todo, max_width=26, tries=12, seed=0):
    """Min-fill (randomised ties, a few restarts) elimination order for the variables in ``todo``."""
    base = defaultdict(set)
    for sc in scopes:
        for v in sc:
            base[v].update(u for u in sc if u != v)
    rng = np.random.default_rng(seed)
    best = None
    for _ in range(tries):
        g = {v: set(n) for v, n in base.items()}
        left, order, width = set(todo), [], 0

        def fill(v):
            nb = list(g[v])
            return sum(1 for i, a in enumerate(nb) for b in nb[i + 1:] if b not in g[a])

        score = {v: fill(v) for v in left}
        while left:
            m = min((score[v], len(g[v])) for v in left)
            v = [v for v in sorted(left, key=repr) if (score[v], len(g[v])) == m]
            v = v[int(rng.integers(len(v)))]
            width = max(width, len(g[v]) + 1)
            nb = g.pop(v)
            for a in nb:
                g[a].discard(v)
                g[a].update(nb - {a})
            dirty = set(nb)
            for a in nb:
                dirty.update(g[a])
            left.remove(v)
            order.append(v)
            for a in dirty & left:
                score[a] = fill(a)
        if best is None or width < best[0]:
            best = (width, order)
    if best and best[0] > max_width:
        raise MemoryError(f"contraction width {best[0]} exceeds the budget")
    return best[1] if best else []


def _rows_key(rows, cols, base):
    key = np.zeros(len(rows), dtype=np.int64)
    for c in cols:
        key = key * base + rows[:, c]
    return key


def contract_sparse(factors, out, max_rows=4_000_000):
    """As ``contract`` but on the supports only (rows of labels and values); admissibility keeps the supports small."""
    store, var_in = {}, defaultdict(set)
    base = 1
    for i, (vs, a) in enumerate(factors):
        a = np.asarray(a)
        if a.ndim:
            base = max(base, a.shape[0])
        nz = np.nonzero(a)
        rows = np.stack(nz, axis=1).astype(np.int8) if a.ndim else np.zeros((1, 0), np.int8)
        store[i] = (list(vs), rows, a[nz] if a.ndim else a.reshape(1))
        for v in vs:
            var_in[v].add(i)

    def join(f, g):
        va, ra, xa = f
        vb, rb, xb = g
        shared = [v for v in va if v in vb]
        assert len(shared) * math.log2(base) < 62
        ka = _rows_key(ra, [va.index(v) for v in shared], base)
        kb = _rows_key(rb, [vb.index(v) for v in shared], base)
        order = np.argsort(kb, kind="stable")
        kb = kb[order]
        lo, hi = np.searchsorted(kb, ka, "left"), np.searchsorted(kb, ka, "right")
        cnt = hi - lo
        total = int(cnt.sum())
        if total > max_rows:
            raise MemoryError(f"sparse contraction needs {total} rows")
        ia = np.repeat(np.arange(len(ka)), cnt)
        ib = order[np.arange(total) - np.repeat(np.cumsum(cnt) - cnt, cnt) + np.repeat(lo, cnt)]
        new = [v for v in vb if v not in va]
        rows = np.concatenate([ra[ia], rb[ib][:, [vb.index(v) for v in new]]], axis=1)
        return va + new, rows, xa[ia] * xb[ib]

    def marginal(f, v):
        vs, rows, x = f
        keep = [u for u in vs if u != v]
        cols = rows[:, [vs.index(u) for u in keep]]
        if not len(cols):
            return keep, cols, x[:0]
        if not keep:
            return keep, cols[:1], np.array([x.sum()])
        uniq, inv = np.unique(cols, axis=0, return_inverse=True)
        inv = inv.reshape(-1)
        val = np.bincount(inv, weights=x.real, minlength=len(uniq)) + 1j * np.bincount(inv, weights=x.imag,
                                                                                          minlength=len(uniq))
        return keep, uniq, val

    todo = set(var_in) - set(out)
    order = elimination_order([f[0] for f in factors], todo, max_width=62)
    nxt = len(factors)
    for v in order:
        ids = sorted(var_in[v], key=lambda i: len(store[i][1]))
        cur = store.pop(ids[0])
        rest = ids[1:]
        while rest:  # join the factor sharing most variables first
            i = max(rest, key=lambda i: (len(set(store[i][0]) & set(cur[0])), -len(store[i][1])))
            rest.remove(i)
            cur = join(cur, store.pop(i))
        cur = marginal(cur, v)
        var_in.pop(v)
        for s_ in var_in.values():
            s_.difference_update(ids)
        store[nxt] = cur
        for u in cur[0]:
            var_in[u].add(nxt)
        nxt += 1
    res = ([], np.zeros((1, 0), np.int8), np.array([1.0 + 0j]))
    for f in store.values():
        res = join(res, f)
    if set(res[0]) != set(out):
        raise ValueError("an output edge does not occur in the complex")
    if not out:
        return np.array(res[2].sum())
    dense = np.zeros((base,) * len(out), dtype=complex)
    perm = [res[0].index(v) for v in out]
    np.add.at(dense, tuple(res[1][:, perm].T), res[2])
    return dense


def contract(factors, out):
    """Sum of the product of factors (vars, array) over every variable not in ``out``; greedy variable elimination."""
    factors = list(factors)
    letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"

    def mul(fa, fb, keep):
        va, a = fa
        vb, b = fb
        allv = list(dict.fromkeys(list(va) + list(vb)))
        res = [v for v in allv if v in keep]
        m = {v: letters[i] for i, v in enumerate(allv)}
        expr = f"{''.join(m[v] for v in va)},{''.join(m[v] for v in vb)}->{''.join(m[v] for v in res)}"
        return res, np.einsum(expr, a, b)

    var_in = defaultdict(set)
    store = {}
    for i, f in enumerate(factors):
        store[i] = f
        for v in f[0]:
            var_in[v].add(i)
    nxt = len(factors)
    todo = set(var_in) - set(out)
    order = elimination_order([f[0] for f in factors], todo)
    for v in order:
        ids = sorted(var_in[v], key=lambda i: len(store[i][0]))
        others = defaultdict(int)
        for i in ids:
            for u in store[i][0]:
                others[u] += 1
        cur = store[ids[0]]
        for u in cur[0]:
            var_in[u].discard(ids[0])
        del store[ids[0]]
        for i in ids[1:]:
            f = store.pop(i)
            for u in f[0]:
                var_in[u].discard(i)
            keep = set(out) | {u for u in set(cur[0]) | set(f[0]) if var_in[u] or u != v}
            cur = mul(cur, f, keep)
        if v in cur[0]:
            ax = cur[0].index(v)
            cur = ([u for u in cur[0] if u != v], cur[1].sum(axis=ax))
        todo.discard(v)
        var_in.pop(v, None)
        store[nxt] = cur
        for u in cur[0]:
            var_in[u].add(nxt)
        nxt += 1
    res = ([], np.array(1.0 + 0j))
    for f in store.values():
        res = mul(res, f, set(res[0]) | set(f[0]))
    if set(res[0]) != set(out):
        raise ValueError("an output edge does not occur in the complex")
    perm = [res[0].index(v) for v in out]
    return np.transpose(res[1], perm) if out else res[1]


def state_sum(X, G, TAU, fixed=None, out=(), sparse=False):
    """Z = prod_bdry-vertices D^-1 prod_int-vertices D^-2 prod_bdry-edges v prod_int-edges v^2 prod_tets tau, summed
    over interior edge labels; boundary edge labels are fixed by ``fixed`` or left open in ``out`` (cell ids)."""
    fixed = dict(fixed or {})
    tet_edges, edges, verts, bcells = X.edge_data()
    n = G.k + 1
    d = np.array([float(G.dim(m)) for m in range(n)])
    D2 = float((d**2).sum())
    v = np.array([(1j) ** m * math.sqrt(d[m]) for m in range(n)])
    factors = []
    for ed in tet_edges:
        free = [e for e in dict.fromkeys(ed) if e not in fixed]
        grid = np.ix_(*[np.arange(n)] * len(free)) if free else ()
        idx = tuple(fixed[e] if e in fixed else grid[free.index(e)] for e in ed)
        factors.append((free, np.asarray(TAU[idx])))
    scalar = 1.0 + 0j
    for e in edges:
        w = v if e in bcells else v**2
        if e in fixed:
            scalar *= w[fixed[e]]
        else:
            factors.append(([e], w))
    for x in verts:
        scalar *= D2 ** (-0.5 if x in bcells else -1.0)
    return scalar * (contract_sparse if sparse else contract)(factors, list(out))


# ---------------------------------------------------------------------------------------------- Theorem A
def barycentric(X):
    """Barycentric subdivision of a gluing complex: tetrahedron (t, p), p a permutation of the slots, has vertex i at the
    barycentre of the face {p0..pi} of t.  Returns (complex, index {(t, p): new tet})."""
    Y = Complex()
    ix = {(t, p): Y.add() for t in X.glue for p in itertools.permutations(SLOTS)}
    for (t, p), n in ix.items():
        for i in range(3):  # across the face opposite vertex i < 3: swap p_i, p_{i+1}
            if Y.glue[n][i] is None:
                q = list(p)
                q[i], q[i + 1] = q[i + 1], q[i]
                Y.join(n, i, ix[(t, tuple(q))], {j: j for j in SLOTS})
        g = X.glue[t][p[3]]
        if g is not None and Y.glue[n][3] is None:
            t2, m = g
            Y.join(n, 3, ix[(t2, tuple(m[x] for x in p))], {j: j for j in SLOTS})
    return Y, ix


class CellDecomposition:
    """Coarsening of sd D by the removal moves M1-M3 of Balsam-Kirillov Def. 3.1, each move checked.

    A cell is a union of open simplices of sd D; ``owner`` maps a simplex to its cell."""

    def __init__(self, D):
        self.D = D
        self.Y, self.ix = barycentric(D)
        cl = self.Y.cells()
        self.sid, self.dim, self.faces = {}, [], []

        def simplex(t, s):
            key = cl[(t, _fs(*s))] if len(s) < 4 else ("T", t)
            if key not in self.sid:
                self.sid[key] = len(self.dim)
                self.dim.append(len(s) - 1)
                self.faces.append(set())
                if len(s) > 1:
                    for r in range(1, len(s)):
                        for u in itertools.combinations(s, r):
                            self.faces[self.sid[key]].add(simplex(t, u))
            return self.sid[key]

        for t in self.Y.glue:
            simplex(t, SLOTS)
        self.cofaces = [set() for _ in self.dim]
        for x, fs in enumerate(self.faces):
            for f in fs:
                self.cofaces[f].add(x)
        self.owner = list(range(len(self.dim)))
        self.members = {x: {x} for x in range(len(self.dim))}
        self.cdim = {x: self.dim[x] for x in range(len(self.dim))}
        self.moves = {"M1": 0, "M2": 0, "M3": 0}

    def s(self, t, p, slots):
        """simplex id of the face ``slots`` of sd tetrahedron (t, p)."""
        n = self.ix[(t, p)]
        return self.sid[self.Y.cells()[(n, _fs(*slots))]]

    def cof(self, x, d):
        return [y for y in self.cofaces[x] if self.dim[y] == d]

    def _merge(self, cells, dim):
        new = cells[0]
        for c in cells[1:]:
            for x in self.members[c]:
                self.owner[x] = new
            self.members[new] |= self.members.pop(c)
            del self.cdim[c]
        self.cdim[new] = dim
        chi = sum((-1) ** self.dim[x] for x in self.members[new])
        assert chi == (-1) ** dim, f"merged {dim}-cell is not a ball (compactly supported chi={chi})"

    def closure(self, c):
        out = set(self.members[c])
        for x in self.members[c]:
            out |= self.faces[x]
        return out

    def _regular_edge(self, e):
        cl = self.closure(e)
        edges = [x for x in cl if self.dim[x] == 1]
        verts = [x for x in cl if self.dim[x] == 0]
        deg = {v: 0 for v in verts}
        for g in edges:
            ends = [f for f in self.faces[g] if self.dim[f] == 0]
            assert len(ends) == 2, "edge of sd D with coinciding ends"
            for v in ends:
                deg[v] += 1
        return len(verts) == len(edges) + 1 and sorted(deg.values()) == [1, 1] + [2] * (len(verts) - 2)

    def _regular_face(self, c):
        cl = self.closure(c)
        tris = [x for x in cl if self.dim[x] == 2]
        for g in cl:
            if self.dim[g] == 1:
                k = sum(1 for t in tris if g in self.faces[t])
                if k != (2 if self.owner[g] == c else 1):
                    return False
        bnd = [g for g in cl if self.dim[g] == 1 and self.owner[g] != c]
        deg = defaultdict(int)
        for g in bnd:
            for v in self.faces[g]:
                deg[v] += 1
        chi = sum((-1) ** self.dim[x] for x in cl)
        return chi == 1 and all(d == 2 for d in deg.values()) and len(deg) == len(bnd)

    def M3(self, c):
        assert self.cdim[c] == 2 and self._regular_face(c), "M3: 2-cell not regular"
        nb = {self.owner[y] for x in self.members[c] if self.dim[x] == 2 for y in self.cof(x, 3)}
        assert len(nb) == 2 and all(self.cdim[b] == 3 for b in nb), "M3: need two distinct 3-cells"
        self._merge([c, *sorted(nb)], 3)
        self.moves["M3"] += 1
        return self.owner[c]

    def M2(self, e):
        assert self.cdim[e] == 1 and self._regular_edge(e), "M2: edge not regular"
        nb = None
        for x in self.members[e]:
            if self.dim[x] == 1:
                two = [self.owner[y] for y in self.cof(x, 2) if self.cdim[self.owner[y]] == 2]
                assert len(two) == 2 and len(set(two)) == 2, "M2: need exactly two distinct 2-cells"
                assert nb is None or set(two) == nb, "M2: adjacency not constant along the edge"
                nb = set(two)
        self._merge([sorted(nb)[0], sorted(nb)[1], e], 2)
        self.moves["M2"] += 1
        return self.owner[e]

    def M1(self, v):
        """v: a vertex of sd D that is a 0-cell."""
        c = self.owner[v]
        assert self.cdim[c] == 0 and self.members[c] == {v}
        ends = [g for g in self.cof(v, 1) if self.cdim[self.owner[g]] == 1]
        assert len(ends) == 2 and self.owner[ends[0]] != self.owner[ends[1]], "M1: need two distinct 1-cells"
        nodes = {g for g in self.cof(v, 1) if self.cdim[self.owner[g]] in (1, 2)}
        arcs = [t for t in self.cof(v, 2) if self.cdim[self.owner[t]] == 2]
        adj = defaultdict(list)
        for t in arcs:
            a, b = [g for g in self.faces[t] if self.dim[g] == 1 and g in nodes and v in self.faces[g]]
            adj[a].append((t, b))
            adj[b].append((t, a))
        assert all(len(adj[g]) == 2 for g in nodes if g not in ends)
        used, leaves = set(), []
        for t, g in adj[ends[0]]:
            if t in used:
                continue
            path = [t]
            used.add(t)
            while g != ends[1]:
                assert g != ends[0], "M1: a page returns to the same end"
                path.append(g)
                t, g = next((t2, h) for t2, h in adj[g] if t2 not in used)
                used.add(t)
                path.append(t)
            owners = {self.owner[x] for x in path}
            assert len(owners) == 1, "M1: a page is split between cells"
            leaves.append(owners.pop())
        assert used == set(arcs) and leaves and len(leaves) == len(set(leaves)), "M1: leaves are not distinct 2-cells"
        e1, e2 = self.owner[ends[0]], self.owner[ends[1]]
        self._merge([e1, e2, c], 1)
        self.moves["M1"] += 1
        return self.owner[v]

    # -------------------------------------------------------------- the reduction sd D -> D (note, Lemma A)
    def reduce(self):
        D = self.D
        cl = D.cells()
        perms = list(itertools.permutations(SLOTS))
        # stage 1: interiors of the tetrahedra
        for t in D.glue:
            tri = {p: (p[0], _fs(*p[:2]), _fs(*p[:3])) for p in perms}  # triangles of sd(boundary of t) as flags
            edges = {p: [_fs(*x) for x in itertools.combinations(tri[p], 2)] for p in perms}
            T0 = perms[0]
            order, inside = [perms[1]], {perms[1]}
            while len(order) < 23:
                reg_e = {e for p in inside for e in edges[p]}
                reg_v = {v for p in inside for v in tri[p]}
                for p in perms:
                    if p == T0 or p in inside:
                        continue
                    sh = [e for e in edges[p] if e in reg_e]
                    if len(sh) == 1 and all(v in sh[0] or v not in reg_v for v in tri[p]):
                        break
                    if len(sh) == 2:
                        break
                else:
                    raise AssertionError("no shelling step")
                order.append(p)
                inside.add(p)
            self.shelling = order
            seen_e = set(edges[order[0]])

            def face_of(p, e):  # sd triangle b * e, e an edge of the triangle p
                slots = sorted(tri[p].index(x) for x in e)
                return self.s(t, p, (*slots, 3))

            def edge_of(p, x):  # sd edge b * x
                return self.s(t, p, (tri[p].index(x), 3))

            region = self.owner[self.s_tet(t, order[0])]
            for p in order[1:]:
                sh = [e for e in edges[p] if e in seen_e]
                if len(sh) == 2:
                    (x,) = sh[0] & sh[1]
                    self.M2(self.owner[edge_of(p, x)])
                region = self.M3(self.owner[face_of(p, sh[0])])
                seen_e |= set(edges[p])
            x, y, z = tri[T0]
            self.M2(self.owner[edge_of(T0, z)])
            b = self.s(t, T0, (3,))
            self.M1(b)
            self.M2(self.owner[edge_of(T0, x)])
            self.M3(self.owner[face_of(T0, _fs(x, y))])
        # stage 2: interiors of the triangles of D
        done = set()
        for t in D.glue:
            for f in itertools.combinations(SLOTS, 3):
                if cl[(t, _fs(*f))] in done:
                    continue
                done.add(cl[(t, _fs(*f))])
                p_of = lambda a, b: (a, b, next(c for c in f if c not in (a, b)), next(c for c in SLOTS if c not in f))
                a, b, c = f
                spokes = {a: (p_of(a, b), 0), b: (p_of(b, a), 0), c: (p_of(c, a), 0),
                          "ab": (p_of(a, b), 1), "bc": (p_of(b, c), 1), "ac": (p_of(a, c), 1)}
                edge = lambda name: self.s(t, spokes[name][0], (spokes[name][1], 2))
                for name in (b, c, "ab", "ac"):  # keep the spokes to the corner a and to the midpoint of bc
                    self.M2(self.owner[edge(name)])
                self.M1(self.s(t, p_of(a, b), (2,)))
                self.M2(self.owner[edge(a)])
        # stage 3: midpoints of the edges of D
        done = set()
        for t in D.glue:
            for a, b in itertools.combinations(SLOTS, 2):
                if cl[(t, _fs(a, b))] not in done:
                    done.add(cl[(t, _fs(a, b))])
                    rest = [c for c in SLOTS if c not in (a, b)]
                    self.M1(self.s(t, (a, b, *rest), (1,)))
        self._check_is_D()

    def s_tet(self, t, p):
        return self.sid[("T", self.ix[(t, p)])]

    def _check_is_D(self):
        """The final cells are exactly the open cells of D."""
        D, cl = self.D, self.D.cells()
        carrier = {}
        for (t, p), n in self.ix.items():
            for r in (1, 2, 3, 4):
                for s in itertools.combinations(SLOTS, r):
                    x = self.s(t, p, s) if r < 4 else self.s_tet(t, p)
                    top = _fs(*p[: max(s) + 1])
                    carrier[x] = cl[(t, top)] if len(top) < 4 else ("T", t)
        assert len(carrier) == len(self.dim)
        groups = defaultdict(set)
        for x, c in carrier.items():
            groups[c].add(x)
        assert sorted(map(sorted, groups.values())) == sorted(map(sorted, self.members.values())), "did not reach D"


def tent_stack(T):
    """D-004 stack of tents over a Triangulation with three distinct vertices per triangle."""
    X = Complex()
    top = [None] * len(T.triangles)  # current surface: (tet, {slot of the triangle: tet slot})
    for v in range(T.n_vertices):
        side = {}
        for ti, tri in enumerate(T.triangles):
            if v not in tri[:3]:
                continue
            sv = tri[:3].index(v)
            o = [s for s in range(3) if s != sv]
            n = X.add()  # slots 0 = v, 1 = v', 2 = u1, 3 = u2
            if top[ti] is not None:
                t2, m = top[ti]
                p = {0: m[sv], 2: m[o[0]], 3: m[o[1]]}
                p[1] = next(i for i in SLOTS if i not in p.values())
                X.join(n, 1, t2, p)
            top[ti] = (n, {sv: 1, o[0]: 2, o[1]: 3})
            eid = {_fs(0, 1): tri[3], _fs(1, 2): tri[4], _fs(0, 2): tri[5]}
            for j, u in enumerate(o):
                e, keep = eid[_fs(sv, u)], 2 + j
                if e not in side:
                    side[e] = (n, keep)
                else:
                    t2, k2 = side.pop(e)
                    p = {0: 0, 1: 1, keep: k2}
                    gone, gone2 = 5 - keep, 5 - k2
                    p[gone] = gone2
                    X.join(n, gone, t2, p)
        assert not side
    return X

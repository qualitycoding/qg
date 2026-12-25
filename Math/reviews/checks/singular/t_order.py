"""Perform the note's three stages on sd D with my own move engine (all hypotheses checked at each move),
and, separately, a modified order for complexes violating (S)."""
import itertools
import sys

from dc import *
from moves import Cells

ORDER = "012 013 031 032 023 021 103 130 132 123 201 203 230 301 302 310 312 320 321 231 213 210 120 102".split()


class Bad(Exception):
    pass


def lemmaA(D, order="paper"):
    X, car = D.sd()
    C = Cells(X)
    perms = list(itertools.permutations(range(4)))
    sid = lambda t, p: t * 24 + perms.index(p)
    n = [0]

    def rem(face):
        c = C.cell[face]
        parts = C.legal_remove(c)
        if parts is None:
            raise Bad(f"M2/M3 illegal, dim {C.cdim[c]}")
        C.apply_remove(parts)
        n[0] += 1

    def m1(v):
        parts = C.legal_vertex(v)
        if parts is None:
            raise Bad("M1 illegal")
        C.apply_M1(parts)
        n[0] += 1

    flags = [tuple(map(int, f)) for f in ORDER]
    flags = [f + tuple(set(range(4)) - set(f)) for f in flags]
    # stage 1
    for t in range(D.N):
        T0 = sid(t, flags[0])
        R = {sid(t, flags[1])}
        for p in flags[2:]:
            i = sid(t, p)
            shared = [k for k in range(3) if X.glue[i, k][0] in R]
            if len(shared) == 1:
                rem(X.cls[i, tuple(a for a in range(4) if a != shared[0])])
            elif len(shared) == 2:
                (x,) = set(range(3)) - set(shared)
                rem(X.cls[i, (x, 3)])
                rem(X.cls[i, tuple(a for a in range(4) if a != shared[0])])
            else:
                raise Bad("not a shelling")
            R.add(i)
        i = T0
        rem(X.cls[i, (0, 3)])
        m1(X.cls[i, (3,)])
        rem(X.cls[i, (1, 3)])  # g (contains the old edges b*x, b*y)
        rem(X.cls[i, (0, 1, 3)])
    # stage 2 and 3
    tri_faces = [f for f in range(D.nf) if D.dim[f] == 2]
    edge_faces = [f for f in range(D.nf) if D.dim[f] == 1]

    def vtx_of(dface):
        t, S = D.rep[dface]
        p = tuple(S) + tuple(a for a in range(4) if a not in S)
        return X.cls[sid(t, p), (len(S) - 1,)]

    def stage3(e):
        m1(vtx_of(e))

    def sub_edges(tau):
        t, F = D.rep[tau]
        rest = tuple(a for a in range(4) if a not in F)
        E = {}
        for q in itertools.permutations(F):
            i = sid(t, q + rest)
            E[("c", q[0])] = X.cls[i, (0, 2)]
            E[("m", frozenset(q[:2]))] = X.cls[i, (1, 2)]
        return F, E, vtx_of(tau)

    def stage2(tau, corner_index):
        F, E, c = sub_edges(tau)
        v = F[corner_index]
        keep = [("c", v), ("m", frozenset(F) - {v})]
        for key, e in E.items():
            if key not in keep:
                rem(e)
        m1(c)
        rem(E[keep[0]])

    if order == "paper":
        for tau in tri_faces:
            stage2(tau, 0)
        for e in edge_faces:
            stage3(e)
    else:
        # reviewer's order: x, y chosen to separate the two sides lying on one edge; midpoints removed before g
        done_edges = set()
        pending = []
        for tau in tri_faces:
            t, F = D.rep[tau]
            sides = {s: D.cls[t, tuple(sorted(s))] for s in itertools.combinations(F, 2)}
            rep = [e for e in set(sides.values()) if list(sides.values()).count(e) == 2]
            if not rep:
                stage2(tau, 0)
                continue
            a, b = [s for s in sides if sides[s] == rep[0]]
            (v,) = set(a) & set(b)
            _, E, c = sub_edges(tau)
            u = next(w for w in F if w != v and D.cls[t, (w,)] != D.cls[t, (v,)])
            keep = [("c", v), ("c", u)]
            for key, e in E.items():
                if key not in keep:
                    rem(e)
            m1(c)
            pending.append(E[keep[0]])
        for e in edge_faces:
            stage3(e)
        for g in pending:
            rem(g)
    want = {}
    for f in range(X.nf):
        want.setdefault(car[f], set()).add(f)
    got = {frozenset(v) for v in C.members.values()}
    assert got == {frozenset(v) for v in want.values()}, "final cells differ from D"
    return n[0]


def attempt(name, D, **kw):
    try:
        print(f"{name}: OK, {lemmaA(D, **kw)} moves (S)={D.condition_S()} simplicial={D.simplicial()}", flush=True)
    except Bad as e:
        print(f"{name}: REFUSED {e} (S)={D.condition_S()}", flush=True)


def one_tet_s3():
    g = {(0, 0): (0, [1, 0, 2, 3]), (0, 1): (0, [1, 0, 2, 3]), (0, 2): (0, [0, 1, 3, 2]), (0, 3): (0, [0, 1, 3, 2])}
    return Delta(3, 1, g)


if __name__ == "__main__":
    tmin = surface_lattice(1, 1)
    D, _ = staircase(tmin)
    attempt("Tmin staircase sd->D", D)
    attempt("sd(Tmin staircase) sd^2->sd", D.sd()[0])
    for L in [(1, 2), (1, 3), (2, 2), (2, 3), (4, 2)]:
        attempt(f"staircase {L}", staircase(surface_lattice(*L))[0])
        if min(L) >= 2:
            attempt(f"tent {L}", tent_stack(surface_lattice(*L))[0])
    S = one_tet_s3()
    print("one-tet S3: V E F T", S.count(0), S.count(1), S.count(2), S.N)
    attempt("one-tet S3, paper order", S)
    attempt("one-tet S3, reviewer order", S, order="mod")

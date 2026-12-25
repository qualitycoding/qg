"""Generic Turaev-Viro state sum with boundary in the Dittrich-Geiller (E1) / Balsam-Kirillov (Def. 4.2) normalisation (issue #37).

This module is an *independent* evaluator used only to identify the repository's projectors with the TV
cylinder operator (Math/Proofs/projector-identification.md).  It does not import the D-003 / D-004
implementations in ``projectors.py``; it builds triangulated 3-complexes (staircase prism decomposition of
T x I, tent ball over a vertex) from the combinatorics of ``Triangulation`` only, and evaluates

    Z(M, psi) = sum_phi  prod_{boundary vertices} D^-1  prod_{interior vertices} D^-2
                         prod_{boundary edges} v      prod_{interior edges} v^2     prod_{tets} G

with v_n = i^n sqrt(d_n) (Dittrich-Geiller: v_j = (-1)^j sqrt(d_j), (-1)^(1/2) = i, n = 2j) and
G = F/(v_m v_n) the DG totally symmetric 6j symbol, F = (-1)^(i+j+k+l) sqrt(d_m d_n) {ijm;kln} (A8).
"""
from __future__ import annotations

import itertools
import math

import numpy as np

from tvtorus.qgroup import SU2k

# ----------------------------------------------------------------------------------------------------
# DG data (twice-spin labels n = 2j)
# ----------------------------------------------------------------------------------------------------


def dg_v(G: SU2k, n: int) -> complex:
    """Dittrich-Geiller branch v_j = (-1)^j sqrt(d_j) = i^n sqrt(d_n), n = 2j (their (3.5) and the sentence after it)."""
    return (1j) ** n * math.sqrt(float(G.dim(n)))


def dg_F(G: SU2k, i, j, m, k, l, n) -> complex:
    """F^{ijm}_{kln} = (-1)^(i+j+k+l) sqrt([2m+1][2n+1]) {i j m; k l n}   (DG (A8)); twice-spin arguments."""
    s = (i + j + k + l) // 2  # i+j+k+l (spins) = (n_i+n_j+n_k+n_l)/2 is an integer on admissible data
    return (-1) ** s * math.sqrt(float(G.dim(m)) * float(G.dim(n))) * float(G.sixj(i, j, m, k, l, n))


def dg_G(G: SU2k, i, j, m, k, l, n) -> complex:
    """G^{ijm}_{kln} = F^{ijm}_{kln} / (v_m v_n)  (DG, below (E1))."""
    return dg_F(G, i, j, m, k, l, n) / (dg_v(G, m) * dg_v(G, n))


def tau_table(G: SU2k) -> np.ndarray:
    """TAU[j1..j6] = G^{j1 j2 j3}_{j4 j5 j6} evaluated from DG (A8) with the DG branch of v (complex array)."""
    n = G.k + 1
    T = np.zeros((n,) * 6, dtype=complex)
    for idx in np.ndindex(*(n,) * 6):
        if G.sixj(*idx) != 0:
            T[idx] = dg_G(G, *idx)
    return T


# ----------------------------------------------------------------------------------------------------
# Triangulated 3-complexes
# ----------------------------------------------------------------------------------------------------


class Complex3:
    """A list of tetrahedra, each given by its six edge keys in the slot order of the 6j {e01 e12 e02; e23 e03 e13}
    of the ordered tetrahedron [a0,a1,a2,a3], plus its four face keys; edges carry kinds."""

    def __init__(self, tets, edge_kind, n_boundary_vertices, n_interior_vertices):
        self.tets = tets  # list of dict(edges=[6 keys], faces=[4 keys])
        self.edge_kind = edge_kind  # key -> 'boundary' | 'interior'
        self.n_bv = n_boundary_vertices
        self.n_iv = n_interior_vertices

    def face_multiplicity(self):
        mult = {}
        for t in self.tets:
            for f in t["faces"]:
                mult[f] = mult.get(f, 0) + 1
        return mult

    def edge_tet_count(self):
        c = {}
        for t in self.tets:
            for e in set(t["edges"]):
                c[e] = c.get(e, 0) + 1
        return c


def _tet_from_vertices(vs, edge_key, face_key):
    """vs = ordered tuple of 4 vertex names.  6j slot order: j1=e01 j2=e12 j3=e02 j4=e23 j5=e03 j6=e13;
    faces (as vertex-index triples) 012, 013, 023, 123."""
    e = lambda a, b: edge_key(vs[a], vs[b])
    edges = [e(0, 1), e(1, 2), e(0, 2), e(2, 3), e(0, 3), e(1, 3)]
    faces = [face_key(tuple(vs[i] for i in tri)) for tri in ((0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3))]
    return dict(edges=edges, faces=faces)


def staircase_complex(T) -> Complex3:
    """Staircase (prism) triangulation of T x [0,1] of D-003, rebuilt from the Delta-complex data of T.
    Vertex names are (triangle, slot, level); edge keys ('x',e) bottom, ('y',e) top, ('t',v) vertical, ('d',e) diagonal
    tail(e) -> head(e)'; face keys identify the faces shared by adjacent prisms."""
    tets = []
    edge_kind = {}
    for ti, (p, q, r, e_pq, e_qr, e_pr) in enumerate(T.triangles):
        vid = (p, q, r)
        eid = {frozenset((0, 1)): e_pq, frozenset((1, 2)): e_qr, frozenset((0, 2)): e_pr}

        def edge_key(a, b, vid=vid, eid=eid):
            (sa, la), (sb, lb) = a[1:], b[1:]
            if sa == sb:
                return ("t", vid[sa])
            e = eid[frozenset((sa, sb))]
            if la == lb == 0:
                return ("x", e)
            if la == lb == 1:
                return ("y", e)
            su, sp = (sa, sb) if la == 0 else (sb, sa)
            assert su < sp, "diagonal must go from the earlier slot (bottom) to the later slot (top)"
            return ("d", e)

        def face_key(tri, ti=ti, eid=eid):
            pts = sorted((s, l) for (_, s, l) in tri)
            levels = {l for _, l in pts}
            if levels == {0}:
                return ("bot", ti)
            if levels == {1}:
                return ("top", ti)
            slots = [s for s, _ in pts]
            if len(set(slots)) == 2:
                # vertical face over the edge between the two slots: [s1,s2,s2'] (A) or [s1,s1',s2'] (B)
                s1, s2 = sorted(set(slots))
                e = eid[frozenset((s1, s2))]
                if (s1, 0) in pts and (s2, 0) in pts and (s2, 1) in pts:
                    return ("vA", e)
                if (s1, 0) in pts and (s1, 1) in pts and (s2, 1) in pts:
                    return ("vB", e)
            return ("in", ti, tuple(pts))

        V = lambda s, l: (ti, s, l)
        for vs in (
            (V(0, 0), V(1, 0), V(2, 0), V(2, 1)),
            (V(0, 0), V(1, 0), V(1, 1), V(2, 1)),
            (V(0, 0), V(0, 1), V(1, 1), V(2, 1)),
        ):
            tets.append(_tet_from_vertices(vs, edge_key, face_key))
    for t in tets:
        for e in t["edges"]:
            edge_kind[e] = "boundary" if e[0] in ("x", "y") else "interior"
    return Complex3(tets, edge_kind, 2 * T.n_vertices, 0)


def tent_complex(T, v: int, order: str = "reverse") -> Complex3:
    """Ball B_v = join({v v'}, link(v)): one tetrahedron [v, v', u1, u2] per triangle of the star of v (D-004), with edge keys
    ('x',e) for e at v, ('y',e) for the copy at v', ('l',l) for the link edge, ('t',v).  The order of (u1,u2) is the
    triangle's slot order ('forward') or its reverse ('reverse'); tau is tetrahedrally symmetric so the result must not depend on it."""
    tets = []
    for ti, (p, q, r, e_pq, e_qr, e_pr) in enumerate(T.triangles):
        vid = (p, q, r)
        if v not in vid:
            continue
        slots = [s for s in range(3) if vid[s] == v]
        if len(slots) != 1:
            raise ValueError("tent_complex needs three distinct vertices per star triangle")
        sv = slots[0]
        others = [s for s in range(3) if s != sv]
        if order == "reverse":
            others = others[::-1]
        eid = {frozenset((0, 1)): e_pq, frozenset((1, 2)): e_qr, frozenset((0, 2)): e_pr}
        s1, s2 = others
        names = {"v": ("v",), "v'": ("vp",), "u1": ("u", ti, s1), "u2": ("u", ti, s2)}
        e1, e2, el = eid[frozenset((sv, s1))], eid[frozenset((sv, s2))], eid[frozenset((s1, s2))]
        edge = {
            frozenset(("v", "v'")): ("t", v),
            frozenset(("v", "u1")): ("x", e1),
            frozenset(("v'", "u1")): ("y", e1),
            frozenset(("v", "u2")): ("x", e2),
            frozenset(("v'", "u2")): ("y", e2),
            frozenset(("u1", "u2")): ("l", el),
        }
        vs = ("v", "v'", "u1", "u2")
        edges = [edge[frozenset((vs[a], vs[b]))] for (a, b) in ((0, 1), (1, 2), (0, 2), (2, 3), (0, 3), (1, 3))]
        faces = [("cap_x", ti), ("cap_y", ti), ("side", e1), ("side", e2)]  # (v u1 u2), (v' u1 u2), (v v' u1), (v v' u2)
        tets.append(dict(edges=edges, faces=faces))
    edge_kind = {}
    for t in tets:
        for e in t["edges"]:
            edge_kind[e] = "interior" if e[0] == "t" else "boundary"
    n = len(tets)
    return Complex3(tets, edge_kind, n + 2, 0)


# ----------------------------------------------------------------------------------------------------
# Evaluation by tensor contraction
# ----------------------------------------------------------------------------------------------------

_LETTERS = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"


def amplitude_tensor(cx: Complex3, G: SU2k, TAU: np.ndarray, fixed: dict, free_boundary: list, link_identified: bool = False):
    """Sum over all interior edge labels with the boundary labels in ``fixed`` held, returning a tensor over ``free_boundary``
    (a list of edge keys) of  prod_{tets} G * prod_{interior edges} v^2.  No vertex/boundary-edge weights are included."""
    n = G.k + 1
    keys = []
    for t in cx.tets:
        for e in t["edges"]:
            if e not in keys:
                keys.append(e)
    var = [e for e in keys if e not in fixed]
    if len(var) > len(_LETTERS):
        raise ValueError("too many free edges for einsum")
    letter = {e: _LETTERS[i] for i, e in enumerate(var)}
    ops, subs = [], []
    for t in cx.tets:
        arr = TAU
        sl = []
        for e in t["edges"]:
            sl.append(fixed[e] if e in fixed else slice(None))
        arr = TAU[tuple(sl)]
        ops.append(arr)
        subs.append("".join(letter[e] for e in t["edges"] if e not in fixed))
    v2 = np.array([((-1) ** m) * float(G.dim(m)) for m in range(n)], dtype=complex)
    for e in var:
        if cx.edge_kind[e] == "interior":
            ops.append(v2)
            subs.append(letter[e])
    out = "".join(letter[e] for e in free_boundary)
    expr = ",".join(subs) + "->" + out
    return np.einsum(expr, *ops, optimize="greedy")


def boundary_weight(G: SU2k, labels):
    w = 1.0 + 0j
    for m in labels:
        w *= dg_v(G, m)
    return w


def row_amplitude(cx: Complex3, G: SU2k, TAU: np.ndarray, fixed: dict, free_keys: list, free_basis: np.ndarray, max_leaves: int = 5_000_000, signed_interior: bool = True):
    """Sum over interior labels by backtracking with exact pruning of vanishing tetrahedra.

    ``fixed`` maps boundary edge keys to labels; ``free_keys`` are the other boundary edge keys, evaluated on the rows of
    ``free_basis`` (array of shape (M, len(free_keys))).  Returns the complex vector of length M of
        sum_interior  prod_{interior edges} v^2 * prod_{tets} G   (no vertex or boundary-edge weights)."""
    n = G.k + 1
    pos = {e: i for i, e in enumerate(free_keys)}
    interior = []
    for t in cx.tets:  # order of first appearance: closes tetrahedra early, which prunes the search
        for e in t["edges"]:
            if cx.edge_kind[e] == "interior" and e not in interior:
                interior.append(e)
    ipos = {e: i for i, e in enumerate(interior)}
    # interior edge weight v_n^2 = (-1)^n d_n (signed_interior=True, the TV weight) or d_n (control used to isolate the sign (-1)^n)
    v2 = [(((-1) ** m) if signed_interior else 1) * float(G.dim(m)) for m in range(n)]
    tet_info = []
    for t in cx.tets:
        ed = t["edges"]
        last = max([ipos[e] for e in ed if e in ipos], default=-1)
        tet_info.append((ed, last, any(e in pos for e in ed)))
    by_last = {}
    for ti, (ed, last, hasy) in enumerate(tet_info):
        by_last.setdefault(last, []).append(ti)

    def slice_of(ti, assign):
        ed = tet_info[ti][0]
        idx = []
        for e in ed:
            if e in fixed:
                idx.append(fixed[e])
            elif e in ipos:
                idx.append(assign[ipos[e]])
            else:
                idx.append(slice(None))
        return TAU[tuple(idx)]

    M = free_basis.shape[0]
    out = np.zeros(M, dtype=complex)
    leaves = [0]
    cols = {ti: [pos[e] for e in tet_info[ti][0] if e in pos] for ti in range(len(tet_info))}

    def finish(assign, scalar, ylist):
        w = scalar
        for lab in assign:
            w *= v2[lab]
        vec = np.full(M, w, dtype=complex)
        for ti, arr in ylist:
            vec = vec * arr[tuple(free_basis[:, c] for c in cols[ti])]
        out[:] += vec

    def rec(i, assign, scalar, ylist):
        if i == len(interior):
            leaves[0] += 1
            if leaves[0] > max_leaves:
                raise RuntimeError("budget exceeded")
            finish(assign, scalar, ylist)
            return
        for lab in range(n):
            assign.append(lab)
            s2, y2, ok = scalar, list(ylist), True
            for ti in by_last.get(i, []):
                arr = slice_of(ti, assign)
                if tet_info[ti][2]:
                    if not np.any(arr):
                        ok = False
                        break
                    y2.append((ti, arr))
                else:
                    if arr == 0:
                        ok = False
                        break
                    s2 = s2 * arr
            if ok:
                rec(i + 1, assign, s2, y2)
            assign.pop()

    scalar, ylist, ok = 1.0 + 0j, [], True
    for ti in by_last.get(-1, []):
        arr = slice_of(ti, [])
        if tet_info[ti][2]:
            if not np.any(arr):
                ok = False
                break
            ylist.append((ti, arr))
        else:
            if arr == 0:
                ok = False
                break
            scalar = scalar * arr
    if ok:
        rec(0, [], scalar, ylist)
    return out, leaves[0]

"""Torus triangulations (NOTATION.md) and admissible bases."""
from __future__ import annotations
from dataclasses import dataclass

import mpmath

from tvtorus.qgroup import SU2k


@dataclass(frozen=True)
class Triangulation:
    name: str
    n_vertices: int
    edges: tuple            # tuple of (edge_id, tail_vertex, head_vertex); edge_id == index
    triangles: tuple        # tuple of (p, q, r, e_pq, e_qr, e_pr): vertex ids in the triangle's local slot order 0,1,2
                            # (Delta-complex; ids may coincide, e.g. all 0 on T_min and on torus_lattice(1,1)); e_pq joins slots 0-1,
                            # e_qr slots 1-2, e_pr slots 0-2 (edge ids distinguish coincident loop edges)
    @property
    def n_edges(self) -> int: return len(self.edges)
    @property
    def n_triangles(self) -> int: return len(self.triangles)


def minimal_torus() -> Triangulation:
    """One-vertex torus T_min: vertex 0; edges a=0, b=1, c=2 (all loops at 0);
    triangles U=(0,0,0, a,b,c) and L=(0,0,0, b,a,c)."""
    a, b, c = 0, 1, 2
    edges = ((a, 0, 0), (b, 0, 0), (c, 0, 0))
    triangles = ((0, 0, 0, a, b, c), (0, 0, 0, b, a, c))
    return Triangulation(name="T_min", n_vertices=1, edges=edges, triangles=triangles)


def torus_lattice(Lx: int, Ly: int) -> Triangulation:
    """T_{Lx x Ly} per NOTATION. Vertex id = x*Ly + y. Edge id = 3*(x*Ly+y) + {h:0, v:1, d:2}.
    Triangles in order: for x, for y: [(x,y),(x+1,y),(x+1,y+1)] then [(x,y),(x,y+1),(x+1,y+1)].
    TypeError for non-int, ValueError if Lx < 1 or Ly < 1."""
    for name, val in (("Lx", Lx), ("Ly", Ly)):
        if isinstance(val, bool) or not isinstance(val, int):
            raise TypeError(f"{name} must be an int, got {type(val).__name__}")
    if Lx < 1 or Ly < 1:
        raise ValueError(f"Lx and Ly must be >= 1, got Lx={Lx}, Ly={Ly}")

    def vid(x, y):
        return (x % Lx) * Ly + (y % Ly)

    def eid(x, y, kind):
        return 3 * ((x % Lx) * Ly + (y % Ly)) + kind

    edges = []
    for x in range(Lx):
        for y in range(Ly):
            edges.append((eid(x, y, 0), vid(x, y), vid(x + 1, y)))       # h
            edges.append((eid(x, y, 1), vid(x, y), vid(x, y + 1)))       # v
            edges.append((eid(x, y, 2), vid(x, y), vid(x + 1, y + 1)))   # d

    triangles = []
    for x in range(Lx):
        for y in range(Ly):
            p, q, r = vid(x, y), vid(x + 1, y), vid(x + 1, y + 1)
            e_pq, e_qr, e_pr = eid(x, y, 0), eid(x + 1, y, 1), eid(x, y, 2)
            triangles.append((p, q, r, e_pq, e_qr, e_pr))

            p, q, r = vid(x, y), vid(x, y + 1), vid(x + 1, y + 1)
            e_pq, e_qr, e_pr = eid(x, y, 1), eid(x, y + 1, 0), eid(x, y, 2)
            triangles.append((p, q, r, e_pq, e_qr, e_pr))

    return Triangulation(
        name=f"T_{Lx}x{Ly}",
        n_vertices=Lx * Ly,
        edges=tuple(edges),
        triangles=tuple(triangles),
    )


def _adm(a, b, c, k):
    return abs(a - b) <= c <= a + b and (a + b + c) % 2 == 0 and a + b + c <= 2 * k


def admissible_basis(T: Triangulation, k: int) -> list[tuple[int, ...]]:
    """All labellings (tuple indexed by edge id, twice-spins) with every triangle admissible,
    in lexicographic order of the tuple."""
    ne = T.n_edges
    labels = range(k + 1)

    # Backtrack over edges in id order; check a triangle as soon as its largest edge id is assigned.
    by_max: dict[int, list[tuple[int, int, int, int, int, int]]] = {}
    for tri in T.triangles:
        m = max(tri[3:])
        by_max.setdefault(m, []).append(tri)

    out: list[tuple[int, ...]] = []
    lab = [0] * ne

    def rec(i):
        if i == ne:
            out.append(tuple(lab))
            return
        for v in labels:
            lab[i] = v
            ok = True
            for (p, q, r, e_pq, e_qr, e_pr) in by_max.get(i, ()):
                if not _adm(lab[e_pq], lab[e_qr], lab[e_pr], k):
                    ok = False
                    break
            if ok:
                rec(i + 1)

    rec(0)
    return sorted(out)


def count_formula(F: int, k: int, exact: bool = False) -> int:
    """sum_j S_{0j}^{-F} (M-003), rounded to int; exact=True evaluates at high precision and asserts integrality."""
    if isinstance(F, bool) or not isinstance(F, int):
        raise TypeError(f"F must be an int, got {type(F).__name__}")
    if isinstance(k, bool) or not isinstance(k, int):
        raise TypeError(f"k must be an int, got {type(k).__name__}")
    if F < 1:
        raise ValueError(f"F must be >= 1, got {F}")
    if F % 2 != 0:
        raise ValueError(f"F must be even (trivalent graphs have even F), got {F}")
    if k < 1:
        raise ValueError(f"k must be >= 1, got {k}")

    if not exact:
        G = SU2k(k)
        total = sum(G.S(0, j) ** (-F) for j in G.labels)
        return round(total)

    # Exact: evaluate sum_j S_{0j}^{-F} at high working precision (60 significant digits, well beyond
    # any accumulated rounding for the small (F, k) this is used at) and assert it is an integer to a
    # tolerance many orders of magnitude tighter than that precision.
    with mpmath.workdps(60):
        theta = mpmath.pi / (k + 2)
        total = mpmath.mpf(0)
        for j in range(k + 1):
            s0j = mpmath.sqrt(mpmath.mpf(2) / (k + 2)) * mpmath.sin((j + 1) * theta)
            total += s0j ** (-F)
        ival = int(mpmath.nint(total))
        err = mpmath.fabs(total - ival)
        if err > mpmath.mpf("1e-40"):
            raise AssertionError(
                f"count_formula(exact=True) result not integer within tolerance: {total} (err={err})"
            )
    return ival

"""Torus triangulations (NOTATION.md) and admissible bases."""
from __future__ import annotations
from dataclasses import dataclass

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
    raise NotImplementedError("S-004")

def torus_lattice(Lx: int, Ly: int) -> Triangulation:
    """T_{Lx x Ly} per NOTATION. Vertex id = x*Ly + y. Edge id = 3*(x*Ly+y) + {h:0, v:1, d:2}.
    Triangles in order: for x, for y: [(x,y),(x+1,y),(x+1,y+1)] then [(x,y),(x,y+1),(x+1,y+1)].
    TypeError for non-int, ValueError if Lx < 1 or Ly < 1."""
    raise NotImplementedError("S-004")

def admissible_basis(T: Triangulation, k: int) -> list[tuple[int, ...]]:
    """All labellings (tuple indexed by edge id, twice-spins) with every triangle admissible,
    in lexicographic order of the tuple."""
    raise NotImplementedError("S-004")

def count_formula(F: int, k: int, exact: bool = False) -> int:
    """sum_j S_{0j}^{-F} (M-003), rounded to int; exact=True evaluates with sympy and asserts integrality."""
    raise NotImplementedError("S-004")

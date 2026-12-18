# FROZEN — DO NOT MODIFY. Hash-locked in tests/FROZEN_MANIFEST.sha256 (frozen on explicit human instruction; see DEVIATIONS.md). Changes require TEST_CHALLENGE.md.
"""Ties the Lean lattice tables (Math/Proofs/LatticeTriangulation.lean, LatticeTables.lean) to
`tvtorus.lattice.torus_lattice`.

* The generated Lean file `Math/Proofs/LatticeTables.lean` must equal what `tools/gen_lattice_tables.py`
  renders from `torus_lattice` now (so a change to the Python tables fails here until the Lean file is
  regenerated, and then `lake build` re-checks the new literals against the Lean geometry).
* The Python tables must equal an independent re-derivation from the geometry (the same specification
  the Lean `bdry` encodes), so this check does not depend on Lean being installed.
* Where `lake` and a built Mathlib are available, the Lean side is built too (slow).
"""
from __future__ import annotations

import importlib.util
import pathlib
import shutil
import subprocess

import pytest

from tvtorus.lattice import torus_lattice

ROOT = pathlib.Path(__file__).resolve().parent.parent


def _load_generator():
    spec = importlib.util.spec_from_file_location("gen_lattice_tables", ROOT / "tools" / "gen_lattice_tables.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# The lattice sizes with a Lean instance are listed once, in the generator (not in this frozen test),
# so adding a size means editing the generator and regenerating, not challenging this test.
SIZES = tuple(_load_generator().SIZES)


def _geometry(Lx: int, Ly: int):
    """Triangles and edges of the plane triangulation modulo (Lx, Ly), from counter-clockwise
    boundaries of oriented segments (base vertex, integer step). Mirrors `bdry` in
    Math/Proofs/LatticeTriangulation.lean but is written independently of `torus_lattice`."""
    vid = lambda x, y: (x % Lx) * Ly + (y % Ly)

    def tri_sides(t):
        x, y, upper = (t // 2) // Ly, (t // 2) % Ly, t % 2 == 0
        if upper:   # (x,y) -> (x+1,y) -> (x+1,y+1) -> (x,y)
            return [((x, y), (1, 0)), ((x + 1, y), (0, 1)), ((x + 1, y + 1), (-1, -1))]
        # lower, counter-clockwise: (x,y) -> (x+1,y+1) -> (x,y+1) -> (x,y)
        return [((x, y), (1, 1)), ((x + 1, y + 1), (-1, 0)), ((x, y + 1), (0, -1))]

    def canon(base, step):
        if step[0] + step[1] > 0:
            return base, step
        return (base[0] + step[0], base[1] + step[1]), (-step[0], -step[1])

    kind = lambda s: 0 if s == (1, 0) else 1 if s == (0, 1) else 2

    def edge_id(base, step):
        (x, y), s = canon(base, step)
        return 3 * ((x % Lx) * Ly + (y % Ly)) + kind(s)

    tris, edges = [], {}
    for t in range(2 * Lx * Ly):
        s = tri_sides(t)
        tail = [vid(*b) for b, _ in s]
        e = [edge_id(b, st) for b, st in s]
        if t % 2 == 0:
            tris.append((tail[0], tail[1], tail[2], e[0], e[1], e[2]))
        else:   # clockwise in the coordinates for the Python slot order (p, q, r)
            tris.append((tail[0], tail[2], tail[1], e[2], e[1], e[0]))
        for b, st in s:
            (cx, cy), cs = canon(b, st)
            edges[edge_id(b, st)] = (vid(cx, cy), vid(cx + cs[0], cy + cs[1]))
    return Lx * Ly, tris, [(j, *edges[j]) for j in sorted(edges)]


@pytest.mark.parametrize("Lx,Ly", SIZES)
def test_python_tables_match_independent_geometry(Lx, Ly):
    """torus_lattice(Lx, Ly) = the tables derived from the oriented-segment geometry."""
    T = torus_lattice(Lx, Ly)
    nv, tris, edges = _geometry(Lx, Ly)
    assert T.n_vertices == nv
    assert [tuple(t) for t in T.triangles] == tris
    assert [tuple(e) for e in T.edges] == edges


def test_generated_lean_tables_are_in_sync():
    """Math/Proofs/LatticeTables.lean is exactly what the generator renders from torus_lattice."""
    gen = _load_generator()
    committed = (ROOT / "Math" / "Proofs" / "LatticeTables.lean").read_text(encoding="utf-8")
    assert committed == gen.render(), "run: python tools/gen_lattice_tables.py"


def test_every_generated_size_has_a_lean_theorem_and_instance():
    """Each size in the generator has a `tables_*` theorem and a Lean lattice instance."""
    tables = (ROOT / "Math" / "Proofs" / "LatticeTables.lean").read_text(encoding="utf-8")
    lattice = (ROOT / "Math" / "Proofs" / "LatticeTriangulation.lean").read_text(encoding="utf-8")
    assert SIZES, "no sizes"
    for Lx, Ly in SIZES:
        assert f"theorem tables_{Lx}_{Ly}" in tables
        assert f"mkLattice {Lx} {Ly} " in lattice, f"no Lean instance of T_{Lx}x{Ly}"


@pytest.mark.slow
@pytest.mark.skipif(shutil.which("lake") is None or not (ROOT / ".lake").exists(),
                    reason="needs lake and a built Mathlib")
def test_lean_checks_tables_against_geometry():
    """`lake build` proves the generated literals equal the Lean geometry's tables."""
    r = subprocess.run(["lake", "build", "Math.Proofs.LatticeTables"], cwd=ROOT,
                       capture_output=True, text=True, timeout=1800)
    assert r.returncode == 0, r.stdout[-2000:] + r.stderr[-2000:]

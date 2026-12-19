"""Ties Math/Proofs/LatticeGeneral.lean (general theorem) to `torus_lattice`.

* `Math/Proofs/LatticeGeneralChecks.lean` is exactly what `tools/gen_lattice_tables.py` renders from
  `torus_lattice` now (so a change to the Python tables fails here until it is regenerated, and then
  `lake build` re-checks the new literals against the Lean transcription of the closed form).
* A Python mirror of the Lean transcription (`pyTriCell`, `pyEdgeCell`, `pyHead`, loop order) equals
  `torus_lattice` for a range of sizes beyond those generated, including degenerate ones.
"""
from __future__ import annotations

import importlib.util
import pathlib

import pytest

from tvtorus.lattice import torus_lattice

ROOT = pathlib.Path(__file__).resolve().parent.parent


def _gen():
    spec = importlib.util.spec_from_file_location("gen_lattice_tables", ROOT / "tools" / "gen_lattice_tables.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _mirror(Lx, Ly):
    """Line-by-line mirror of pyTriList / pyEdgeList in Math/Proofs/LatticeGeneral.lean."""
    vid = lambda x, y: (x % Lx) * Ly + (y % Ly)
    eid = lambda x, y, k: 3 * ((x % Lx) * Ly + (y % Ly)) + k
    head = lambda X, Y, K: vid(X + 1, Y) if K == 0 else vid(X, Y + 1) if K == 1 else vid(X + 1, Y + 1)
    edges = [(eid(x, y, k), vid(x, y), head(x, y, k)) for x in range(Lx) for y in range(Ly) for k in range(3)]
    tris = []
    for x in range(Lx):
        for y in range(Ly):
            tris.append((vid(x, y), vid(x + 1, y), vid(x + 1, y + 1), eid(x, y, 0), eid(x + 1, y, 1), eid(x, y, 2)))
            tris.append((vid(x, y), vid(x, y + 1), vid(x + 1, y + 1), eid(x, y, 1), eid(x, y + 1, 0), eid(x, y, 2)))
    return tris, edges


@pytest.mark.parametrize("Lx,Ly", [(a, b) for a in range(1, 9) for b in range(1, 9)])
def test_lean_transcription_mirror_matches_torus_lattice(Lx, Ly):
    T = torus_lattice(Lx, Ly)
    tris, edges = _mirror(Lx, Ly)
    assert [tuple(t) for t in T.triangles] == tris
    assert [tuple(e) for e in T.edges] == edges


def test_generated_checks_are_in_sync():
    gen = _gen()
    committed = (ROOT / "Math" / "Proofs" / "LatticeGeneralChecks.lean").read_text(encoding="utf-8")
    assert committed == gen.render_checks(), "run: python tools/gen_lattice_tables.py"


def test_every_check_size_has_a_lean_theorem():
    gen = _gen()
    text = (ROOT / "Math" / "Proofs" / "LatticeGeneralChecks.lean").read_text(encoding="utf-8")
    assert gen.CHECK_SIZES
    for Lx, Ly in gen.CHECK_SIZES:
        assert f"theorem check_{Lx}_{Ly} " in text

"""Issue #24: consistency checks for the ambient space of the TV cylinder projector.

Not a frozen test. The statement "the TV state space is the image of the cylinder operator acting on the
span of admissible edge colourings" is a CITED input (Math/Proofs/ambient-space-sources.md). These tests
check the two computable parts of it on the repo's own implementation:

(a) dim H_T (the number of admissible labellings enumerated by tvtorus) equals N_T = sum_j S_0j^{-F};
(b) if the cylinder amplitude P_T[x, y] of D-003 is evaluated on the FULL space of edge labellings
    (admissible or not, as in Koenig-Kuperberg-Reichardt, Eq. (83)-(84)), every row and column belonging to an
    inadmissible labelling vanishes identically, and the admissible block equals the projector built on
    admissible_basis. Hence im P_T lies in the span of admissible labellings, so the restriction to H_T
    loses nothing.
"""
import importlib.util
import itertools
from pathlib import Path

import numpy as np
import pytest

from tvtorus.lattice import admissible_basis, count_formula, minimal_torus, torus_lattice
from tvtorus.projectors import cylinder_projector

ROOT = Path(__file__).resolve().parent.parent


def _adm(a, b, c, k):
    return abs(a - b) <= c <= a + b and (a + b + c) % 2 == 0 and a + b + c <= 2 * k


def _is_admissible(T, lab, k):
    return all(_adm(lab[t[3]], lab[t[4]], lab[t[5]], k) for t in T.triangles)


CASES = [(1, 1, 1), (2, 1, 1), (3, 1, 1), (1, 2, 1)]  # (k, Lx, Ly); (1,1) is T_min


def _torus(Lx, Ly):
    return minimal_torus() if (Lx, Ly) == (1, 1) else torus_lattice(Lx, Ly)


@pytest.mark.parametrize("k,Lx,Ly", CASES + [(2, 2, 1), (1, 2, 2)])
def test_ambient_dimension_equals_N_T(k, Lx, Ly):
    T = _torus(Lx, Ly)
    assert len(admissible_basis(T, k)) == count_formula(T.n_triangles, k)


@pytest.mark.parametrize("k,Lx,Ly", CASES)
def test_cylinder_amplitude_supported_on_admissible_labellings(k, Lx, Ly):
    T = _torus(Lx, Ly)
    full = list(itertools.product(range(k + 1), repeat=T.n_edges))
    adm_flags = np.array([_is_admissible(T, lab, k) for lab in full])
    assert 0 < adm_flags.sum() < len(full)  # the full space genuinely contains inadmissible labellings
    P_full = cylinder_projector(T, k, basis=full, assume_symmetric=False)
    # rows and columns of inadmissible labellings vanish identically
    assert np.abs(P_full[~adm_flags, :]).max() == 0.0
    assert np.abs(P_full[:, ~adm_flags]).max() == 0.0
    # admissible block = projector built on the admissible basis only
    B = admissible_basis(T, k)
    index = {lab: i for i, lab in enumerate(full)}
    sel = [index[b] for b in B]
    P_adm = cylinder_projector(T, k, basis=B, assume_symmetric=False)
    assert np.allclose(P_full[np.ix_(sel, sel)], P_adm, atol=1e-12, rtol=0)
    # the full-space operator is itself idempotent, with image of the same rank as on H_T
    assert np.allclose(P_full @ P_full, P_full, atol=1e-10)
    assert np.linalg.matrix_rank(P_full, tol=1e-8) == np.linalg.matrix_rank(P_adm, tol=1e-8)


@pytest.mark.parametrize("k", [1, 2])
def test_cylinder_formula_is_not_a_projector_on_split_minimal_torus(k):
    """Review AMBIENT-r2: on T_min with one triangle split 1->3 the D-003 formula is neither symmetric nor idempotent."""
    spec = importlib.util.spec_from_file_location("check_general_T_projector", ROOT / "scripts" / "check_general_T_projector.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    r = mod.check(mod.split_minimal_torus(), k)
    assert r["euler_characteristic"] == 0 and r["N"] == r["N_formula"] and r["degrees"] == [9, 3]
    assert r["symmetry_error"] > 0.2 and r["idempotence_error"] > 0.2
    assert abs(r["trace"] - (k + 1) ** 2) > 1

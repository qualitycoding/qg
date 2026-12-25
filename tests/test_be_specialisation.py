"""Quick checks for Math/Proofs/BE-specialisation.md (issue #38). Not frozen."""
import cmath
import importlib.util
import itertools
import math
from pathlib import Path

from tvtorus.qgroup import SU2k

_PATH = Path(__file__).resolve().parents[1] / "scripts" / "check_be_specialisation.py"
_SPEC = importlib.util.spec_from_file_location("check_be_specialisation", _PATH)
m = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(m)


def _at_root(value, h):
    """Numerical value at v = exp(i pi/h) of a value regular there."""
    assert value.ord(h) >= 0
    if value.ord(h) > 0:
        return 0.0
    v = cmath.exp(1j * math.pi / h)
    phi = m.cyclo(2 * h)
    poly, order = value.p, value.m.c[2 * h]
    for _ in range(-order):
        poly //= phi
    out = v ** value.m.s * sum(int(c) * v ** i for i, c in enumerate(poly.coeffs()))
    for d, e in value.m.c.items():
        if d != 2 * h:
            out *= sum(int(c) * v ** i for i, c in enumerate(m.cyclo(d).coeffs())) ** e
    return out


def test_normalisation_matches_repository_sixj():
    k = 3
    alg = SU2k(k)
    seen = 0
    for j in itertools.product(range(k + 1), repeat=6):
        if not all(m.level(*t, k) for t in m.faces(j)):
            continue
        deltas = 1.0
        for t in m.faces(j):
            deltas *= math.sqrt(_at_root(m.Val([m.delta2(*t)]), k + 2).real)
        assert abs(deltas * _at_root(m.racah(j), k + 2) - alg.sixj(*j)) < 1e-10
        seen += 1
    assert seen > 50


def test_generic_identity_and_recursion():
    fails, counts = [], {}
    m.check_generic(2, fails, counts)
    m.check_recursion(4, fails, counts)
    m.check_coupling(2, fails, counts)
    assert fails == []
    assert counts["C_generic"]["control_no_phase_detected"] > 0
    assert counts["recursion"]["control_flipped_sign_detected"] > 0


def test_specialisation_small_levels():
    fails, counts = [], {}
    for k in (2, 3):
        m.check_level(k, fails, counts)
    assert fails == []
    c = counts["level_k3"]
    assert c["terms_V1"] and c["terms_V2"] and c["pair_members"] and c["middle_violates_level"]
    # negative controls: each wrong variant must be detected
    assert c["control_wrong_pair_sign_detected"] > 0
    assert c["control_wrong_partner_detected"] > 0
    assert c["control_no_Dbar_detected"] > 0

"""Exact (algebraic) check of the M-008 q-6j identities for small k (new test file; not part of the frozen suite).

Full table (k = 1..18) lives in results/m008_exact.json, produced by scripts/verify_m008_exact.py.
"""
import importlib.util, itertools, math, pathlib
import pytest
from tvtorus.qgroup import SU2k

pytest.importorskip("flint", reason="python-flint is not in the lock files (see PR #31)")

_p = pathlib.Path(__file__).resolve().parents[1] / "scripts" / "verify_m008_exact.py"
_spec = importlib.util.spec_from_file_location("verify_m008_exact", _p)
V = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(V)


@pytest.mark.parametrize("k", [1, 2, 3, 4, 5])
def test_exact_identities(k):
    r = V.verify(k)
    for name in ("D2", "tetrahedral_symmetry", "special_value", "orthogonality"):
        assert r[name]["ok"], (k, name)
        assert r[name]["checks"] > 0


def test_negative_control_detects_wrong_claim():
    """The exact comparison is not vacuous: a wrong D^2 value and a wrong orthogonality normalisation are rejected."""
    k = 3
    F = V.Field(k)
    tot = F.zero
    for n in range(k + 1):
        tot = tot + F.mul(F.d[n], F.d[n])
    lhs = F.mul(V.fmpq_poly([4]) - F.mul(F.c, F.c), F.red(tot))
    assert F.is_zero(lhs - V.fmpq_poly([2 * (k + 2)]))
    assert not F.is_zero(lhs - V.fmpq_poly([2 * (k + 3)]))
    S = V.SixJ(F)
    # {a b c; 0 c b}: the sign (-1)^{(A+B+C)/2} is essential
    A, B, C = 2, 2, 2
    prod = F.mul(S.D2(A, B, C), S.T((A, B, C, 0, C, B)))
    assert F.is_zero(prod - (-1 if ((A + B + C) // 2) % 2 else 1))
    assert not F.is_zero(prod + (-1 if ((A + B + C) // 2) % 2 else 1))


@pytest.mark.parametrize("k", [2, 3])
def test_exact_objects_match_repo_floats(k):
    """Embed K_k in R (c -> 2cos(pi/(k+2))): sqrt(prod Delta^2) * T must equal SU2k.sixj (links exact data to repo code)."""
    F = V.Field(k); S = V.SixJ(F); G = SU2k(k)
    c = 2 * math.cos(math.pi / (k + 2))
    ev = lambda p: sum(float(p[i]) * c ** i for i in range(p.degree() + 1))
    n = 0
    for j in itertools.product(range(k + 1), repeat=6):
        T = S.T(j)
        if T is None:
            assert G.sixj(*j) == 0
            continue
        j1, j2, j3, j4, j5, j6 = j
        P = 1.0
        for t in [(j1, j2, j3), (j1, j5, j6), (j4, j2, j6), (j4, j5, j3)]:
            P *= math.sqrt(ev(S.D2(*t)))
        assert abs(P * ev(T) - G.sixj(*j)) < 1e-12
        n += 1
    assert n > 0

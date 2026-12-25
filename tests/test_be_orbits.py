"""Issue #38 (non-frozen): orbit-reduced exact check of the TV-gauge Biedenharn-Elliott identity and the source-form checks.
Everything that needs python-flint is skipped when it is not installed."""
import importlib.util
from pathlib import Path

import pytest

from tvtorus.provenance import read_result

ROOT = Path(__file__).resolve().parent.parent


def _load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def eb():
    pytest.importorskip("flint")
    from tvtorus import exact_be

    return exact_be


def test_symmetry_group_has_twelve_elements_and_preserves_the_tuple_set(eb):
    assert len(set(eb.PERMS)) == 12
    # closure under composition
    comp = {tuple(p[q[i]] for i in range(9)) for p in eb.PERMS for q in eb.PERMS}
    assert comp == set(eb.PERMS)
    full = set(eb.tuples_six_faces(3))
    for x in list(full)[:200]:
        assert eb.orbit_of(x) <= full


@pytest.mark.parametrize("k", [1, 2, 3, 4, 5])
def test_orbits_cover_exactly_the_full_enumeration(eb, k):
    full = set(eb.tuples_six_faces(k))
    seen = set()
    total = 0
    for x, size in eb.orbit_representatives(k):
        orb = eb.orbit_of(x)
        assert len(orb) == size and x == min(orb)
        assert not (orb & seen)
        seen |= orb
        total += size
    assert seen == full and total == len(full)


@pytest.mark.parametrize("k", [1, 2, 3, 4, 5])
def test_be_exact_on_orbit_representatives(eb, k):
    r = eb.check_BE_orbits(k)
    assert r["failures"] == 0 and r["nontrivial_representatives"] == r["orbit_representatives"] > 0


def test_orbit_reduction_is_sound_against_full_check(eb):
    """The identity holds on every element of every orbit (full enumeration, small k) and not only on representatives."""
    from tvtorus.exact_k import KField

    F = KField(3)
    for x in eb.tuples_six_faces(3):
        lhs, rhs = eb.be_instance(F, x)
        assert F.is_zero(lhs - rhs)


def test_negative_control_wrong_weight_is_detected(eb):
    from tvtorus.exact_k import KField

    F = KField(3)
    F.w2 = lambda n: F.d[n]  # drop the Frobenius-Schur sign of w_n^2 = (-1)^n d_n
    bad = 0
    for x, _ in eb.orbit_representatives(3):
        res = eb.be_instance(F, x)
        bad += not F.is_zero(res[0] - res[1])
    assert bad > 0


def test_source_forms_float_check_small_k():
    pytest.importorskip("flint")
    doc = _load("check_be_sources").run(2)
    assert doc["all_ok"]
    assert doc["bijections"]["DG_to_BER"]["count"] == 12 and doc["bijections"]["TW_to_BER"]["count"] == 12


def test_committed_orbit_results_consistent_with_full_enumeration():
    files = sorted((ROOT / "results").glob("be_orbits_exact_k*.json"))
    assert files
    rows = []
    for f in files:
        doc = read_result(f)["payload"]
        assert doc["all_ok"]
        rows += doc["BE_orbits"]
    old = read_result(ROOT / "results" / "m005_local_identities_exact.json")["payload"]
    full = {r["k"]: r["tuples_with_six_common_faces"] for r in old["BE"]}
    ks = sorted(r["k"] for r in rows)
    assert ks == list(range(1, max(ks) + 1)) and max(ks) >= 13
    for r in rows:
        assert r["failures"] == 0 and r["orbit_representatives"] == r["nontrivial_representatives"]
        if r["k"] in full:
            assert r["tuples_covered"] == full[r["k"]]


def test_committed_source_check_results():
    doc = read_result(ROOT / "results" / "be_sources_check.json")["payload"]
    assert doc["all_ok"] and len(doc["float_checks"]) >= 4

# FROZEN — DO NOT MODIFY. Hash-locked in tests/FROZEN_MANIFEST.sha256 (plan 2E, run v1tn-20261108T210247Z). Changes require TEST_CHALLENGE.md.
"""T-200..T-227: the technical note's Edge-Flip operator H_TN (Zenodo 10.5281/zenodo.20524252) and its claims.
Statements M-010..M-015, M-018; claims C-111..C-129; gaps G-T01..G-T10, G-T14 (research/GAP_REGISTER.md).
Tolerances: TAU_NUM = 1e-10 (conftest; binary64, N <= 1771, O(1) entries); involution/symmetry errors are
expected at ~1e-14 (SP-02), so 1e-10 leaves 4 orders of margin; kernel separation >= 1e6 (D-110)."""
import hashlib, json, math, pathlib, subprocess
import numpy as np
import pytest
from tvtorus.edgeflip import (flip_operators, hamiltonian_tn, count_kernel, kernel_dimension, gap_tn, tv_overlap,
                              run_legacy_edgeflip, ols_loglog, NumericalSeparationError)
from tvtorus.legacy import legacy_scaling_fits
from conftest import ROOT, FIX, TAU_NUM, comb

LEGACY = ROOT / "legacy"
SP03 = json.loads((FIX / "edgeflip_sp03.json").read_text())["per_k"]
SP07 = json.loads((FIX / "edgeflip_sp07_gauge.json").read_text())["per_k"]
TN = json.loads((FIX / "tn_published.json").read_text())
FAST = range(1, 13)
SLOW = range(13, 21)


def _structure(k):
    F = flip_operators(k)
    N = comb(k + 3, 3)
    assert len(F) == 3
    I = np.eye(N)
    for f in F:
        f = np.asarray(f)
        assert f.shape == (N, N) and f.dtype.kind == "f"
        assert np.abs(f - f.T).max() <= TAU_NUM                    # symmetric
        assert np.abs(f @ f - I).max() <= TAU_NUM                  # involution (M-011)
        assert np.abs(f @ f - f).max() >= 1.0                      # not a projector
        ev = np.linalg.eigvalsh(f)
        assert np.all(np.minimum(np.abs(ev - 1), np.abs(ev + 1)) <= TAU_NUM)
    return F


@pytest.mark.parametrize("k", FAST)
def test_T200_flips_are_involutions_not_projectors(k):
    """T-200 (M-011, C-113, G-T01): each F_x is real symmetric with F_x^2 = I, eigenvalues +-1, and ||F_x^2 - F_x|| >= 1."""
    _structure(k)


@pytest.mark.slow
@pytest.mark.parametrize("k", SLOW)
def test_T200s_flips_are_involutions_slow(k):
    """T-200s (M-011): as T-200 for k = 13..20."""
    _structure(k)


@pytest.mark.parametrize("k", range(1, 21))
def test_T201_flips_do_not_commute(k):
    """T-201 (M-013, C-114; amended for R-126): for EACH pair (x, y) the commutator vanishes at k = 1 and has an entry
    >= 1 for every 2 <= k <= 20."""
    F = [np.asarray(f) for f in flip_operators(k)]
    for i, j in ((0, 1), (0, 2), (1, 2)):
        m = np.abs(F[i] @ F[j] - F[j] @ F[i]).max()
        if k == 1:
            assert m <= TAU_NUM
        else:
            assert m >= 1.0, (k, i, j)


@pytest.mark.parametrize("k", range(1, 11))
def test_T202_flips_vs_tv_projector(k):
    """T-202 (M-019, C-163; amended for R-120): in the legacy convention F_a and F_b commute with P_min for every k, and
    F_c commutes for k = 1, 2 and has a commutator entry >= 0.2 for 3 <= k <= 10."""
    r = tv_overlap(k, gauge="legacy")
    c = r["commutator_F_P"]
    assert r["gauge"] == "legacy"
    assert c["a"] <= TAU_NUM and c["b"] <= TAU_NUM
    assert (c["c"] <= TAU_NUM) if k <= 2 else (c["c"] >= 0.2)
    assert r["max_commutator_F_P"] == max(c.values())


@pytest.mark.parametrize("k", range(1, 12))
def test_T229_dc_convention_commutes(k):
    """T-229 (M-019, C-163): in the D_c convention all three flips commute with P_min (entries <= TAU_NUM), and the
    spectrum of H_TN is unchanged (gap and kernel dimension as in the legacy convention)."""
    r = tv_overlap(k, gauge="dc")
    assert r["gauge"] == "dc"
    assert max(r["commutator_F_P"].values()) <= TAU_NUM
    assert r["ker_dim"] == SP03[str(k)]["ker_dim"] == tv_overlap(k, gauge="legacy")["ker_dim"]


@pytest.mark.parametrize("k", range(1, 12))
def test_T230_kernel_tv_intersection_by_convention(k):
    """T-230 (M-015, C-163): dim(ker H_TN cap im P_min) equals the SP-07 reference in each convention; for k >= 2 it is
    smaller than dim ker H_TN in both."""
    for gauge, key in (("legacy", "ker_in_tv_legacy"), ("dc", "ker_in_tv_dc")):
        r = tv_overlap(k, gauge=gauge)
        assert r["dim_kernel_in_tv"] == SP07[str(k)][key], (gauge, k)
        if k >= 2:
            assert r["dim_kernel_in_tv"] < r["ker_dim"]
    with pytest.raises(ValueError):
        tv_overlap(k, gauge="other")


@pytest.mark.parametrize("k", (3, 4, 6, 12, 16))
def test_T203_legacy_script_is_H_TN(k):
    """T-203 (M-010, C-112): legacy calc-for-k-16.py (only k_val changed) builds H_TN: entrywise difference <= 1e-12 and
    the same spectrum within 1e-12; script hash equals the committed legacy file's."""
    r = run_legacy_edgeflip(k, str(LEGACY))
    assert r["N"] == comb(k + 3, 3)
    pinned = json.loads((FIX / "zenodo_inputs.json").read_text())["legacy_script_sha256"]["calc-for-k-16.py"]
    assert r["script_sha256"] == hashlib.sha256((LEGACY / "calc-for-k-16.py").read_bytes()).hexdigest() == pinned   # R-132
    assert r["H_max_abs_diff_vs_tvtorus"] <= 1e-12
    ev = np.linalg.eigvalsh(np.asarray(hamiltonian_tn(k)))
    assert np.abs(np.sort(np.asarray(r["evals"])) - ev).max() <= 1e-12


@pytest.mark.parametrize("k", FAST)
def test_T204_sum_of_projectors_psd(k):
    """T-204 (M-012, C-120, G-T10): H_TN = 2 sum_x Q_x with Q_x = (I - F_x)/2 projectors; spec(H_TN) in [-TAU_NUM, 6 + TAU_NUM]."""
    F = [np.asarray(f) for f in flip_operators(k)]
    H = np.asarray(hamiltonian_tn(k))
    N = H.shape[0]
    Q = [(np.eye(N) - f) / 2 for f in F]
    for q in Q:
        assert np.abs(q @ q - q).max() <= TAU_NUM
    assert np.abs(H - 2 * sum(Q)).max() <= TAU_NUM
    ev = np.linalg.eigvalsh(H)
    assert ev.min() >= -TAU_NUM and ev.max() <= 6 + TAU_NUM


@pytest.mark.parametrize("k", (1, 2, 3, 4, 7, 8))
def test_T205_s3_covariance(k):
    """T-205 (C-118, G-T09): H_TN commutes with every permutation of the three edge labels."""
    import itertools
    from tvtorus.lattice import minimal_torus, admissible_basis
    B = admissible_basis(minimal_torus(), k)
    idx = {t: i for i, t in enumerate(B)}
    H = np.asarray(hamiltonian_tn(k))
    for p in itertools.permutations(range(3)):
        P = np.zeros_like(H)
        for i, t in enumerate(B):
            P[idx[tuple(t[p[x]] for x in range(3))], i] = 1.0
        assert np.abs(P @ H - H @ P).max() <= TAU_NUM


def test_T206_input_validation():
    """T-206 (interface D-120): bad k raises TypeError/ValueError; count_kernel validates its input."""
    for bad in (True, 2.0, "3"):
        with pytest.raises(TypeError):
            flip_operators(bad)
    for bad in (0, -1, 41):
        with pytest.raises(ValueError):
            flip_operators(bad)
    with pytest.raises(ValueError):
        count_kernel([])
    with pytest.raises(ValueError):
        count_kernel([1.0, -1e-3])


@pytest.mark.parametrize("k", range(1, 21))
def test_T210_kernel_dimension(k):
    """T-210 (M-014, C-116, C-121, G-T02): z(k) equals the SP-03 reference for k = 1..20 with separation >= 1e6;
    z(k) = 2(k+1) iff k in {14, 16} (within k <= 20); z(16) != (k+1)^2."""
    r = kernel_dimension(k)
    assert r["N"] == comb(k + 3, 3)
    assert r["dim"] == SP03[str(k)]["ker_dim"]
    assert r["separation"] >= 1e6
    assert (r["dim"] == 2 * (k + 1)) == (k in (14, 16))
    if k == 16:
        assert r["dim"] != (k + 1) ** 2


@pytest.mark.parametrize("k", (2, 3, 4, 5, 6))
def test_T210b_kernel_dimension_mp50(k):
    """T-210b (C-121): the kernel count is unchanged when the 6j symbols are evaluated at 50 digits."""
    F = flip_operators(k, precision="mp50")
    N = comb(k + 3, 3)
    S = np.linalg.svd(np.vstack([np.eye(N) - np.asarray(f) for f in F]), compute_uv=False)
    assert count_kernel(S)["dim"] == SP03[str(k)]["ker_dim"]


def test_T213_count_kernel_separation_rule():
    """T-213 (D-110, Rule 14): count_kernel counts below tol and raises NumericalSeparationError on poor separation."""
    assert count_kernel([0.0, 1e-15, 0.5, 1.0])["dim"] == 2
    assert count_kernel([0.3, 0.5])["dim"] == 0
    assert math.isinf(count_kernel([0.0, 0.0, 2.0])["separation"])
    with pytest.raises(NumericalSeparationError):
        count_kernel([1e-9, 1e-4, 1.0])          # 1e-4 / 1e-9 = 1e5 < 1e6
    assert count_kernel([1e-9, 1e-2, 1.0])["dim"] == 1


@pytest.mark.parametrize("k", range(2, 11))
def test_T211_zero_modes_not_tv_states(k):
    """T-211 (M-015, C-117, G-T01): ker H_TN is not contained in im P_min for 2 <= k <= 10 (residual >= 0.2) and
    dim(ker H_TN cap im P_min) < dim ker H_TN; tv_rank = (k+1)^2."""
    r = tv_overlap(k)
    assert r["tv_rank"] == (k + 1) ** 2
    assert r["ker_dim"] == SP03[str(k)]["ker_dim"]
    assert r["max_kernel_residual"] >= 0.2
    assert 0 <= r["dim_kernel_in_tv"] < r["ker_dim"]


@pytest.mark.parametrize("k", range(1, 21))
def test_T212_gap_and_multiplicity(k):
    """T-212 (M-018, C-118, C-119, G-T09): gap_TN(k) and its multiplicity equal the SP-03 reference (gap within 1e-10);
    multiplicity 3 for even k and k = 1, 2 for odd k >= 3."""
    r = gap_tn(k)
    ref = SP03[str(k)]
    assert abs(r["gap"] - ref["gap"]) <= TAU_NUM
    assert r["multiplicity"] == ref["gap_mult"]
    assert r["multiplicity"] == (3 if (k % 2 == 0 or k == 1) else 2)
    assert r["lambda_min"] >= -TAU_NUM


def test_T226_gap_parity_alternation():
    """T-226 (M-018, C-119, G-T08): for odd k in 3..19, gap_TN(k) exceeds both neighbours, so the gap is not monotone in k."""
    g = {k: gap_tn(k)["gap"] for k in range(2, 21)}
    for k in range(3, 20, 2):
        assert g[k] > g[k - 1] and g[k] > g[k + 1], k


def test_T220_note_table_not_reproduced():
    """T-220 (C-111, G-T03): running the published script reproduces the note's k = 16 row (34 zero modes with the
    script's own rule eig < 1e-7; gap 0.010145 to 6 d.p.) but none of the rows k = 3, 4, 6, 12 (zero modes and gap)."""
    for row in TN["table_1"]:
        r = run_legacy_edgeflip(row["k"], str(LEGACY))
        ev = np.asarray(r["evals"])
        z = int((ev < 1e-7).sum())
        gap = float(ev[ev > 1e-5][0] - ev[0])
        assert r["N"] == row["N"]                                   # G-T14: basis sizes are right
        if row["k"] == 16:
            assert z == row["zero_modes"] and round(gap, 6) == row["gap"]
        else:
            assert z != row["zero_modes"] and round(gap, 6) != row["gap"]


def test_T221_no_code_below_k16():
    """T-221 (C-110, G-T03, G-T13): no commit of the legacy repository contains a file other than the k = 16 scripts that
    builds the Edge-Flip operator (searched by the flip construction's distinctive line), and k_val is 16 wherever it occurs."""
    revs = subprocess.run(["git", "-C", str(LEGACY), "rev-list", "--all"], capture_output=True, text=True, check=True).stdout.split()
    assert len(revs) >= 6
    hits = set()
    for rev in revs:
        out = subprocess.run(["git", "-C", str(LEGACY), "grep", "-l", "-e", "Pa flips edge", rev], capture_output=True, text=True)
        assert out.returncode in (0, 1)
        hits |= {l.split(":", 1)[1] for l in out.stdout.split()}
        kv = subprocess.run(["git", "-C", str(LEGACY), "grep", "-h", "-e", "^k_val *=", rev], capture_output=True, text=True)
        assert kv.returncode in (0, 1)
        assert all(l.replace(" ", "") == "k_val=16" for l in kv.stdout.splitlines())
    assert hits == {"calc-for-k-16.py"}


def test_T222_basis_dimensions():
    """T-222 (M-003, G-T14): the note's basis dimensions equal C(k+3, 3)."""
    for row in TN["table_1"]:
        assert row["N"] == comb(row["k"] + 3, 3)


def test_T223_k16_outputs_disagree():
    """T-223 (C-129, G-T04): the two k = 16 output files report different gaps (0 vs 0.0101453192) for one spectrum;
    calc-eig-k-16.py uses names it never defines (not runnable on its own)."""
    a = (LEGACY / "k-16-cal-results.txt").read_text()
    b = (LEGACY / "eig-k-16.txt").read_text()
    assert "Numerical Spectral Gap: 0.0000000000" in a and "Expected torus degeneracy: 17" in a
    assert "0.0101453192" in b and "Total zero-modes found: 34" in b
    src = (LEGACY / "calc-eig-k-16.py").read_text()
    assert "evals" in src and "k_val" in src
    assert "evals =" not in src and "def " not in src and "import" not in src


def test_T224_note_regression_statistics():
    """T-224 (C-125, C-126, G-T05): OLS on the note's own Table 1 gives beta = 1.873 +- 0.119 (R^2 = 0.988), not the
    printed 1.88 +- 0.06 (R^2 = 0.999); the reproduced gaps give beta = 1.96 +- 0.27 (R^2 = 0.947)."""
    ks = [r["k"] for r in TN["table_1"]]
    r = ols_loglog(ks, [r["gap"] for r in TN["table_1"]])
    assert r["n"] == 5
    assert abs(r["beta"] - 1.8731) <= 5e-4 and abs(r["beta_se"] - 0.1190) <= 5e-4 and abs(r["r2"] - 0.9880) <= 5e-4
    assert abs(r["beta_se"] - TN["claimed_beta_err"]) > 0.05 and abs(r["r2"] - TN["claimed_r2"]) > 0.01
    rep = ols_loglog(ks, [gap_tn(k)["gap"] for k in ks])
    assert abs(rep["beta"] - 1.9636) <= 5e-4 and abs(rep["beta_se"] - 0.2678) <= 5e-4 and abs(rep["r2"] - 0.9471) <= 5e-4


def test_T225_note_gamma_is_identity():
    """T-225 (M-009, C-127, G-T06): the note's gamma equals (1+beta)/2 of its own data to 1e-12 (no independent content)."""
    ks = [r["k"] for r in TN["table_1"]]
    fits = legacy_scaling_fits(ks, [r["gap"] for r in TN["table_1"]])
    assert abs(fits["gamma"] - (1 + fits["beta"]) / 2) <= 1e-12
    assert round(fits["gamma"], 2) == TN["claimed_gamma"]


def test_T227_ols_validation():
    """T-227 (interface D-120): ols_loglog rejects fewer than 3 points, non-positive values and all-equal k."""
    for ks, gs in (([3, 4], [0.1, 0.2]), ([3, 4, 6], [0.1, 0.0, 0.2]), ([3, 3, 3], [0.1, 0.2, 0.3]), ([3, -4, 6], [0.1, 0.2, 0.3])):
        with pytest.raises(ValueError):
            ols_loglog(ks, gs)


def test_T228_legacy_get6j_misses_integer_sum_check():
    """T-228 (C-162, G-T15): legacy get_6j (definitions only, executed at k_val = 2) returns a nonzero value for
    {0 1/2 1/2; 1/2 1/2 1/2}, two of whose triads, (1/2, 1/2, 1/2), have a half-integer sum (inadmissible);
    SU2k returns 0. On an admissible tuple, {1/2 1/2 1; 1/2 1/2 0}, both agree within 1e-14 and are nonzero."""
    import ast
    from tvtorus.qgroup import SU2k
    src = (LEGACY / "calc-for-k-16.py").read_text()
    tree = ast.parse(src)
    keep = [n for n in tree.body if isinstance(n, (ast.Import, ast.ImportFrom, ast.FunctionDef))]
    g = {}
    exec(compile(ast.Module(body=keep, type_ignores=[]), "legacy_defs", "exec"), g)
    from mpmath import mp
    mp.dps = 100
    g["k_val"] = 2
    g["theta"] = mp.pi / 4
    g["q_fact"] = [mp.mpf(1)]
    for i in range(1, 2 * 2 + 5):
        g["q_fact"].append(g["q_fact"][-1] * g["q_sin"](i))
    assert abs(g["get_6j"](0, 0.5, 0.5, 0.5, 0.5, 0.5)) > 0.5
    assert SU2k(2).sixj(0, 1, 1, 1, 1, 1) == 0
    ref = SU2k(2).sixj(1, 1, 2, 1, 1, 0)
    assert abs(ref) > 0.1 and abs(g["get_6j"](0.5, 0.5, 1, 0.5, 0.5, 0) - ref) <= 1e-14

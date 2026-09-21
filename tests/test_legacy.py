# FROZEN — DO NOT MODIFY. Hash-locked in tests/FROZEN_MANIFEST.sha256 (plan 2E). Changes require TEST_CHALLENGE.md.
"""T-040..T-046: faithful reproduction of legacy errors for the erratum (M-006, M-009; C-005..C-008, C-013, C-015; SC-5)."""
import json, math, os, pathlib, re, subprocess, sys
import numpy as np
import pytest
from tvtorus.legacy import legacy_qint_halfpower, legacy_operator, legacy_hamiltonian, legacy_basis, legacy_table_iii
from tvtorus.qgroup import SU2k
from conftest import ROOT, FIX

LEGACY = ROOT / "legacy"

def test_T040_halfpower_bug():
    """T-040 (C-005): legacy [n] = sin(n pi/(2k+4))/sin(pi/(2k+4)); differs from correct; legacy [k+2] != 0."""
    for k in (3, 4, 12):
        assert abs(legacy_qint_halfpower(2, k) - math.sin(2 * math.pi / (2 * k + 4)) / math.sin(math.pi / (2 * k + 4))) < 1e-13
        assert abs(legacy_qint_halfpower(k + 2, k)) > 1.0
        assert abs(legacy_qint_halfpower(2, k) - SU2k(k).qint(2)) > 0.03

@pytest.mark.parametrize("k", range(3, 13))
def test_T041_legacy_not_idempotent(k):
    """T-041 (M-006): P_leg (both symmetrised and raw) not idempotent (max|P^2-P| >= 1); raw not symmetric."""
    for sym in (True, False):
        P = np.asarray(legacy_operator(k, symmetrise=sym))
        assert np.abs(P @ P - P).max() >= 1.0
    Praw = np.asarray(legacy_operator(k, symmetrise=False))
    assert np.abs(Praw - Praw.T).max() > 0.1

@pytest.mark.parametrize("k", range(3, 13))
def test_T042_legacy_negative_spectrum(k):
    """T-042 (M-006): H_leg (symmetrised, as published code) has a negative eigenvalue and no |E|<1e-8."""
    ev = np.linalg.eigvalsh(np.asarray(legacy_hamiltonian(k)))
    assert ev.min() < -0.1
    assert not np.any(np.abs(ev) < 1e-8)

def test_T043_legacy_k4_matches_published_code_not_table_I(published):
    """T-043 (C-007): tvtorus.legacy reproduces legacy figure_4 stdout (E[5] = -0.47383703 at k=4, 8 d.p.) and differs from Table I (0.34115610)."""
    ev = np.linalg.eigvalsh(np.asarray(legacy_hamiltonian(4)))
    txt = (FIX / "legacy_figure_4_stdout.txt").read_text()
    val = float(re.search(r"Numerical Spectral Gap \(Delta_num\): (-?[0-9.]+)", txt).group(1))
    assert abs(ev[5] - val) < 5e-9
    assert abs(ev[5] - published["table_I_delta_num"]["4"]) > 0.5

def test_T044_table_III_probabilities(published):
    """T-044 (C-008): legacy Table III probabilities reproduced to 4 d.p.; signs agree up to one global sign (row with zero amplitude excluded)."""
    t = legacy_table_iii(4)
    signs_match, signs_flip = True, True
    for row in published["table_III_k4"]:
        st = tuple(row["state"])
        p_vac, p_exc, sgn = t[st]
        assert round(p_vac, 4) == pytest.approx(row["p_vac"], abs=1e-12)
        assert round(p_exc, 4) == pytest.approx(row["p_exc"], abs=1e-12)
        if row["p_exc"] > 0:
            signs_match &= (sgn == row["sign"]); signs_flip &= (sgn != row["sign"])
    assert signs_match or signs_flip

def test_T045_legacy_json_table_wrong():
    """T-045 (C-015): every entry of legacy 6j_table_k4.json disagrees with the correct Racah-Wigner value (k=4)."""
    G = SU2k(4)
    data = json.loads((FIX / "legacy_6j_table_k4.json").read_text())
    assert data["k"] == 4 and len(data["symbols"]) == 4
    correct = [G.sixj(0, 0, 0, 2, 2, 2), G.sixj(1, 1, 1, 1, 1, 1), G.sixj(2, 2, 2, 2, 2, 2)]
    for got, ref in zip([s["val"] for s in data["symbols"][:3]], [correct[0], correct[1], correct[2]]):
        assert abs(got - ref) > 0.1
    # entry 4 is not a consistent tetrahedron labelling; its closest reading {0 1/2 1/2; 0 1/2 1/2} has the opposite sign
    assert G.sixj(0, 1, 1, 0, 1, 1) < 0 < data["symbols"][3]["val"]

def test_T046_legacy_code_runs_and_matches(tmp_path):
    """T-046 (C-007/C-008): legacy/figure_4_breathing_mode.py at commit 3d5890d runs and its stdout equals the fixture (requires S-001 clone at ./legacy)."""
    assert (LEGACY / "figure_4_breathing_mode.py").exists(), "run S-001 to clone the legacy repo into ./legacy"
    head = subprocess.run(["git", "-C", str(LEGACY), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    assert head == "3d5890d0be619a4ccccbb0b7a00733a7fdd3cf28"
    env = dict(os.environ, MPLBACKEND="Agg")
    out = subprocess.run([sys.executable, "figure_4_breathing_mode.py"], cwd=LEGACY, env=env, capture_output=True, text=True, timeout=600)
    subprocess.run(["git", "-C", str(LEGACY), "checkout", "--", "."], check=True)
    assert out.returncode == 0
    # fixture comparison: identical except the Table III sign column, which may be globally flipped (eigenvector sign is LAPACK-dependent, R-039)
    strip_sign = lambda s: [re.sub(r"\|\s*[+-]\s*$", "| ?", l.rstrip()) for l in s.strip().splitlines()]
    assert strip_sign(out.stdout) == strip_sign((FIX / "legacy_figure_4_stdout.txt").read_text())
    live = [l.rstrip()[-1] for l in out.stdout.splitlines() if re.match(r"\(\S+, \S+, \S+\)\s+\|", l) and not l.startswith("(2.0, 2.0, 0.0)")]
    fix = [l.rstrip()[-1] for l in (FIX / "legacy_figure_4_stdout.txt").read_text().splitlines() if re.match(r"\(\S+, \S+, \S+\)\s+\|", l) and not l.startswith("(2.0, 2.0, 0.0)")]
    assert live == fix or live == ["+" if c == "-" else "-" for c in fix]
    # and tvtorus.legacy reproduces the printed Table III rows exactly (4 d.p. and sign)
    t = legacy_table_iii(4)
    for line in out.stdout.splitlines():
        m = re.match(r"\((\S+), (\S+), (\S+)\)\s+\|\s+(\S+)\s+\|\s+(\S+)\s+\|\s+([+-])", line)
        if m:
            st = tuple(float(m.group(i)) for i in (1, 2, 3))
            p_vac, p_exc, sgn = t[st]
            assert f"{p_vac:.4f}" == m.group(4) and f"{p_exc:.4f}" == m.group(5) and sgn == m.group(6)

def test_T047_scaling_identity(published):
    """T-047 (M-009, C-013, C-014): legacy_scaling_fits reproduces an independent OLS; gamma = (1+beta)/2, SE_gamma = SE_beta/2;
    three-parameter fit gives b in [0.3, 0.55] and A < 0 (A != 0 by > 3 SE); gamma(k+2) differs from gamma by > 0.1."""
    from scipy.stats import linregress
    from tvtorus.legacy import legacy_scaling_fits
    ks = np.array(sorted(int(k) for k in published["table_I_delta_num"]))
    d = np.array([published["table_I_delta_num"][str(k)] for k in ks])
    g = linregress(np.log(ks ** -2.0), np.log(d / ks)); b = linregress(np.log(ks), np.log(d))
    f = legacy_scaling_fits(ks, d)
    assert abs(f["gamma"] - g.slope) < 1e-12 and abs(f["beta"] + b.slope) < 1e-12
    assert abs(f["gamma"] - (1 + f["beta"]) / 2) < 1e-12 and abs(f["gamma_se"] - f["beta_se"] / 2) < 1e-12
    assert abs(f["gamma"] - published["claimed_gamma"]) < 5e-4
    tp = f["three_param"]
    assert 0.3 <= tp["b"] <= 0.55 and tp["A"] < 0 and abs(tp["A"]) > 3 * tp["A_se"]
    assert abs(f["gamma_kplus2"] - f["gamma"]) > 0.1

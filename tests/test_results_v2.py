# FROZEN — DO NOT MODIFY. Hash-locked in tests/FROZEN_MANIFEST.sha256 (plan 2E, run v1tn-20261108T210247Z). Changes require TEST_CHALLENGE.md.
"""T-130..T-139: committed results of this run and the referee report's data/code items (G-R10, G-R14, G-R16, G-R17).
Provenance contract: tvtorus.provenance.write_result (git_commit, env_lock_sha256, env_matches_lock, seeds, params,
utc_timestamp, hardware, tvtorus_version, software)."""
import hashlib, json, re, subprocess
import pytest
from conftest import ROOT, FIX, TAU_NUM, comb, must_read

RES = ROOT / "results"
SP03 = json.loads((FIX / "edgeflip_sp03.json").read_text())["per_k"]
TN = json.loads((FIX / "tn_published.json").read_text())
PROV_KEYS = {"git_commit", "env_lock_sha256", "env_matches_lock", "seeds", "params", "utc_timestamp", "hardware",
             "tvtorus_version", "software"}


def _load(name):
    d = json.loads(must_read(RES / name))
    assert set(d) == {"provenance", "payload"} and PROV_KEYS <= set(d["provenance"])
    return d


def test_T130_edgeflip_results():
    """T-130 (M-012..M-015, M-018; C-113..C-121): results/edgeflip_k1_20.json has one record per k = 1..20 with
    N = C(k+3,3), involution/symmetry errors <= TAU_NUM, projector error >= 1, ker_dim = SP-03 reference with
    separation >= 1e6, ker_dim_from_H (eigenvalues of H_TN below 1e-8) = ker_dim, gap and multiplicity = reference,
    and for k <= 13 a TV-overlap block with tv_rank = (k+1)^2."""
    d = _load("edgeflip_k1_20.json")
    assert d["provenance"]["params"]["task"] == "edgeflip"
    recs = {r["k"]: r for r in d["payload"]["records"]}
    assert sorted(recs) == list(range(1, 21))
    for k, r in recs.items():
        ref = SP03[str(k)]
        assert r["N"] == comb(k + 3, 3)
        assert r["sym_err"] <= TAU_NUM and r["involution_err"] <= TAU_NUM and r["projector_err"] >= 1.0
        assert r["ker_dim"] == ref["ker_dim"] == r["ker_dim_from_H"] and r["separation"] >= 1e6
        assert abs(r["gap"] - ref["gap"]) <= TAU_NUM and r["gap_mult"] == ref["gap_mult"]
        assert r["lambda_min"] >= -TAU_NUM and r["lambda_max"] <= 6 + TAU_NUM
        if k <= 13:
            d = r["tv_dc"]                                                  # R-161: D_c block checked to k = 13
            assert d["gauge"] == "dc" and max(d["commutator_F_P"].values()) <= TAU_NUM
            assert d["tv_rank"] == (k + 1) ** 2 and 0 <= d["dim_kernel_in_tv"] <= r["ker_dim"]
            if k >= 2:
                assert d["dim_kernel_in_tv"] < r["ker_dim"]
            t = r["tv"]
            assert t["tv_rank"] == (k + 1) ** 2 and 0 <= t["dim_kernel_in_tv"] <= r["ker_dim"]
            if k >= 2:
                assert t["max_kernel_residual"] >= 0.2 and t["dim_kernel_in_tv"] < r["ker_dim"]


def test_T131_legacy_edgeflip_results():
    """T-131 (M-010, C-111, C-129): results/legacy_edgeflip.json has the legacy script's spectrum for k in {3,4,6,12,16},
    the script's sha256 equals the committed legacy file's, and H agrees with tvtorus to 1e-12."""
    d = _load("legacy_edgeflip.json")
    recs = {r["k"]: r for r in d["payload"]["records"]}
    assert sorted(recs) == [3, 4, 6, 12, 16]
    sha = json.loads((FIX / "zenodo_inputs.json").read_text())["legacy_script_sha256"]["calc-for-k-16.py"]   # pinned, R-132
    assert hashlib.sha256((ROOT / "legacy" / "calc-for-k-16.py").read_bytes()).hexdigest() == sha
    for k, r in recs.items():
        assert r["script_sha256"] == sha and r["N"] == comb(k + 3, 3) and len(r["evals"]) == r["N"]
        assert r["H_max_abs_diff_vs_tvtorus"] <= 1e-12
    assert d["payload"]["table_1_comparison"] and len(d["payload"]["table_1_comparison"]) == len(TN["table_1"])


@pytest.mark.parametrize("name", ["counts.json", "explore_x001.json", "lattice_staircase.json", "lattice_tents.json",
                                  "lattice_tents_optional.json", "legacy.json", "minimal_k2_12.json",
                                  "edgeflip_k1_20.json", "legacy_edgeflip.json"])
def test_T132_locked_clean_provenance(name):
    """T-132 (G-R16, referee D1): every committed result was produced in the locked environment from a clean tree:
    env_matches_lock is true, git_commit is a 40-hex SHA without '-dirty', python is 3.11.x, and OMP/OpenBLAS threads are 1."""
    p = _load(name)["provenance"]
    assert p["env_matches_lock"] is True
    assert re.fullmatch(r"[0-9a-f]{40}", p["git_commit"])
    assert p["software"]["python"].startswith("3.11.")
    assert str(p["hardware"]["omp_num_threads"]) == "1" and str(p["hardware"]["openblas_num_threads"]) == "1"


@pytest.mark.parametrize("name", ["minimal_k2_12.json", "lattice_staircase.json", "lattice_tents.json"])
def test_T133_ker_dim_from_H(name):
    """T-133 (G-R14, referee C3): every production record carries ker_dim_from_H, counted from H's own spectrum
    (eigenvalues below TAU_DEG = 1e-8), equal to ker_dim."""
    for r in _load(name)["payload"]["records"]:
        assert "ker_dim_from_H" in r, r.get("k")
        assert r["ker_dim_from_H"] == r["ker_dim"]


def test_T134_staircase_symmetry_measured():
    """T-134 (G-R10, referee P10): lattice_staircase.json records were computed with assume_symmetric = False and
    the measured sym_err is <= TAU_NUM for every record, including T_2x2 at k = 1."""
    d = _load("lattice_staircase.json")
    assert d["provenance"]["params"].get("assume_symmetric") is False
    recs = d["payload"]["records"]
    assert any(r["case"] == {"k": 1, "Lx": 2, "Ly": 2} for r in recs)
    for r in recs:
        assert r["sym_err"] <= TAU_NUM


def test_T135_test_setup_documented():
    """T-135 (G-R17, referee D2): 'make legacy' clones legacy.bundle at 3d5890d into ./legacy; README names the LaTeX
    requirement (latexmk, chktex) and the legacy step."""
    mk = must_read(ROOT / "Makefile")
    assert re.search(r"^legacy:", mk, flags=re.M)
    assert "legacy.bundle" in mk and "3d5890d" in mk
    readme = must_read(ROOT / "README.md")
    assert "make legacy" in readme and "latexmk" in readme and "chktex" in readme


def test_T136_gap_register_complete():
    """T-136 (A-103): every row of research/GAP_REGISTER.md has an ID, exactly one verdict from the allowed set and a
    non-empty resolution; tools/gap_counts.py exits 0 and its counts match the rows."""
    r = subprocess.run(["python", "tools/gap_counts.py", "--json"], cwd=ROOT, capture_output=True, text=True, timeout=60)
    assert r.returncode == 0, r.stderr
    counts = json.loads(r.stdout)
    assert counts["rows"] == sum(counts["by_verdict"].values()) and counts["rows"] >= 45
    assert counts["missing_resolution"] == []


def test_T137_src_not_newer_than_results():
    """T-137 (lesson L-20261009T193614Z; archive branch added for R-124): no commit after a result's git_commit changed
    src/tvtorus (results reflect the code that is shipped). In a deposited archive (no .git), every src/tvtorus/*.py
    instead matches the sha256 recorded in release/src_manifest.json (written by S-108 at the results' commit)."""
    if not (ROOT / ".git").exists():
        man = json.loads(must_read(ROOT / "release" / "src_manifest.json"))
        files = sorted(p.relative_to(ROOT).as_posix() for p in (ROOT / "src" / "tvtorus").glob("*.py"))
        assert sorted(man) == files
        for f in files:
            assert hashlib.sha256((ROOT / f).read_bytes()).hexdigest() == man[f], f
        return
    for name in ("edgeflip_k1_20.json", "legacy_edgeflip.json", "minimal_k2_12.json"):
        c = _load(name)["provenance"]["git_commit"]
        out = subprocess.run(["git", "diff", "--name-only", c, "HEAD", "--", "src/tvtorus"], cwd=ROOT,
                             capture_output=True, text=True)
        assert out.returncode == 0, out.stderr
        assert out.stdout.strip() == "", (name, out.stdout)


def test_T138_compare_results_ignore_key(tmp_path):
    """T-138 (D-118): tools/compare_results.py accepts a repeatable --ignore-key; identical directories compare clean
    (exit 0); a changed float beyond 1e-9 is reported (exit != 0); a key present on one side only (a probe key that no
    production record carries) is reported unless it is ignored."""
    import shutil
    a, b = tmp_path / "a", tmp_path / "b"
    shutil.copytree(RES, a); shutil.copytree(RES, b)
    rec = json.loads((a / "minimal_k2_12.json").read_text())
    run = lambda *x: subprocess.run(["python", "tools/compare_results.py", str(a), str(b), *x], cwd=ROOT, capture_output=True, text=True)
    assert run().returncode == 0
    rec2 = json.loads(json.dumps(rec)); rec2["payload"]["records"][0]["gap"] += 1e-6
    (b / "minimal_k2_12.json").write_text(json.dumps(rec2))
    assert run().returncode != 0
    rec3 = json.loads(json.dumps(rec)); rec3["payload"]["records"][0]["zz_t138_probe"] = 1
    assert "zz_t138_probe" not in json.dumps(rec)
    (b / "minimal_k2_12.json").write_text(json.dumps(rec3))
    assert run().returncode != 0
    assert run("--ignore-key", "zz_t138_probe").returncode == 0

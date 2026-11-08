# FROZEN — DO NOT MODIFY. Hash-locked in tests/FROZEN_MANIFEST.sha256 (plan 2E, run v1tn-20261108T210247Z). Changes require TEST_CHALLENGE.md.
"""T-110..T-121: v1 gaps not covered by the earlier correction note (research/GAP_REGISTER.md G-V07..G-V12, G-R07)
and the identity of the two input records. Statements M-017; claims C-104, C-105, C-135..C-137, C-140, C-141."""
import hashlib, json, math, subprocess, urllib.request
import numpy as np
import pytest
from tvtorus.edgeflip import three_point_continuum
from tvtorus.legacy import legacy_hamiltonian
from conftest import ROOT, FIX, TAU_NUM

LEGACY = ROOT / "legacy"
INP = json.loads((FIX / "zenodo_inputs.json").read_text())


@pytest.fixture(scope="module")
def table_ii(published):
    return published["table_II"]


def test_T110_no_positive_exponent_for_vertices_or_edges(table_ii):
    """T-110 (M-017, C-135, G-V07): with V = vertices (1,4,6) or edges (3,12,18) the ratio is 0.75333 < ln4/ln6 and the
    model has no solution with alpha > 0; the only exact solution has alpha < 0 and c < 0."""
    D = [r["delta_num"] for r in table_ii]
    for key in ("V", "E"):
        r = three_point_continuum([row[key] for row in table_ii], D)
        assert abs(r["ratio"] - 0.0113 / 0.0150) <= 1e-12
        lo, hi = r["ratio_bounds"]
        assert abs(lo - math.log(4) / math.log(6)) <= 1e-12 and hi == 1.0
        assert r["ratio"] < lo
        assert r["residual_dof"] == 0
        assert [s for s in r["solutions"] if s["alpha"] > 0] == []
        neg = [s for s in r["solutions"] if s["alpha"] < 0]
        assert len(neg) == 1 and neg[0]["c"] < 0
        assert abs(neg[0]["alpha"] - (-0.127329)) <= 1e-5 and abs(neg[0]["D_inf"] - 0.465833) <= 1e-5


def test_T111_basis_dimension_reading(table_ii):
    """T-111 (C-135, G-V07): with V = basis dimension the exact interpolation gives D_inf = 0.387909 (correct
    dimensions 20, 5600, 288000) and 0.389768 (v1's printed 20, 1152, 39304); every solution fits the three points exactly."""
    D = [r["delta_num"] for r in table_ii]
    for V, want in (([20, 5600, 288000], 0.387909), ([r["N"] for r in table_ii], 0.389768)):
        r = three_point_continuum(V, D)
        pos = [s for s in r["solutions"] if s["alpha"] > 0]
        assert len(pos) == 1
        s = pos[0]
        assert abs(s["D_inf"] - want) <= 5e-6
        fit = [s["D_inf"] + s["c"] * v ** (-s["alpha"]) for v in V]
        assert np.abs(np.asarray(fit) - np.asarray(D)).max() <= 1e-12


def test_T112_three_point_validation():
    """T-112 (interface D-120): three_point_continuum requires exactly three distinct positive V."""
    for V, D in (([1, 4], [0.4, 0.3]), ([1, 4, 4], [0.4, 0.3, 0.2]), ([0, 4, 6], [0.4, 0.3, 0.2]), ([1, 4, 6, 8], [0.4, 0.3, 0.2, 0.1])):
        with pytest.raises(ValueError):
            three_point_continuum(V, D)


def test_T113_v1_verification_claims_false():
    """T-113 (C-136, G-V08): v1 III.D claims, at k = 3, 'exactly 4 eigenvalues < 1e-14' and 'Tr(P_v) = k+1'.
    H_leg has no eigenvalue with |E| < 1e-8 and the TV projector at k = 3 has rank (k+1)^2 = 16 (results/minimal_k2_12.json)."""
    ev = np.linalg.eigvalsh(np.asarray(legacy_hamiltonian(3)))
    assert not np.any(np.abs(ev) < 1e-8)
    rec = json.loads((ROOT / "results" / "minimal_k2_12.json").read_text())
    rows = [r for r in rec["payload"]["records"] if r["k"] == 3]
    assert len(rows) == 1 and rows[0]["ker_dim"] == 16 != 3 + 1


def test_T114_v1_conditioning_premise_false():
    """T-114 (C-137, G-V09): v1 III.E assumes spec(H) in [0, V] (V = 1 on T_min); H_leg has negative eigenvalues for k = 3..12."""
    for k in range(3, 13):
        ev = np.linalg.eigvalsh(np.asarray(legacy_hamiltonian(k)))
        assert ev.min() < 0.0


def test_T115_v1_pdf_identity():
    """T-115 (C-104, G-R07): paper.pdf in legacy.bundle has the sha256 recorded and the md5 Zenodo serves for record 20395773."""
    b = subprocess.run(["git", "-C", str(LEGACY), "show", INP["legacy_commit"] + ":paper.pdf"], capture_output=True, check=True).stdout
    assert hashlib.sha256(b).hexdigest() == INP["v1_paper_pdf"]["sha256"]
    assert hashlib.md5(b).hexdigest() == INP["v1_paper_pdf"]["md5"] and len(b) == INP["v1_paper_pdf"]["size"]
    t = (ROOT / "research" / "original_v1_materials" / "accompanying_files.tar.gz").read_bytes()
    assert hashlib.md5(t).hexdigest() == INP["v1_tarball"]["md5"] and hashlib.sha256(t).hexdigest() == INP["v1_tarball"]["sha256"]


def test_T116_tn_pdf_identity():
    """T-116 (C-101, A-102): the archived technical note matches the record's checksum."""
    b = (ROOT / "research" / "original_tn_materials" / "note 1.pdf").read_bytes()
    assert hashlib.md5(b).hexdigest() == INP["tn_pdf"]["md5"] and hashlib.sha256(b).hexdigest() == INP["tn_pdf"]["sha256"]
    assert len(b) == INP["tn_pdf"]["size"]


def test_T117_no_lattice_or_symmetry_code_in_legacy():
    """T-117 (C-140, C-141, G-V11, G-V12): no commit of the legacy repository calls eigsh/ARPACK, builds a 2x2 or 3x2
    lattice, or contains a 6j lookup table other than 6j_table_k4.json."""
    revs = subprocess.run(["git", "-C", str(LEGACY), "rev-list", "--all"], capture_output=True, text=True, check=True).stdout.split()
    assert len(revs) >= 6
    for rev in revs:
        for pat in ("eigsh", "ARPACK", "arpack", "Lanczos", "regge", "Regge"):
            out = subprocess.run(["git", "-C", str(LEGACY), "grep", "-l", "-e", pat, rev, "--", "*.py"], capture_output=True, text=True)
            assert out.returncode == 1, (rev, pat, out.stdout)
        files = subprocess.run(["git", "-C", str(LEGACY), "ls-tree", "-r", "--name-only", rev], capture_output=True, text=True, check=True).stdout.split()
        assert [f for f in files if "6j" in f and f.endswith(".json")] in ([], ["6j_table_k4.json"])


@pytest.mark.network
def test_T120_live_legacy_head():
    """T-120 (C-103): the live Codeberg main branch is still commit 3d5890d (network; run at S-000 and before G-002)."""
    with urllib.request.urlopen("https://codeberg.org/api/v1/repos/ghsc-research/hamil-3-qg-pos-cosmo/branches/main", timeout=30) as f:
        assert json.load(f)["commit"]["id"] == INP["legacy_commit"]


@pytest.mark.network
def test_T121_zenodo_checksums_live():
    """T-121 (C-104, C-101): Zenodo still serves the files recorded in the fixture (network; run at S-000 and before G-002)."""
    for rec, keys in (("20395773", {"paper.pdf": INP["v1_paper_pdf"]["md5"], "accompanying_files.tar.gz": INP["v1_tarball"]["md5"]}),
                      ("20524252", {"note 1.pdf": INP["tn_pdf"]["md5"]})):
        with urllib.request.urlopen(f"https://zenodo.org/api/records/{rec}", timeout=30) as f:
            files = {x["key"]: x["checksum"] for x in json.load(f)["files"]}
        assert files == {k: "md5:" + v for k, v in keys.items()}

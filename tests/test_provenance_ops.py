# FROZEN — DO NOT MODIFY. Hash-locked in tests/FROZEN_MANIFEST.sha256 (plan 2E). Changes require TEST_CHALLENGE.md.
"""T-050..T-055: provenance contract (D-008), reproducibility, operational behaviour (D-009)."""
import json, os, pathlib, subprocess, sys
import numpy as np
import pytest
from tvtorus.provenance import write_result, read_result, REQUIRED_KEYS
from tvtorus.errors import ProvenanceError
from conftest import ROOT

def _cli(args, env_extra=None, timeout=900):
    env = dict(os.environ, **(env_extra or {}))
    return subprocess.run([sys.executable, "-m", "tvtorus"] + args, capture_output=True, text=True, env=env, timeout=timeout, cwd=ROOT)

def test_T050_provenance_contract(tmp_path):
    """T-050 (D-008): all REQUIRED_KEYS present and non-empty; hardware has thread counts; env hash = sha256(requirements.full.lock); atomic write leaves no temp files."""
    p = tmp_path / "r.json"
    write_result(str(p), {"x": 1}, params={"k": 3}, seeds=[])
    d = json.loads(p.read_text())
    assert set(REQUIRED_KEYS) <= set(d["provenance"]) and d["payload"] == {"x": 1}
    pv = d["provenance"]
    for key in REQUIRED_KEYS:
        if key != "seeds": assert pv[key] not in (None, "", {}, [])
    import hashlib
    assert pv["env_lock_sha256"] == hashlib.sha256((ROOT / "requirements.full.lock").read_bytes()).hexdigest()
    assert {"omp_num_threads", "openblas_num_threads", "cpu_count"} <= set(pv["hardware"])
    assert list(tmp_path.iterdir()) == [p]
    class Boom:  # not JSON-serialisable -> write must fail without leaving a partial/target file
        pass
    q = tmp_path / "bad.json"
    with pytest.raises(Exception):
        write_result(str(q), {"x": Boom()}, params={})
    assert not q.exists() and list(tmp_path.iterdir()) == [p]

def test_T052_read_rejects_bad(tmp_path):
    """T-052 (D-008): missing file, non-JSON, missing key -> ProvenanceError."""
    with pytest.raises(ProvenanceError): read_result(str(tmp_path / "none.json"))
    (tmp_path / "a.json").write_text("not json")
    with pytest.raises(ProvenanceError): read_result(str(tmp_path / "a.json"))
    (tmp_path / "b.json").write_text(json.dumps({"provenance": {"git_commit": "x"}, "payload": {}}))
    with pytest.raises(ProvenanceError): read_result(str(tmp_path / "b.json"))

def test_T051_reproducibility(tmp_path):
    """T-051 (A-009): same config twice -> identical payload numbers (<=1e-12); 1 vs 2 threads -> within 1e-10."""
    cfg = tmp_path / "c.json"
    cfg.write_text(json.dumps({"task": "minimal", "k": [3, 4], "max_dense_dim": 20000}))
    outs = []
    for i, thr in enumerate(["1", "1", "2"]):
        o = tmp_path / f"o{i}.json"
        r = _cli(["run", "--config", str(cfg), "--out", str(o)], {"OMP_NUM_THREADS": thr, "OPENBLAS_NUM_THREADS": thr})
        assert r.returncode == 0, r.stderr
        outs.append(read_result(str(o))["payload"])
    def flat(p): return np.array([v for rec in p["records"] for v in rec["eigenvalues"]])
    assert np.abs(flat(outs[0]) - flat(outs[1])).max() <= 1e-12
    assert np.abs(flat(outs[0]) - flat(outs[2])).max() <= 1e-10

def test_T053_config_errors(tmp_path):
    """T-053 (operational): bad configs -> exit 2 and stderr starts with 'config error:'."""
    bad = [{"task": "nope"}, {"task": "minimal"}, {"task": "minimal", "k": [0]}, {"task": "lattice", "k": [1], "Lx": 2}]
    for i, c in enumerate(bad):
        f = tmp_path / f"b{i}.json"; f.write_text(json.dumps(c))
        r = _cli(["run", "--config", str(f), "--out", str(tmp_path / "x.json")])
        assert r.returncode == 2 and r.stderr.startswith("config error:")
    r = _cli(["run", "--config", str(tmp_path / "missing.json"), "--out", str(tmp_path / "x.json")])
    assert r.returncode == 2

def test_T054_resume_after_interruption(tmp_path):
    """T-054 (operational, 3.4): --max-steps 1 stops with exit 4 and a .partial.json; --resume completes; result equals an uninterrupted run."""
    cfg = tmp_path / "c.json"
    cfg.write_text(json.dumps({"task": "minimal", "k": [2, 3, 4], "max_dense_dim": 20000}))
    a = tmp_path / "a.json"; b = tmp_path / "b.json"
    assert _cli(["run", "--config", str(cfg), "--out", str(a)]).returncode == 0
    r1 = _cli(["run", "--config", str(cfg), "--out", str(b), "--max-steps", "1"])
    assert r1.returncode == 4 and (tmp_path / "b.json.partial.json").exists() and not b.exists()
    r2 = _cli(["run", "--config", str(cfg), "--out", str(b), "--resume"])
    assert r2.returncode == 0 and b.exists() and not (tmp_path / "b.json.partial.json").exists()
    pa, pb = read_result(str(a))["payload"], read_result(str(b))["payload"]
    assert [r["k"] for r in pa["records"]] == [r["k"] for r in pb["records"]] == [2, 3, 4]
    for ra, rb in zip(pa["records"], pb["records"]):
        assert np.abs(np.array(ra["eigenvalues"]) - np.array(rb["eigenvalues"])).max() <= 1e-12

def test_T055_resource_guard(tmp_path):
    """T-055 (operational: resource exhaustion): N > max_dense_dim -> ResourceLimitError / exit 3 with message."""
    from tvtorus.errors import ResourceLimitError
    from tvtorus.projectors import cylinder_projector
    from tvtorus.lattice import minimal_torus
    with pytest.raises(ResourceLimitError): cylinder_projector(minimal_torus(), 6, max_dense_dim=10)
    cfg = tmp_path / "c.json"; cfg.write_text(json.dumps({"task": "minimal", "k": [6], "max_dense_dim": 10}))
    r = _cli(["run", "--config", str(cfg), "--out", str(tmp_path / "o.json")])
    assert r.returncode == 3 and "max_dense_dim" in r.stderr

# FROZEN — DO NOT MODIFY. Hash-locked in tests/FROZEN_MANIFEST.sha256 (plan 2E). Changes require TEST_CHALLENGE.md.
"""T-095: exploration X-001 (unknown outcome, Rule 8): freeze PROCEDURE + VALIDITY + FORMAT, not the gap values."""
import json
import pytest
from tvtorus.provenance import read_result
from conftest import ROOT, must_read

CASES = [[1, 2, 2], [1, 3, 3], [1, 3, 2], [2, 2, 2], [3, 2, 2], [2, 3, 2]]

@pytest.mark.slow
def test_T095_exploration_result_valid():
    """T-095: results/explore_x001.json exists (produced by S-011 with configs/explore_x001.json), covers exactly CASES,
    every case passed the projector validity checks, gaps are integers; the VALUES are recorded at G-001."""
    cfg = json.loads((ROOT / "configs" / "explore_x001.json").read_text())
    assert cfg["task"] == "explore" and cfg["cases"] == CASES
    must_read(ROOT / "results" / "explore_x001.json")
    d = read_result(str(ROOT / "results" / "explore_x001.json"))["payload"]
    got = [r["case"] for r in d["records"]]
    assert got == CASES
    for r in d["records"]:
        assert r["valid"] is True
        assert r["idem_err"] < 1e-10 and r["comm_err"] < 1e-10
        assert r["ker_dim"] == (r["case"][0] + 1) ** 2
        assert r["gap"] is None or abs(r["gap"] - round(r["gap"])) < 1e-9

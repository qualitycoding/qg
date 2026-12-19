"""M-004 evidence record: committed T_min results versus the source chain (Math/Proofs/M-004-sources.md).

The chain gives dim ker(H_min) = card Irr(Z(C_k)) = card Irr(C_k ⊠ C_k^rev) = (k+1)^2.
This test only reads committed results; it does not recompute anything.
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]


def test_m004_kernel_dimension_matches_simple_object_count_squared():
    rec = json.loads((ROOT / "results" / "minimal_k2_12.json").read_text())["payload"]["records"]
    assert [r["k"] for r in rec] == list(range(2, 13))
    for r in rec:
        k = r["k"]
        n_simples = k + 1  # full SU(2)_k: spins 0, 1/2, ..., k/2
        assert r["ker_dim"] == n_simples ** 2 == (k + 1) ** 2
        assert r["rank"] == r["ker_dim"]
        assert abs(r["trace_P"] - (k + 1) ** 2) < 1e-8
        assert r["idem_err"] < 1e-10

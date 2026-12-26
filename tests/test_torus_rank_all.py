"""Quick checks for Math/Proofs/torus-rank.md (issue #80), at k = 1."""
import importlib.util
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("check_torus_rank_all", ROOT / "scripts" / "check_torus_rank_all.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


def test_twisted_torus_and_split():
    T = m.twisted_torus()
    Ts = m.split_triangle0(T)
    rec, A = m.check(T, 1, repo_cylinder=True)
    assert rec["gauge_defect_A_vs_P_T"] < m.TOL
    recs, As = m.check(Ts, 1, repo_cylinder=False)
    Phi = m.phi_split(T, Ts, m.Data(1))
    assert m.err(Phi.T @ Phi, m.np.eye(len(A))) < m.TOL
    assert m.err(Phi @ A @ Phi.T, As) < m.TOL
    # negative controls
    assert recs["P_T_formula"]["idem"] > 1e-3
    assert recs["control_plain_6j_tents"]["product_idem_error"] > 1e-3

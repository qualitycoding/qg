"""Faithful re-implementation of the legacy (published) operators, for the erratum only (D-005)."""
from __future__ import annotations

def legacy_qint_halfpower(n: int, k: int) -> float:
    """[n] as computed by legacy generate_6j_symbols.py: sin(n*pi/(2k+4))/sin(pi/(2k+4))."""
    raise NotImplementedError("S-005")

def legacy_operator(k: int, symmetrise: bool = True):
    """P_leg in the legacy basis order of figure_4_breathing_mode.py (loops a,b,c over spins 0..k/2).
    symmetrise=True reproduces the legacy upper-triangle mirroring; False evaluates every entry from the formula."""
    raise NotImplementedError("S-005")

def legacy_basis(k: int) -> list[tuple[float, float, float]]:
    """Legacy basis (a,b,c) as floats in legacy loop order."""
    raise NotImplementedError("S-005")

def legacy_hamiltonian(k: int, symmetrise: bool = True):
    """I - legacy_operator(k, symmetrise)."""
    raise NotImplementedError("S-005")

def legacy_table_iii(k: int = 4) -> dict:
    """{(a,b,c): (p_vac, p_exc, sign_exc)} computed exactly as legacy figure_4_breathing_mode.py (5-fold 'vacuum' average, index 5 'excited')."""
    raise NotImplementedError("S-005")

def legacy_scaling_fits(ks, deltas) -> dict:
    """Re-analysis of legacy Table I: returns
    {'beta', 'beta_se'}  from OLS of ln(delta) on ln(k) (beta = -slope),
    {'gamma','gamma_se'} from OLS of ln(delta/k) on ln(k^-2) (legacy definition),
    {'gamma_kplus2'}     OLS of ln(delta/(k+2)) on ln((k+2)^-2) over the same points, unweighted,
    {'three_param': {'A','B','b','A_se','B_se','b_se'}} from scipy.optimize.curve_fit of A + B k^-b (p0=[0,1,0.8], maxfev=20000)."""
    raise NotImplementedError("S-005")

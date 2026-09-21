"""Spectral utilities."""
from __future__ import annotations

def levels(H, tol: float = 1e-8) -> list[tuple[float, int]]:
    """Eigenvalues of symmetric H (dense or sparse -> densified) clustered with tolerance tol:
    list of (mean value, multiplicity) sorted ascending."""
    raise NotImplementedError("S-005")

def gap(H, tau_deg: float = 1e-8):
    """NOTATION gap: smallest eigenvalue > lambda_min + tau_deg; None if only one level."""
    raise NotImplementedError("S-005")

def check_projector(P) -> dict:
    """{'sym_err': max|P-P^T|, 'idem_err': max|P@P-P|, 'trace': float, 'rank': int (eigenvalues > 0.5)}."""
    raise NotImplementedError("S-005")

def commutator_err(Ps) -> float:
    """max over pairs of max|P_v P_w - P_w P_v|."""
    raise NotImplementedError("S-005")

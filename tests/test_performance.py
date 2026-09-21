# FROZEN — DO NOT MODIFY. Hash-locked in tests/FROZEN_MANIFEST.sha256 (plan 2E). Changes require TEST_CHALLENGE.md.
"""T-063..T-064: performance targets (intake A-009 budget; harness = time.perf_counter, single run, 1 thread; tolerance: limit is >=3x the planning-spike time)."""
import os, time
import pytest

@pytest.mark.slow
def test_T063_minimal_k12_time():
    """T-063: hamiltonian_min(12) incl. eigendecomposition <= 1800 s (spike S-07 extrapolation ~<600 s)."""
    from tvtorus.projectors import hamiltonian_min
    import numpy as np
    t0 = time.perf_counter(); H = hamiltonian_min(12); np.linalg.eigvalsh(H); dt = time.perf_counter() - t0
    assert dt <= 1800, dt

@pytest.mark.slow
def test_T064_tents_2x2_k3_time():
    """T-064: vertex_projectors(2x2, k=3) <= 900 s (spike S-06: 95 s)."""
    from tvtorus.projectors import vertex_projectors
    from tvtorus.lattice import torus_lattice
    t0 = time.perf_counter(); vertex_projectors(torus_lattice(2, 2), 3); dt = time.perf_counter() - t0
    assert dt <= 900, dt

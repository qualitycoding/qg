# FROZEN — DO NOT MODIFY. Hash-locked in tests/FROZEN_MANIFEST.sha256 (plan 2E). Changes require TEST_CHALLENGE.md.
import json, os, pathlib, math
import pytest
ROOT = pathlib.Path(__file__).resolve().parents[1]
FIX = ROOT / "tests" / "fixtures"
TAU_NUM = 1e-10   # NOTATION tau_num: binary64, N<=5600, O(1) entries -> accumulated error ~N*eps*kappa ~1e-12; 100x margin
TAU_DEG = 1e-8    # NOTATION tau_deg

@pytest.fixture(scope="session")
def published():
    return json.loads((FIX / "legacy_published.json").read_text())

def comb(n, r):
    return math.comb(n, r)

def must_read(path, binary=False):
    """Assert the file exists (clean failure in the red phase) and return its content."""
    path = pathlib.Path(path)
    assert path.exists(), f"missing required file: {path.relative_to(ROOT) if str(path).startswith(str(ROOT)) else path}"
    return path.read_bytes() if binary else path.read_text(errors="ignore")

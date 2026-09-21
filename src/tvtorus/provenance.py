"""Provenance contract (D-008): every result JSON has a top-level 'provenance' object with REQUIRED_KEYS."""
from __future__ import annotations
REQUIRED_KEYS = ("git_commit", "env_lock_sha256", "seeds", "params", "utc_timestamp", "hardware", "tvtorus_version")

def write_result(path: str, payload: dict, params: dict, seeds=None) -> None:
    """Atomically write {'provenance': {...}, 'payload': payload} as JSON (tmp file + os.replace).
    hardware = {'machine','processor','cpu_count','omp_num_threads','openblas_num_threads'}."""
    raise NotImplementedError("S-007")

def read_result(path: str) -> dict:
    """Load and validate; raise ProvenanceError if file missing, not JSON, or any REQUIRED_KEYS absent/empty
    (seeds may be an empty list)."""
    raise NotImplementedError("S-007")

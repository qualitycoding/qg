"""Provenance contract (D-008): every result JSON has a top-level 'provenance' object with REQUIRED_KEYS."""
from __future__ import annotations

import datetime
import hashlib
import importlib.metadata
import json
import os
import platform
import subprocess
from pathlib import Path

REQUIRED_KEYS = ("git_commit", "env_lock_sha256", "seeds", "params", "utc_timestamp", "hardware", "tvtorus_version")

_PKG_ROOT = Path(__file__).resolve().parents[2]  # parent of src/


def _repo_root() -> Path:
    return _PKG_ROOT


def _is_tvtorus_checkout(root: Path) -> bool:
    if not (root / ".git").exists() or not (root / "pyproject.toml").exists():
        return False
    try:
        text = (root / "pyproject.toml").read_text()
    except OSError:
        return False
    return 'name = "tvtorus"' in text


def _git_commit() -> str:
    root = _repo_root()
    if _is_tvtorus_checkout(root):
        try:
            out = subprocess.run(
                ["git", "rev-parse", "HEAD"], cwd=root, capture_output=True, text=True, check=True
            )
            commit = out.stdout.strip()
            status = subprocess.run(
                ["git", "status", "--porcelain", "--", "src", "configs", "pyproject.toml",
                 "requirements.lock", "requirements.full.lock"],
                cwd=root, capture_output=True, text=True, check=True,
            )
            if status.stdout.strip():
                commit += "-dirty"
            return commit
        except Exception:
            pass
    commit_file = Path(__file__).resolve().parent / "_commit.txt"
    try:
        return commit_file.read_text().strip()
    except OSError:
        return "unknown"


def _env_lock_info():
    lock = _repo_root() / "requirements.full.lock"
    if not lock.exists():
        return "unavailable", False
    sha = hashlib.sha256(lock.read_bytes()).hexdigest()
    matches = True
    try:
        for line in lock.read_text().splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "==" not in line:
                continue
            name, _, version = line.partition("==")
            name = name.strip()
            if name.lower() in ("pip", "setuptools", "tvtorus"):
                continue
            try:
                installed = importlib.metadata.version(name)
            except importlib.metadata.PackageNotFoundError:
                matches = False
                continue
            if installed != version.strip():
                matches = False
    except OSError:
        matches = False
    return sha, matches


def _hardware() -> dict:
    return {
        "machine": platform.machine(),
        "processor": platform.processor(),
        "cpu_count": os.cpu_count(),
        "omp_num_threads": os.environ.get("OMP_NUM_THREADS"),
        "openblas_num_threads": os.environ.get("OPENBLAS_NUM_THREADS"),
    }


def _software() -> dict:
    info = {"python": platform.python_version()}
    for pkg in ("numpy", "scipy", "mpmath"):
        try:
            info[pkg] = importlib.metadata.version(pkg)
        except importlib.metadata.PackageNotFoundError:
            info[pkg] = None
    blas = None
    try:
        import numpy
        cfg = numpy.__config__.show(mode="dicts")
        blas = cfg.get("Build Dependencies", {}).get("blas", {}).get("name")
    except Exception:
        blas = None
    info["blas"] = blas
    return info


def write_result(path: str, payload: dict, params: dict, seeds=None) -> None:
    """Atomically write {'provenance': {...}, 'payload': payload} as JSON (tmp file + os.replace).
    hardware = {'machine','processor','cpu_count','omp_num_threads','openblas_num_threads'}."""
    import tvtorus

    env_sha, env_matches = _env_lock_info()
    provenance = {
        "git_commit": _git_commit(),
        "env_lock_sha256": env_sha,
        "env_matches_lock": env_matches,
        "seeds": list(seeds) if seeds is not None else [],
        "params": params,
        "utc_timestamp": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "hardware": _hardware(),
        "tvtorus_version": tvtorus.__version__,
        "software": _software(),
    }
    data = {"provenance": provenance, "payload": payload}
    text = json.dumps(data, indent=1)  # raises (e.g. TypeError) before any file IO if not serialisable

    path = str(path)
    tmp = f"{path}.tmp.{os.getpid()}"
    with open(tmp, "w") as f:
        f.write(text)
    os.replace(tmp, path)


def read_result(path: str) -> dict:
    """Load and validate; raise ProvenanceError if file missing, not JSON, or any REQUIRED_KEYS absent/empty
    (seeds may be an empty list)."""
    from tvtorus.errors import ProvenanceError

    p = Path(path)
    if not p.exists():
        raise ProvenanceError(f"result file not found: {path}")
    try:
        data = json.loads(p.read_text())
    except (OSError, json.JSONDecodeError) as exc:
        raise ProvenanceError(f"result file is not valid JSON: {path} ({exc})") from exc
    if not isinstance(data, dict) or "provenance" not in data:
        raise ProvenanceError(f"result file missing 'provenance': {path}")
    prov = data["provenance"]
    if not isinstance(prov, dict):
        raise ProvenanceError(f"result file 'provenance' is not an object: {path}")
    for key in REQUIRED_KEYS:
        if key not in prov:
            raise ProvenanceError(f"result file missing provenance key {key!r}: {path}")
        if key != "seeds" and prov[key] in (None, "", {}, []):
            raise ProvenanceError(f"result file has empty provenance key {key!r}: {path}")
    return data

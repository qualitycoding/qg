# FROZEN — DO NOT MODIFY. Hash-locked in tests/FROZEN_MANIFEST.sha256 (plan 2E). Changes require TEST_CHALLENGE.md.
"""T-060..T-062: security per threat model (offline numerical library; risks = secret leakage, network use, supply chain)."""
import re, socket, subprocess
import pytest
from conftest import ROOT

def test_T060_no_network(monkeypatch):
    """T-060: the library performs no network I/O during computation."""
    def deny(*a, **k): raise AssertionError("network access attempted")
    monkeypatch.setattr(socket.socket, "connect", deny)
    monkeypatch.setattr(socket, "create_connection", deny)
    from tvtorus.projectors import hamiltonian_min
    hamiltonian_min(2)

SECRET_PATTERNS = [r"access_token(=|%3D)[A-Za-z0-9]{16,}", r"access_token['\"]?\s*:\s*['\"][A-Za-z0-9]{16,}", r"(Bearer|Basic)(%20|\+)[A-Za-z0-9+/=._-]{20,}", r"Authorization['\"]?\s*[:=]\s*['\"]?(Bearer|Basic)\s+[A-Za-z0-9+/=._-]{20,}", r"github_pat_[A-Za-z0-9_]{20,}", r"ghp_[A-Za-z0-9]{30,}", r"gho_[A-Za-z0-9]{30,}", r"Authorization:\s*(Basic|Bearer)\s+[A-Za-z0-9+/=._-]{20,}", r"ZENODO_TOKEN\s*=\s*['\"]?[A-Za-z0-9]{20,}", r"-----BEGIN [A-Z ]*PRIVATE KEY-----"]

def test_T061_no_secrets_committed():
    """T-061 (R-001, R-004): no shipped file matches a secret pattern (tokens are env-only, A-019). In a git checkout: tracked
    files AND the full history (git log -p --all); in an unpacked archive (no .git): every file under ROOT."""
    if (ROOT / ".git").exists():
        files = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True).stdout.split()
        hist = subprocess.run(["git", "log", "-p", "--all"], cwd=ROOT, capture_output=True, text=True, errors="ignore").stdout
        for pat in SECRET_PATTERNS:
            assert not re.search(pat, hist), f"secret pattern {pat!r} in git history"
    else:
        files = [str(p.relative_to(ROOT)) for p in ROOT.rglob("*") if p.is_file() and ".venv" not in p.parts]
    assert files
    hits = []
    for f in files:
        p = ROOT / f
        if not p.is_file() or p.stat().st_size > 5_000_000: continue
        try: txt = p.read_text(errors="ignore")
        except Exception: continue
        for pat in SECRET_PATTERNS:
            if re.search(pat, txt): hits.append((f, pat))
    assert hits == []

@pytest.mark.network
def test_T062_dependency_audit():
    """T-062: pip-audit on requirements.lock reports no known vulnerabilities (command in D-011)."""
    r = subprocess.run(["pip-audit", "-r", str(ROOT / "requirements.lock"), "--progress-spinner", "off"], capture_output=True, text=True, timeout=900)
    assert r.returncode == 0, r.stdout + r.stderr

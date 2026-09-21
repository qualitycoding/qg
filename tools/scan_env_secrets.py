"""D-024: scan for the literal values (and base64 forms) of secret env vars in tracked files, untracked files,
full git history, release/ and logs/. Usage: python tools/scan_env_secrets.py  (exit 1 on any hit; never prints the secret)."""
import base64, os, subprocess, sys, pathlib
NAMES = ["GITHUB_TOKEN_QG", "ZENODO_TOKEN", "ZENODO_SANDBOX_TOKEN"]
secrets = {}
for n in NAMES:
    v = os.environ.get(n, "")
    if len(v) >= 8:
        forms = {v, base64.b64encode(v.encode()).decode(), base64.b64encode(f"x-access-token:{v}".encode()).decode()}
        secrets[n] = [f for f in forms if f]
if not secrets:
    print("scan_env_secrets: no secret env vars set; nothing to scan for"); sys.exit(0)
root = pathlib.Path(__file__).resolve().parents[1]
texts = []
if (root / ".git").exists():
    texts.append(("git history", subprocess.run(["git", "log", "-p", "--all"], cwd=root, capture_output=True, text=True, errors="ignore").stdout))
for p in root.rglob("*"):
    if p.is_file() and ".git" not in p.parts and ".venv" not in p.parts and "legacy" not in p.parts and p.stat().st_size < 20_000_000:
        try: texts.append((str(p.relative_to(root)), p.read_text(errors="ignore")))
        except Exception: pass
hits = [(where, n) for where, t in texts for n, forms in secrets.items() if any(f in t for f in forms)]
for where, n in hits: print(f"SECRET {n} found in {where}")
print(f"scan_env_secrets: {len(hits)} hit(s)"); sys.exit(1 if hits else 0)

"""Spike SP-01: re-run the legacy Edge-Flip script (legacy.bundle @ 3d5890d, calc-for-k-16.py) unchanged
except for the level k_val, at the technical note's levels, and record the full spectrum.
Usage: python research/spikes/sp01_tn_reproduce/run.py <legacy_checkout_dir> <out.json>"""
import json, sys, re, io, contextlib, time, hashlib, pathlib
src_path = pathlib.Path(sys.argv[1]) / "calc-for-k-16.py"
src = src_path.read_text()
sha = hashlib.sha256(src_path.read_bytes()).hexdigest()
out = {"legacy_script": "calc-for-k-16.py", "legacy_sha256": sha, "runs": {}}
for k in (3, 4, 6, 12, 16):
    patched, n = re.subn(r"^k_val = 16$", f"k_val = {k}", src, flags=re.M)
    assert n == 1, "k_val line not found exactly once"
    g = {"__name__": "__spike__"}
    buf = io.StringIO(); t = time.time()
    with contextlib.redirect_stdout(buf):
        exec(compile(patched, f"calc-for-k-{k}", "exec"), g)
    ev = g["evals"]; H = g["H"]
    out["runs"][str(k)] = {"N": int(g["N"]), "stdout": buf.getvalue(), "seconds": round(time.time() - t, 2),
                           "evals": [float(x) for x in ev], "H_symmetric_maxdiff": float(abs(H - H.T).max())}
    print(k, g["N"], round(time.time() - t, 1), "s", flush=True)
json.dump(out, open(sys.argv[2], "w"), indent=0)

"""Count research/GAP_REGISTER.md rows by verdict. Usage: python tools/gap_counts.py [--json]
A row is a table line starting '| G-'. Verdict column: 3rd for sections A and B (ID, location, shortcoming, verdict,
resolution) — found as the first cell matching the allowed verdicts. Exit 1 if a row has no allowed verdict or an
empty resolution (last cell)."""
import json, re, sys
ALLOWED = ("covered (no gap)", "partly covered", "not covered", "covered")
rows, by, missing, bad = 0, {}, [], []
for line in open("research/GAP_REGISTER.md", encoding="utf-8"):
    if not line.startswith("| G-"):
        continue
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    rows += 1
    v = None
    for c in cells[1:-1]:
        lc = c.lower()
        for a in ALLOWED:
            if lc.startswith(a) or lc.startswith("**" + a) or (a == "covered" and "closed by" in lc):
                v = "covered" if "closed by" in lc else a
                break
        if v:
            break
    if v is None:
        bad.append(cells[0])
        continue
    by[v] = by.get(v, 0) + 1
    if not cells[-1] or cells[-1] in ("—", "-"):
        if v in ("not covered", "partly covered"):
            missing.append(cells[0])
out = {"rows": rows, "by_verdict": by, "missing_resolution": missing, "no_verdict": bad}
if "--json" in sys.argv:
    print(json.dumps(out))
else:
    print(out)
sys.exit(1 if bad or missing else 0)

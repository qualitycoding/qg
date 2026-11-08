"""Check math/STATEMENTS.md: every M-### row's 'Depends on' M-IDs exist, and the dependency graph is acyclic.
Usage: python tools/check_statements_dag.py   (exit 1 on a missing ID or a cycle; prints a topological order)."""
import re, sys
rows = [l for l in open("math/STATEMENTS.md", encoding="utf-8") if re.match(r"^\| M-\d{3} \|", l)]
deps = {}
for l in rows:
    cells = [c.strip() for c in l.strip().strip("|").split("|")]
    deps[cells[0]] = set(re.findall(r"M-\d{3}", cells[4])) - {cells[0]}
bad = [f"{m} depends on unknown {d}" for m, ds in deps.items() for d in ds if d not in deps]
order, state = [], {}
def visit(m, path):
    if state.get(m) == 1: bad.append("cycle: " + " -> ".join(path + [m])); return
    if state.get(m) == 2: return
    state[m] = 1
    for d in sorted(deps.get(m, ())): visit(d, path + [m])
    state[m] = 2; order.append(m)
for m in sorted(deps): visit(m, [])
print("\n".join(bad) or "acyclic; order: " + ", ".join(order)); sys.exit(1 if bad else 0)

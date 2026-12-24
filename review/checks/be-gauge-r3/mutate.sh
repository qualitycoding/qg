#!/bin/bash
# Usage: mutate.sh <checkout of the reviewed head>  (a throw-away checkout: files are edited and restored)
cd "$1" || exit 2
export OMP_NUM_THREADS=1 PYTHONPATH=src
P=${PYTHON:-/home/claude/venv/bin/python}
W=$(mktemp -d)
mut(){ cp "$1" "$W/orig.py"
 $P - "$1" "$2" "$3" <<'PY'
import sys
p, o, n = sys.argv[1:]
s = open(p).read()
assert s.count(o) == 1, (o, s.count(o))
open(p, "w").write(s.replace(o, n))
PY
 if [[ $1 == *tw5* ]]; then $P "$1" "$W/m.json" >"$W/m.log" 2>&1; else $P "$1" 2 "$W/m.json" >"$W/m.log" 2>&1; fi
 echo "$4: exit $? | $(grep -E 'all_ok|Error' "$W/m.log" | tail -1)"; cp "$W/orig.py" "$1"; }
S=scripts/check_be_sources.py T=scripts/check_tw5_printed.py
mut $S 'abs(lb_nosign - rb))' 'abs(lb - rb))' "be control no-sign neutered"
mut $S 'tvdiff(tau_np, lambda x: (-1) ** x)' 'tvdiff(tau, lambda x: (-1) ** x)' "be control no-phase neutered"
mut $S 'tvdiff(tau, lambda x: 1)' 'tvdiff(tau, lambda x: (-1) ** x)' "be control no-sign-r neutered"
mut $S 'rhs6 = sj(i, j, m, s, p, r) * sj(p, q, l, kk, m, s)' 'rhs6 = -sj(i, j, m, s, p, r) * sj(p, q, l, kk, m, s)' "be identity corrupted"
mut $T 'v * (-1) ** (sum(args) // 2) if other and v else v' 'v' "tw control neutered"
mut $T 'rhs += (-1) ** ((total + x) // 2)' 'rhs += (-1) ** ((total + x) // 2 + 1)' "tw identity corrupted"
mut $S '{"j13": -2, "j15": -2, "j35": -2}' '{}' "be raw bookkeeping corrupted"

"""Compare a re-run result file with the committed one, record by record (usage: compare_rerun.py COMMITTED RERUN)."""
import json, sys
a = json.load(open(sys.argv[1]))["payload"]["records"]
b = json.load(open(sys.argv[2]))["payload"]["records"]
assert len(a) == len(b), (len(a), len(b))
worst_lv = 0.0
for ra, rb in zip(a, b):
    key = ra.get("case", ra.get("k"))
    assert key == rb.get("case", rb.get("k")), (key, rb)
    same_mult = [m for _, m in ra["levels"]] == [m for _, m in rb["levels"]]
    dv = max(abs(x[0] - y[0]) for x, y in zip(ra["levels"], rb["levels"]))
    worst_lv = max(worst_lv, dv)
    print(key, "N", ra["N"], rb["N"], "ker_dim", ra["ker_dim"], rb["ker_dim"], "gap %.15g %.15g" % (ra["gap"], rb["gap"]),
          "multiplicities equal:", same_mult, "max level diff %.1e" % dv)
print("max level difference over all records: %.1e" % worst_lv)

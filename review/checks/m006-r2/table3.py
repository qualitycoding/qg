import json
import os; S=os.environ.get("M006_SRC", ".")
pub=json.load(open(S+"/tests/fixtures/legacy_published.json"))["table_III_k4"]
def find(o):
    if isinstance(o,dict):
        if "rows" in o and "ref_index" in o: yield o
        for v in o.values(): yield from find(v)
    elif isinstance(o,list):
        for v in o: yield from find(v)
rows={tuple(r["state"]):r for r in next(find(json.load(open(S+"/results/legacy_eig_certificate.json"))["payload"]))["rows"]}
rel=set()
for p in pub:
    r=rows[tuple(p["state"])]
    ok={k: round(r[k][0],4)==p[k]==round(r[k][1],4) for k in ("p_vac","p_exc")}
    s=r["rel_sign_vs_ref"]
    if s is not None: rel.add(s*(1 if p["sign"]=="+" else -1))
    print(p["state"],ok,"rel sign",s,"published",p["sign"])
print("certified signs consistent with one global sign:",len(rel)==1)

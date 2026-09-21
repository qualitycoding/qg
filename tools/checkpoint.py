"""Write .checkpoints/state.json. Usage: python tools/checkpoint.py <phase> <subphase> '<json-patch>'
The patch (JSON object) is merged into the existing state; 'artifacts' is recomputed over all tracked plan files."""
import json, sys, hashlib, subprocess, datetime, os
p=".checkpoints/state.json"
st=json.load(open(p)) if os.path.exists(p) else {"run_id":"","branch":"","profiles":[],"mode_flags":{},"phase":"","subphase":"",
 "research_round":0,"exploration_round":0,"proof_review_round":0,"premortem_round":0,"completed":[],"pending":[],"not_applicable":[],
 "artifacts":{},"tier_substitutions":[],"open_items":[],"updated_at":""}
st["phase"],st["subphase"]=sys.argv[1],sys.argv[2]
patch=json.loads(sys.argv[3]) if len(sys.argv)>3 else {}
for k,v in patch.items():
    if k in ("completed","open_items","tier_substitutions","not_applicable") and isinstance(v,list):
        st[k]=st.get(k,[])+[x for x in v if x not in st.get(k,[])]
    else: st[k]=v
files=subprocess.run(["git","ls-files"],capture_output=True,text=True).stdout.split()+subprocess.run(["git","ls-files","--others","--exclude-standard"],capture_output=True,text=True).stdout.split()
st["artifacts"]={f:hashlib.sha256(open(f,"rb").read()).hexdigest() for f in sorted(set(files)) if f!=p and os.path.isfile(f)}
st["updated_at"]=datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
json.dump(st,open(p,"w"),indent=1); print("checkpoint",st["phase"],st["subphase"],len(st["artifacts"]),"artifacts")

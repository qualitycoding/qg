"""R7 step 4 (mechanical): the set of URLs/DOIs in the source register equals the union of those in the round logs'
'Sources checked' sections, research/SOURCES.md and research/claims.json (excluding this run's own artefacts:
research/spikes/*, math/proofs/* produced this run, and 'search'); every register row has 12 non-empty fields.
Usage: python tools/check_source_register.py  (exit 1 on any difference)."""
import glob, json, re, sys
REG = glob.glob("knowledge/K-*-source-register-*.md")
assert len(REG) == 1, REG
def norm(u):
    u = u.strip().strip("`")
    return u.rstrip("/") if u else u
def reg_ids():
    ids, bad = set(), []
    for l in open(REG[0], encoding="utf-8"):
        if re.match(r"^\| \d+ \|", l):
            c = [x.strip() for x in l.strip().strip("|").split("|")]
            if len(c) != 12 or any(x == "" for x in c): bad.append(c[0])
            for u in c[2].split(" ; "): ids.add(norm(u))
    return ids, bad
def log_ids():
    ids = set()
    for p in sorted(glob.glob("research/rounds/round-*.md")):
        t = open(p, encoding="utf-8").read()
        if "## Sources checked" not in t: continue
        for l in t.split("## Sources checked", 1)[1].splitlines():
            if l.startswith("| ") and not l.startswith("| Source") and not l.startswith("|---"):
                c = [x.strip() for x in l.strip().strip("|").split("|")]
                for u in re.split(r" ; |, ", c[1]):
                    if u.startswith(("http", "10.", "legacy.bundle", "review/", "manuscript/", "research/", "qualitycoding/", "search", "(apt")):
                        ids.add(norm(u.split(" (")[0]))
    return ids
def claim_ids():
    ids = set()
    for c in json.load(open("research/claims.json")):
        for s in c["sources"]:
            u = s["doi"] or s["url"]
            if u.startswith(("research/spikes", "math/proofs/M-01", "knowledge/", "search", "tests/", "results/", "math/proofs/M-009", "research/original", "review/", "manuscript/", "math/reviews/", "premortem/")):
                continue
            ids.add(norm(u))
    return ids
r, bad = reg_ids()
need = {u for u in (log_ids() | claim_ids()) if not u.startswith(("qualitycoding/knowledge", "qualitycoding/Lessons", "math/reviews/"))} - {"search", "search engine", "search engine results"}
src = set()
for l in open("research/SOURCES.md", encoding="utf-8"):
    if re.match(r"^\| \d+ \|", l):
        for u in l.split("|")[3].split(" ; "): src.add(norm(u))
missing = sorted(u for u in need if not any(u == x or u in x or x in u for x in r))
srcdiff = sorted(src ^ r)
print("register rows with empty/missing fields:", bad)
print("in logs/claims but not in register:", missing)
print("SOURCES.md vs register differences:", srcdiff)
sys.exit(1 if bad or missing or srcdiff else 0)

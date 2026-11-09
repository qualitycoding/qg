"""Generate knowledge/K-*.md items (protocol Rule 12, Appendix B) from research/claims.json, mechanically:
statement = claim, source = first source, derived_from = claim id, tags from SUBJECT below.
Claims about this repository's own state (C-130..C-134, C-142) are excluded: they are not facts about the Subject.
Usage: python tools/claims_to_knowledge.py  (idempotent: fixed timestamps derived from the claim number)."""
import json, re, pathlib
RUN = "gen-20261108T210247Z-v1-tn-gap-correction"
SUPERSEDES = {"C-115": ["K-20261108T230155Z-for-3-k-13-the-f-x-do-not-commute-with-the-verif"]}
EXCLUDE = {"C-130", "C-131", "C-132", "C-133", "C-134", "C-142"}
def subject(cid, c):
    n = int(cid[2:])
    if n in (101, 102, 104, 105, 150, 151): return ["subject:zenodo-versioning", "tech:zenodo"]
    if n in (143, 144): return ["subject:turaev-viro-torus-state-space"]
    if n == 152: return ["subject:arxiv-ai-policy"]
    if n == 120: return ["subject:projector-spectral-gap", "subject:edge-flip-hamiltonian"]
    if n in (103, 110, 128, 129, 140, 141, 161, 162): return ["subject:legacy-code-audit", "tech:python"]
    if n in (135, 136, 137, 138): return ["subject:legacy-code-audit"]
    if n in (125, 126, 127): return ["subject:edge-flip-hamiltonian", "subject:legacy-code-audit"]
    return ["subject:edge-flip-hamiltonian"]
claims = json.load(open("research/claims.json"))
existing = {}
for f in pathlib.Path("knowledge").glob("K-*.md"):
    t = f.read_text(encoding="utf-8")
    m = re.search(r"^derived_from: \[(C-\d+)\]$", t, re.M)
    if m and "kind:source-register" not in t:
        existing.setdefault(m.group(1), []).append(f)
out = pathlib.Path("knowledge"); out.mkdir(exist_ok=True)
made = []
for c in claims:
    cid = c["id"]
    if cid in EXCLUDE: continue
    n = int(cid[2:])
    ts = f"20261108T23{(n // 60) % 60:02d}{n % 60:02d}Z"
    slug = re.sub(r"[^a-z0-9]+", "-", c["claim"].lower())[:48].strip("-")
    kid = f"K-{ts}-{slug}"
    s = c["sources"][0]
    tags = ["domain:quantum-gravity"] + subject(cid, c) + ["phase:research"]
    conf = c["confidence"]
    ver = "version-independent" if c["kind"] == "mathematical" else (s.get("version") or "as accessed")
    stmt = c["claim"].replace('"', "'")
    src = "{ url: \"%s\", doi: \"%s\", title: \"%s\", locator: \"%s\", accessed: %s, tier: %s }" % (
        s["url"], s["doi"], s["title"].replace('"', "'"), s["locator"].replace('"', "'"), s["accessed"], s["tier"])
    body = (f"---\nid: {kid}\nstatement: \"{stmt}\"\nstatus: current\nsupersedes: [{", ".join(SUPERSEDES.get(cid, []))}]\ntags: [{', '.join(tags)}]\n"
            f"applies_to_version: \"{ver}\"\nsource: {src}\nconfidence: {conf}\nderived_from: [{cid}]\n"
            f"discovered_by: planner\nrun: {RUN}\nrecorded_at: 2026-11-08T23:{(n // 60) % 60:02d}:{n % 60:02d}Z\n---\n"
            f"Generated from research/claims.json {cid} (kind {c['kind']}, evidence class {c['evidence_class']}). "
            f"All sources: " + "; ".join(f"{x['title']} ({x['locator']})" for x in c["sources"]) + ".\n")
    olds = [f for f in existing.get(cid, []) if f.stem != kid]
    for f in olds:   # Rule 12: a changed fact supersedes the earlier item; the earlier item is kept, marked superseded
        f.write_text(re.sub(r"^status: current$", "status: superseded", f.read_text(encoding="utf-8"), flags=re.M), encoding="utf-8")
    sup = sorted(set(SUPERSEDES.get(cid, []) + [f.stem for f in olds]))
    body = body.replace("supersedes: [" + ", ".join(SUPERSEDES.get(cid, [])) + "]", "supersedes: [" + ", ".join(sup) + "]", 1)
    (out / f"{kid}.md").write_text(body, encoding="utf-8")
    made.append(kid)
print(len(made), "knowledge items")

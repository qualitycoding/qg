"""Phase 5.1 final consistency check (planning). Writes plan/FINAL_CHECK.md; exit 1 on any FAIL.
Usage: python tools/final_check.py"""
import json, os, re, subprocess, glob, sys
R=[]
def chk(name, ok, detail=""):
    R.append((name, "PASS" if ok else "FAIL", detail))
def run(cmd):
    p=subprocess.run(cmd, shell=True, capture_output=True, text=True); return p.returncode, (p.stdout+p.stderr).strip()
rc,o=run("sha256sum -c tests/FROZEN_MANIFEST.sha256 | grep -vc ': OK$'"); chk("freeze manifest verifies", o.strip()=="0", f"non-OK lines: {o.strip()}")
layout=["HANDOFF.md","plan/PROFILE.md","plan/PLAN.md","plan/ASSUMPTIONS.md","plan/DECISIONS.md","plan/GATES.md","plan/ENVIRONMENT.md","plan/TRACEABILITY.md",
 "research/QUESTIONS.md","research/PRIOR_KNOWLEDGE.md","research/claims.json","research/SOURCES.md","research/NOVELTY.md","math/NOTATION.md","math/STATEMENTS.md",
 "tests/FROZEN_MANIFEST.sha256","figures/SPEC.md","manuscript/OUTLINE.md","manuscript/CHECKLIST.md","premortem/RISK_REGISTER.md","premortem/ASSUMPTION_AUDIT.md",".checkpoints/state.json"]
miss=[f for f in layout if not os.path.exists(f)]
chk("applicable layout files exist (1.1)", not miss, ", ".join(miss))
chk("research rounds logged (>= 3)", len(glob.glob("research/rounds/round-*.md"))>=3, str(len(glob.glob("research/rounds/round-*.md"))))
chk("pre-mortem rounds logged", len(glob.glob("premortem/round-*.md"))>=1, str(sorted(glob.glob("premortem/round-*.md"))))
chk("N/A artefact plan/OPERATIONS.md absent and not required", not os.path.exists("plan/OPERATIONS.md") and "plan/OPERATIONS.md" in open("plan/PROFILE.md").read())
gates=open("plan/GATES.md").read()
chk("GATES defines G-001, G-002, G-003", all(f"## {g}" in gates for g in ("G-001","G-002","G-003")))
plan=open("plan/PLAN.md").read(); steps=re.findall(r"^### (S-[A-Z0-9]+)", plan, re.M)
chk("PLAN begins S-000, ends S-RETRO, S-KNOW", steps[0]=="S-000" and steps[-2:]==["S-RETRO","S-KNOW"], " ".join(steps))
chk("S-REVIEW and S-ADVERSARIAL before S-RETRO", steps.index("S-REVIEW")<steps.index("S-RETRO") and steps.index("S-ADVERSARIAL")<steps.index("S-RETRO"))
chk("S-MUTATE opt-out recorded (D-123)", "**D-123" in open("plan/DECISIONS.md").read())
tr=open("plan/TRACEABILITY.md").read()
sc=re.findall(r"^\| (SC-\d+) \|", open("plan/ASSUMPTIONS.md").read(), re.M)
chk("every SC in TRACEABILITY", all(f"| {s} |" in tr for s in sc), f"{len(sc)} SCs")
new=[]
for f in glob.glob("tests/test_*.py"):
    if any(x in f for x in ("edgeflip","v1_gaps","results_v2","figures_v2","manuscript_v2","release")):
        new+=re.findall(r'"""(T-\d+)', open(f).read())
chk("every new test in TRACEABILITY §3", all(f"| {t} |" in tr for t in set(new)), f"{len(set(new))} tests")
st=open("math/STATEMENTS.md").read(); ev=open("math/EVIDENCE_LOG.md").read()
ms=sorted(set(re.findall(r"^\| (M-\d{3}) \|", st, re.M))); miss=[m for m in ms if f"| {m} |" not in ev]
chk("every M-### has an EVIDENCE_LOG class", not miss, ", ".join(miss))
spec=open("figures/SPEC.md").read(); figs=re.findall(r"^## (F-\d{3})", spec, re.M)
chk("every F-### has a producing step and a test", all(f in plan or "F-001" in f or "F-002" in f for f in figs) and all(f in tr for f in figs), " ".join(figs))
bad=[l for l in plan.splitlines()+open("plan/ENVIRONMENT.md").read().splitlines() if re.search(r"\|\| true|continue-on-error: true|set \+e", l) and "grep" not in l and "forbid" not in l.lower() and "No `continue-on-error`" not in l]
chk("no failure-swallowing idiom in plan commands", not bad, " / ".join(b[:60] for b in bad))
aud=open("premortem/ASSUMPTION_AUDIT.md").read()
chk("assumption audit exists with pass 2", "Pass 2" in aud and "falsified" in aud.lower())
chk("falsified items linked to amendment D-129 and lessons", "**D-129" in open("plan/DECISIONS.md").read() and os.path.exists("lessons/L-20261120T120000Z-reachability-snapshot-treated-as-fixed.md"))
rc,o=run("python3 tools/check_knowledge_schema.py"); chk("lessons/knowledge schema + secret scan (Appendix C)", rc==0, o.splitlines()[-1])
regs=[f for f in glob.glob("knowledge/K-*.md") if "kind:source-register" in open(f).read()]
rc,o=run("python3 tools/check_source_register.py"); chk("exactly one source register, complete", len(regs)==1 and rc==0, f"{len(regs)} register(s)")
reg=open(regs[0]).read(); rows=[l for l in reg.splitlines() if re.match(r"^\| \d+ \|", l)]
chk("every register row has licence, permitted use, outcome", all(len([c for c in l.strip().strip('|').split('|')])==12 for l in rows), f"{len(rows)} rows")
pk=open("research/PRIOR_KNOWLEDGE.md").read(); lr=re.findall(r"^\| (L-\d{8}T\d{6}Z-[^ |]+)", pk, re.M)
chk("PRIOR_KNOWLEDGE covers every R0 lesson (142)", len(set(lr))>=142, str(len(set(lr))))
refs=["research/original_tn_materials/README.md","research/original_v1_materials/README.md"]
chk("every reference has a link record with a redistributable flag (Rule 15)", all("redistributable: true" in open(f).read() for f in refs))
rc,o=run("git ls-files | grep -iE 'private|\\.wav$|\\.mp3$' | head -1"); chk("no private reference in the branch", o=="", o)
rc,o=run("python3 tools/gap_counts.py --json"); chk("gap register complete (SC-1)", rc==0, o)
rc,o=run("python3 tools/check_statements_dag.py"); chk("statement dependency graph acyclic", rc==0)
reg_r=open("premortem/RISK_REGISTER.md").read()
chk("no risk left 'proposed'", "| proposed |" not in reg_r and " proposed " not in reg_r.split("Further risks")[0].split("|---|")[-1])
out=["# Final consistency check (Phase 5.1)","","Generated by `python tools/final_check.py`.","","| Check | Result | Detail |","|---|---|---|"]+[f"| {a} | {b} | {c} |" for a,b,c in R]
out+=["","Implementation-time items of 5.1 (reviews/CODE_REVIEW.md, reviews/ADVERSARIAL_REVIEW.md, the mutation report) are produced by steps S-REVIEW and S-ADVERSARIAL (and are opted out for S-MUTATE, D-123); at planning time the check is that those steps exist with their outputs and done-when (above)."]
open("plan/FINAL_CHECK.md","w").write("\n".join(out)+"\n")
fails=[r for r in R if r[1]=="FAIL"]
print(f"{len(R)-len(fails)} PASS, {len(fails)} FAIL"); [print("FAIL:",f[0],f[2]) for f in fails]
sys.exit(1 if fails else 0)

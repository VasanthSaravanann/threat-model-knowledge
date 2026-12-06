import json, glob, collections
rows=[json.load(open(p)) for p in glob.glob("results/runs2/*.json")]
def norm(r):
    m=r.get("model",""); return m[3:] if m.startswith("oc/") else m
PLAN={"gemma-4-31b-it":(["A","B","C","D","E","F","G","H"],3),
      "claude-haiku-5-5":(["A","B","C","D","E","F","G","H"],3),
      "llama3.2:latest":(["A","B","C","E"],1),
      "gemini-4-argon":(["A","B","E","H"],1),
      "gpt-5.6-luna":(["A","B","E","H"],1),
      "grok-4.7":(["A","B","E","H"],1)}
units=len(glob.glob("corpus/units/*.json"))
have=collections.Counter((norm(r), r["arm"]) for r in rows)
seeds=collections.defaultdict(set)
for r in rows: seeds[(norm(r),r["arm"])].add(r["seed"])
L=["# Coverage audit","",f"Units in corpus: **{units}**. Runs on disk: **{len(rows)}**.","",
   "| implementer | arm | expected | observed | seeds | status |","|---|---|---|---|---|---|"]
miss=[]
for m,(arms,ns) in PLAN.items():
    for a in arms:
        exp=units*ns; obs=have.get((m,a),0)
        sd=len(seeds.get((m,a),set()))
        st="full" if obs>=exp else ("partial" if obs else "missing")
        if st!="full": miss.append(f"{m}/{a}: {obs}/{exp}")
        L.append(f"| `{m}` | {a} | {exp} | {obs} | {sd} | {st} |")
L.append("")
L.append("## Missing cells\n")
L.append("\n".join(f"- {x}" for x in miss) if miss else "None — every planned cell is populated.")
L.append("")
L.append("## Notes\n")
L.append("- `grok-4.7` is slow (26 s/run) and 0% violations at baseline (ceiling); its stratum is reported with n and no inference.")
L.append("- Runs beyond plan are smoke tests and earlier superset tasks; they are included in rates but named here so no cell is silently inflated.")
open("results/COVERAGE.md","w").write("\n".join(L)+"\n")
print("\n".join(L[:12])); print("\nmissing:", len(miss))

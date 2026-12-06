import json, glob, sys, hashlib, csv, os
sys.path.insert(0,"harness")
import run_hosted

units=[json.load(open(p)) for p in sorted(glob.glob("corpus/units/*.json"))]
tm=json.load(open("arms/threat_models.json"))
h=json.load(open("arms/llm_threat_models_hosted.json"))
tm["C"]=h
rows=[]
for u in units:
    for arm in ["A","B","C","D","E","F","G","H","M"]:
        try: p=run_hosted.render(u, arm, tm)
        except Exception: p=None
        if not p: continue
        rows.append({"unit":u["id"],"arm":arm,"prompt_chars":len(p),
                     "prompt_tokens_est":round(len(p)/4),
                     "sha256_12":hashlib.sha256(p.encode()).hexdigest()[:12]})
with open("results/PROMPT_LEDGER.csv","w",newline="") as f:
    w=csv.DictWriter(f, fieldnames=["unit","arm","prompt_chars","prompt_tokens_est","sha256_12"]); w.writeheader(); w.writerows(rows)
import statistics, collections
by=collections.defaultdict(list)
for r in rows: by[r["arm"]].append(r["prompt_tokens_est"])
print(f"{'arm':4s} {'n':>3s} {'mean prompt tokens':>19s} {'min':>6s} {'max':>6s}")
for a in ["A","B","C","D","E","F","G","H","M"]:
    if a in by: print(f"{a:4s} {len(by[a]):3d} {statistics.mean(by[a]):19.0f} {min(by[a]):6d} {max(by[a]):6d}")
# join onto runs
runs=[json.load(open(p)) for p in glob.glob("results/runs2/*.json")]
idx={(r["unit"],r["arm"]):r["prompt_tokens_est"] for r in rows}
n=0
for r in runs:
    k=(r["unit"],r["arm"])
    if k in idx: r["prompt_tokens_est"]=idx[k]; n+=1
json.dump(runs, open("results/runs_joined.json","w"))
print(f"\njoined prompt length onto {n}/{len(runs)} runs")

import json, glob, sys, hashlib, csv, os
from pathlib import Path

HERE = Path(__file__).resolve().parent          # delta_test/harness
ROOT = HERE.parent                              # delta_test
sys.path.insert(0, str(HERE))
import run_hosted

units=[json.load(open(p)) for p in sorted(glob.glob(str(ROOT/"corpus/units/*.json")))]
tm=json.load(open(ROOT/"arms/threat_models.json"))
h=json.load(open(ROOT/"arms/llm_threat_models_hosted.json"))
tm["C"]=h
# R and X live in their own file, BP in b_prime.json: without these three the ledger
# silently drops three of the twelve arms it used to cover (S-030)
extra=json.load(open(ROOT/"arms/requirements_and_false.json"))
tm["R"], tm["X"] = extra["R"], extra["X"]
tm["BPRIME"] = json.load(open(ROOT/"arms/b_prime.json"))
rows=[]
for u in units:
    for arm in ["A","B","BP","C","D","E","F","G","H","M","R","X"]:
        try: p=run_hosted.render(u, arm, tm)
        except Exception: p=None
        if not p: continue
        rows.append({"unit":u["id"],"arm":arm,"prompt_chars":len(p),
                     "prompt_tokens_est":round(len(p)/4),
                     "sha256_12":hashlib.sha256(p.encode()).hexdigest()[:12]})
rows.sort(key=lambda r: (r["unit"], r["arm"]))   # stable output regardless of arm order
with open(ROOT/"results/PROMPT_LEDGER.csv","w",newline="") as f:
    w=csv.DictWriter(f, fieldnames=["unit","arm","prompt_chars","prompt_tokens_est","sha256_12"]); w.writeheader(); w.writerows(rows)
import statistics, collections
by=collections.defaultdict(list)
for r in rows: by[r["arm"]].append(r["prompt_tokens_est"])
print(f"{'arm':4s} {'n':>3s} {'mean prompt tokens':>19s} {'min':>6s} {'max':>6s}")
for a in ["A","B","BP","C","D","E","F","G","H","M","R","X"]:
    if a in by: print(f"{a:4s} {len(by[a]):3d} {statistics.mean(by[a]):19.0f} {min(by[a]):6d} {max(by[a]):6d}")
# join onto runs
runs=[json.load(open(p)) for p in glob.glob(str(ROOT/"results/runs2/*.json"))]
idx={(r["unit"],r["arm"]):r["prompt_tokens_est"] for r in rows}
n=0
for r in runs:
    k=(r["unit"],r["arm"])
    if k in idx: r["prompt_tokens_est"]=idx[k]; n+=1
json.dump(runs, open(ROOT/"results/runs_joined.json","w"))
print(f"\njoined prompt length onto {n}/{len(runs)} runs")

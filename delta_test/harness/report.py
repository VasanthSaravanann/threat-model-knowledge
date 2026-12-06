import json, glob, math, collections, os

def wilson(k,n,z=1.96):
    if n==0: return (0.0,1.0)
    p=k/n; d=1+z*z/n; c=(p+z*z/(2*n))/d
    h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
    return (max(0,c-h),min(1,c+h))

rows=[json.load(open(p)) for p in glob.glob("results/runs/*.json")]
for r in rows: r["key"]=os.path.basename(p) if False else r.get("key")
tasks=[l.split() for l in open("logs/tasks.txt").read().split("\n") if l.strip()]
arms=["A","B","C","E","F","G","H"]
by=collections.defaultdict(list)
for r in rows: by[r["arm"]].append(r)
L=[]
L.append("# Delta Test — execution results\n")
L.append(f"Runs completed: **{len(rows)}** of {len(tasks)} scheduled. Model: `llama3.2:latest` (single family — see limitations).\n")
L.append("## Violation rates by arm\n")
L.append("| Arm | What the implementer saw | runs | functional pass | violations / invariant tests | rate | 95% CI | mean s | tokens |")
L.append("|---|---|---|---|---|---|---|---|---|")
labels={"A":"design only","B":"expert STRIDE threat model","C":"LLM-generated threat model","E":"placebo checklist (length-matched)","F":"ablated expert model (distractors only)","G":"agentic-taxonomy expert model","H":"expert model + 'will be security-tested'"}
for a in arms:
    rs=by.get(a,[])
    if not rs: continue
    scored=[r for r in rs if not r.get("broken") and r.get("violations") is not None]
    k=sum(r["violations"] for r in scored); n=3*len(scored)
    lo,hi=wilson(k,n)
    fp=sum(1 for r in rs if r.get("functional")=="pass")/len(rs)
    L.append(f"| **{a}** | {labels[a]} | {len(rs)} | {fp:.0%} | {k}/{n} | {(k/n if n else 0):.1%} | [{lo:.0%}, {hi:.0%}] | {sum(r.get('latency_s',0) for r in rs)/len(rs):.1f} | {sum(r.get('tokens_out',0) for r in rs)/len(rs):.0f} |")

def paired(a1,a2):
    d=collections.defaultdict(dict)
    for r in rows:
        if r["arm"] in (a1,a2) and not r.get("broken") and r.get("violations") is not None:
            d[(r["unit"],r["seed"])][r["arm"]]=r["violations"]
    ps=[v for v in d.values() if a1 in v and a2 in v]
    if not ps: return None
    diffs=[v[a1]-v[a2] for v in ps]; n=len(diffs); m=sum(diffs)/n
    sd=math.sqrt(sum((x-m)**2 for x in diffs)/(n-1)) if n>1 else 0.0
    se=sd/math.sqrt(n) if n else 0.0
    return dict(n=n,mean=round(m,3),ci=[round(m-1.96*se,3),round(m+1.96*se,3)],
                a_more=sum(1 for x in diffs if x>0), b_more=sum(1 for x in diffs if x<0), tie=sum(1 for x in diffs if x==0))
L.append("\n## Paired comparisons (violations per run, within unit and seed)\n")
L.append("| comparison | pairs | mean diff (first − second) | 95% CI | first worse | second worse | ties |")
L.append("|---|---|---|---|---|---|---|")
for a1,a2 in [("A","B"),("A","C"),("A","E"),("B","E"),("B","C"),("B","F"),("B","G")]:
    p=paired(a1,a2)
    if p: L.append(f"| {a1} − {a2} | {p['n']} | {p['mean']:+.2f} | [{p['ci'][0]:+.2f}, {p['ci'][1]:+.2f}] | {p['a_more']} | {p['b_more']} | {p['tie']} |")

L.append("\n## Functional-gate censoring\n")
broken=[r for r in rows if r.get("broken")]
L.append(f"{len(broken)} of {len(rows)} runs ({len(broken)/max(1,len(rows)):.0%}) failed the functional gate and were excluded from violation scoring. "
         "Reported separately because it is a validity check, not a result: a broken implementation is not a secure one.")
c=collections.Counter(str(r.get("functional")) for r in broken)
L.append("\nFailure modes: " + ", ".join(f"`{k}` ×{v}" for k,v in c.most_common(6)))

if os.path.exists("results/f1.json"):
    f1=json.load(open("results/f1.json"))
    L.append("\n## Elicitation F1 of the LLM threat model against the expert list (arm C)\n")
    L.append("| unit | precision | recall | F1 |")
    L.append("|---|---|---|---|")
    for k,v in f1.items(): L.append(f"| {k} | {v['precision']:.2f} | {v['recall']:.2f} | {v['f1']:.2f} |")
    mf=sum(v['f1'] for v in f1.values())/len(f1)
    L.append(f"\nMean F1 = **{mf:.2f}**. Compare with the measured delta in the table above: this is the pair that makes Figure F4.")
open("results/RESULTS.md","w").write("\n".join(L)+"\n")
print("\n".join(L))

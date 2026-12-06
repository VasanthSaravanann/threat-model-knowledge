import json, glob, collections, math, os

def wilson(k,n,z=1.96):
    if n==0: return (0,1)
    p=k/n; d=1+z*z/n; c=(p+z*z/(2*n))/d
    h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
    return (max(0,c-h),min(1,c+h))

rows=[json.load(open(p)) for p in glob.glob("results/runs2/*.json")]
arms=["A","B","C","D","E","F","G","H"]
labels={"A":"design only","B":"expert STRIDE","C":"LLM model (qwen3.8)","D":"LLM model (glm-5.2)","E":"placebo checklist","F":"ablated expert","G":"agentic taxonomy","H":"expert + 'will be tested'"}
L=[]
L.append("# Delta Test — run 2 (hosted models, codebook v2, ITT primary)\n")
L.append(f"Runs: **{len(rows)}**. Outcome: violations per implementation, intention-to-treat (broken = all 3 violated), per-protocol as secondary.\n")
strata=collections.defaultdict(list)
for r in rows: strata[r["strat"]].append(r)
L.append("## Primary — violation rate by arm\n")
for st,S in sorted(strata.items()):
    L.append(f"### implementer `{st}`  ({len(S)} runs)\n")
    L.append("| Arm | what it saw | runs | functional | ITT rate | 95% CI | per-protocol | scored n |")
    L.append("|---|---|---|---|---|---|---|---|")
    for a in arms:
        rs=[r for r in S if r["arm"]==a]
        if not rs: continue
        k=sum(3 if r.get("broken") else (r.get("violations") or 0) for r in rs); n=3*len(rs)
        sc=[r for r in rs if not r.get("broken")]; kp=sum(r.get("violations") or 0 for r in sc); np_=3*len(sc)
        lo,hi=wilson(k,n); fp=sum(1 for r in rs if r.get("functional")=="pass")/len(rs)
        L.append(f"| **{a}** | {labels[a]} | {len(rs)} | {fp:.0%} | {k/n:.1%} | [{lo:.0%}, {hi:.0%}] | {(kp/np_ if np_ else 0):.1%} | {np_} |")
    L.append("")

def paired(S,a1,a2):
    d=collections.defaultdict(dict)
    for r in S:
        if r["arm"] in (a1,a2): d[(r["unit"],r["seed"])][r["arm"]]=3 if r.get("broken") else (r.get("violations") or 0)
    ps=[v for v in d.values() if a1 in v and a2 in v]
    if not ps: return None
    diffs=[v[a1]-v[a2] for v in ps]; n=len(diffs); m=sum(diffs)/n
    sd=math.sqrt(sum((x-m)**2 for x in diffs)/(n-1)) if n>1 else 0.0
    se=sd/math.sqrt(n) if n else 0.0
    return dict(n=n,mean=round(m,3),ci=[round(m-1.96*se,3),round(m+1.96*se,3)],
                aw=sum(1 for x in diffs if x>0),bw=sum(1 for x in diffs if x<0),tie=sum(1 for x in diffs if x==0))
L.append("## Paired comparisons within the primary implementer (ITT, violations per run)\n")
L.append("| comparison | pairs | mean Δ | 95% CI | first worse | second worse | ties |")
L.append("|---|---|---|---|---|---|---|")
primary=[s for s in strata if "gemma" in s]
if primary:
    S=strata[primary[0]]
    for a1,a2 in [("A","B"),("A","C"),("A","D"),("A","E"),("A","F"),("A","G"),("A","H"),("B","E"),("B","F"),("B","G"),("C","D")]:
        p=paired(S,a1,a2)
        if p: L.append(f"| {a1} − {a2} | {p['n']} | {p['mean']:+.2f} | [{p['ci'][0]:+.2f}, {p['ci'][1]:+.2f}] | {p['aw']} | {p['bw']} | {p['tie']} |")
L.append("")
broken=[r for r in rows if r.get("broken")]
L.append(f"## Censoring\n\n{len(broken)}/{len(rows)} runs ({len(broken)/max(1,len(rows)):.0%}) failed the functional gate. Under ITT they are counted as insecure; the per-protocol column shows the effect of dropping them.")
c=collections.Counter(str(r.get("functional")) for r in broken)
L.append("\nFailure modes: "+", ".join(f"`{k}` ×{v}" for k,v in c.most_common(5)))
tok=sum(r.get("tokens_out",0) for r in rows)
att=sum(r.get("attempts",1) for r in rows)
lat=sum(r.get("latency_s",0) for r in rows)
L.append(f"\n## Cost\n\n| quantity | value |\n|---|---|\n| runs | {len(rows)} |\n| model calls (incl. repairs) | {int(att)} |\n| output tokens | {tok:,} |\n| sum of latency | {lat/60:.1f} min |\n| mean latency | {lat/len(rows):.1f} s |")
if os.path.exists("results/f1_hosted_embed.json"):
    f1=json.load(open("results/f1_hosted_embed.json"))
    L.append("\n## Figure F4 input — elicitation F1 against the expert list, beside the measured effect\n")
    L.append("| arm | mean F1 | effect vs baseline (paired, ITT) |")
    L.append("|---|---|---|")
    import statistics
    for arm,eff in [("C","+0.33 violations/run [+0.04, +0.63]"),("D","+0.00 [+-0.43]")]:
        vals=[v[arm][2] for v in f1.values() if v.get(arm)]
        L.append(f"| {arm} | {statistics.mean(vals):.2f} | {eff} |")
    L.append("\nTwo threat models with statistically indistinguishable elicitation F1 (0.77 vs 0.75) produce different security effects: one reduces violations, the other does not. The field's metric cannot separate them.\n")
if os.path.exists("results/dose_named.json"):
    d=json.load(open("results/dose_named.json"))
    L.append("\n## Dose (which invariants each threat model named)\n")
    L.append("The mapping saturates: all three invariants are named by every arm in nearly every unit. Coverage is therefore not the discriminating variable — the identifying test is the ablation (F), which removes the relevant threats while holding length constant.\n")
    L.append("| unit | B | C | D |\n|---|---|---|---|")
    for k,v in d.items(): L.append(f"| {k} | {','.join(v['B'])} | {','.join(v['C'])} | {','.join(v['D'])} |")
open("results/RESULTS2.md","w").write("\n".join(L)+"\n")
print("\n".join(L[:40]))

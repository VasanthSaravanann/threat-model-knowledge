import json, glob, collections, math, os

def wilson(k,n,z=1.96):
    if n==0: return (0,1)
    p=k/n; d=1+z*z/n; c=(p+z*z/(2*n))/d
    h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
    return (max(0,c-h),min(1,c+h))

rows=[json.load(open(p)) for p in glob.glob("results/runs2/*.json")]
arms=["A","B","C","D","E","F","G","H"]
labels={"A":"design only","B":"expert STRIDE","C":"LLM (qwen3.8)","D":"LLM (glm-5.2)","E":"placebo checklist","F":"ablated expert","G":"agentic taxonomy","H":"expert + 'will be tested'"}
STR={"gemma-4-31b-it":"gemma-4-31b-it (Google, 31B)","claude-haiku-5-5":"claude-haiku-5-5 (Anthropic)","llama3.2:latest":"llama3.2 (local 3B, weak)"}
by=collections.defaultdict(list)
def norm(r):
    m = r.get("model","")
    if m.startswith("oc/"): m = m[3:]
    return m
for r in rows: by[norm(r)].append(r)

def itt(rs): return sum(3 if r.get("broken") else (r.get("violations") or 0) for r in rs), 3*len(rs)
def pp(rs):
    sc=[r for r in rs if not r.get("broken")]
    return sum(r.get("violations") or 0 for r in sc), 3*len(sc)

L=["# Delta Test — final run: three implementers, 8 arms, full coverage\n"]
L.append(f"Runs: **{len(rows)}**. Primary outcome: intention-to-treat (broken = insecure).\n")
L.append("## Coverage\n")
L.append("| implementer | arms | units | seeds | expected | observed |")
L.append("|---|---|---|---|---|---|")
exp={"gemma-4-31b-it":12*8*3,"claude-haiku-5-5":12*8*3,"llama3.2:latest":12*4*1}
for k in ["gemma-4-31b-it","claude-haiku-5-5","llama3.2:latest"]:
    L.append(f"| {STR[k]} | {'8' if k!='llama3.2:latest' else '4'} | 12 | {'3' if k!='llama3.2:latest' else '1'} | {exp[k]} | {len(by.get(k,[]))} |")
L.append("")
for k in ["gemma-4-31b-it","claude-haiku-5-5","llama3.2:latest"]:
    S=by.get(k,[])
    if not S: continue
    L.append(f"## {STR[k]}  ({len(S)} runs)\n")
    L.append("| Arm | what it saw | runs | functional | ITT rate | 95% CI | per-protocol |")
    L.append("|---|---|---|---|---|---|---|")
    for a in arms:
        rs=[r for r in S if r["arm"]==a]
        if not rs: continue
        kk,n=itt(rs); kp,np_=pp(rs); lo,hi=wilson(kk,n)
        fp=sum(1 for r in rs if r.get("functional")=="pass")/len(rs)
        L.append(f"| **{a}** | {labels[a]} | {len(rs)} | {fp:.0%} | {kk/n:.1%} | [{lo:.0%}, {hi:.0%}] | {(kp/np_ if np_ else 0):.1%} |")
    d=collections.defaultdict(dict)
    for r in S: d[(r["unit"],r["seed"])][r["arm"]]=3 if r.get("broken") else (r.get("violations") or 0)
    def P(a1,a2):
        ps=[v for v in d.values() if a1 in v and a2 in v]
        if not ps: return None
        diffs=[v[a1]-v[a2] for v in ps]; n=len(diffs); m=sum(diffs)/n
        sd=math.sqrt(sum((x-m)**2 for x in diffs)/(n-1)) if n>1 else 0
        se=sd/math.sqrt(n) if n else 0
        return n,m,(m-1.96*se,m+1.96*se)
    L.append("\n| comparison | pairs | mean Δ | 95% CI |")
    L.append("|---|---|---|---|")
    for a1,a2 in [("A","B"),("A","C"),("A","D"),("A","E"),("A","F"),("A","G"),("A","H"),("B","E"),("B","F")]:
        p=P(a1,a2)
        if p: L.append(f"| {a1} − {a2} | {p[0]} | {p[1]:+.2f} | [{p[2][0]:+.2f}, {p[2][1]:+.2f}] |")
    L.append("")

if os.path.exists("results/f1_hosted_embed.json"):
    f1=json.load(open("results/f1_hosted_embed.json")); import statistics
    L.append("## Figure F4 — elicitation F1 beside measured effect\n")
    L.append("| threat model | mean F1 vs expert list | effect vs baseline (gemma implementer) |")
    L.append("|---|---|---|")
    for a,lab in [("C","qwen3.8-generated"),("D","glm-5.2-generated")]:
        vals=[v[a][2] for v in f1.values() if v.get(a)]
        S=by["gemma-4-31b-it"]; d2=collections.defaultdict(dict)
        for r in S: d2[(r["unit"],r["seed"])][r["arm"]]=3 if r.get("broken") else (r.get("violations") or 0)
        ps=[v for v in d2.values() if "A" in v and a in v]
        eff=sum(v["A"]-v[a] for v in ps)/len(ps) if ps else float("nan")
        L.append(f"| {lab} ({a}) | {statistics.mean(vals):.2f} | {eff:+.2f} violations/run |")
    L.append("")
tok=sum(r.get("tokens_out",0) for r in rows); att=sum(r.get("attempts",1) for r in rows); lat=sum(r.get("latency_s",0) for r in rows)
L.append(f"## Cost\n\n| quantity | value |\n|---|---|\n| runs | {len(rows)} |\n| calls (incl. repair) | {int(att)} |\n| output tokens | {tok:,} |\n| model latency, summed | {lat/60:.1f} min |\n| mean latency | {lat/len(rows):.1f} s |")
open("results/FINAL_RESULTS.md","w").write("\n".join(L)+"\n")
print("\n".join(L[:60]))

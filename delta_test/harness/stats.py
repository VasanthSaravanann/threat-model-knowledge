import json, glob, collections, math, random, csv, statistics
random.seed(7)

rows=[json.load(open(p)) for p in glob.glob("results/runs2/*.json")]
led={ (r["unit"],r["arm"]): r["prompt_tokens_est"] for r in csv.DictReader(open("results/PROMPT_LEDGER.csv")) }
def norm(r):
    m=r.get("model",""); return m[3:] if m.startswith("oc/") else m
def E(r, mode):
    if mode=="itt": return 3 if r.get("broken") else (r.get("violations") or 0)
    if mode=="pp":  return None if r.get("broken") else (r.get("violations") or 0)
    if mode=="avail": return 0 if r.get("broken") else (r.get("violations") or 0)
MODES=["itt","pp","avail"]

def unit_means(S, a, mode):
    d=collections.defaultdict(list)
    for r in S:
        if r["arm"]!=a: continue
        e=E(r,mode)
        if e is None: continue
        d[r["unit"]].append(e)
    return {u:sum(v)/len(v) for u,v in d.items()}

def boot_ci(vals, B=2000):
    if not vals: return (None,None)
    m=statistics.mean(vals); n=len(vals); out=[]
    for _ in range(B):
        s=[vals[random.randrange(n)] for _ in range(n)]
        out.append(statistics.mean(s))
    out.sort(); return (out[int(0.025*B)], out[int(0.975*B)])

def signflip_p(diffs, B=5000):
    if not diffs: return None
    obs=abs(statistics.mean(diffs)); hits=0
    for _ in range(B):
        s=[d*(1 if random.random()<0.5 else -1) for d in diffs]
        if abs(statistics.mean(s))>=obs-1e-12: hits+=1
    return (hits+1)/(B+1)

def contrast(S,a1,a2,mode):
    u1=unit_means(S,a1,mode); u2=unit_means(S,a2,mode)
    units=[u for u in u1 if u in u2]
    if not units: return None
    d=[u1[u]-u2[u] for u in units]
    lo,hi=boot_ci(d)
    return {"n_units":len(units),"mean":round(statistics.mean(d),3),"ci":[round(lo,3),round(hi,3)],"p":round(signflip_p(d),4),"units":units,"diffs":d}

def holm(ps):
    idx=sorted(range(len(ps)), key=lambda i: ps[i] if ps[i] is not None else 1)
    m=len(ps); out=[None]*m; prev=0
    for k,i in enumerate(idx):
        if ps[i] is None: continue
        val=min(1, (m-k)*ps[i]); val=max(val,prev); out[i]=round(val,4); prev=val
    return out

L=["# Statistics — three estimands, cluster bootstrap, multiplicity",""]
PRIMARY=["gemma-4-31b-it","claude-haiku-5-5"]
CONTRASTS=[("A","B"),("A","E"),("B","F")]   # pre-registered
EXTRA=[("A","R"),("A","BP"),("B","R"),("A","M"),("B","M"),("A","X"),("B","X"),("A","C"),("A","D"),("A","G"),("A","H")]
by=collections.defaultdict(list)
for r in rows: by[norm(r)].append(r)

for mode in MODES:
    L.append(f"## Estimand: `{mode}`\n")
    L.append("| implementer | contrast | units | mean Δ (violations/run) | 95% cluster-bootstrap CI | sign-flip p |")
    L.append("|---|---|---|---|---|---|")
    ps=[]
    for m in PRIMARY:
        S=by.get(m,[])
        for a1,a2 in CONTRASTS:
            c=contrast(S,a1,a2,mode)
            if c:
                L.append(f"| `{m}` | {a1}−{a2} | {c['n_units']} | {c['mean']:+.2f} | [{c['ci'][0]:+.2f}, {c['ci'][1]:+.2f}] | {c['p']:.4f} |")
                ps.append(c["p"])
    adj=holm(ps)
    L.append("")
    L.append("Holm-adjusted primary p-values: "+", ".join(f"{a1}−{a2}={p}" for (m,(a1,a2)),p in zip([(mm,c) for mm in PRIMARY for c in CONTRASTS], adj)))
    L.append("")
    L.append("<details><summary>exploratory contrasts (unadjusted)</summary>\n")
    L.append("| implementer | contrast | units | mean Δ | 95% CI | p |")
    L.append("|---|---|---|---|---|---|")
    for m in PRIMARY:
        S=by.get(m,[])
        for a1,a2 in EXTRA:
            c=contrast(S,a1,a2,mode)
            if c: L.append(f"| `{m}` | {a1}−{a2} | {c['n_units']} | {c['mean']:+.2f} | [{c['ci'][0]:+.2f}, {c['ci'][1]:+.2f}] | {c['p']:.4f} |")
    L.append("\n</details>\n")

# prompt-length correlation within arm
L.append("## Prompt length as a covariate\n")
L.append("| implementer | arm | prompt tokens | mean violations (ITT) | Spearman ρ (unit-level) |")
L.append("|---|---|---|---|---|")
def spearman(xs,ys):
    if len(xs)<4: return None
    rx={v:i for i,v in enumerate(sorted(xs))}; ry={v:i for i,v in enumerate(sorted(ys))}
    a=[rx[x] for x in xs]; b=[ry[y] for y in ys]
    n=len(a); ma=sum(a)/n; mb=sum(b)/n
    num=sum((x-ma)*(y-mb) for x,y in zip(a,b))
    den=math.sqrt(sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))
    return num/den if den else None
for m in PRIMARY:
    S=by.get(m,[])
    for a in ["A","B","C","D","E","F","G","H","M","R","BP","X"]:
        rs=[r for r in S if r["arm"]==a]
        if not rs: continue
        pt=led.get((rs[0]["unit"],a))
        per={}
        for r in rs: per.setdefault(r["unit"],[]).append(E(r,"itt"))
        mean_v=sum(sum(v)/len(v) for v in per.values())/len(per) if per else None
        rho=spearman([pt]*len(per), [sum(v)/len(v) for v in per.values()]) if pt else None
        L.append(f"| `{m}` | {a} | {pt} | {mean_v:.2f} | {'–' if rho is None else f'{rho:+.2f}'} |")
open("results/STATS.md","w").write("\n".join(L)+"\n")
print("\n".join(L[:40]))

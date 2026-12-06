import os as _os
# Anchor to delta_test/ so results do not depend on the working directory.
_os.chdir(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
import json, glob, collections, statistics, random
random.seed(31)
rows=[json.load(open(p)) for p in glob.glob("results/runs7/*.json")]
def norm(r):
    m=r.get("model",""); return m[3:] if m.startswith("oc/") else m
def itt(r): return 3 if r.get("broken") else (r.get("violations") or 0)
def um(S,a):
    d=collections.defaultdict(list)
    for r in S:
        if r["arm"]==a: d[r["unit"]].append(itt(r))
    return {k:sum(v)/len(v) for k,v in d.items()}
def boot(d,B=4000):
    n=len(d); o=sorted(statistics.mean([d[random.randrange(n)] for _ in range(n)]) for _ in range(B))
    return o[int(.025*B)], o[int(.975*B)]
def sf(d,B=8000):
    obs=abs(statistics.mean(d)); h=0
    for _ in range(B):
        s=[x*(1 if random.random()<.5 else -1) for x in d]
        if abs(statistics.mean(s))>=obs-1e-12: h+=1
    return (h+1)/(B+1)
def holm(ps):
    idx=sorted(range(len(ps)), key=lambda i:ps[i]); m=len(ps); out=[None]*m; prev=0
    for k,i in enumerate(idx):
        v=min(1,(m-k)*ps[i]); v=max(v,prev); out[i]=v; prev=v
    return out
L=["# Corpus 5 — confirmatory test of the three claims","",f"Runs: **{len(rows)}** (10 units × 4 arms × 2 implementers × 3 seeds)",""]
PRIM=[("A","RB","C1 generic requirements inert"),("A","R","C2 specific requirements work"),("R","B","C3 specific beats threat list")]
for m in ["gemma-4-31b-it","gemma-4-26b-a4b-it"]:
    S=[r for r in rows if norm(r)==m]
    if not S: continue
    L.append(f"## `{m}` ({len(S)} runs)\n")
    L.append("| arm | units | runs | functional | ITT |")
    L.append("|---|---|---|---|---|")
    for a in ["A","B","R","RB"]:
        rs=[r for r in S if r["arm"]==a]
        if not rs: continue
        fp=sum(1 for r in rs if r.get("functional")=="pass")/len(rs)
        L.append(f"| {a} | {len(um(S,a))} | {len(rs)} | {fp:.0%} | {sum(itt(r) for r in rs)/(3*len(rs))*100:.1f}% |")
    L.append("")
    L.append("| claim | contrast | units | mean Δ | 95% CI | p | Holm |")
    L.append("|---|---|---|---|---|---|---|")
    ps=[]; recs=[]
    for a1,a2,lab in PRIM:
        u1,u2=um(S,a1),um(S,a2); ks=[k for k in u1 if k in u2]
        if not ks: continue
        d=[u1[k]-u2[k] for k in ks]; lo,hi=boot(d); p=sf(d)
        ps.append(p); recs.append((lab,a1,a2,len(ks),statistics.mean(d),lo,hi,p))
    adj=holm(ps) if ps else []
    for (lab,a1,a2,n,mean,lo,hi,p),h in zip(recs,adj):
        L.append(f"| {lab} | {a1}−{a2} | {n} | {mean:+.2f} | [{lo:+.2f}, {hi:+.2f}] | {p:.4f} | {h:.4f} |")
    L.append("")
open("results/CONFIRM5.md","w").write("\n".join(L)+"\n")
print("\n".join(L))

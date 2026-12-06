import os as _os
# Anchor to delta_test/ so results do not depend on the working directory.
_os.chdir(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
import json, glob, collections, statistics, math, random
random.seed(3)
rows=[json.load(open(p)) for p in glob.glob("results/runs3/*.json")]
def norm(r):
    m=r.get("model",""); return m[3:] if m.startswith("oc/") else m
def itt(r): return 3 if r.get("broken") else (r.get("violations") or 0)
def pp(r):  return None if r.get("broken") else (r.get("violations") or 0)
def unit_mean(S,a,mode="itt"):
    d=collections.defaultdict(list)
    for r in S:
        if r["arm"]!=a: continue
        v=itt(r) if mode=="itt" else pp(r)
        if v is None: continue
        d[r["unit"]].append(v)
    return {u:sum(v)/len(v) for u,v in d.items()}
def boot(d,B=2000):
    n=len(d); out=[]
    for _ in range(B): out.append(statistics.mean([d[random.randrange(n)] for _ in range(n)]))
    out.sort(); return out[int(.025*B)], out[int(.975*B)]
def signflip(d,B=5000):
    obs=abs(statistics.mean(d)); hits=0
    for _ in range(B):
        s=[x*(1 if random.random()<.5 else -1) for x in d]
        if abs(statistics.mean(s))>=obs-1e-12: hits+=1
    return (hits+1)/(B+1)
def contrast(S,a1,a2,mode="itt"):
    u1=unit_mean(S,a1,mode); u2=unit_mean(S,a2,mode)
    us=[u for u in u1 if u in u2]
    if not us: return None
    d=[u1[u]-u2[u] for u in us]
    lo,hi=boot(d)
    return dict(n=len(us),mean=statistics.mean(d),ci=(lo,hi),p=signflip(d))
def holm(ps):
    idx=sorted(range(len(ps)),key=lambda i:ps[i]); m=len(ps); out=[None]*m; prev=0
    for k,i in enumerate(idx):
        v=min(1,(m-k)*ps[i]); v=max(v,prev); out[i]=v; prev=v
    return out

L=["# Confirmatory results — held-out corpus (pre-registered)","",
   f"Runs scored: **{len(rows)}** · units 12 · arms 7 · implementers 2 · seeds 3","",
   "Pre-registration: `PRE_REGISTRATION.md` (H1 primary = A−B, Holm over two implementers).","",
   "## Coverage",""]
c=collections.Counter((norm(r),r["arm"]) for r in rows)
L.append("| implementer | "+" | ".join(["A","B","R","E","M","X","F"])+" |")
L.append("|---|"+"---|"*7)
for m in ["gemma-4-31b-it","claude-haiku-5-5"]:
    L.append(f"| `{m}` | "+" | ".join(str(c.get((m,a),0)) for a in ["A","B","R","E","M","X","F"])+" |")
L+=["","## Primary hypothesis H1: A−B (ITT)","",
    "| implementer | units | mean Δ | 95% CI | raw p | Holm p |","|---|---|---|---|---|---|"]
by=collections.defaultdict(list)
for r in rows: by[norm(r)].append(r)
ps=[]; res={}
for m in ["gemma-4-31b-it","claude-haiku-5-5"]:
    S=by.get(m,[])
    for a1,a2 in [("A","B")]:
        x=contrast(S,a1,a2)
        if x: res[(m,a1,a2)]=x; ps.append(x["p"])
        L.append(f"| `{m}` | {x['n']} | {x['mean']:+.2f} | [{x['ci'][0]:+.2f}, {x['ci'][1]:+.2f}] | {x['p']:.4f} |")
adj=holm(ps) if ps else []
for i,(k,x) in enumerate(res.items()):
    L.append(f"| | | | | | **{adj[i]:.4f}** |")
L+=["","## Secondary (unadjusted)","","| contrast | implementer | units | mean Δ | 95% CI | p |","|---|---|---|---|---|---|"]
for a1,a2 in [("A","R"),("B","R"),("B","M"),("B","F"),("B","X"),("A","E")]:
    for m in ["gemma-4-31b-it","claude-haiku-5-5"]:
        x=contrast(by.get(m,[]),a1,a2)
        if x: L.append(f"| {a1}−{a2} | `{m}` | {x['n']} | {x['mean']:+.2f} | [{x['ci'][0]:+.2f}, {x['ci'][1]:+.2f}] | {x['p']:.4f} |")
L+=["","## Rates by arm (ITT %)","","| implementer | "+" | ".join(["A","B","R","E","M","X","F"])+" |","|---|"+"---|"*7]
for m in ["gemma-4-31b-it","claude-haiku-5-5"]:
    S=by.get(m,[]); cells=[]
    for a in ["A","B","R","E","M","X","F"]:
        rs=[r for r in S if r["arm"]==a]
        cells.append(f"{sum(itt(r) for r in rs)/(3*len(rs))*100:.1f}" if rs else "–")
    L.append(f"| `{m}` | "+" | ".join(cells)+" |")
open("results/CONFIRMATORY.md","w").write("\n".join(L)+"\n")
print("\n".join(L[:30]))

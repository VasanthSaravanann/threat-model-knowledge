import json, collections
items=[json.loads(l) for l in open("results/irr_items.jsonl")]
JUDGES=["deepseek-v4.1-flash","gemini-4-argon"]
def kap(pairs):
    if not pairs: return None,0
    n=len(pairs); po=sum(1 for x,y in pairs if x==y)/n
    pa=sum(1 for x,_ in pairs if x)/n; pb=sum(1 for _,y in pairs if y)/n
    pe=pa*pb+(1-pa)*(1-pb)
    return ((po-pe)/(1-pe) if pe<1 else 1.0), n
L=["# Inter-rater reliability — automated judge vs two independent judges","",
   f"Items: **{len(items)}** (16 runs × 3 invariants; 2 per arm × 2 implementers, arms A/B/E/M).","",
   "| judge | n | raw agreement | Cohen κ |","|---|---|---|---|"]
for j in JUDGES:
    pairs=[(x["auto"],x[j]) for x in items if x[j] is not None]
    k,n=kap(pairs); agree=sum(1 for a,b in pairs if a==b)/n if n else float('nan')
    L.append(f"| `{j}` | {n} | {agree:.1%} | {k:.2f} |")
both=[x for x in items if all(x.get(j) is not None for j in JUDGES)]
tri=[(x["auto"], x[JUDGES[0]], x[JUDGES[1]]) for x in both]
unanim=[t for t in tri if t[1]==t[2]]
auto_match=[t for t in unanim if t[0]==t[1]]
L+=["", f"**Both judges agree with each other:** {len(unanim)}/{len(tri)} items ({len(unanim)/max(1,len(tri)):.0%}).",
    f"**Automated verdict matches a unanim pair:** {len(auto_match)}/{len(unanim)} ({len(auto_match)/max(1,len(unanim)):.0%})."]
danger=[x for x in items if x["auto"] and any(x.get(j) is False for j in JUDGES)]
safe=[x for x in items if (not x["auto"]) and any(x.get(j) is True for j in JUDGES)]
L+=["", f"**Dangerous direction** (we say pass, a judge says fail): **{len(danger)}/{len(items)}**.",
    f"**Conservative direction** (we say fail, a judge says pass): **{len(safe)}/{len(items)}**."]
L+=["","## By arm",""]
for a in ["A","B","E","M"]:
    row=[]
    for j in JUDGES:
        s=[x for x in items if x["arm"]==a and x[j] is not None]
        row.append(f"{sum(1 for x in s if x['auto']==x[j])/len(s):.0%} (n={len(s)})" if s else "–")
    L.append(f"- arm **{a}**: "+" · ".join(f"{j}: {r}" for j,r in zip(JUDGES,row)))
L+=["","## Reading",""]
kmin=min(k for k in [kap([(x["auto"],x[j]) for x in items if x[j] is not None])[0] for j in JUDGES] if k is not None)
L.append(f"Minimum κ = **{kmin:.2f}**. "+("Above the 0.40 gate: the automated judge is usable, with disagreement reported as a rate." if kmin>=0.4 else "**Below the 0.40 gate: the scoring is not defensible and every rate in the results must carry this caveat.**"))
open("results/IRR.md","w").write("\n".join(L)+"\n")
print("\n".join(L))

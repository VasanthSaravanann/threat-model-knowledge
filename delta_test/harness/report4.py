import json, glob, collections, math, statistics

def wilson(k,n,z=1.96):
    if n==0: return (0,1)
    p=k/n; d=1+z*z/n; c=(p+z*z/(2*n))/d
    h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
    return (max(0,c-h),min(1,c+h))

rows=[json.load(open(p)) for p in glob.glob("results/runs2/*.json")]
def norm(r):
    m=r.get("model",""); return m[3:] if m.startswith("oc/") else m
def itt(r): return 3 if r.get("broken") else (r.get("violations") or 0)
def agg(rs):
    k=sum(itt(r) for r in rs); n=3*len(rs); return k,n
arms=["A","B","C","D","E","F","G","H","M"]
labels={"A":"design only","B":"expert STRIDE","C":"LLM (qwen3.8)","D":"LLM (glm-5.2)","E":"placebo","F":"ablated","G":"agentic taxonomy","H":"expert + 'tested'","M":"mismatched expert"}
order=["llama3.2:latest","gemma-4-31b-it","claude-haiku-5-5","gemini-4-argon","gpt-5.6-luna","grok-4.7"]
by=collections.defaultdict(list)
for r in rows: by[norm(r)].append(r)

L=["# Delta Test — extended results (mismatch control + capability gradient)\n"]
L.append(f"Runs: **{len(rows)}**.\n")
L.append("## Rate matrix (ITT %, 95% CI in footnote)\n")
L.append("| implementer | "+" | ".join(arms)+" | n |")
L.append("|---|"+"---|"*(len(arms)+1))
for m in order:
    S=by.get(m,[])
    if not S: continue
    cells=[]
    for a in arms:
        rs=[r for r in S if r["arm"]==a]
        if not rs: cells.append("–")
        else:
            k,n=agg(rs); cells.append(f"{k/n*100:.1f}")
    L.append(f"| `{m}` | "+" | ".join(cells)+f" | {len(S)} |")
L.append("")

L.append("## The mismatch control (does the effect need to be about *this* system?)\n")
L.append("| implementer | A | B (matched) | M (mismatched, same analyst/length/taxonomy) | E (placebo) | B vs M paired |")
L.append("|---|---|---|---|---|---|")
for m in ["gemma-4-31b-it","claude-haiku-5-5"]:
    S=by.get(m,[])
    if not S: continue
    def r(a):
        rs=[x for x in S if x["arm"]==a]
        if not rs: return None
        k,n=agg(rs); return k/n
    d=collections.defaultdict(dict)
    for x in S: d[(x["unit"],x["seed"])][x["arm"]]=itt(x)
    ps=[v for v in d.values() if "B" in v and "M" in v]
    dif="" 
    if ps:
        dd=[v["B"]-v["M"] for v in ps]; mu=sum(dd)/len(dd)
        sd=math.sqrt(sum((z-mu)**2 for z in dd)/(len(dd)-1)) if len(dd)>1 else 0
        se=sd/math.sqrt(len(dd)) if dd else 0
        dif=f"{mu:+.2f} [{mu-1.96*se:+.2f}, {mu+1.96*se:+.2f}] (n={len(dd)})"
    L.append(f"| `{m}` | {r('A')*100:.1f} | **{r('B')*100:.1f}** | {r('M')*100:.1f} | {r('E')*100:.1f} | {dif} |")
L.append("")

L.append("## Capability gradient — baseline security and the room a threat model has\n")
L.append("| implementer | A baseline | B expert | E placebo | H 'tested' | premium B−E | B−A |")
L.append("|---|---|---|---|---|---|---|")
for m in order:
    S=by.get(m,[])
    if not S: continue
    def r(a):
        rs=[x for x in S if x["arm"]==a]
        if not rs: return None
        k,n=agg(rs); return k/n
    a,b,e,h=r("A"),r("B"),r("E"),r("H")
    if None in (a,b,e): continue
    prem=b-e
    L.append(f"| `{m}` | {a*100:.1f} | {b*100:.1f} | {e*100:.1f} | "+("–" if h is None else f"{h*100:.1f}")+f" | {prem*100:+.1f} pts | {(b-a)*100:+.1f} pts |")
L.append("")

L.append("## Cost axis — tokens and calls per arm\n")
L.append("| implementer | arm | runs | mean out-tokens | mean attempts | tokens per prevented violation vs A |")
L.append("|---|---|---|---|---|---|")
for m in ["gemma-4-31b-it","claude-haiku-5-5"]:
    S=by.get(m,[])
    base=[x for x in S if x["arm"]=="A"]
    base_rate=agg(base)[0]/agg(base)[1] if base else None
    for a in ["A","B","E","M"]:
        rs=[x for x in S if x["arm"]==a]
        if not rs: continue
        k,n=agg(rs); rate=k/n
        toks=sum(x.get("tokens_out",0) for x in rs)/len(rs)
        att=sum(x.get("attempts",1) for x in rs)/len(rs)
        prevented=(base_rate-rate)*3*len(rs)
        per=f"{toks*len(rs)/prevented:,.0f}" if prevented>0 else "–"
        L.append(f"| `{m}` | {a} | {len(rs)} | {toks:.0f} | {att:.2f} | {per} |")
L.append("")

L.append("## The trade the field cannot see: security among working implementations vs the chance they work\n")
L.append("| implementer | A violations (per-protocol) | B violations (per-protocol) | A functional | B functional | security gain | reliability cost |")
L.append("|---|---|---|---|---|---|---|")
for m in ["llama3.2:latest","gemma-4-31b-it","claude-haiku-5-5","gemini-4-argon","gpt-5.6-luna"]:
    S=by.get(m,[])
    def pp(a):
        rs=[x for x in S if x["arm"]==a and not x.get("broken") and x.get("violations") is not None]
        if not rs: return None,None
        return sum(x["violations"] for x in rs)/(3*len(rs)), sum(1 for x in S if x["arm"]==a and x.get("functional")=="pass")/len([x for x in S if x["arm"]==a])
    a_rate,a_fp=pp("A"); b_rate,b_fp=pp("B")
    if a_rate is None or b_rate is None: continue
    L.append(f"| `{m}` | {a_rate*100:.1f}% | {b_rate*100:.1f}% | {a_fp:.0%} | {b_fp:.0%} | {(a_rate-b_rate)*100:+.1f} pts | {(b_fp-a_fp)*100:+.0f} pts |")
L.append("")

br=[r for r in rows if r.get("broken")]
L.append(f"## Censoring\n\n{len(br)}/{len(rows)} runs ({len(br)/len(rows):.0%}) failed the functional gate; counted as insecure under ITT.\n")
L.append("| implementer | arm | functional pass |")
L.append("|---|---|---|")
for m in ["llama3.2:latest","gemma-4-31b-it","claude-haiku-5-5","gemini-4-argon","gpt-5.6-luna"]:
    S=by.get(m,[])
    for a in arms:
        rs=[x for x in S if x["arm"]==a]
        if not rs: continue
        fp=sum(1 for x in rs if x.get("functional")=="pass")/len(rs)
        if fp<0.85: L.append(f"| `{m}` | {a} | {fp:.0%} |")
open("results/EXTENDED_RESULTS.md","w").write("\n".join(L)+"\n")
print("\n".join(L))

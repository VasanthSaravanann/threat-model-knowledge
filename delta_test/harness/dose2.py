import json, glob, math, os, urllib.request, time, collections, statistics, random
random.seed(41)
CACHE="results/embed_cache.json"
cache=json.load(open(CACHE)) if os.path.exists(CACHE) else {}
def embed(t):
    if t in cache: return cache[t]
    body=json.dumps({"model":"nomic-embed-text:latest","prompt":t}).encode()
    for i in range(3):
        try:
            req=urllib.request.Request("http://localhost:11434/api/embeddings",data=body,headers={"Content-Type":"application/json"})
            v=json.loads(urllib.request.urlopen(req,timeout=120).read())["embedding"]; cache[t]=v; return v
        except Exception: time.sleep(2)
    return None
def cos(a,b):
    n=sum(x*y for x,y in zip(a,b)); da=math.sqrt(sum(x*x for x in a)); db=math.sqrt(sum(y*y for y in b))
    return n/(da*db) if da and db else 0.0
def coverage(unit, lines, thr=0.60):
    inv=[f"{i['id']}: {i['statement']}. {i['acceptance']}" for i in unit["invariants"]]
    I=[embed(x) for x in inv]
    L=[embed(x) for x in lines if x]
    if any(v is None for v in I) or not L or any(v is None for v in L): return None
    named=set()
    for j,iv in enumerate(I):
        if any(cos(l,iv)>=thr for l in L): named.add(unit["invariants"][j]["id"])
    return named

def load_c5():
    units={json.load(open(p))["id"]: json.load(open(p)) for p in glob.glob("corpus5/units/*.json")}
    A=json.load(open("arms/corpus5_arms.json"))
    RB=json.load(open("arms/r_blind5.json"))
    out={}
    for uid,u in units.items():
        out[uid]={"B":[t[0] for t in A["B"][uid]], "R":A["R"][uid], "RB":RB[uid]["lines"]}
    return units,out

def main():
    units,txt = load_c5()
    cov={uid:{a:coverage(units[uid], lines) for a,lines in arms.items()} for uid,arms in txt.items()}
    json.dump(cache, open(CACHE,"w"))
    runs=[json.load(open(p)) for p in glob.glob("results/runs7/*.json")]
    def norm(r):
        m=r.get("model",""); return m[3:] if m.startswith("oc/") else m
    L=["# Coverage dose-response — does the list need to name the invariant?","",
       "For each run, invariant *i* is **named** when a line of that arm's list maps to it at cosine ≥ 0.60.","",
       "## Coverage achieved per arm (of 3 invariants)","",
       "| unit | B (STRIDE) | R (specific) | RB (blind) |","|---|---|---|---|"]
    for uid in sorted(units):
        row=[]
        for a in ["B","R","RB"]:
            c=cov[uid][a]
            row.append("—" if c is None else f"{len(c)}/3")
        L.append(f"| {uid} | {row[0]} | {row[1]} | {row[2]} |")
    agg=collections.defaultdict(lambda:[0,0])
    for uid in units:
        for a in ["B","R","RB"]:
            c=cov[uid][a]
            if c is not None: agg[a][0]+=len(c); agg[a][1]+=3
    L.append("")
    L.append("| arm | mean coverage |")
    L.append("|---|---|")
    for a in ["B","R","RB"]:
        L.append(f"| {a} | {agg[a][0]}/{agg[a][1]} = {agg[a][0]/agg[a][1]:.0%} |")
    L+=["","## Violation rate by whether the invariant was named","",
        "| arm | named: violations / tests | unnamed: violations / tests |","|---|---|---|"]
    tallies=collections.defaultdict(lambda:{"n":[0,0],"u":[0,0]})
    for r in runs:
        uid=r["unit"]; a=r["arm"]
        if a not in ("B","R","RB"): continue
        c=cov.get(uid,{}).get(a)
        if c is None: continue
        for inv in ["I1","I2","I3"]:
            v=r.get(inv)
            if v is None: continue
            viol = (v!="pass")
            key = "n" if inv in c else "u"
            tallies[a][key][0]+= viol; tallies[a][key][1]+=1
    for a in ["B","R","RB"]:
        n=tallies[a]["n"]; u=tallies[a]["u"]
        L.append(f"| {a} | {n[0]}/{n[1]} = {(n[0]/n[1] if n[1] else 0):.1%} | {u[0]}/{u[1]} = {(u[0]/u[1] if u[1] else 0):.1%} |")
    L+=["","## Reading","",
        "If the effect is carried by the list, violations should concentrate on **unnamed** invariants. Coverage, not arm identity, should predict where the code is insecure."]
    open("results/DOSE.md","w").write("\n".join(L)+"\n")
    print("\n".join(L))
if __name__=="__main__": main()

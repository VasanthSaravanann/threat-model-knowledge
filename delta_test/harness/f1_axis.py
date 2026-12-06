import json, glob, urllib.request, math

def embed(texts, model="nomic-embed-text:latest"):
    out=[]
    for t in texts:
        body=json.dumps({"model":model,"prompt":t}).encode()
        req=urllib.request.Request("http://localhost:11434/api/embeddings",data=body,headers={"Content-Type":"application/json"})
        out.append(json.loads(urllib.request.urlopen(req,timeout=120).read())["embedding"])
    return out

def cos(a,b):
    num=sum(x*y for x,y in zip(a,b)); da=math.sqrt(sum(x*x for x in a)); db=math.sqrt(sum(y*y for y in b))
    return num/(da*db) if da and db else 0.0

def f1_for_unit(unit_id, tm, thr=0.62):
    exp=[t[0] for t in tm["B"][unit_id]]
    gen=[g.lstrip("-*• ").strip() for g in tm["C"][unit_id]["threats"]]
    if not gen or not exp: return {"precision":0,"recall":0,"f1":0,"n_exp":len(exp),"n_gen":len(gen)}
    E=embed(exp); G=embed(gen)
    matched_exp=set(); matched_gen=set()
    for i,g in enumerate(G):
        best=max(range(len(E)), key=lambda j: cos(g,E[j]))
        if cos(g,E[best])>=thr: matched_gen.add(i); matched_exp.add(best)
    p=len(matched_gen)/len(G); r=len(matched_exp)/len(E)
    f1=2*p*r/(p+r) if p+r else 0.0
    return {"precision":round(p,3),"recall":round(r,3),"f1":round(f1,3),"n_exp":len(E),"n_gen":len(G)}

if __name__=="__main__":
    tm=json.load(open("arms/threat_models.json")); tm["C"]=json.load(open("arms/llm_threat_models.json"))
    units=[json.load(open(p)) for p in sorted(glob.glob("corpus/units/*.json")) if json.load(open(p))["stratum"]=="ai_infra"]
    out={}
    for u in units:
        out[u["id"]]=f1_for_unit(u["id"], tm)
        print(u["id"], out[u["id"]])
    json.dump(out, open("results/f1.json","w"), indent=1)

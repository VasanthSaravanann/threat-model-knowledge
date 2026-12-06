import json, glob, math, urllib.request

import time, re
def embed(t, model="nomic-embed-text:latest", tries=3):
    body=json.dumps({"model":model,"prompt":t}).encode()
    for i in range(tries):
        try:
            req=urllib.request.Request("http://localhost:11434/api/embeddings",data=body,headers={"Content-Type":"application/json"})
            return json.loads(urllib.request.urlopen(req,timeout=180).read())["embedding"]
        except Exception:
            time.sleep(2+i*3)
    return None

STOP=set("the a an of to in for on and or is are be by with that this it as at from not no any must".split())
def toks(t):
    return {w for w in re.findall(r"[a-z]{4,}", t.lower()) if w not in STOP}
def jac(a,b):
    A,B=toks(a),toks(b)
    return len(A&B)/max(1,len(A|B))

def cos(a,b):
    n=sum(x*y for x,y in zip(a,b)); da=math.sqrt(sum(x*x for x in a)); db=math.sqrt(sum(y*y for y in b))
    return n/(da*db) if da and db else 0.0

units={json.load(open(p))["id"]: json.load(open(p)) for p in glob.glob("corpus/units/*.json")}
tm=json.load(open("arms/threat_models.json")); h=json.load(open("arms/llm_threat_models_hosted.json"))

out={}   # unit -> arm -> [named invariant ids]
for uid,u in units.items():
    iv_texts=[f"{i['id']}: {i['statement']}. Acceptance: {i['acceptance']}" for i in u["invariants"]]
    I=embed(iv_texts[0]) and [embed(x) for x in iv_texts] or None
    out[uid]={}
    # B: explicit covers tags
    out[uid]["B"]=[t[1] for t in tm["B"][uid] if t[1]]
    for arm in ["C","D"]:
        threats=[t.lstrip("-*• ").strip() for t in h[uid][arm]["threats"]]
        if not threats: out[uid][arm]=[]; continue
        T=[embed(t) for t in threats]
        use_emb = all(x is not None for x in T) and I and all(x is not None for x in I)
        named=set()
        for j,iv in enumerate(u["invariants"]):
            if use_emb:
                hit=any(cos(t,I[j])>=0.60 for t in T)
            else:
                hit=any(jac(t,iv_texts[j])>=0.18 for t in threats)
            if hit: named.add(iv["id"])
        out[uid][arm]=sorted(named)
json.dump(out, open("results/dose_named.json","w"), indent=1)
for uid in units: print(f"{uid:20s} B={out[uid]['B']} C={out[uid]['C']} D={out[uid]['D']}")

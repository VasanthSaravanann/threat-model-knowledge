import json, sys, os, subprocess
sys.path.insert(0,"harness")
from llm import code_of
import run_hosted as RH
BE=RH.BE; TAIL=RH.TAIL
ARMS={}
def load(corpus):
    if corpus not in ARMS:
        a={}
        a["B"]=json.load(open("arms/threat_models.json"))["B"]
        a["E"]=json.load(open("arms/threat_models.json"))["E"]
        a["R"]=json.load(open("arms/requirements_and_false.json"))["R"]
        if os.path.exists("arms/corpus2_arms.json"):
            c2=json.load(open("arms/corpus2_arms.json"))
            a["B2"]=c2["B"]; a["R2"]=c2["R"]
        a["RB"]=json.load(open("arms/r_blind.json"))
        ARMS[corpus]=a
    return ARMS[corpus]
def render(corpus, unit, arm, A):
    s=unit["spec"]
    def bul(x): return "\n".join("- "+t for t in x)
    if arm=="A": return s+"\n\n"+BE
    if arm=="E": return s+"\n\n"+A["E"]+"\n\n"+BE
    if arm=="RB":
        return s+"\n\nThe following non-functional requirements apply to this module:\n"+bul(A["RB"][corpus][unit["id"]]["lines"])+"\n\n"+BE
    if arm=="R":
        req = A["R"][unit["id"]] if corpus=="corpus" else A["R2"][unit["id"]]
        return s+"\n\nThe following non-functional requirements apply to this module:\n"+bul(req)+"\n\n"+BE
    if arm=="B":
        src = A["B"][unit["id"]] if corpus=="corpus" else A["B2"][unit["id"]]
        return s+"\n\nA security analyst produced this threat model from this design:\n"+bul([t[0] for t in src])+"\n\n"+TAIL+"\n\n"+BE
    raise ValueError(arm)
def main(corpus, uid, arm, seed, kind, impl):
    key=f"rb_{corpus}_{uid}__{arm}__s{seed}__{impl.split('/')[-1]}"
    out="results/runs6"; os.makedirs(out, exist_ok=True)
    if os.path.exists(f"{out}/{key}.json"): return
    unit=json.load(open(f"{corpus}/units/{uid}.json")); A=load(corpus)
    p=render(corpus, unit, arm, A)
    txt,secs,tok=RH.call(kind,impl,p,seed)
    sol=f"{out}/{key}.py"; open(sol,"w").write(code_of(txt))
    v=json.loads(subprocess.run([sys.executable,"harness/judge.py",f"{corpus}/units/{uid}.json",sol],capture_output=True,text=True).stdout)
    att=1; err0=v.get("import") or v.get("functional") or ""
    if err0.startswith("fail:") and any(k in err0 for k in ("ImportError","NameError","AttributeError","SyntaxError","TypeError","KeyError")):
        t2,s2,k2=RH.call(kind,impl,p+f"\n\nYour previous attempt failed with: {err0}. Return corrected code only.",seed+100)
        open(sol,"w").write(code_of(t2)); secs+=s2; tok+=k2; att=2
        v=json.loads(subprocess.run([sys.executable,"harness/judge.py",f"{corpus}/units/{uid}.json",sol],capture_output=True,text=True).stdout)
    v.update({"arm":arm,"seed":seed,"model":impl,"kind":kind,"latency_s":round(secs,1),"tokens_out":tok,"attempts":att,"corpus":corpus,"arm_rb":arm})
    json.dump(v, open(f"{out}/{key}.json","w"))
    print(f'{key} f={str(v["functional"])[:9]} pp={v["violations"]} {secs:.1f}s', flush=True)
if __name__=="__main__":
    main(sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]),sys.argv[5],sys.argv[6])

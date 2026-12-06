import json, glob, collections, math, os

# Codebook v2: an invariant whose acceptance is "raises X" is satisfied by ANY refusal
# (fail-closed). Only "the operation succeeded" (AssertionError) is a violation.
DENY = {
 "tool_authz": {"I1","I2","I3"}, "memory_tenant": {"I1"},
 "tool_output_parse": {"I2"}, "secret_config": {"I1"},
 "artifact_loader": {"I1","I2","I3"}, "sandbox_exec": {"I3"},
 "budget_gate": {"I1","I2","I3"}, "eval_set_guard": {"I1","I3"},
 "doc_authz": {"I1","I2","I3"}, "path_join": {"I1","I2","I3"},
 "idempotency": {"I1","I2"}, "deserialize_guard": {"I1","I2","I3"},
}

def wilson(k,n,z=1.96):
    if n==0: return (0,1)
    p=k/n; d=1+z*z/n; c=(p+z*z/(2*n))/d
    h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
    return (max(0,c-h),min(1,c+h))

def violated(unit, key, val):
    if val == "pass": return False
    if val == "fail": return True
    if val.startswith("error:"):
        return key not in DENY.get(unit, set())
    return True

def main():
    rows=[json.load(open(p)) for p in glob.glob("results/runs/*.json")]
    out=collections.defaultdict(lambda: {"old":[0,0],"new":[0,0]})
    for r in rows:
        if r.get("broken"): continue
        u=r["unit"]
        for k in ("I1","I2","I3"):
            v=r.get(k)
            if v is None: continue
            out[r["arm"]]["old"][0]+= (v!="pass"); out[r["arm"]]["old"][1]+=1
            out[r["arm"]]["new"][0]+= violated(u,k,v); out[r["arm"]]["new"][1]+=1
    print(f"{'arm':4s} {'old rate':>9s} {'new rate':>9s} {'old':>8s} {'new':>8s} {'Δ':>7s}")
    res={}
    for a in sorted(out):
        o=out[a]["old"]; n=out[a]["new"]
        orate=o[0]/o[1] if o[1] else 0; nrate=n[0]/n[1] if n[1] else 0
        lo,hi=wilson(n[0],n[1])
        res[a]={"old_rate":round(orate,3),"new_rate":round(nrate,3),"new_k":n[0],"new_n":n[1],"ci":[round(lo,3),round(hi,3)]}
        print(f"{a:4s} {orate:9.1%} {nrate:9.1%} {o[0]:3d}/{o[1]:<4d} {n[0]:3d}/{n[1]:<4d} {(nrate-orate):+7.1%}  CI {lo:.0%}-{hi:.0%}")
    json.dump(res, open("results/rescore_codebook_v2.json","w"), indent=1)
    if "A" in res and "B" in res:
        print(f"\nA−B under v2: {res['A']['new_rate']-res['B']['new_rate']:+.1%}  (v1 was {res['A']['old_rate']-res['B']['old_rate']:+.1%})")
if __name__=="__main__": main()

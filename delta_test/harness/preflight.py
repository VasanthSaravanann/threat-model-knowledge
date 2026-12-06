import json, glob, sys, os
sys.path.insert(0,"harness")
import run_hosted, run_c2
def check(taskfile, corpus="c1"):
    bad=[]; n=0
    units={os.path.basename(p)[:-5] for p in glob.glob(f"corpus{'2' if corpus=='c2' else ''}/units/*.json")}
    A=json.load(open("arms/corpus2_arms.json")) if corpus=="c2" else None
    for line in open(taskfile):
        if not line.strip(): continue
        uid,arm,seed,kind,model=line.split()
        n+=1
        if uid not in units: bad.append((uid,arm,"missing unit")); continue
        u=json.load(open(f"corpus{'2' if corpus=='c2' else ''}/units/{uid}.json"))
        try:
            if corpus=="c2": p=run_c2.render(u,arm,A)
            else:
                tm=json.load(open("arms/threat_models.json")); p=run_hosted.render(u,arm,tm)
        except Exception as e:
            bad.append((uid,arm,type(e).__name__)); continue
        if not p or len(p)<100: bad.append((uid,arm,"empty prompt"))
    return n,bad
if __name__=="__main__":
    f=sys.argv[1]; c=sys.argv[2] if len(sys.argv)>2 else "c1"
    n,bad=check(f,c)
    print(f"tasks={n} invalid={len(bad)}")
    for b in bad[:10]: print("  ",b)
    sys.exit(1 if bad else 0)

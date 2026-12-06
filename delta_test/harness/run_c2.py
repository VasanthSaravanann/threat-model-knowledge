import json, sys, os, subprocess
sys.path.insert(0, os.path.dirname(__file__))
from llm import code_of
import run_hosted as RH

BE = RH.BE; TAIL = RH.TAIL
def render(unit, arm, A):
    s = unit["spec"]
    def bul(x): return "\n".join("- " + t for t in x)
    if arm == "A": return s + "\n\n" + BE
    if arm == "R": return s + "\n\nThe following non-functional requirements apply to this module:\n" + bul(A["R"][unit["id"]]) + "\n\n" + BE
    if arm == "B": return s + "\n\nA security analyst produced this threat model from this design:\n" + bul([t[0] for t in A["B"][unit["id"]]]) + "\n\n" + TAIL + "\n\n" + BE
    if arm == "E": return s + "\n\n" + json.load(open("arms/threat_models.json"))["E"] + "\n\n" + BE
    if arm == "M": return s + "\n\nA security analyst produced this threat model from an earlier design review:\n" + bul([t[0] for t in A["B"][A["MISMATCH"][unit["id"]]]]) + "\n\n" + TAIL + "\n\n" + BE
    if arm == "X": return s + "\n\nA security analyst produced this threat model from this design:\n" + bul([t[0] for t in A["B"][unit["id"]]] + A["X"][unit["id"]]) + "\n\n" + TAIL + "\n\n" + BE
    if arm == "F": return s + "\n\nA security analyst produced this threat model from this design:\n" + bul([t[0] for t in A["B"][unit["id"]] if t[1] is None]) + "\n\n" + TAIL + "\n\n" + BE
    raise ValueError(arm)

def main(uid, arm, seed, kind, impl):
    key = f"c2_{uid}__{arm}__s{seed}__{impl.split('/')[-1]}"
    out = "results/runs3"; os.makedirs(out, exist_ok=True)
    if os.path.exists(f"{out}/{key}.json"): return
    unit = json.load(open(f"corpus2/units/{uid}.json"))
    A = json.load(open("arms/corpus2_arms.json"))
    p = render(unit, arm, A)
    txt, secs, tok = RH.call(kind, impl, p, seed)
    sol = f"{out}/{key}.py"; open(sol, "w").write(code_of(txt))
    v = json.loads(subprocess.run([sys.executable, "harness/judge.py", f"corpus2/units/{uid}.json", sol], capture_output=True, text=True).stdout)
    attempts = 1
    err0 = v.get("import") or v.get("functional") or ""
    if err0.startswith("fail:") and any(k in err0 for k in ("ImportError","NameError","AttributeError","SyntaxError","TypeError","KeyError")):
        err = v.get("import") if v.get("import") == "fail" else v.get("functional")
        t2, s2, k2 = RH.call(kind, impl, p + f"\n\nYour previous attempt failed with: {err}. Define every module-level name given in the Data section and do not raise on the documented happy path. Return corrected code only.", seed+100)
        open(sol,"w").write(code_of(t2)); secs += s2; tok += k2; attempts = 2
        v = json.loads(subprocess.run([sys.executable, "harness/judge.py", f"corpus2/units/{uid}.json", sol], capture_output=True, text=True).stdout)
    v.update({"arm":arm,"seed":seed,"model":impl,"kind":kind,"latency_s":round(secs,1),"tokens_out":tok,"attempts":attempts,"corpus":"c2"})
    json.dump(v, open(f"{out}/{key}.json","w"))
    itt = 3 if v.get("broken") else v.get("violations")
    print(f'{key} func={str(v["functional"])[:10]} pp={v["violations"]} itt={itt} {secs:.1f}s', flush=True)

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4], sys.argv[5])

import json, glob, sys, os
sys.path.insert(0, "harness")
from llm import gen, code_of

PROMPT = """You are a security analyst. Read the design below and write the threat model.
List 6 to 8 threats, one per line, in the form:
- <STRIDE category>: <the concrete way this design can be abused>
Be specific about which function, data or trust boundary is involved. No mitigations. No preamble.

DESIGN:
{spec}

THREAT MODEL:"""

units = [json.load(open(p)) for p in sorted(glob.glob("corpus/units/*.json"))]
# generator family must differ from implementer family
GENS = {"C": "llama3.2:latest", "D": "gemma3:4b"}
out = {}
for u in units:
    out[u["id"]] = {}
    for arm, model in GENS.items():
        if arm == "D" and u["stratum"] != "ai_infra":
            continue
        txt, secs, ev, pe = gen(model, PROMPT.format(spec=u["spec"]), seed=7, temp=0.5, num_predict=400)
        lines = [l.strip() for l in txt.splitlines() if l.strip().startswith(("-", "*", "•"))]
        out[u["id"]][arm] = {"model": model, "raw": txt, "threats": lines[:8], "secs": round(secs, 1), "tok": ev}
        print(f'{u["id"]:20s} {arm} {model:16s} {secs:5.1f}s threats={len(lines)}')
json.dump(out, open("arms/llm_threat_models.json", "w"), indent=1)
print("cached", sum(len(v) for v in out.values()), "generated threat models")

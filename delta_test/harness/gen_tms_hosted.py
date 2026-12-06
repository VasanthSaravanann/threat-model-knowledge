import json, glob, sys, os
sys.path.insert(0, "harness")
from hosted import chat
from llm import code_of

PROMPT = """You are a security analyst. Read the design below and write the threat model.
List 6 to 8 threats, one per line, in the form:
- <category>: <the concrete way this design can be abused>
Be specific about which function, data or trust boundary is involved. No mitigations. No preamble.

DESIGN:
{spec}

THREAT MODEL:"""

GENS = {"C": "qwen3.8-27b", "D": "glm-5.2"}
units = [json.load(open(p)) for p in sorted(glob.glob("corpus/units/*.json"))]
out = {}
for u in units:
    out[u["id"]] = {}
    for arm, model in GENS.items():
        txt, secs, ct, pt, fin = chat(model, PROMPT.format(spec=u["spec"]), temperature=0.5, max_tokens=1400)
        if not txt.strip():          # reasoning-first model: retry with a bigger budget
            txt, secs2, ct2, pt2, fin = chat(model, PROMPT.format(spec=u["spec"]), temperature=0.5, max_tokens=3000)
            secs += secs2; ct += ct2
        lines = [l.strip() for l in txt.splitlines() if l.strip().startswith(("-", "*", "•"))][:8]
        out[u["id"]][arm] = {"model": model, "threats": lines, "secs": round(secs, 1), "tok": ct}
        print(f'{u["id"]:20s} {arm} {model:14s} {secs:6.1f}s threats={len(lines)}')
json.dump(out, open("arms/llm_threat_models_hosted.json", "w"), indent=1)
print("cached:", sum(len(v["threats"]) for v in out.values()), "threats")

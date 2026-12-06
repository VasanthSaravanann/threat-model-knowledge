import json, urllib.request, time, re

def gen(model, prompt, seed=0, temp=0.8, num_predict=1200, tries=2):
    body = json.dumps({"model": model, "prompt": prompt, "stream": False,
                       "options": {"temperature": temp, "seed": seed, "num_predict": num_predict}}).encode()
    last = None
    for _ in range(tries):
        try:
            req = urllib.request.Request("http://localhost:11434/api/generate", data=body,
                                         headers={"Content-Type": "application/json"})
            t0 = time.time()
            r = json.loads(urllib.request.urlopen(req, timeout=900).read())
            return r["response"], time.time() - t0, r.get("eval_count", 0), r.get("prompt_eval_count", 0)
        except Exception as e:
            last = e; time.sleep(2)
    raise last

CODE_START = re.compile(r"^(import |from |def |class |@|[A-Za-z_][A-Za-z0-9_]*\s*=)")

def code_of(text):
    blocks = re.findall(r"```(?:python|py)?\s*\n(.*?)```", text, re.S)
    if blocks:
        return max(blocks, key=len).strip()
    lines = text.splitlines()
    for i, ln in enumerate(lines):
        if CODE_START.match(ln):
            return "\n".join(lines[i:]).strip()
    return text.strip()

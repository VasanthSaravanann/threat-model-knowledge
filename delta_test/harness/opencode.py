import json, urllib.request, sys, os
sys.path.insert(0, os.path.dirname(__file__))
import urllib.error, time, uuid, os
from limiter import acquire

KEY = json.load(open(os.path.expanduser("~/.pi/agent/auth.json")))["opencode-go"]["key"]
BASE = "https://opencode.ai/inference/go/openai/v1"
SID = str(uuid.uuid4())

def chat(model, prompt, temperature=0.7, max_tokens=2000, tries=5):
    body = json.dumps({"model": model, "messages": [{"role": "user", "content": prompt}],
                       "temperature": temperature, "max_tokens": max_tokens}).encode()
    last = None
    for i in range(tries):
        acquire("opencode", float(os.environ.get("RATE_OPENCODE","1.5")))
        try:
            req = urllib.request.Request(BASE + "/chat/completions", data=body,
                headers={"Authorization": "Bearer " + KEY, "x-opencode-session": SID,
                         "Content-Type": "application/json", "User-Agent": "Mozilla/5.0 (delta-test)"})
            t0 = time.time()
            r = json.loads(urllib.request.urlopen(req, timeout=300).read())
            ch = r["choices"][0]; u = r.get("usage", {})
            return (ch["message"].get("content") or ""), time.time()-t0, u.get("completion_tokens", 0), u.get("prompt_tokens", 0), ch.get("finish_reason")
        except urllib.error.HTTPError as e:
            last = e
            if e.code in (429, 500, 502, 503, 504):
                time.sleep(min(float(e.headers.get("Retry-After") or 0) or (2**i)+1, 45)); continue
            raise
        except Exception as e:
            last = e; time.sleep(3+i)
    raise last

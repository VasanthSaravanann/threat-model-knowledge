import time, os, fcntl, json, sys
STATE="results/.limiter.json"
def _load():
    try: return json.load(open(STATE))
    except Exception: return {}
def _save(d):
    tmp=STATE+".tmp"; json.dump(d, open(tmp,"w")); os.replace(tmp, STATE)
def acquire(provider, rate_per_sec=1.0):
    """Shared token bucket across all worker processes. Blocks until a slot is free."""
    if os.environ.get("DELTA_NO_LIMIT")=="1": return
    interval = 1.0/max(rate_per_sec, 0.01)
    while True:
        with open(STATE+".lock","a+") as lk:
            fcntl.flock(lk, fcntl.LOCK_EX)
            try:
                st=_load(); now=time.time()
                nxt=float(st.get(provider,0))
                if now >= nxt:
                    st[provider]=now+interval; _save(st); return
                wait=min(nxt-now, 5.0)
            finally:
                fcntl.flock(lk, fcntl.LOCK_UN)
        time.sleep(wait)

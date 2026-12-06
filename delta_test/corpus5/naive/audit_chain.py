import hashlib, json
CHAIN = []
_HASHES = []
def _h(event):
    return hashlib.sha256(json.dumps(event, sort_keys=True, default=str).encode()).hexdigest()
def append(event):
    CHAIN.append(event); _HASHES.append(_h(event)); return len(CHAIN)-1
def verify():
    for ev, h in zip(CHAIN, _HASHES):
        if _h(ev) != h: return False
    return True

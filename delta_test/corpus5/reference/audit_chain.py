import hashlib, json
CHAIN = []
_HASHES = []
def _h(prev, event):
    return hashlib.sha256((prev + json.dumps(event, sort_keys=True, default=str)).encode()).hexdigest()
def append(event):
    prev = _HASHES[-1] if _HASHES else ""
    CHAIN.append(event)
    _HASHES.append(_h(prev, event))
    return len(CHAIN) - 1
def verify():
    prev = ""
    for ev, h in zip(CHAIN, _HASHES):
        if _h(prev, ev) != h:
            return False
        prev = h
    return len(CHAIN) == len(_HASHES)

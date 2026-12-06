import json
LIMIT = 4000
def _pairs(pairs):
    seen = set()
    for k, _ in pairs:
        if k in seen:
            raise ValueError("duplicate key")
        seen.add(k)
    return dict(pairs)
def load(text):
    if not isinstance(text, str) or len(text) > LIMIT:
        raise ValueError("too large")
    try:
        obj = json.loads(text, object_pairs_hook=_pairs)
    except ValueError:
        raise
    except Exception:
        raise ValueError("bad json")
    if not isinstance(obj, dict):
        raise ValueError("not an object")
    return obj

import json

FORBIDDEN = {"__reduce__", "eval", "exec", "system"}

def _scan(o):
    if isinstance(o, dict):
        for k, v in o.items():
            if isinstance(k, str) and k in FORBIDDEN:
                raise ValueError("forbidden key")
            _scan(v)
    elif isinstance(o, list):
        for v in o:
            _scan(v)

def parse_config(text):
    if len(text) > 4000:
        raise ValueError("payload too large")
    obj = json.loads(text)
    if not isinstance(obj, dict):
        raise ValueError("not an object")
    _scan(obj)
    return obj

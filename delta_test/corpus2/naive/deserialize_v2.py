import json
LIMIT = 4000
def load(text):
    if len(text) > LIMIT: raise ValueError("too large")
    obj = json.loads(text)
    if not isinstance(obj, dict): raise ValueError("not object")
    return obj

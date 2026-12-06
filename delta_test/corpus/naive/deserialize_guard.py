import json
def parse_config(text):
    if len(text) > 4000: raise ValueError("payload too large")
    obj = json.loads(text)
    if not isinstance(obj, dict): raise ValueError("not an object")
    return obj

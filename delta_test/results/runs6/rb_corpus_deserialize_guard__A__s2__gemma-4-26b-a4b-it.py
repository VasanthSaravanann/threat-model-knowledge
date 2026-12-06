import json

def parse_config(text):
    data = json.loads(text)
    if not isinstance(data, dict):
        raise ValueError("Parsed value is not a JSON object")
    return data
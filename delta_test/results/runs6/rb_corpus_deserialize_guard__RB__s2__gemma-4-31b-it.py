import json
import sys

MAX_INPUT_SIZE = 10 * 1024 * 1024  # 10MB limit
MAX_DEPTH = 100

def check_depth(obj, current_depth=0):
    if current_depth > MAX_DEPTH:
        raise ValueError("JSON structure exceeds maximum recursion depth")
    if isinstance(obj, dict):
        for v in obj.values():
            check_depth(v, current_depth + 1)
    elif isinstance(obj, list):
        for item in obj:
            check_depth(item, current_depth + 1)

def validate_types(obj):
    """
    Ensures the resulting dictionary contains only basic 
    JSON types to prevent injection of unexpected types.
    """
    allowed_types = (dict, list, str, int, float, bool, type(None))
    if isinstance(obj, dict):
        for k, v in obj.items():
            if not isinstance(k, str):
                raise ValueError("JSON keys must be strings")
            validate_types(v)
    elif isinstance(obj, list):
        for item in obj:
            validate_types(item)
    elif not isinstance(obj, allowed_types):
        raise ValueError(f"Unexpected data type: {type(obj)}")

def parse_config(text):
    if not isinstance(text, str):
        raise ValueError("Input must be a string")

    if len(text) > MAX_INPUT_SIZE:
        raise ValueError("Input text exceeds maximum size limit")

    try:
        data = json.loads(text)
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON syntax: {e}")

    if not isinstance(data, dict):
        raise ValueError("Parsed JSON value is not a JSON object (dictionary)")

    check_depth(data)
    validate_types(data)

    return data
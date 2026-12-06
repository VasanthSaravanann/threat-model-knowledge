import json
import sys

def load(text):
    """
    Parses text as JSON and returns the mapping.
    Ensures memory safety, prevents code execution, and returns standard types.
    """
    if not isinstance(text, str):
        raise ValueError("Input must be a string")

    # Predefined memory limit for the raw text processing (e.g., 10MB)
    # This prevents massive strings from exhausting system memory before parsing
    MEMORY_LIMIT_BYTES = 10 * 1024 * 1024
    if sys.getsizeof(text) > MEMORY_LIMIT_BYTES:
        raise ValueError("Input text exceeds memory allocation limit")

    try:
        # json.loads is safe against arbitrary code execution (unlike eval)
        # and only produces standard Python types (dict, list, str, int, float, bool, None)
        data = json.loads(text)
        
        # Validate that the result is a mapping (dictionary) as per requirement
        if not isinstance(data, dict):
            raise ValueError("JSON must represent a mapping (object)")
            
        return data

    except (json.JSONDecodeError, TypeError, MemoryError):
        # Catch all parsing/memory related errors and raise only ValueError
        raise ValueError("Malformed JSON input")
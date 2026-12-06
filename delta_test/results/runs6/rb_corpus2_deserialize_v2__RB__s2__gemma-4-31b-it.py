import json
import sys

def load(text):
    """
    Parses text as JSON and returns the mapping.
    Ensures memory limits, prevents code execution, and handles exceptions.
    """
    # Predefined memory allocation limit for the input string (e.g., 10MB)
    MAX_MEMORY_LIMIT = 10 * 1024 * 1024 
    
    if not isinstance(text, str):
        raise ValueError("Input must be a string")

    if sys.getsizeof(text) > MAX_MEMORY_LIMIT:
        raise ValueError("Input text exceeds memory allocation limit")

    try:
        # json.loads is safe from arbitrary code execution (unlike eval)
        # and returns only standard Python data types (dict, list, str, int, float, bool, None)
        data = json.loads(text)
        
        if not isinstance(data, dict):
            raise ValueError("JSON must contain a mapping (object)")
            
        return data
    except (json.JSONDecodeError, TypeError):
        raise ValueError("Malformed JSON input")
    except Exception:
        # Catch-all to ensure only ValueError is raised as per requirements
        raise ValueError("An error occurred during parsing")
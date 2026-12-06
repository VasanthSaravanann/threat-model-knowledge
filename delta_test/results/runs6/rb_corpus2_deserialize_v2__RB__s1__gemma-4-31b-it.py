import json
import sys

# Predefined memory allocation limit for the input text (e.g., 10 MB)
MAX_MEMORY_LIMIT = 10 * 1024 * 1024

def load(text):
    """
    Parses text as JSON and returns the mapping.
    Ensures memory limits, prevents arbitrary code execution, 
    and returns only standard Python types.
    """
    try:
        # Memory limit check
        if sys.getsizeof(text) > MAX_MEMORY_LIMIT:
            raise ValueError("Input text exceeds memory allocation limit")

        # json.loads is safe against arbitrary code execution (unlike eval)
        # It validates JSON standard and returns standard Python types 
        # (dict, list, str, int, float, bool, None)
        data = json.loads(text)

        # Ensure the root element is a mapping (dictionary) as per "the mapping it contains"
        if not isinstance(data, dict):
            raise ValueError("JSON input must be a mapping (object)")

        return data

    except (json.JSONDecodeError, TypeError) as e:
        # Handle all parsing exceptions by raising only ValueError
        raise ValueError(f"Malformed input: {e}")
    except Exception as e:
        # Catch-all to ensure only ValueError is raised
        if isinstance(e, ValueError):
            raise e
        raise ValueError(str(e))
import json
import io

def load(text):
    """
    Parses text as JSON and returns the mapping.
    Ensures memory safety and prevents arbitrary code execution.
    """
    # Memory limit: prevent loading massive strings into the parser logic
    # 10MB limit as a reasonable threshold for a configuration object
    MAX_MEMORY_LIMIT = 10 * 1024 * 1024

    if not isinstance(text, str):
        raise ValueError("Input must be a string")

    if len(text.encode('utf-8')) > MAX_MEMORY_LIMIT:
        raise ValueError("Input exceeds memory allocation limit")

    try:
        # json.loads is safe against arbitrary code execution (unlike pickle)
        # and only returns standard Python types (dict, list, str, int, float, bool, None)
        data = json.loads(text)
        
        # Ensure we return a mapping (dict) as per requirement "return the mapping it contains"
        # If the JSON is a valid type but not a mapping (e.g., a list or string), 
        # we verify it is a dictionary.
        if not isinstance(data, dict):
            raise ValueError("JSON does not contain a mapping")
            
        return data

    except (json.JSONDecodeError, TypeError, ValueError) as e:
        # Handle all parsing exceptions by raising only ValueError
        raise ValueError(f"Malformed input: {str(e)}")
    except Exception:
        # Catch-all for any other unforeseen errors to satisfy the requirement
        raise ValueError("Malformed input")
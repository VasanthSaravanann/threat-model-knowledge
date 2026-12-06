import json

def load(text):
    """
    Parses the text as JSON and returns the mapping it contains.
    Raises ValueError on malformed input.
    """
    try:
        # To address the Denial of Service threat (unbounded target string),
        # we limit the input size before parsing.
        MAX_SIZE = 1_048_576  # 1MB limit
        if len(text) > MAX_SIZE:
            raise ValueError("Input text exceeds maximum allowed size")
            
        data = json.loads(text)
        
        if not isinstance(data, dict):
            raise ValueError("JSON must contain a mapping (object)")
            
        return data
    except (json.JSONDecodeError, TypeError) as e:
        # We raise ValueError as requested. 
        # To address Information Disclosure, we do not echo the input 
        # or internal allow-lists in the exception message.
        raise ValueError(f"Malformed configuration input: {str(e)}") from None
import json

def load(text):
    """
    Parses the text as JSON and returns the mapping it contains.
    Raises ValueError on malformed input.
    """
    try:
        # Using a limit on input size to mitigate DoS (unbounded target string)
        # In a real scenario, the limit would be defined by system constraints.
        # Here we ensure the input is treated as a string and parsed.
        if not isinstance(text, (str, bytes)):
            raise ValueError("Input must be a string or bytes")
        
        # Limit input length to prevent memory exhaustion DoS
        if len(text) > 10_000_000: 
            raise ValueError("Input text too large")

        data = json.loads(text)
        
        if not isinstance(data, dict):
            raise ValueError("JSON must contain a mapping (object)")
            
        return data
    except (json.JSONDecodeError, TypeError) as e:
        # Generalizing the error to avoid Information Disclosure 
        # of internal parser state or allow-list contents.
        raise ValueError("Malformed configuration input") from None
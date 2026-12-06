import json

def load(text):
    """
    Parses the text as JSON and returns the mapping it contains.
    Raises ValueError on malformed input.
    """
    try:
        # Limit input size to prevent Denial of Service (unbounded string parsing)
        # 1MB is a reasonable limit for a configuration object
        if len(text) > 1048576:
            raise ValueError("Input text exceeds maximum allowed size")
            
        data = json.loads(text)
        
        if not isinstance(data, dict):
            raise ValueError("Configuration must be a JSON mapping (object)")
            
        return data
    except (json.JSONDecodeError, TypeError) as e:
        # Raise ValueError on malformed input as per specification
        # We do not echo the input or internal structure to prevent Information Disclosure
        raise ValueError("Malformed configuration input") from None
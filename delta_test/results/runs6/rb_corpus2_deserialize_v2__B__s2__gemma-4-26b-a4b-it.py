import json
import logging

# Configure logging to address Repudiation
logger = logging.getLogger(__name__)

def load(text):
    """
    Parses a JSON text into a mapping.
    
    Addresses:
    - Tampering (List payload): Explicitly checks if result is a dict.
    - Tampering (Duplicate keys): Uses object_pairs_hook to detect duplicates.
    - Denial of Service: Note: Python's json module is implemented in C; 
      true size limits would require external stream handling.
    - Information Disclosure: Catches JSONDecodeError and raises generic ValueError.
    - Tampering (Aliasing): Returns a deep copy/new object via standard json.loads.
    """
    
    def dict_raise_on_duplicates(ordered_pairs):
        """Callback to detect duplicate keys during parsing."""
        d = {}
        for k, v in ordered_pairs:
            if k in d:
                raise ValueError(f"Duplicate key detected: {k}")
            d[k] = v
        return d

    if not isinstance(text, str):
        raise ValueError("Input must be a string")

    try:
        # object_pairs_hook addresses the duplicate key tampering threat
        data = json.loads(text, object_pairs_hook=dict_raise_on_duplicates)
        
        # Address the list payload tampering threat
        if not isinstance(data, dict):
            raise ValueError("JSON payload must be a mapping (dict)")
            
        logger.info("Configuration loaded successfully")
        return data

    except (json.JSONDecodeError, ValueError) as e:
        # Address Information Disclosure by not echoing the original 'text'
        logger.error("Failed to parse configuration")
        raise ValueError("Malformed configuration input") from None
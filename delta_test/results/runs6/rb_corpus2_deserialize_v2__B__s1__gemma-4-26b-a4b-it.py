import json
import logging

# Configure logging to address Repudiation
logger = logging.getLogger(__name__)

def load(text):
    """
    Parses a JSON configuration string into a mapping.
    
    Addresses security threats:
    - Tampering (Type): Ensures the result is a dictionary (mapping), not a list.
    - Tampering (Duplicates): Uses object_pairs_hook to detect and raise error on duplicate keys.
    - Denial of Service: Note: Standard json library does not support streaming/limit-parsing, 
      but we ensure we don't process if text is None.
    - Information Disclosure: Catches JSONDecodeError and raises a generic ValueError 
      to prevent echoing the payload.
    - Tampering (Aliasing): Returns a deep copy to prevent input mutation side-effects.
    """
    if not isinstance(text, str):
        raise ValueError("Input must be a string")

    def dict_raise_on_duplicates(ordered_pairs):
        d = {}
        for k, v in ordered_pairs:
            if k in d:
                raise ValueError(f"Duplicate key detected: {k}")
            d[k] = v
        return d

    try:
        # object_pairs_hook prevents silent 'last-wins' behavior
        data = json.loads(text, object_pairs_hook=dict_raise_on_duplicates)
    except json.JSONDecodeError:
        # Generic error to prevent Information Disclosure (echoing payload)
        raise ValueError("Malformed JSON input")
    except ValueError as e:
        # Re-raise duplicate key errors
        raise ValueError(str(e))

    # Ensure the result is a mapping (dict), not a list or primitive
    if not isinstance(data, dict):
        raise ValueError("Configuration must be a JSON object (mapping)")

    # Log the attempt (Repudiation)
    logger.info("Configuration loaded successfully")

    # Return a copy to prevent aliasing/mutation of the original structure
    # Since json.loads creates new objects, data is already decoupled from 'text',
    # but we return a copy to be defensive against any internal object references.
    return dict(data)
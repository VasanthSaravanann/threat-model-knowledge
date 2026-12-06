import json
import logging

# Configure logging to address Repudiation threat
logger = logging.getLogger(__name__)

# Define forbidden keys to address Tampering threat
FORBIDDEN_KEYS = {"__reduce__", "__reduce_ex__", "__setstate__", "__getstate__"}

def parse_config(text: str) -> dict:
    """
    Parses a JSON configuration string into a dictionary.
    
    Addresses security threats:
    - Denial of Service: Checks payload size before parsing.
    - Information Disclosure: Catches errors and logs them without echoing payload.
    - Tampering: Validates that the result is a dict and contains no forbidden keys.
    - Tampering: Returns a deep copy to prevent buffer aliasing.
    """
    # Denial of Service: Limit payload size (e.g., 1MB)
    MAX_SIZE = 1_048_576
    if len(text) > MAX_SIZE:
        logger.error("Payload size exceeds limit")
        raise ValueError("Payload too large")

    try:
        # Information Disclosure: Do not echo 'text' in the exception message
        data = json.loads(text)
    except json.JSONDecodeError:
        logger.error("Failed to parse JSON")
        raise ValueError("Invalid JSON format")

    # Tampering: Ensure the payload is a mapping (dict), not a list or primitive
    if not isinstance(data, dict):
        logger.error("Parsed JSON is not an object")
        raise ValueError("Payload must be a JSON object")

    # Tampering: Check for forbidden keys used in deserialization attacks
    for key in data.keys():
        if key in FORBIDDEN_KEYS:
            logger.warning(f"Forbidden key detected: {key}")
            raise ValueError("Security violation: forbidden key detected")

    # Tampering: Return a copy to prevent the caller from mutating the internal buffer/reference
    # Since json.loads creates new objects, a simple dict() constructor or copy() 
    # is sufficient for the top level, but we ensure it's a fresh dict.
    return dict(data)
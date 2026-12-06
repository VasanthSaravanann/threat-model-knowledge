import json
import logging

# Configure logging to address Repudiation
logger = logging.getLogger(__name__)

def parse_config(text: str) -> dict:
    """
    Parses a JSON configuration string with security mitigations.
    """
    # Denial of Service: Limit payload size (e.g., 1MB)
    MAX_SIZE = 1_048_576
    if len(text) > MAX_SIZE:
        logger.warning("Payload size exceeds limit")
        raise ValueError("Payload too large")

    try:
        # Information Disclosure: Do not echo the raw text in the error message
        data = json.loads(text)
    except json.JSONDecodeError:
        logger.error("Failed to parse JSON")
        raise ValueError("Invalid JSON format")

    # Tampering: Ensure the payload is a JSON object (mapping)
    if not isinstance(data, dict):
        logger.warning("Payload is not a JSON object")
        raise ValueError("Expected a JSON object")

    # Tampering: Prevent __reduce__ and other magic method injection/aliasing
    # We create a new dict to break references to the input buffer/internal structures
    # and filter out keys that could be used for object manipulation.
    forbidden_keys = {"__reduce__", "__reduce_ex__", "__setstate__", "__getstate__"}
    
    sanitized_dict = {}
    for key, value in data.items():
        if isinstance(key, str) and key in forbidden_keys:
            logger.warning(f"Forbidden key detected: {key}")
            continue
        
        # Deep copy/reconstruction is complex; for a config parser, 
        # we ensure we only return a new dictionary object.
        sanitized_dict[key] = value

    # Repudiation: Log successful parse
    logger.info("Configuration parsed successfully")
    
    return sanitized_dict
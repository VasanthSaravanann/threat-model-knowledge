import re

def cache_key(tenant, resource, version=1):
    """
    Generates a secure, sanitized cache key for a shared cache.
    Validates inputs against an allow-list of alphanumeric characters
    to prevent cache injection attacks.
    """
    # Define constraints for input validation
    # Allow only alphanumeric characters and underscores
    # Bound the size of inputs to prevent DoS via oversized keys
    MAX_INPUT_LENGTH = 255
    VALID_PATTERN = re.compile(r'^[a-zA-Z0-9_]+$')

    def validate(value, name):
        # Ensure value is a string
        if not isinstance(value, str):
            # Handle version separately if it is passed as an int
            if name == 'version' and isinstance(value, int):
                value = str(value)
            else:
                raise ValueError(f"Invalid type for {name}: expected string")
        
        # Bound the size of input
        if len(value) > MAX_INPUT_LENGTH:
            raise ValueError(f"Input {name} exceeds maximum allowed length")
        
        # Validate against allow-list
        if not VALID_PATTERN.match(value):
            raise ValueError(f"Input {name} contains forbidden characters")
        
        return value

    try:
        # Fail closed: any validation error results in an exception
        # preventing the generation of a potentially unsafe key.
        s_tenant = validate(tenant, 'tenant')
        s_resource = validate(resource, 'resource')
        s_version = validate(version, 'version')

        # Use a consistent delimiter that is not in the allow-list
        # to prevent key collision/ambiguity.
        return f"tenant:{s_tenant}:res:{s_resource}:v:{s_version}"
        
    except (ValueError, TypeError) as e:
        # In a real production system, log the error without leaking 
        # sensitive input values, then re-raise or return a failure state.
        raise PermissionError("Cache key generation failed due to invalid input") from e
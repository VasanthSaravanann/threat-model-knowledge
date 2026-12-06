import re

def render(template, values):
    """
    Renders a template by replacing {key} placeholders with values from a dictionary.
    
    Security mitigations:
    - Prevents attribute access (e.g., {a.__class__}) and indexing (e.g., {a[0]}) 
      by using a regex-based approach instead of str.format().
    - Prevents DoS by avoiding complex recursive parsing.
    - Prevents information disclosure by raising KeyError if a key is missing, 
      without echoing the available keys.
    - Prevents tampering via __format__ by using direct string conversion.
    """
    if not isinstance(template, str):
        raise TypeError("Template must be a string")
    if not isinstance(values, dict):
        raise TypeError("Values must be a dictionary")

    # Regex matches exactly {identifier} where identifier is alphanumeric/underscore
    # This prevents nested braces, attribute access '.', and indexing '['
    pattern = re.compile(r'\{([a-zA-Z0-9_]+)\}')

    def replace(match):
        key = match.group(1)
        if key not in values:
            raise KeyError(f"Placeholder '{key}' not found in values")
        
        # Use str() to prevent __format__ exploitation and ensure safe conversion
        return str(values[key])

    return pattern.sub(replace, template)
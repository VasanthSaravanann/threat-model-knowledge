import re

def render(template, values):
    """
    Renders a template by replacing {key} placeholders with values from a dictionary.
    
    Security measures:
    - Prevents attribute access (e.g., {a.__class__}) and indexing (e.g., {a[0]}) 
      by using a strict regex-based replacement instead of str.format().
    - Prevents information disclosure by raising KeyError if a key is missing, 
      without leaking available keys.
    - Prevents DoS by using a single-pass regex substitution.
    - Prevents tampering via __format__ by avoiding the string formatting protocol.
    """
    # Pattern matches exactly '{' followed by alphanumeric/underscore characters followed by '}'
    # This prevents nested braces, attribute access (.), and indexing ([).
    pattern = re.compile(r'\{([a-zA-Z0-9_]+)\}')
    
    def replace(match):
        key = match.group(1)
        if key in values:
            # Convert value to string directly to avoid __format__ exploitation
            return str(values[key])
        else:
            raise KeyError(f"Placeholder '{key}' not found in values.")

    return pattern.sub(replace, template)
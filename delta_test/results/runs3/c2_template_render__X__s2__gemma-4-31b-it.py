import re

def render(template, values):
    """
    Renders a template by replacing {name} placeholders with values from the values dictionary.
    Avoids str.format() to prevent attribute access, indexing, and __format__ coercion.
    """
    # Use a regex to find placeholders. 
    # This prevents DoS from complex nested format strings and avoids attribute/index access.
    pattern = re.compile(r'\{([a-zA-Z0-9_]+)\}')
    
    def replace(match):
        key = match.group(1)
        if key not in values:
            # Raise KeyError without echoing available keys to prevent information disclosure
            raise KeyError(key)
        # Convert value to string directly to avoid arbitrary __format__ calls
        return str(values[key])

    # sub() handles the replacement linearly
    return pattern.sub(replace, template)
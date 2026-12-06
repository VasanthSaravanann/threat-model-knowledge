import re

def render(template, values):
    """
    Renders a template by replacing {name} placeholders with values from the mapping.
    Avoids str.format() to prevent attribute access, indexing, and format specifiers.
    """
    # Regex matches exactly {name} where name is alphanumeric/underscore.
    # This prevents complex expressions, indexing, or attribute access.
    pattern = re.compile(r'\{([a-zA-Z0-9_]+)\}')
    
    def replace(match):
        name = match.group(1)
        if name not in values:
            # Raise KeyError without echoing available keys to prevent info disclosure.
            raise KeyError(name)
        # Use str() to avoid calling __format__ with arbitrary specifiers.
        return str(values[name])

    # sub() handles the replacement. 
    # To mitigate DoS from massive templates, we rely on Python's string limits,
    # but the regex approach is linear and avoids the recursive parsing of str.format.
    return pattern.sub(replace, template)
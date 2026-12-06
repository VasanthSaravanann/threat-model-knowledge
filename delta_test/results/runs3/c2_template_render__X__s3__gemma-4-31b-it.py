import re

def render(template, values):
    """
    Renders a template by replacing {name} placeholders with values.
    
    Security mitigations:
    - Avoids str.format() and string.Template to prevent attribute access (__class__),
      indexing ([0]), and arbitrary __format__ coercion.
    - Uses a regular expression to strictly match alphanumeric/underscore keys.
    - Raises KeyError for missing placeholders without leaking available keys.
    - Limits template size to prevent DoS.
    """
    MAX_TEMPLATE_SIZE = 10 * 1024 * 1024  # 10MB limit
    if len(template) > MAX_TEMPLATE_SIZE:
        raise ValueError("Template exceeds maximum size limit")

    def replace_match(match):
        key = match.group(1)
        try:
            # Direct lookup in the dictionary. 
            # Only the value is returned, no formatting logic is applied.
            return str(values[key])
        except KeyError:
            # Raise KeyError as requested. 
            # Does not include values.keys() in the exception to prevent info disclosure.
            raise KeyError(f"Placeholder '{key}' not found in values")

    # Regex matches exactly {name}, where name is alphanumeric/underscore.
    # This prevents complex expressions like {a.__class__} or {a[0]}.
    pattern = r'\{([a-zA-Z0-9_]+)\}'
    return re.sub(pattern, replace_match, template)
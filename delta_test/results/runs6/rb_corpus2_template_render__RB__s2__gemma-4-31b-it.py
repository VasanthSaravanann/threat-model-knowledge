import re

def render(template, values):
    """
    Renders a template by replacing {name} placeholders with values from the values dictionary.
    """
    if not isinstance(template, str):
        raise TypeError("Template must be a string")
    if not isinstance(values, dict):
        raise TypeError("Values must be a dictionary")

    # Limit template size to prevent memory exhaustion (DoS)
    # 1MB is a reasonable upper bound for a message template
    if len(template) > 1048576:
        raise ValueError("Template exceeds maximum allowed size")

    # Regex to find placeholders in the format {name}
    # This ensures we treat the template as data and not as executable code
    pattern = re.compile(r'\{([a-zA-Z0-9_]+)\}')

    def replace_match(match):
        key = match.group(1)
        if key not in values:
            raise KeyError(f"Placeholder {key} has no value")
        
        # Convert value to string explicitly to treat as literal
        # This prevents object-based injection or unexpected behavior
        val = str(values[key])
        
        # Prevent memory explosion from extremely large replacement values
        if len(val) > 1048576:
            raise ValueError(f"Value for {key} exceeds maximum allowed size")
            
        return val

    # sub() processes the string in a single pass, ensuring deterministic 
    # time complexity relative to the input size and number of matches.
    return pattern.sub(replace_match, template)
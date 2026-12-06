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
    # 1MB limit is a reasonable default for a template string
    if len(template) > 1048576:
        raise MemoryError("Template exceeds maximum allowed size")

    # Regex to find all {name} patterns
    # This ensures we treat the template as data, not as a format string or code
    pattern = re.compile(r'\{([a-zA-Z_][a-zA-Z0-9_]*)\}')
    
    def replace(match):
        name = match.group(1)
        if name not in values:
            raise KeyError(f"Placeholder '{name}' has no value")
        
        # Convert value to string explicitly to treat it as a literal
        # This prevents injection attacks and ensures deterministic processing
        return str(values[name])

    # sub() processes the string in a single pass, maintaining deterministic 
    # time complexity relative to the number of matches and template length.
    result = pattern.sub(replace, template)
    
    # Final sanity check on output size to prevent memory explosion 
    # if values are extremely large.
    if len(result) > 10485760: # 10MB limit for rendered output
        raise MemoryError("Rendered output exceeds maximum allowed size")
        
    return result
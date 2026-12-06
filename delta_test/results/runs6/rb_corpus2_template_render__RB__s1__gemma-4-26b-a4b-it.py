import re

def render(template, values):
    """
    Renders a template by replacing {name} placeholders with values from a dictionary.
    
    Security features:
    - Uses regex-based substitution instead of eval() or string.format() to prevent code execution.
    - Only processes keys explicitly provided in the values dictionary to prevent environment access.
    - Converts all values to strings to prevent injection.
    - Limits replacement iterations to prevent DoS via recursive patterns.
    """
    if not isinstance(template, str):
        raise TypeError("Template must be a string")
    if not isinstance(values, dict):
        raise TypeError("Values must be a dictionary")

    # Regex to find {key} patterns. 
    # We use a non-greedy match to ensure we don't capture across multiple placeholders.
    pattern = re.compile(r'\{([a-zA-Z0-9_]+)\}')

    def replace_func(match):
        key = match.group(1)
        if key not in values:
            raise KeyError(f"Placeholder '{key}' not found in values")
        
        # Ensure value is treated as a literal string to prevent injection/type confusion
        val = str(values[key])
        
        # Basic complexity check: prevent extremely large string expansions 
        # that could lead to memory exhaustion.
        if len(val) > 10**6:  # 1MB limit per placeholder for safety
            raise ValueError("Replacement value exceeds safety limit")
            
        return val

    # sub() performs a single pass over the string, ensuring deterministic 
    # execution time relative to template length and preventing recursive injection.
    result = pattern.sub(replace_func, template)
    
    # Final safety check on total output size to prevent memory exhaustion
    if len(result) > 10**7: # 10MB total limit
        raise ValueError("Resulting string exceeds safety limit")
        
    return result
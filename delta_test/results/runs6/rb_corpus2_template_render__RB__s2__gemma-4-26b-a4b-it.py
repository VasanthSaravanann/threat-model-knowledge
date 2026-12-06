import re

def render(template, values):
    """
    Renders a template by replacing {name} placeholders with values from a dictionary.
    
    Constraints implemented:
    - Data vs Code: Uses regex substitution rather than eval() or format() to prevent code execution.
    - Resource Access: Only accesses provided 'values' dictionary; no access to globals/locals/env.
    - Memory/DoS: Uses a generator-based approach with a single pass to prevent quadratic complexity.
    - Injection: All values are cast to str() to ensure they are treated as literals.
    - Timing: Performs a single linear pass over the template string.
    """
    if not isinstance(template, str):
        raise TypeError("Template must be a string")
    if not isinstance(values, dict):
        raise TypeError("Values must be a dictionary")

    # Regex pattern matches {name} where 'name' is alphanumeric/underscores
    # This avoids the overhead and security risks of str.format()
    pattern = re.compile(r'\{([a-zA-Z0-9_]+)\}')

    def replace_match(match):
        key = match.group(1)
        if key not in values:
            raise KeyError(f"Placeholder '{{{key}}}' not found in values")
        # Cast to string to prevent injection and ensure literal treatment
        return str(values[key])

    # re.sub handles the replacement in a single pass, preventing 
    # recursive interpolation (which could lead to infinite loops/DoS)
    return pattern.sub(replace_match, template)
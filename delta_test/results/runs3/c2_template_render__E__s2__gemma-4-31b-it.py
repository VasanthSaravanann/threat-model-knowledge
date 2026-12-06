import re

def render(template, values):
    """
    Replaces placeholders in the format {name} with corresponding values from the values dictionary.
    Raises KeyError if a placeholder is not found in the values dictionary.
    """
    if not isinstance(template, str):
        raise TypeError("Template must be a string")
    if not isinstance(values, dict):
        raise TypeError("Values must be a dictionary")

    def replace_match(match):
        name = match.group(1)
        if name not in values:
            raise KeyError(f"Placeholder '{name}' has no value")
        return str(values[name])

    # Regex matches {name} where name is alphanumeric/underscore
    # Using a non-greedy match inside curly braces
    return re.sub(r'\{([^}]+)\}', replace_match, template)
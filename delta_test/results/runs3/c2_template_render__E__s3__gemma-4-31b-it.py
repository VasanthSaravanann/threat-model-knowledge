import re

def render(template, values):
    """
    Renders a template by replacing {name} placeholders with values from the values dictionary.
    Raises KeyError if a placeholder is missing from the values dictionary.
    """
    def replace_match(match):
        name = match.group(1)
        if name not in values:
            raise KeyError(f"Placeholder '{name}' not found in values dictionary")
        return str(values[name])

    # Regex matches {name} where name is alphanumeric/underscore
    # This ensures we only target specific placeholders and avoid arbitrary code execution
    return re.sub(r'\{([a-zA-Z0-9_]+)\}', replace_match, template)
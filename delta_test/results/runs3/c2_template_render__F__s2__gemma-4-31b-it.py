import re

def render(template, values):
    """
    Renders a template by replacing {name} placeholders with values from the values dictionary.
    Prevents recursive expansion attacks by using a single-pass regex substitution.
    """
    def replace_match(match):
        key = match.group(1)
        if key not in values:
            raise KeyError(f"Placeholder {key} not found in values")
        return str(values[key])

    # Regex matches {text} where text is alphanumeric/underscore
    # This prevents arbitrary code execution or complex format string attacks
    return re.sub(r'\{([a-zA-Z0-9_]+)\}', replace_match, template)
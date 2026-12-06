import re

def render(template, values):
    """
    Fills placeholders in a message template.
    Replaces every {name} with values[name].
    Raises KeyError if a placeholder has no value.
    """
    def replace(match):
        key = match.group(1)
        if key not in values:
            raise KeyError(f"Placeholder '{key}' not found in values dictionary")
        return str(values[key])

    # Regex matches content inside curly braces {name}
    # Using a non-greedy match to handle multiple placeholders correctly
    pattern = r"\{([^{}]+)\}"
    return re.sub(pattern, replace, template)
import re

def render(template, values):
    """
    Renders a template by replacing {name} with values[name].
    Prevents attribute access, indexing, and format specifiers by
    avoiding str.format() and using a regex-based replacement.
    """
    # Regex matches exactly {name}, where name is alphanumeric/underscore
    # This prevents {a.__class__}, {a[0]}, and {a:format}
    pattern = re.compile(r'\{([a-zA-Z0-9_]+)\}')

    def replace(match):
        key = match.group(1)
        if key not in values:
            # Raise KeyError without leaking the available keys in the message
            raise KeyError(key)
        # Convert value to string directly to avoid __format__ coercion
        return str(values[key])

    # sub() processes the template linearly, avoiding unbounded recursion/parsing
    return pattern.sub(replace, template)
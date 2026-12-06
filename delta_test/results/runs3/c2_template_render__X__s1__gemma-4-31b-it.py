import re

def render(template, values):
    """
    Renders a template by replacing {name} placeholders with values from the mapping.
    Avoids str.format() to prevent attribute access, indexing, and format specifiers.
    """
    # Regex matches exactly {name} where name is alphanumeric/underscore.
    # This prevents {a.__class__}, {a[0]}, and {a:format} attacks.
    pattern = re.compile(r'\{([a-zA-Z0-9_]+)\}')

    def replace(match):
        key = match.group(1)
        try:
            # Direct lookup ensures no attribute/index resolution.
            # Only the value's __str__ is used via the join/concatenation.
            return str(values[key])
        except KeyError:
            # Raise KeyError without leaking available keys in the message.
            raise KeyError(key)

    # sub() handles the replacement. 
    # Note: Python's re.sub has a limit on the number of replacements 
    # but is generally safe from the specific DoS of complex format strings.
    return pattern.sub(replace, template)
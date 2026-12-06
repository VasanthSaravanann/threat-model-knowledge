import string

def render(template, values):
    """
    Renders a template string by replacing placeholders in the format {name}
    with corresponding values from the values dictionary.
    Raises KeyError if a placeholder is missing from the values dictionary.
    """
    class SafeFormatter(string.Formatter):
        def get_value(self, key, args, kwargs):
            if key not in kwargs:
                raise KeyError(key)
            return kwargs[key]

    formatter = SafeFormatter()
    return formatter.format(template, **values)
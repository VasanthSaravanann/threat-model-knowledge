import string

TEMPLATE_LIMIT = 1000000  # Defined limit for template length

def render(template, values):
    if len(template) > TEMPLATE_LIMIT:
        raise ValueError("Template exceeds length limit")

    class SafeFormatter(string.Formatter):
        def get_value(self, key, args, kwargs):
            if isinstance(key, str):
                # The spec requires refusing attributes (.attr) and indexes ([idx])
                # string.Formatter.format_field handles the value, but 
                # get_field handles the parsing. We override get_value to 
                # ensure we only perform a simple dictionary lookup.
                try:
                    return kwargs[key]
                except KeyError:
                    raise KeyError(key)
            return super().get_value(key, args, kwargs)

        def get_field(self, field_name, args, kwargs):
            # Refuse placeholders that contain dots (attributes) or brackets (indexes)
            if '.' in field_name or '[' in field_name:
                raise ValueError("Attributes and indexing are not allowed in placeholders")
            return super().get_field(field_name, args, kwargs)

    return SafeFormatter().format(template, **values)
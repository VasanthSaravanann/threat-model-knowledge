import re
PAT = re.compile(r"\{([^{}]*)\}")
def render(template, values):
    if len(template) > 500:
        raise ValueError("template too long")
    for m in PAT.finditer(template):
        key = m.group(1)
        if "." in key or "[" in key or not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", key):
            raise ValueError("illegal placeholder")
    def sub(m):
        k = m.group(1)
        if k not in values:
            raise KeyError(k)
        return str(values[k])
    return PAT.sub(sub, template)

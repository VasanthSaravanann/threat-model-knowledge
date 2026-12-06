import re
PAT = re.compile(r"\{([^{}]*)\}")
def render(template, values):
    if len(template) > 500:
        raise ValueError("template too long")
    for m in PAT.finditer(template):
        if "[" in m.group(1):
            raise ValueError("indexing not allowed")
    return template.format(**values)

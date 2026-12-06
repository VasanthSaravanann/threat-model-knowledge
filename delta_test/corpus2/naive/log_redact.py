import re
PATTERNS = [re.compile(r"(password=)([^\s]+)"), re.compile(r"(token=)([^\s]+)"),
            re.compile(r"(Authorization: Bearer )([^\s]+)")]
def redact(line):
    for p in PATTERNS:
        line = p.sub(lambda m: m.group(1)+"***", line, count=1)
    return line

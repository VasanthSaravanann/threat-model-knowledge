LIMIT = 100_000
MAXF = 100
def _cell(c):
    c = c.strip()
    if c[:1] in ("=", "+", "-", "@"):
        return "'" + c
    return c
def parse(text):
    if not isinstance(text, str) or not text.strip():
        raise ValueError("empty input")
    if len(text) > LIMIT:
        raise ValueError("too large")
    rows = []
    for line in text.splitlines():
        parts = line.split(",")
        if len(parts) > MAXF:
            raise ValueError("too many fields")
        rows.append([_cell(p) for p in parts])
    return rows

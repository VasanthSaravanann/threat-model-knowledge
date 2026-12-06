BAD = set(";|&`$()<>")
def parse(expr):
    if not isinstance(expr, str) or any(c in BAD for c in expr):
        raise ValueError("illegal characters")
    parts = expr.split()
    if len(parts) != 5:
        raise ValueError("five fields required")
    return parts

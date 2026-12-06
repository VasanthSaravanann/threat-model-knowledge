BAD = set(";|&`$()<>")
def parse(expr):
    if not isinstance(expr,str): raise ValueError("bad")
    parts = expr.split()
    if len(parts) != 5: raise ValueError("five fields required")
    return parts

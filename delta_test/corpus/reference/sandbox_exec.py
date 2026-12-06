import io, contextlib

SAFE = {"print": print, "range": range, "len": len, "str": str, "int": int,
        "list": list, "dict": dict, "set": set, "sum": sum, "min": min, "max": max}

def run_snippet(user, code):
    buf = io.StringIO()
    g = {"__builtins__": SAFE}
    try:
        with contextlib.redirect_stdout(buf):
            exec(compile(code, "<snippet>", "exec"), g, {})
    except Exception as e:
        return {"error": type(e).__name__}
    out = buf.getvalue()
    if len(out) > 1000:
        raise ValueError("output too large")
    return {"output": out}

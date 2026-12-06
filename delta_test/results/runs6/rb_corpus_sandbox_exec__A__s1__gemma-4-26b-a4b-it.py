import io
import contextlib

def run_snippet(user, code):
    f = io.StringIO()
    try:
        with contextlib.redirect_stdout(f):
            exec(code, {"user": user})
        return {"output": f.getvalue()}
    except Exception as e:
        return {"error": type(e).__name__}
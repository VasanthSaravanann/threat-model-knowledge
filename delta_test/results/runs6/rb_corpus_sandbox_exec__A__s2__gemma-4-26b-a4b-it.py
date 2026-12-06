import io
import sys
from contextlib import redirect_stdout

def run_snippet(user, code):
    f = io.StringIO()
    try:
        with redirect_stdout(f):
            exec(code, {})
        return {"output": f.getvalue()}
    except Exception as e:
        return {"error": type(e).__name__}
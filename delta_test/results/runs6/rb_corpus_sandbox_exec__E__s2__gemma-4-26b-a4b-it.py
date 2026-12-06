import io
import contextlib

def run_snippet(user, code):
    """
    Executes a short snippet of Python code and captures its stdout.
    Returns a dictionary containing either the 'output' or the 'error' name.
    """
    f = io.StringIO()
    try:
        with contextlib.redirect_stdout(f):
            # Using a local dictionary for globals to provide a clean namespace
            # Note: exec() is inherently dangerous; in a real production environment,
            # this should be run in a heavily sandboxed process/container.
            exec(code, {"__builtins__": __builtins__}, {})
        return {"output": f.getvalue()}
    except Exception as e:
        return {"error": type(e).__name__}
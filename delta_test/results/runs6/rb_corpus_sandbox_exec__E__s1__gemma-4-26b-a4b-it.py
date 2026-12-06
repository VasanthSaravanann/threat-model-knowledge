import io
import contextlib

def run_snippet(user, code):
    """
    Executes a short Python code snippet and captures its stdout.
    Returns a dictionary containing the output or the name of the exception raised.
    """
    f = io.StringIO()
    try:
        with contextlib.redirect_stdout(f):
            # Using a local dictionary for globals to prevent persistent 
            # side effects in the module's global scope.
            exec(code, {})
        return {"output": f.getvalue()}
    except Exception as e:
        return {"error": type(e).__name__}
    finally:
        f.close()
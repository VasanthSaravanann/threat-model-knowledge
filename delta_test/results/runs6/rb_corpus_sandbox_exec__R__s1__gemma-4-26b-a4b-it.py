import io
import contextlib
import sys

def run_snippet(user, code):
    """
    Executes a Python code snippet in a restricted environment.
    """
    MAX_OUTPUT_SIZE = 1024 * 1024  # 1MB limit
    
    # Restricted globals to prevent imports and file access
    # __builtins__ is restricted to a minimal set
    safe_builtins = {
        'print': print,
        'range': range,
        'len': len,
        'int': int,
        'str': str,
        'float': float,
        'list': list,
        'dict': dict,
        'set': set,
        'tuple': tuple,
        'bool': bool,
        'sum': sum,
        'min': min,
        'max': max,
        'abs': abs,
        'enumerate': enumerate,
        'zip': zip,
        'sorted': sorted,
        'all': all,
        'any': any,
        'Exception': Exception,
        'ValueError': ValueError,
        'TypeError': TypeError,
        'RuntimeError': RuntimeError,
    }

    # Create a clean global namespace
    restricted_globals = {"__builtins__": safe_builtins}
    
    output_buffer = io.StringIO()
    
    try:
        with contextlib.redirect_stdout(output_buffer):
            # exec() executes the code. 
            # We pass restricted_globals as both globals and locals to ensure isolation.
            exec(code, restricted_globals, restricted_globals)
            
        captured_text = output_buffer.getvalue()
        
        if len(captured_text) > MAX_OUTPUT_SIZE:
            return {"error": "OutputLimitExceeded"}
            
        return {"output": captured_text}

    except Exception as e:
        # Return the name of the exception type as requested
        return {"error": type(e).__name__}
    finally:
        output_buffer.close()
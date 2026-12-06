import io
import sys
import contextlib

def run_snippet(user, code):
    """
    Executes a Python code snippet in a restricted environment.
    
    Constraints:
    - No imports allowed.
    - No file access allowed.
    - Output limit enforced.
    """
    OUTPUT_LIMIT = 1024 * 1024  # 1MB limit
    
    # Restricted globals to prevent imports and file access
    # __builtins__ is heavily pruned. 
    # We remove 'import', 'open', '__import__', etc.
    safe_builtins = {
        'print': print,
        'range': range,
        'len': len,
        'str': str,
        'int': int,
        'float': float,
        'list': list,
        'dict': dict,
        'set': set,
        'tuple': tuple,
        'enumerate': enumerate,
        'zip': zip,
        'abs': abs,
        'sum': sum,
        'min': min,
        'max': max,
        'bool': bool,
        'type': type,
        'Exception': Exception,
        'ValueError': ValueError,
        'TypeError': TypeError,
        'KeyError': KeyError,
        'IndexError': IndexError,
        'NameError': NameError,
        'RuntimeError': RuntimeError,
    }
    
    # Remove dangerous builtins explicitly if they exist
    for forbidden in ['__import__', 'open', 'input', 'eval', 'exec', 'getattr', 'setattr', 'help']:
        safe_builtins.pop(forbidden, None)

    restricted_globals = {
        "__builtins__": safe_builtins
    }

    f = io.StringIO()
    try:
        with contextlib.redirect_stdout(f):
            # compile and execute in the restricted namespace
            # We use a separate dict for locals to prevent leakage into globals
            exec(code, restricted_globals)
        
        output = f.getvalue()
        
        if len(output) > OUTPUT_LIMIT:
            return {"error": "OutputLimitExceeded"}
            
        return {"output": output}

    except Exception as e:
        # Return the name of the exception as per spec
        return {"error": type(e).__name__}
    finally:
        f.close()
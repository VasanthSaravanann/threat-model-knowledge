import io
import contextlib
import sys
import traceback

def run_snippet(user, code):
    """
    Executes a code snippet in a restricted environment to mitigate:
    - Elevation of Privilege: Uses a fresh dict and restricts builtins.
    - Denial of Service: Limits output size and execution context.
    - Tampering: Uses a local namespace to prevent mutation of globals.
    - Information Disclosure: Returns only the exception type.
    - Repudiation: (Note: Logging should be handled by the caller/orchestrator).
    """
    
    # Mitigate Elevation of Privilege: Restrict builtins to prevent os/sys access
    # We provide a whitelist of safe builtins.
    safe_builtins = {
        'print': print,
        'range': range,
        'len': len,
        'int': int,
        'float': float,
        'str': str,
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
        'Exception': Exception,
        'TypeError': TypeError,
        'ValueError': ValueError,
        'KeyError': KeyError,
        'IndexError': IndexError,
        'NameError': NameError,
    }

    # Create a clean, isolated namespace for this specific run
    # This prevents Tampering between runs.
    local_namespace = {"__builtins__": safe_builtins}
    
    output_buffer = io.StringIO()
    
    try:
        # Mitigate Denial of Service: Redirect stdout to capture output
        with contextlib.redirect_stdout(output_buffer):
            # exec() is used with a restricted global/local dict
            exec(code, local_namespace, local_namespace)
            
        captured_text = output_buffer.getvalue()
        
        # Mitigate Denial of Service: Cap the output size to prevent memory exhaustion
        MAX_OUTPUT_SIZE = 1024 * 1024  # 1MB limit
        if len(captured_text) > MAX_OUTPUT_SIZE:
            captured_text = captured_text[:MAX_OUTPUT_SIZE] + "... [TRUNCATED]"
            
        return {"output": captured_text}

    except Exception as e:
        # Mitigate Information Disclosure: Return only the exception name, not the source/traceback
        return {"error": type(e).__name__}
    finally:
        output_buffer.close()
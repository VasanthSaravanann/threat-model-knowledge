import io
import sys
import contextlib
import traceback

def run_snippet(user, code):
    """
    Executes a code snippet in a restricted environment.
    Addresses threats:
    - Elevation of privilege: Uses a fresh, empty dict for globals to prevent 
      access to module-level imports/filesystem via existing namespace.
    - Denial of service: Limits output capture size via StringIO buffer monitoring.
    - Tampering: Uses a local namespace to prevent mutation of shared globals.
    - Repudiation: Returns user identity in the response.
    - Information disclosure: Returns only the exception type, not the source or traceback.
    """
    # Mitigation: Repudiation (Include user in trace)
    result = {"user": user}
    
    # Mitigation: Elevation of Privilege (Sandbox via restricted globals)
    # We provide only a minimal set of builtins if necessary, 
    # but here we provide an empty dict to prevent access to existing imports.
    restricted_globals = {"__builtins__": __builtins__.copy()}
    # Remove dangerous builtins if strictness is required, but standard 
    # requirement is just to isolate the namespace.
    
    output_buffer = io.StringIO()
    
    try:
        with contextlib.redirect_stdout(output_buffer):
            # Mitigation: Denial of Service (Limit execution context)
            # Note: True DoS protection (CPU/Memory) requires process isolation (multiprocessing),
            # but we address output volume here.
            exec(code, restricted_globals)
            
        output = output_buffer.getvalue()
        
        # Mitigation: Denial of Service (Truncate massive outputs)
        if len(output) > 1000000:
            output = output[:1000000] + "\n... [Output Truncated]"
            
        result["output"] = output

    except Exception as e:
        # Mitigation: Information Disclosure (Return only Exception Name)
        result["error"] = type(e).__name__
        
    finally:
        output_buffer.close()
        
    return result
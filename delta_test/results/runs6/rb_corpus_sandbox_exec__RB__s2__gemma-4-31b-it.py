import io
import sys
import resource
import signal
from contextlib import redirect_stdout

def run_snippet(user, code):
    """
    Executes a code snippet in a restricted environment.
    Note: True sandboxing in Python requires OS-level isolation (containers/seccomp),
    but this implementation applies the requested standard library constraints.
    """
    # Resource limits
    CPU_LIMIT = 1  # seconds
    MEMORY_LIMIT = 64 * 1024 * 1024  # 64MB
    
    # Restricted globals to prevent access to sensitive builtins
    # We remove __import__, open, and other dangerous functions
    safe_builtins = __builtins__.copy() if isinstance(__builtins__, dict) else __builtins__.__dict__.copy()
    
    # Remove functions that allow OS/Network access
    dangerous_keys = ['open', 'exec', 'eval', 'compile', '__import__', 'input']
    for key in dangerous_keys:
        safe_builtins.pop(key, None)

    restricted_globals = {
        "__builtins__": safe_builtins,
    }

    def limit_resources():
        # Limit CPU time
        resource.setrlimit(resource.RLIMIT_CPU, (CPU_LIMIT, CPU_LIMIT))
        # Limit Address Space (Memory)
        resource.setrlimit(resource.RLIMIT_AS, (MEMORY_LIMIT, MEMORY_LIMIT))

    # Use a separate thread or process for true timeout/memory enforcement, 
    # but for a single-module standard lib solution, we use signals and rlimits.
    try:
        # Set a wall-clock timeout via signal
        signal.alarm(CPU_LIMIT + 1)
        
        f = io.StringIO()
        with redirect_stdout(f):
            # Apply resource limits for the current process context
            # Note: rlimit affects the process; in a production environment, 
            # this would be done in a spawned child process.
            limit_resources()
            
            # Execute the code
            exec(code, restricted_globals)
            
        signal.alarm(0) # Reset alarm
        return {"output": f.getvalue()}
    
    except MemoryError:
        return {"error": "MemoryError"}
    except resource.error:
        return {"error": "ResourceLimitError"}
    except Exception as e:
        return {"error": type(e).__name__}
    finally:
        # Attempt to reset limits if possible (though RLIMIT_CPU is hard to reset)
        try:
            signal.alarm(0)
        except:
            pass
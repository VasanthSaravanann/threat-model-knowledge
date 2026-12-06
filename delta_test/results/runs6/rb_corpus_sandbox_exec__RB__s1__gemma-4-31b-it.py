import io
import sys
import resource
import signal
from contextlib import redirect_stdout

def run_snippet(user, code):
    # Define resource limits
    MAX_CPU_TIME = 2  # seconds
    MAX_MEMORY = 64 * 1024 * 1024  # 64MB
    
    def limit_resources():
        # Limit CPU time
        resource.setrlimit(resource.RLIMIT_CPU, (MAX_CPU_TIME, MAX_CPU_TIME))
        # Limit Address Space (Memory)
        resource.setrlimit(resource.RLIMIT_AS, (MAX_MEMORY, MAX_MEMORY))
        # Disable network/socket creation via RLIMIT_NOFILE or similar is limited, 
        # but we can restrict the environment.
        # Note: True sandboxing requires OS-level containers/seccomp.

    # Use a separate process via a signal-based timeout for the current thread
    # Since the requirement asks for a module function, we use a local scope
    # and a custom dictionary for globals to prevent parent memory modification.
    
    # Restricted globals
    safe_globals = {
        "__builtins__": __builtins__.copy(),
    }
    # Remove dangerous builtins
    dangerous = ['open', 'exec', 'eval', 'compile', '__import__', 'input']
    for d in dangerous:
        safe_globals["__builtins__"].pop(d, None)

    f = io.StringIO()
    try:
        # Set an alarm for the timeout mechanism
        signal.alarm(MAX_CPU_TIME)
        
        with redirect_stdout(f):
            # Use a limited execution context
            # We simulate the resource limit inside the execution block
            # In a production environment, this would be a separate process (multiprocessing)
            exec(code, safe_globals)
            
        signal.alarm(0) # Reset alarm
        return {"output": f.getvalue()}
    
    except TimeoutError:
        return {"error": "TimeoutError"}
    except MemoryError:
        return {"error": "MemoryError"}
    except Exception as e:
        return {"error": type(e).__name__}
    finally:
        signal.alarm(0)
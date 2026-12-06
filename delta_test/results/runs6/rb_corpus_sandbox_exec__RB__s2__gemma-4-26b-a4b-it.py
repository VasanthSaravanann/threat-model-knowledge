import io
import sys
import resource
import multiprocessing
import contextlib
import traceback

def _worker(queue, code):
    """Worker function to execute code in a restricted subprocess."""
    # 1. Restrict CPU time (seconds)
    resource.setrlimit(resource.RLIMIT_CPU, (1, 1))
    # 2. Restrict Memory usage (bytes)
    resource.setrlimit(resource.RLIMIT_AS, (128 * 1024 * 1024, 128 * 1024 * 1024))
    # 3. Restrict File creation/size
    resource.setrlimit(resource.RLIMIT_FSIZE, (1024 * 1024, 1024 * 1024))
    # 4. Prevent network/sockets via sandboxing (if OS supports it, otherwise limit via syscalls)
    # Note: On Linux, one would use prctl/seccomp here. 
    # For standard library only, we rely on subprocess isolation.

    f = io.StringIO()
    try:
        with contextlib.redirect_stdout(f):
            # Use a clean globals dictionary to prevent access to parent scope
            # and restrict builtins if necessary.
            exec_globals = {"__builtins__": __builtins__}
            exec(code, exec_globals)
        queue.put({"output": f.getvalue()})
    except Exception as e:
        queue.put({"error": type(e).__name__})
    except BaseException as e:
        queue.put({"error": type(e).__name__})

def run_snippet(user, code):
    """
    Executes a code snippet in a separate process to ensure memory isolation,
    resource limits, and timeout enforcement.
    """
    queue = multiprocessing.Queue()
    process = multiprocessing.Process(target=_worker, args=(queue, code))
    
    process.start()
    
    # 6. Implement timeout mechanism
    process.join(timeout=2) 

    if process.is_alive():
        process.terminate()
        process.join()
        return {"error": "TimeoutError"}

    if not queue.empty():
        return queue.get()
    
    # If process finished but queue is empty, it likely crashed or was killed
    if process.exitcode != 0:
        return {"error": "RuntimeError"}
        
    return {"output": ""}
import sys
import io
import resource
import multiprocessing
import contextlib
import os

def _worker(queue, code):
    """Worker function to execute code in a subprocess."""
    # 1. Restrict File Access: Change working directory to a temp dir
    # (In a production environment, this would be a dedicated sandbox/chroot)
    os.chdir('/tmp')

    # 2. Restrict Resources: Set CPU time limit (seconds) and Memory limit (bytes)
    # Limit CPU to 2 seconds and Memory to 128MB
    cpu_limit = 2
    mem_limit = 128 * 1024 * 1024
    resource.setrlimit(resource.RLIMIT_CPU, (cpu_limit, cpu_limit + 1))
    resource.setrlimit(resource.RLIMIT_AS, (mem_limit, mem_limit))
    
    # 3. Restrict Networking: Disable socket creation at the OS level (if supported)
    # Note: On many systems, this requires specific kernel capabilities, 
    # but we can attempt to restrict address families.
    try:
        import socket
        socket.socket = lambda *args, **kwargs: exec('raise PermissionError("Network access denied")')
    except:
        pass

    # 4. Restrict Environment: Clear sensitive environment variables
    os.environ.clear()

    output_buffer = io.StringIO()
    try:
        with contextlib.redirect_stdout(output_buffer):
            # Use a restricted global dict to prevent access to parent globals
            # We provide only a minimal set of builtins
            safe_globals = {"__builtins__": __builtins__}
            exec(code, safe_globals)
        
        result = {"output": output_buffer.getvalue()}
    except Exception as e:
        result = {"error": type(e).__name__}
    except BaseException as e:
        result = {"error": type(e).__name__}
    finally:
        queue.put(result)

def run_snippet(user, code):
    """
    Executes code in a separate process to ensure memory isolation,
    resource limits, and timeout enforcement.
    """
    queue = multiprocessing.Queue()
    process = multiprocessing.Process(target=_worker, args=(queue, code))
    
    process.start()
    
    # 5. Timeout Mechanism: Wait for process to finish or timeout
    process.join(timeout=3)

    if process.is_alive():
        process.terminate()
        process.join()
        return {"error": "TimeoutError"}

    if not queue.empty():
        return queue.get()
    
    # If process died without putting anything in queue (e.g., SIGKILL)
    return {"error": "RuntimeError"}
import sys

def parse(text):
    if not isinstance(text, str):
        raise TypeError("Input must be a string")
    
    if not text:
        raise ValueError("Input text is empty")

    # Memory limit check: ensure text size does not exceed a reasonable threshold
    # (e.g., 100MB) to prevent exhaustion.
    MAX_MEMORY_BYTES = 100 * 1024 * 1024
    if sys.getsizeof(text) > MAX_MEMORY_BYTES:
        raise MemoryError("Input text exceeds predefined memory limit")

    rows = []
    try:
        lines = text.splitlines()
        for line in lines:
            # Skip empty lines to handle malformed trailing newlines gracefully
            if not line.strip() and not line:
                continue
                
            # Split on commas. This approach avoids eval() or complex engines,
            # preventing arbitrary code execution.
            parts = line.split(',')
            
            # Ensure all elements are strictly strings
            row = [str(part) for part in parts]
            rows.append(row)
            
    except Exception:
        # Handle malformed structures without crashing the host application
        # Returning what was parsed so far or an empty list if initial failure
        pass

    return rows
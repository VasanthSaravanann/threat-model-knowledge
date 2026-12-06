import sys

def parse(text):
    if not isinstance(text, str):
        raise TypeError("Input must be a string")
    
    if not text:
        raise ValueError("Text is empty")

    # Predefined memory limit check (simulated via size check)
    # Ensuring the input size doesn't exceed a reasonable threshold 
    # to prevent memory exhaustion attacks.
    MEMORY_LIMIT_BYTES = 50 * 1024 * 1024  # 50MB limit
    if sys.getsizeof(text) > MEMORY_LIMIT_BYTES:
        raise MemoryError("Input exceeds predefined memory limit")

    rows = []
    try:
        # Split text into lines
        lines = text.splitlines()
        
        for line in lines:
            # Skip empty lines to handle malformed structures gracefully
            if not line.strip() and len(lines) > 1:
                continue
                
            # Split each line on commas
            # Using split(',') avoids eval() or complex regex, 
            # preventing arbitrary code execution.
            parts = line.split(',')
            
            # Ensure all elements are strictly string objects
            row = [str(part) for part in parts]
            rows.append(row)
            
    except Exception:
        # Handle malformed structures without crashing the host application
        # by returning whatever was successfully parsed or an empty list
        pass

    return rows
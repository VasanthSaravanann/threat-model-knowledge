import sys

def parse(text):
    if not isinstance(text, str):
        raise ValueError("Input must be a string")
    
    if not text:
        raise ValueError("Input text is empty")

    # Memory limit check (approximate)
    # Using a limit of 100MB for the text itself to prevent exhaustion
    MEMORY_LIMIT_BYTES = 100 * 1024 * 1024
    if sys.getsizeof(text) > MEMORY_LIMIT_BYTES:
        raise ValueError("Input exceeds memory limit")

    rows = []
    
    try:
        # Split text into lines
        lines = text.splitlines()
        
        for line in lines:
            # Skip empty lines to handle malformed structures gracefully
            if not line.strip() and not line:
                continue
                
            # Split each line on commas
            # Using simple split to prevent arbitrary code execution (avoiding eval/exec)
            parts = line.split(',')
            
            # Ensure all returned data consists strictly of string objects
            # and handle potential malformed rows by stripping whitespace
            row = [str(part).strip() for part in parts]
            rows.append(row)
            
    except Exception:
        # Handle malformed structures without crashing the host application
        # Return what has been parsed so far or an empty list
        pass

    return rows
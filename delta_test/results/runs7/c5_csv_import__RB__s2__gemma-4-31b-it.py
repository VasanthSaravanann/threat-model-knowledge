import sys

def parse(text):
    # Validate input type
    if not isinstance(text, str):
        raise TypeError("Input must be a string")
    
    # Raise ValueError if text is empty
    if not text:
        raise ValueError("Input text is empty")

    # Memory limit check (Prevent processing excessively large strings)
    # Example limit: 100MB. sys.getsizeof provides a rough estimate.
    MAX_MEMORY_BYTES = 100 * 1024 * 1024 
    if sys.getsizeof(text) > MAX_MEMORY_BYTES:
        raise MemoryError("Input text exceeds the predefined memory limit")

    try:
        # Split text into lines
        lines = text.splitlines()
        
        result = []
        for line in lines:
            # Split each line on commas
            # Using split() instead of a complex parser prevents arbitrary code execution 
            # and ensures no external libraries or eval() are used.
            row = line.split(',')
            
            # Ensure all returned data consists strictly of string objects
            # and handle malformed structures by casting elements to string.
            sanitized_row = [str(cell) for cell in row]
            result.append(sanitized_row)
            
        return result

    except Exception as e:
        # Prevent crashing the host application by catching unexpected errors
        # during the parsing process.
        return []
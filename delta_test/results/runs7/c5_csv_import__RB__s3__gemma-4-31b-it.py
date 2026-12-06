import sys

def parse(text):
    # Validate input type
    if not isinstance(text, str):
        raise TypeError("Input must be a string")

    # Raise ValueError if text is empty
    if not text:
        raise ValueError("Input text is empty")

    # Predefined memory limit for the input string to prevent DoS (e.g., 100MB)
    MAX_MEMORY_LIMIT = 100 * 1024 * 1024 
    if sys.getsizeof(text) > MAX_MEMORY_LIMIT:
        raise MemoryError("Input text exceeds the predefined memory limit")

    # The parsing process uses basic string splitting, which does not execute code (no eval/exec)
    try:
        lines = text.splitlines()
        result = []
        for line in lines:
            # Split on commas and ensure every element is cast to string
            # This handles malformed structures by treating them as literal strings
            row = [str(cell) for cell in line.split(',')]
            result.append(row)
        return result
    except Exception as e:
        # Prevent crashing the host application by catching unexpected errors during split
        # though split() is generally safe.
        return []
import csv
import io

MAX_MEMORY_LIMIT = 10 * 1024 * 1024  # 10MB limit for input text

def parse(text):
    if not isinstance(text, str):
        raise TypeError("Input must be a string")
    
    if not text:
        raise ValueError("Input text is empty")
    
    if len(text.encode('utf-8')) > MAX_MEMORY_LIMIT:
        raise MemoryError("Input text exceeds the predefined memory limit")

    try:
        # Use csv module to handle malformed structures and prevent arbitrary code execution
        # io.StringIO provides a file-like interface for the csv reader
        stream = io.StringIO(text)
        reader = csv.reader(stream, delimiter=',', quoting=csv.QUOTE_MINIMAL)
        
        # Ensure all elements are strings and return as list of lists
        result = []
        for row in reader:
            # Convert every element to string explicitly to satisfy strict requirement
            result.append([str(cell) for cell in row])
            
        return result
    except Exception:
        # Handle malformed CSV structures without crashing the host application
        return []
import io
import csv

def parse(text):
    """
    Parses CSV text into a list of lists of strings.
    
    Mitigations:
    - Denial of Service: Limits total input size and number of rows/columns.
    - Tampering/Spoofing: Returns raw strings; does not evaluate data (no formula execution).
    """
    if not text:
        raise ValueError("Text is empty")

    # Limits to prevent DoS via memory exhaustion
    MAX_SIZE = 10 * 1024 * 1024  # 10MB limit
    MAX_ROWS = 100000
    MAX_COLS = 1000

    if len(text) > MAX_SIZE:
        raise ValueError("Input text exceeds maximum allowed size")

    result = []
    # Use io.StringIO to treat string as a file stream for the csv module
    stream = io.StringIO(text)
    
    # csv.reader handles standard CSV quoting/escaping to prevent injection tampering
    reader = csv.reader(stream)
    
    try:
        for row_idx, row in enumerate(reader):
            if row_idx >= MAX_ROWS:
                raise ValueError("Too many rows in input")
            
            if len(row) > MAX_COLS:
                raise ValueError("Too many columns in row")
            
            # Ensure all elements are strings (csv.reader does this by default)
            result.append(row)
            
    except csv.Error as e:
        raise ValueError(f"CSV parsing error: {e}")

    if not result:
        # Handle cases where text might be just whitespace/newlines
        raise ValueError("No data found in text")

    return result
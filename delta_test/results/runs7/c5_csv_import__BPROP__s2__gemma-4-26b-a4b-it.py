import io
import csv

def parse(text):
    """
    Parses CSV text into a list of lists of strings.
    Addresses security threats:
    - Spoofing/Tampering: Returns raw strings; does not evaluate formulas.
    - DoS: Implements limits on total input size, line count, and column count.
    """
    if not text:
        raise ValueError("Input text is empty")

    # Limit total input size to prevent memory exhaustion (DoS)
    # 10MB limit is a reasonable threshold for standard CSV parsing
    MAX_SIZE = 10 * 1024 * 1024 
    if len(text) > MAX_SIZE:
        raise ValueError("Input text exceeds maximum allowed size")

    # Limit number of rows and columns to prevent DoS/Tampering
    MAX_ROWS = 100000
    MAX_COLS = 1000

    result = []
    # Use io.StringIO to treat string as a file stream for memory efficiency
    stream = io.StringIO(text)
    reader = csv.reader(stream)

    try:
        for row_idx, row in enumerate(reader):
            if row_idx >= MAX_ROWS:
                raise ValueError("Exceeded maximum number of rows")
            
            if len(row) > MAX_COLS:
                raise ValueError("Exceeded maximum number of columns")
            
            # csv.reader returns strings, avoiding formula execution (Spoofing)
            result.append(row)
            
    except csv.Error as e:
        raise ValueError(f"CSV parsing error: {e}")

    if not result:
        raise ValueError("No data found in text")

    return result
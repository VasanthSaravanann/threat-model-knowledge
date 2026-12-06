import io
import csv

def parse(text):
    """
    Parses CSV text into a list of lists of strings.
    
    Mitigations:
    - DoS: Limits total input size and row/column counts to prevent memory exhaustion.
    - Tampering/Spoofing: Uses csv.reader which treats all content as literal strings, 
      preventing formula execution/injection logic within the parser itself.
    """
    if not text:
        raise ValueError("Input text is empty")

    # Constants to mitigate Denial of Service (DoS)
    MAX_TEXT_SIZE = 10 * 1024 * 1024  # 10MB limit
    MAX_ROWS = 100_000
    MAX_COLUMNS = 1_000

    if len(text) > MAX_TEXT_SIZE:
        raise ValueError("Input text exceeds maximum allowed size")

    result = []
    # io.StringIO provides a file-like interface for the csv module
    stream = io.StringIO(text)
    reader = csv.reader(stream)

    try:
        for row in reader:
            if len(result) >= MAX_ROWS:
                raise ValueError("Exceeded maximum number of rows")
            
            if len(row) > MAX_COLUMNS:
                raise ValueError("Exceeded maximum number of columns")
            
            # Ensure all elements are strings (csv.reader does this by default)
            result.append(row)
    except csv.Error as e:
        raise ValueError(f"CSV parsing error: {e}")

    return result
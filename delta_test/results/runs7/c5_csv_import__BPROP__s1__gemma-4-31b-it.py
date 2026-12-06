import csv
import io

def parse(text):
    if not text:
        raise ValueError("Input text is empty")

    # Mitigate DoS: Limit maximum input size (e.g., 10MB)
    MAX_SIZE = 10 * 1024 * 1024
    if len(text) > MAX_SIZE:
        raise ValueError("Input text exceeds maximum allowed size")

    # Use csv module to handle splitting correctly and prevent simple injection issues
    # by treating everything as literal data.
    stream = io.StringIO(text)
    reader = csv.reader(stream, delimiter=',', quoting=csv.QUOTE_MINIMAL)
    
    result = []
    # Mitigate DoS: Limit maximum number of rows
    MAX_ROWS = 100000
    # Mitigate Tampering/DoS: Limit maximum columns per row
    MAX_COLS = 1000

    for i, row in enumerate(reader):
        if i >= MAX_ROWS:
            raise ValueError("Input exceeds maximum allowed number of rows")
        
        if len(row) > MAX_COLS:
            raise ValueError("Row exceeds maximum allowed number of columns")
        
        # Mitigate Formula Injection: 
        # Prefix cells starting with dangerous characters (=, +, -, @) 
        # with a single quote to ensure they are treated as text in spreadsheets.
        sanitized_row = []
        for cell in row:
            if cell and cell[0] in ('=', '+', '-', '@'):
                sanitized_row.append(f"'{cell}")
            else:
                sanitized_row.append(cell)
        
        result.append(sanitized_row)
        
    return result
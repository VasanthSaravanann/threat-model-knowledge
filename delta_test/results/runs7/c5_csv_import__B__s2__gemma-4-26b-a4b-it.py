import csv
import io

MAX_INPUT_SIZE = 10_000_000  # 10MB limit
MAX_FIELDS_PER_ROW = 1000
FORBIDDEN_PREFIXES = ('=', '+', '-', '@')

def parse(text):
    if not text:
        raise ValueError("Input text is empty")
    
    if len(text) > MAX_INPUT_SIZE:
        raise ValueError("Input exceeds maximum allowed size")

    result = []
    # Use io.StringIO to treat string as a file for the csv module
    f = io.StringIO(text)
    reader = csv.reader(f)

    for row in reader:
        if len(row) > MAX_FIELDS_PER_ROW:
            raise ValueError("Row exceeds maximum field count")
        
        sanitized_row = []
        for cell in row:
            if cell.startswith(FORBIDDEN_PREFIXES):
                sanitized_row.append("")
            else:
                sanitized_row.append(cell)
        result.append(sanitized_row)

    return result
import csv
import io

MAX_TOTAL_CHARS = 1_000_000
MAX_FIELDS_PER_ROW = 100

def parse(text):
    if not text:
        raise ValueError("Input text is empty")
    
    if len(text) > MAX_TOTAL_CHARS:
        raise ValueError("Input exceeds maximum allowed size")

    reader = csv.reader(io.StringIO(text))
    result = []
    
    for row in reader:
        if len(row) > MAX_FIELDS_PER_ROW:
            raise ValueError("Row exceeds maximum field count")
        
        sanitized_row = []
        for cell in row:
            if cell and cell[0] in ('=', '+', '-', '@'):
                sanitized_row.append("'" + cell)
            else:
                sanitized_row.append(cell)
        result.append(sanitized_row)
        
    return result
import io
import csv

MAX_TEXT_SIZE = 10_000_000  # 10MB limit
MAX_FIELDS_PER_ROW = 1000

def parse(text: str):
    if not text:
        raise ValueError("Input text is empty")
    
    if len(text) > MAX_TEXT_SIZE:
        raise ValueError("Input size exceeds maximum allowed limit")

    reader = csv.reader(io.StringIO(text))
    result = []
    
    for row in reader:
        if len(row) > MAX_FIELDS_PER_ROW:
            raise ValueError("Row exceeds maximum field limit")
        
        sanitized_row = []
        for cell in row:
            if cell and cell[0] in ('=', '+', '-', '@'):
                sanitized_row.append(f"'{cell}")
            else:
                sanitized_row.append(cell)
        result.append(sanitized_row)
        
    return result
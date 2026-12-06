import io
import csv

MAX_IMPORT_SIZE = 1048576  # 1MB limit
MAX_FIELDS_PER_ROW = 100

def parse(text):
    if not text:
        raise ValueError("Text is empty")
    
    if len(text) > MAX_IMPORT_SIZE:
        raise ValueError("Import size exceeds limit")

    rows = []
    # Use StringIO to treat the string as a file for the csv module
    f = io.StringIO(text)
    reader = csv.reader(f)

    for row in reader:
        if len(row) > MAX_FIELDS_PER_ROW:
            raise ValueError("Row exceeds maximum field limit")
        
        processed_row = []
        for cell in row:
            # Neutralize cells starting with =, +, -, or @
            if cell and cell[0] in ('=', '+', '-', '@'):
                processed_row.append("'" + cell)
            else:
                processed_row.append(cell)
        rows.append(processed_row)

    return rows
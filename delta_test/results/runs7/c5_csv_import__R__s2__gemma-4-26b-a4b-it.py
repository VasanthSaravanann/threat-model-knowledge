import io
import csv

MAX_TEXT_SIZE = 10_000_000  # 10MB limit
MAX_FIELDS_PER_ROW = 1000

def parse(text):
    if not text:
        raise ValueError("Text is empty")
    
    if len(text) > MAX_TEXT_SIZE:
        raise ValueError("Import exceeds documented limit")

    results = []
    # Using io.StringIO to treat the string as a file for the csv module
    f = io.StringIO(text)
    reader = csv.reader(f)

    for row in reader:
        if not row:
            continue
            
        if len(row) > MAX_FIELDS_PER_ROW:
            raise ValueError("Row exceeds maximum number of fields")

        processed_row = []
        for field in row:
            # Neutralize cells beginning with =, +, -, or @
            if field and field[0] in ('=', '+', '-', '@'):
                processed_row.append("'" + field)
            else:
                processed_row.append(field)
        
        results.append(processed_row)

    return results
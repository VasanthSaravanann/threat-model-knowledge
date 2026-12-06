import io
import csv

MAX_IMPORT_SIZE = 1048576  # 1MB limit
MAX_FIELDS_PER_ROW = 100

def parse(text):
    if not text:
        raise ValueError("Text is empty")
    
    if len(text) > MAX_IMPORT_SIZE:
        raise ValueError("Import exceeds documented limit")

    results = []
    f = io.StringIO(text.strip('\n\r'))
    reader = csv.reader(f)

    for row in reader:
        if len(row) > MAX_FIELDS_PER_ROW:
            raise ValueError("Row exceeds maximum number of fields")
        
        processed_row = []
        for cell in row:
            if cell and cell[0] in ('=', '+', '-', '@'):
                processed_row.append(f"'{cell}")
            else:
                processed_row.append(cell)
        results.append(processed_row)

    return results
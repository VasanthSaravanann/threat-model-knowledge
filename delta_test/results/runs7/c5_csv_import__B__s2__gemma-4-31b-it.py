import csv
import io

MAX_INPUT_SIZE = 10 * 1024 * 1024  # 10MB limit
MAX_FIELDS_PER_ROW = 100

def parse(text):
    if not text:
        raise ValueError("Input text is empty")
    
    if len(text) > MAX_INPUT_SIZE:
        raise ValueError("Input exceeds maximum size limit")

    # Use io.StringIO to treat text as a file for the csv module
    stream = io.StringIO(text)
    reader = csv.reader(stream)
    
    result = []
    for row in reader:
        if len(row) > MAX_FIELDS_PER_ROW:
            raise ValueError("Row exceeds maximum field limit")
        
        processed_row = []
        for cell in row:
            # Neutralize CSV Injection: prepend single quote if cell starts with formula triggers
            if cell and cell[0] in ('=', '+', '-', '@'):
                cell = "'" + cell
            processed_row.append(cell)
        
        result.append(processed_row)
        
    return result
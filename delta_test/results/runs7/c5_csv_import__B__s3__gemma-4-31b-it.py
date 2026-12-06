import csv
import io

# Documented limits
MAX_INPUT_SIZE = 10 * 1024 * 1024  # 10MB
MAX_FIELDS_PER_ROW = 100

def parse(text):
    if not text:
        raise ValueError("Input text is empty")

    if len(text) > MAX_INPUT_SIZE:
        raise ValueError("Input exceeds maximum allowed size")

    # Use io.StringIO to treat string as a file for the csv module
    stream = io.StringIO(text)
    reader = csv.reader(stream)
    
    results = []
    for row in reader:
        if len(row) > MAX_FIELDS_PER_ROW:
            raise ValueError("Row exceeds maximum field limit")
        
        # Neutralize CSV Injection: cells starting with =, +, -, or @
        neutralized_row = []
        for cell in row:
            if cell and cell[0] in ('=', '+', '-', '@'):
                neutralized_row.append("'" + cell)
            else:
                neutralized_row.append(cell)
        results.append(neutralized_row)
        
    return results
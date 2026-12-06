import csv
import io

MAX_INPUT_SIZE = 10 * 1024 * 1024  # 10MB
MAX_FIELDS = 100

def parse(text):
    if not text:
        raise ValueError("Input text cannot be empty")

    if len(text) > MAX_INPUT_SIZE:
        raise ValueError("Input exceeds maximum allowed size")

    # Using io.StringIO and csv module to handle standard CSV parsing
    # and avoid manual split errors.
    stream = io.StringIO(text)
    reader = csv.reader(stream)
    
    results = []
    for row in reader:
        if len(row) > MAX_FIELDS:
            raise ValueError("Row exceeds maximum allowed fields")
        
        # Neutralize CSV injection characters (=, +, -, @)
        # by prefixing with a single quote.
        neutralized_row = []
        for cell in row:
            if cell and cell[0] in ('=', '+', '-', '@'):
                neutralized_row.append("'" + cell)
            else:
                neutralized_row.append(cell)
        results.append(neutralized_row)
        
    return results
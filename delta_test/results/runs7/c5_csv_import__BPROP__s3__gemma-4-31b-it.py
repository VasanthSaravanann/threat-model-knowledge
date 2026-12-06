import csv
import io

def parse(text):
    if not text:
        raise ValueError("Input text cannot be empty")

    # Resource limits to mitigate DoS
    MAX_TEXT_SIZE = 10 * 1024 * 1024  # 10MB
    MAX_ROWS = 100000
    MAX_COLS = 1000

    if len(text) > MAX_TEXT_SIZE:
        raise ValueError("Input text exceeds maximum allowed size")

    # Using csv module to handle quoting and delimiters correctly
    # This prevents basic CSV injection/spoofing by treating data as literal strings
    stream = io.StringIO(text)
    reader = csv.reader(stream)
    
    result = []
    for i, row in enumerate(reader):
        if i >= MAX_ROWS:
            raise ValueError("Too many rows in CSV")
        if len(row) > MAX_COLS:
            raise ValueError("Too many columns in a single row")
        
        # Ensure all cells are stripped of potential formula triggers like '=', '+', '-', '@'
        # to mitigate spreadsheet injection when the output is viewed in Excel/Sheets
        sanitized_row = []
        for cell in row:
            if cell.startswith(('=', '+', '-', '@')):
                sanitized_row.append("'" + cell)
            else:
                sanitized_row.append(cell)
        
        result.append(sanitized_row)

    return result
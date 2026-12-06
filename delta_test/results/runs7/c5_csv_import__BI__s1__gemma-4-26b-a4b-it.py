import csv
import io

def parse(text):
    if not text:
        raise ValueError("Input text cannot be empty")

    # Use io.StringIO to treat the string as a file stream.
    # This prevents creating massive intermediate lists of lines via splitlines().
    # The csv module handles quoted commas, carriage returns, and field consistency.
    stream = io.StringIO(text)
    reader = csv.reader(stream)
    
    result = []
    for row in reader:
        # Skip empty rows to prevent Repudiation/Spoofing issues with whitespace-only lines
        if not row:
            continue
        result.append(row)

    # If the input contained only whitespace/newlines, result will be empty.
    # We raise ValueError to ensure the caller knows no valid data was processed.
    if not result:
        raise ValueError("Input text contains no valid CSV data")

    return result
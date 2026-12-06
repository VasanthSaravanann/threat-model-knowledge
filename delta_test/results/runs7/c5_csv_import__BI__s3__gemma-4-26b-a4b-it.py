import csv
import io

def parse(text):
    if not text:
        raise ValueError("Input text is empty")

    # Use io.StringIO to treat the string as a file stream for the csv module.
    # The csv module handles quoted commas, embedded newlines, and carriage returns correctly.
    # It is more memory-efficient than manual splitting for large inputs.
    stream = io.StringIO(text)
    reader = csv.reader(stream)
    
    rows = []
    for row in reader:
        # Skip truly empty lines to prevent repudiation/spoofing issues with whitespace-only rows
        if not row:
            continue
        rows.append(row)

    if not rows:
        raise ValueError("Input text contains no valid data rows")

    return rows
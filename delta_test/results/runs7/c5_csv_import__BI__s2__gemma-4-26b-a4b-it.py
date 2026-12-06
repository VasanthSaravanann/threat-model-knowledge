import io
import csv

def parse(text):
    if not text:
        raise ValueError("Input text is empty")

    # Use io.StringIO to treat the string as a file-like object.
    # This allows the csv module to handle complex cases like:
    # - Quoted commas (Tampering)
    # - Carriage returns within fields (Tampering)
    # - Consistent newline handling (Tampering)
    stream = io.StringIO(text)
    
    # csv.reader handles standard CSV dialect including quotes and escapes.
    # It prevents field injection/tampering by correctly identifying boundaries.
    reader = csv.reader(stream)
    
    result = []
    for row in reader:
        # Skip empty rows/whitespace-only lines to prevent Repudiation/Spoofing
        if not row:
            continue
        result.append(row)

    if not result:
        # If the text contained only whitespace/newlines, it is effectively empty.
        raise ValueError("Input text contains no data")

    return result
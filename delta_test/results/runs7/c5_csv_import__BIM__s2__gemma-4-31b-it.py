import csv
import io

def parse(text):
    if not text:
        raise ValueError("Input text cannot be empty")

    # Limit input size to mitigate Denial of Service (e.g., 10MB)
    if len(text) > 10 * 1024 * 1024:
        raise ValueError("Input text exceeds maximum allowed size")

    # Use csv module to handle "Tampering" (quoted commas) 
    # and ensure standard parsing to avoid "Elevation of Privilege" (no eval())
    stream = io.StringIO(text)
    reader = csv.reader(stream, quotechar='"', delimiter=',', quoting=csv.QUOTE_MINIMAL)
    
    try:
        return list(reader)
    except csv.Error as e:
        raise ValueError(f"Invalid CSV format: {e}")
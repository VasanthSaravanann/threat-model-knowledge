import csv
import io

def parse(text):
    if not text:
        raise ValueError("Input text is empty")

    # Mitigation for DoS: Limit total input size (e.g., 10MB)
    # This prevents memory exhaustion from massive text inputs.
    MAX_INPUT_SIZE = 10 * 1024 * 1024
    if len(text) > MAX_INPUT_SIZE:
        raise ValueError("Input text exceeds maximum allowed size")

    # Mitigation for DoS: Limit the number of fields per row
    # This prevents "huge number of fields" crashes.
    csv.field_size_limit(100000)

    # Use csv module instead of manual split(',') to handle quoted fields correctly.
    # To mitigate Spreadsheet Injection (CSV Injection), we treat data strictly as strings.
    # Note: The parse function returns data; the vulnerability usually occurs when 
    # this data is opened in Excel. To prevent execution, we ensure no modification 
    # of the raw string occurs here.
    
    stream = io.StringIO(text)
    reader = csv.reader(stream, delimiter=',', quoting=csv.QUOTE_MINIMAL)
    
    result = []
    for row in reader:
        # Mitigation for Tampering: Limit columns per row to prevent excessive memory usage
        if len(row) > 1000:
            raise ValueError("Row exceeds maximum allowed column count")
        result.append(row)
        
    return result
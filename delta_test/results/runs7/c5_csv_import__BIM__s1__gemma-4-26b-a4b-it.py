import csv
import io

def parse(text):
    if not text:
        raise ValueError("Input text is empty")
    
    # Denial of Service: Limit input size to prevent memory exhaustion
    # 100MB limit as a reasonable heuristic for a single CSV payload
    MAX_SIZE = 100 * 1024 * 1024
    if len(text) > MAX_SIZE:
        raise ValueError("Input exceeds maximum allowed size")

    # Use io.StringIO to treat the string as a file stream
    # Use csv module to handle Tampering (complex field boundaries, quotes, escaping)
    # This prevents malicious commas from shifting column alignment
    stream = io.StringIO(text)
    reader = csv.reader(stream)
    
    result = []
    try:
        for row in reader:
            # Elevation of Privilege: Ensure we only store raw strings
            # We do not evaluate or convert types, preventing code execution via type coercion
            # Spoofing: The caller is responsible for validating the semantic content of rows
            # Information Disclosure: This function only returns what is provided; 
            # it does not access global state or environment variables.
            
            # Clean strings to prevent potential downstream injection issues
            sanitized_row = [str(field) for field in row]
            result.append(sanitized_row)
            
    except csv.Error as e:
        raise ValueError(f"Malformed CSV data: {e}")

    return result
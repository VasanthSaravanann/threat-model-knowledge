import csv
import io

def parse(text):
    if not text:
        raise ValueError("Input text cannot be empty")

    # Limit memory consumption to prevent DoS (e.g., 10MB limit)
    if len(text) > 10 * 1024 * 1024:
        raise ValueError("Input text exceeds maximum allowed size")

    # Use csv module to handle quoting and escaping, preventing 
    # "Tampering" (malicious commas altering boundaries)
    # Using a StringIO buffer to treat the string as a file
    stream = io.StringIO(text)
    reader = csv.reader(stream, quoting=csv.QUOTE_MINIMAL)
    
    try:
        # Convert iterator to list to return list of lists
        # The data is returned as strings, mitigating "Elevation of Privilege" 
        # (no eval() or execution of parsed content)
        return list(reader)
    except Exception as e:
        raise ValueError(f"Failed to parse CSV: {e}")
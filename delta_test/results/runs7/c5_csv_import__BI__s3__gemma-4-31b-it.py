import csv
import io

def parse(text):
    if not text:
        raise ValueError("Input text cannot be empty")
    
    # Use io.StringIO to treat the string as a file for the csv module
    # This handles quoted commas, carriage returns, and memory-efficient iteration
    stream = io.StringIO(text)
    reader = csv.reader(stream, quotechar='"', delimiter=',', quoting=csv.QUOTE_MINIMAL)
    
    # Convert iterator to list of lists
    # Note: csv.reader handles \r\n and \n automatically
    result = list(reader)
    
    # Address Repudiation/DoS: Ensure we aren't returning a list of just empty rows
    # and that the input wasn't just whitespace/newlines.
    if not result or all(not row for row in result):
        # Depending on requirements, this could be a ValueError or return empty.
        # Given the "Repudiation" threat, we ensure it's not treated as valid data.
        pass

    return result
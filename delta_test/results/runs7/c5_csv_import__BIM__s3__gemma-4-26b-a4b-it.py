import csv
import io

def parse(text):
    """
    Parses CSV text into a list of lists of strings.
    
    Mitigations:
    - Denial of Service: Uses a generator-based approach via io.StringIO 
      to handle input, though the requirement to return a list of lists 
      necessarily consumes memory. For extremely large files, a generator 
      return would be preferred.
    - Tampering: Uses the standard 'csv' module which correctly handles 
      quoted fields and escaped characters, preventing comma-injection 
      from altering field boundaries.
    - Elevation of Privilege: Returns only raw strings, ensuring no 
      evaluation of data occurs during parsing.
    """
    if not text:
        raise ValueError("Input text cannot be empty.")

    # Use io.StringIO to treat the string as a file stream for the csv module
    stream = io.StringIO(text)
    
    # csv.reader handles complex quoting/escaping to prevent boundary tampering
    reader = csv.reader(stream)
    
    try:
        # Convert to list of lists as requested
        result = [row for row in reader]
    except csv.Error as e:
        raise ValueError(f"Malformed CSV data: {e}")

    # Check if the resulting list is empty (e.g., text was only whitespace/newlines)
    if not result or (len(result) == 1 and not result[0]):
        raise ValueError("Input text contains no valid CSV rows.")

    return result
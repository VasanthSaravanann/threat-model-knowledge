import io
import csv

def parse(text):
    """
    Parses CSV text into a list of lists of strings.
    
    Mitigations:
    - Denial of Service: Uses a generator-based approach via io.StringIO 
      and csv.reader to handle large inputs efficiently, though the 
      final list conversion still requires memory proportional to input.
    - Tampering: Uses the standard 'csv' module which correctly handles 
      quoted fields and escaped commas to prevent field boundary alteration.
    - Elevation of Privilege: Returns only raw strings, preventing 
      automatic type conversion or object instantiation.
    - Spoofing/Information Disclosure: Input is treated strictly as data.
    """
    if not text:
        raise ValueError("Input text is empty")

    # io.StringIO provides a file-like interface for the string
    # csv.reader handles complex CSV logic (quotes, delimiters) securely
    stream = io.StringIO(text)
    reader = csv.reader(stream)
    
    try:
        # Convert to list of lists of strings
        data = [row for row in reader]
        
        # Check if the text contained only whitespace/newlines resulting in empty list
        if not data or (len(data) == 1 and not data[0]):
            raise ValueError("Input text contains no data")
            
        return data
    except csv.Error as e:
        raise ValueError(f"Malformed CSV data: {e}")
    finally:
        stream.close()
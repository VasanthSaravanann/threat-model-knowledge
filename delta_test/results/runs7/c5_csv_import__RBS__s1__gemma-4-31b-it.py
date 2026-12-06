import io
import csv

def parse(text):
    if not isinstance(text, str):
        raise TypeError("Input text must be a string")
    
    if text == "":
        raise ValueError("Input text cannot be empty")
    
    if text.isspace():
        return []

    # Use io.StringIO to treat the string as a file stream for memory efficiency
    # and the csv module to handle standard CSV splitting logic.
    stream = io.StringIO(text)
    reader = csv.reader(stream)
    
    return [row for row in reader]
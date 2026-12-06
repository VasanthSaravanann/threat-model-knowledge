import io
import csv

def parse(text):
    if not isinstance(text, str):
        raise TypeError("Input must be a string")
    
    if not text:
        raise ValueError("Input text is empty")

    if text.isspace():
        return []

    # Using io.StringIO and csv.reader allows for efficient stream processing.
    # For very large strings, this avoids unnecessary duplication of the data
    # while adhering to the standard library requirement.
    stream = io.StringIO(text)
    reader = csv.reader(stream)
    
    return [row for row in reader]
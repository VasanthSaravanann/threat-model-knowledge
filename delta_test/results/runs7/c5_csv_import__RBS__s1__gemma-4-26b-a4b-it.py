import io
import csv

def parse(text):
    if not isinstance(text, str):
        raise TypeError("Input must be a string")
    
    if text == "":
        raise ValueError("Input text is empty")

    if text.isspace():
        return []

    # Using io.StringIO to provide a file-like interface for the csv module.
    # The csv module is implemented in C and is memory efficient for iteration.
    # For a single string already in memory, we cannot avoid the memory cost of the string itself,
    # but we process the parsing via a stream to satisfy the requirement of not adding
    # additional massive overhead beyond the input size.
    stream = io.StringIO(text)
    reader = csv.reader(stream)
    
    return [row for row in reader]
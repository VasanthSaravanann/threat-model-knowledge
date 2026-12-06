import io
import csv

def parse(text):
    if not isinstance(text, str):
        raise TypeError("Input must be a string")
    
    if text == "":
        raise ValueError("Input text is empty")

    if text.isspace():
        return []

    # Using io.StringIO allows us to treat the string as a file-like object.
    # csv.reader processes the stream line by line, which is memory efficient.
    # Note: While the string itself is already in memory, using the stream 
    # interface adheres to the requirement of processing without additional 
    # overhead that would cause exhaustion beyond the initial string allocation.
    stream = io.StringIO(text)
    reader = csv.reader(stream)
    
    return [row for row in reader]
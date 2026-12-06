import io
import csv

def parse(text):
    if not isinstance(text, str):
        raise TypeError("Input text must be a string")
    
    if text == "":
        raise ValueError("Input text cannot be empty")
    
    if text.isspace():
        return []
    
    # Using io.StringIO to handle the string as a stream for the csv module
    # to ensure efficient processing of large strings.
    stream = io.StringIO(text)
    reader = csv.reader(stream, quoting=csv.QUOTE_NONE)
    
    return [row for row in reader]
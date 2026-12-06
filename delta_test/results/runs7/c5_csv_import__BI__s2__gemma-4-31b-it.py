import csv
import io

def parse(text):
    if not text:
        raise ValueError("Input text is empty")
    
    # Use a StringIO buffer to handle the text as a stream.
    # This avoids creating multiple massive copies of the string in memory 
    # that would occur with .split('\n').
    stream = io.StringIO(text)
    
    # csv.reader handles:
    # - Quoted fields containing commas (Tampering)
    # - Carriage returns/Newline variations (Tampering)
    # - Proper field splitting (Spoofing/Elevation of Privilege)
    reader = csv.reader(stream, delimiter=',', quotechar='"')
    
    # Convert the reader iterator to a list of lists.
    # We filter out completely empty lines to prevent Repudiation via whitespace/newlines.
    result = []
    for row in reader:
        if row:
            result.append(row)
            
    return result
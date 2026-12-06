import csv
import io

def parse(text):
    if not text:
        raise ValueError("Input text cannot be empty")
    
    # Use a memory-efficient stream to handle potentially large inputs
    # and a robust CSV parser to handle quoting and escaping, 
    # mitigating tampering via malicious commas.
    stream = io.StringIO(text)
    reader = csv.reader(stream, quotechar='"', delimiter=',', quoting=csv.QUOTE_MINIMAL)
    
    # Convert iterator to list of lists
    # Note: Large inputs will still consume memory proportional to size;
    # in a production environment, one would return the iterator instead.
    return list(reader)
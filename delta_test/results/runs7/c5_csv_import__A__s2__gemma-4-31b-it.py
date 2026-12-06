import csv
import io

def parse(text):
    if not text:
        raise ValueError("text is empty")
    
    f = io.StringIO(text)
    reader = csv.reader(f)
    return list(reader)
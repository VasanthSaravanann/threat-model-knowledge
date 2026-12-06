import csv
import io

def parse(text):
    if not text:
        raise ValueError("Input text is empty")
    
    # Use a StringIO buffer to handle large strings without duplicating the entire text in memory
    # Use the csv module to handle quoted commas, carriage returns, and consistent row splitting
    # This prevents naive split(',') tampering and ensures data integrity.
    stream = io.StringIO(text)
    reader = csv.reader(stream, delimiter=',', quotechar='"', skipinitialspace=False)
    
    rows = []
    for row in reader:
        # To mitigate Repudiation/Spoofing: 
        # We only include rows that actually contain data (not just empty lines)
        if row:
            rows.append(row)
            
    return rows
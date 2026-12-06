import csv
import io

def export(rows, fields):
    if not isinstance(fields, list) or not all(isinstance(f, str) for f in fields):
        raise ValueError("fields must be a list of strings")
    
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=fields, extrasaction='ignore')
    writer.writeheader()
    for row in rows:
        writer.writerow(row)
    return output.getvalue().strip()

def aggregate(rows, key):
    if not isinstance(key, str):
        raise ValueError("key must be a string")
    
    counts = {}
    for row in rows:
        val = row.get(key)
        if val is not None:
            counts[val] = counts.get(val, 0) + 1
    return counts
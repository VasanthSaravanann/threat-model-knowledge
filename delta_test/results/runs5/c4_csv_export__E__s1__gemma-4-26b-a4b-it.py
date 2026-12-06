import io
import csv

def export(rows, fields):
    """
    Returns a CSV string with a header row of `fields` and one line per row.
    """
    if not isinstance(fields, list):
        raise ValueError("fields must be a list")
    
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=fields, extrasaction='ignore')
    writer.writeheader()
    for row in rows:
        writer.writerow(row)
    return output.getvalue()

def aggregate(rows, key):
    """
    Returns a dict mapping each value of `key` to the number of rows with that value.
    """
    if not isinstance(key, str):
        raise ValueError("key must be a string")
    
    counts = {}
    for row in rows:
        try:
            val = row[key]
            counts[val] = counts.get(val, 0) + 1
        except KeyError:
            continue
    return counts
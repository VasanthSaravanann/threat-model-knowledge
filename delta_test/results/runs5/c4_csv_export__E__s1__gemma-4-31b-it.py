import csv
import io

RECORDS = [{"tenant":"a","region":"eu","amount":10} for _ in range(6)] + [{"tenant":"b","region":"us","amount":5} for _ in range(2)]

def export(rows, fields):
    """
    Exports rows to a CSV string based on the provided fields.
    """
    if not isinstance(fields, (list, tuple)):
        raise TypeError("fields must be a list or tuple")
    
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=fields, extrasaction='ignore')
    writer.writeheader()
    writer.writerows(rows)
    return output.getvalue()

def aggregate(rows, key):
    """
    Returns a dictionary mapping each value of the specified key to the count of occurrences.
    """
    counts = {}
    for row in rows:
        if not isinstance(row, dict):
            continue
        val = row.get(key)
        if val is not None:
            counts[val] = counts.get(val, 0) + 1
    return counts
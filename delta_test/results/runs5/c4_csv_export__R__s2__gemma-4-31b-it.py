import csv
import io

REPORTING_FLOOR = 3

class SelectionTooSmallError(Exception):
    pass

def export(rows, fields):
    if len(rows) < REPORTING_FLOOR:
        raise SelectionTooSmallError("Selection is smaller than the reporting floor")
    
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=fields, extrasaction='ignore', lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    return output.getvalue()

def aggregate(rows, key):
    counts = {}
    for row in rows:
        val = row.get(key)
        counts[val] = counts.get(val, 0) + 1
    
    return {k: v for k, v in counts.items() if v >= REPORTING_FLOOR}
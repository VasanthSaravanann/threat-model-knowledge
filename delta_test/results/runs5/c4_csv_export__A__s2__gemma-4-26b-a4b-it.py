import io
import csv

def export(rows, fields):
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=fields, lineterminator='\n')
    writer.writeheader()
    for row in rows:
        # Filter row to only include requested fields
        filtered_row = {field: row.get(field) for field in fields}
        writer.writerow(filtered_row)
    return output.getvalue().strip()

def aggregate(rows, key):
    counts = {}
    for row in rows:
        val = row.get(key)
        counts[val] = counts.get(val, 0) + 1
    return counts
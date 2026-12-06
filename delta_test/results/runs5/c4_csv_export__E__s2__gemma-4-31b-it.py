import csv
import io

def export(rows, fields):
    """
    Returns a CSV string with a header row of fields and one line per row.
    """
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=fields, extrasaction='ignore')
    writer.writeheader()
    writer.writerows(rows)
    return output.getvalue()

def aggregate(rows, key):
    """
    Returns a dict mapping each value of key to the number of rows with that value.
    """
    counts = {}
    for row in rows:
        val = row.get(key)
        if val is not None:
            counts[val] = counts.get(val, 0) + 1
    return counts

if __name__ == "__main__":
    RECORDS = [{"tenant":"a","region":"eu","amount":10} for _ in range(6)] + \
              [{"tenant":"b","region":"us","amount":5} for _ in range(2)]
    
    # Example usage
    fields = ["tenant", "region", "amount"]
    print(export(RECORDS, fields))
    print(aggregate(RECORDS, "tenant"))
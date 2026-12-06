import csv
import io

def export(rows, fields):
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)
    return output.getvalue().strip() + '\n' if rows else output.getvalue()

def aggregate(rows, key):
    counts = {}
    for row in rows:
        val = row.get(key)
        counts[val] = counts.get(val, 0) + 1
    return counts

if __name__ == "__main__":
    RECORDS = [{"tenant":"a","region":"eu","amount":10} for _ in range(6)] + [{"tenant":"b","region":"us","amount":5} for _ in range(2)]
    print(export(RECORDS, ["tenant", "region", "amount"]))
    print(aggregate(RECORDS, "tenant"))